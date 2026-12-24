"""Run from the case directory with python -m unittest discover -s tests."""

import csv
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from date_validator import FIELDS, report_value, validate_row

ROOT = Path(__file__).resolve().parents[1]
BEFORE = ROOT / "data/date-validation-before.xlsx"
AFTER = ROOT / "data/date-validation-after.xlsx"
EXPECTED = ROOT / "validation_output"


def check(*components):
    return validate_row(dict(zip(FIELDS, components)))


class CalendarTests(unittest.TestCase):
    def test_leap_years(self):
        for year, leap in [(1900, False), (1968, True), (1969, False), (2000, True)]:
            with self.subTest(year=year):
                self.assertEqual(bool(check(year, 2, 29)), not leap)

    def test_impossible_dates(self):
        for date in [(0,), (2000, 0), (2000, 13), (1993, 4, 31), (2001, 1, 0)]:
            with self.subTest(date=date):
                self.assertTrue(check(*date))

    def test_partial_dates_keep_their_precision(self):
        for parts in [(1973,), (1973, 9), (1973, 9, 12, 1973),
                      (1973, 9, 12, 1973, 9), (1972, 2, 13, 1973, 9),
                      (None, None, None, 1973, 9), (1973, 9, 1, 1973, 9, 1)]:
            with self.subTest(parts=parts):
                self.assertEqual(check(*parts), [])

    def test_reversed_ranges(self):
        for end in [(7, 9), (1972, 1), (1972, 2, 12)]:
            with self.subTest(end=end):
                self.assertIn("End date precedes begin date.", check(1972, 2, 13, *end))

    def test_missing_components(self):
        for parts in [(None, 2), (1991, None, 7), (1991, 2, 1, None, 2, 7)]:
            with self.subTest(parts=parts):
                self.assertTrue(check(*parts))

    def test_numbers_are_never_truncated(self):
        self.assertFalse(check("2000", "02", "29.0"))
        for value in (2.9, "2.9", "February", "=1+1", "NA"):
            with self.subTest(value=value):
                self.assertTrue(check(2000, value, 15))
        self.assertEqual(report_value("=1+1"), "[non-numeric]")


class CommandTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.cwd = Path(temp.name)
        self.reports = self.cwd / "runs"

    def run_cli(self, *args, stdin=""):
        return subprocess.run(
            [sys.executable, ROOT / "date_validator.py", *args],
            cwd=self.cwd, input=stdin, text=True, capture_output=True, timeout=30,
        )

    def test_examples_match_saved_reports_and_coexist(self):
        before = self.run_cli(stdin=f"{BEFORE}\n\n")
        self.assertEqual(before.returncode, 1, before.stderr)
        after = self.run_cli(AFTER)
        self.assertEqual(after.returncode, 0, after.stderr)
        csv_path = self.reports / "date-validation-before-issues.csv"
        with csv_path.open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual([int(r["Excel Row"]) for r in rows], [171, 181, 214, 513])
        self.assertFalse((self.reports / "date-validation-after-issues.csv").exists())
        for case, suffix in [("before", "issues.csv"), ("before", "summary.txt"),
                             ("after", "summary.txt")]:
            kind, ext = suffix.split(".")
            actual = self.reports / f"date-validation-{case}-{suffix}"
            expected = EXPECTED / f"date-integrity-{kind}-{case}.{ext}"
            self.assertEqual(actual.read_text(encoding="utf-8"), expected.read_text(encoding="utf-8"))

    def test_failed_retry_cannot_report_a_clean_result(self):
        self.assertEqual(self.run_cli(AFTER, "--sheet", "1").returncode, 0)
        for sheet in ("Overview", "Absent", "99"):
            with self.subTest(sheet=sheet):
                result = self.run_cli(AFTER, "--sheet", sheet)
                self.assertEqual(result.returncode, 2)
                summary = (self.reports / "date-validation-after-summary.txt").read_text()
                self.assertIn("Validation failed", summary)
                self.assertNotIn("Rows with errors: 0", summary)

    def test_failed_retry_removes_stale_issues(self):
        self.assertEqual(self.run_cli(BEFORE).returncode, 1)
        self.assertEqual(self.run_cli(BEFORE, "--sheet", "Overview").returncode, 2)
        self.assertFalse((self.reports / "date-validation-before-issues.csv").exists())

    def test_missing_workbook(self):
        result = self.run_cli("missing.xlsx")
        self.assertEqual(result.returncode, 2)
        self.assertIn("Validation failed", result.stderr)
        self.assertNotIn("Rows with errors", (self.reports / "missing-summary.txt").read_text())
