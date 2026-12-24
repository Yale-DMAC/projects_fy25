import csv
import unittest

from src.classify_008_dates import EXAMPLE, bounds, classify


class DateTests(unittest.TestCase):
    def test_example_decisions_and_reasons(self):
        with EXAMPLE.open(encoding="utf-8") as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual({r["expected_rule"] for r in rows}, {
            "after", "within", "crosses", "questionable", "questionable_after", "unresolved"
        })
        for row in rows:
            with self.subTest(row=row):
                result = classify(row["date_type"], row["date1"], row["date2"])
                self.assertEqual(result, (row["expected_decision"], row["expected_rule"]))

    def test_year_bounds(self):
        self.assertEqual(bounds("15uu"), (1500, 1599))
        self.assertEqual(bounds("1uuu"), (1000, 1999))
        for value in ("", "0000", "9999", "uuuu", "15", "15x0"):
            self.assertIsNone(bounds(value))

    def test_upper_boundary(self):
        self.assertEqual(classify("i", "1550", "1599"), ("Include", "within"))
        self.assertEqual(classify("i", "1550", "1600"), ("Exclude", "crosses"))

    def test_questionable_start_controls_decision(self):
        self.assertEqual(classify("q", "1599", "1700")[0], "Manual Review")
        self.assertEqual(classify("q", "1600", "")[0], "Exclude")

    def test_late_start_precedes_endpoint_review(self):
        for date2 in ("", "9999", "1640"):
            self.assertEqual(classify("m", "1650", date2), ("Exclude", "after"))
        self.assertEqual(classify("i", "1540", "")[0], "Manual Review")

    def test_reprint_uncertainty(self):
        self.assertEqual(classify("r", "1800", "uuuu"), ("Exclude", "crosses"))
        self.assertEqual(classify("r", "1800", "")[0], "Manual Review")
        self.assertEqual(classify("r", "1550", "1900"), ("Exclude", "after"))

    def test_summary_denominators(self):
        with (EXAMPLE.parent / "osborn-date-summary.csv").open() as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual(sum(int(r["holding_rows"]) for r in rows), 8843)
        self.assertEqual(sum(int(r["distinct_bibs"]) for r in rows), 6088)
