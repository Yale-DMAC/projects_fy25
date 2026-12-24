"""Check all five command-line tools and reconcile the historical CSVs offline."""

import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts" / "python-postprocessing"
DATA = ROOT / "data" / "spreadsheets"
EXPORT = DATA / "2025-04-24-mssa-diss-blank-mfhd.csv"


def analyze(script, dataset, *args):
    result = subprocess.run(
        [sys.executable, SCRIPTS / f"{script}.py", dataset, *args],
        check=True, capture_output=True, text=True, encoding="utf-8",
    )
    return json.loads(result.stdout)


class SmallExportTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.dataset = Path(directory.name) / "example.csv"
        with self.dataset.open("w", encoding="utf-8-sig", newline="") as stream:
            csv.writer(stream).writerows([
                ["MFHD_ID", "BIB_ID", "TITLE", "AUTHOR", "BEGIN_PUB_DATE",
                 "PUBLISHER", "PUB_PLACE", "DISPLAY_CALL_NO"],
                ["001", "A", " Map ", " Reed ", "", "Press", " Town ", ""],
                ["002", "A", "Map ", "Reed  ", "19uu", " ", "Town", "   "],
                ["003", "B", "Letters", "", "2025", "", "", "None"],
                ["004", "C", "Notes", " ", "2026", "Press ", " ", "MS 4"],
            ])

    def test_literal_none_survives_blank_check(self):
        result = analyze("analyze_blanks", self.dataset)
        field = result["columns"]["DISPLAY_CALL_NO"]
        self.assertEqual(field["blank_count"], 2)
        self.assertEqual(field["example_ids"], ["001", "002"])

    def test_year_check_separates_missing_uncertain_and_future_values(self):
        result = analyze("analyze_pub_date", self.dataset)
        self.assertEqual(result["blank_ids"], ["001"])
        self.assertEqual(result["valid_year_count"], 1)
        self.assertEqual(result["valid_year_range"], [2025, 2025])
        self.assertEqual(result["invalid_patterns"], {"19uu": ["002"], "2026": ["004"]})

    def test_missing_publishers_and_places_are_excluded_from_frequencies(self):
        fields = analyze("analyze_publisher_place", self.dataset)["columns"]
        for name, value in [("PUBLISHER", "Press"), ("PUB_PLACE", "Town")]:
            with self.subTest(field=name):
                self.assertEqual(fields[name]["blank_count"], 2)
                self.assertEqual(fields[name]["value_counts"], {value: 2})

    def test_blank_authors_do_not_form_a_duplicate_group(self):
        field = analyze("analyze_uniqueness", self.dataset)["columns"]["AUTHOR"]
        self.assertEqual(field["blank_count"], 2)
        self.assertEqual(field["duplicate_value_count"], 1)
        self.assertEqual(field["rows_with_duplicate_values"], 2)

    def test_padded_titles_and_authors_keep_their_holdings_ids(self):
        output = self.dataset.with_name("groups.csv")
        result = analyze("summarize_duplicates", self.dataset, "--output-csv", output)
        self.assertEqual(result["summary_row_count"], 3)
        with output.open(encoding="utf-8", newline="") as stream:
            self.assertCountEqual(list(csv.reader(stream))[1:], [
                ["BIB_ID", "A", "2", "001, 002"],
                ["TITLE", "Map", "2", "001, 002"],
                ["AUTHOR", "Reed", "2", "001, 002"],
            ])


class HistoricalExportTests(unittest.TestCase):
    def test_holdings_and_bibliographic_counts(self):
        result = analyze("analyze_uniqueness", EXPORT)
        self.assertEqual(result["total_records"], 11566)
        columns = result["columns"]
        self.assertEqual(columns["MFHD_ID"]["unique_nonblank_count"], 11566)
        self.assertEqual(columns["BIB_ID"]["unique_nonblank_count"], 11363)
        self.assertEqual(columns["BIB_ID"]["rows_with_duplicate_values"], 404)

    def test_corrected_blank_counts(self):
        fields = analyze("analyze_blanks", EXPORT)["columns"]
        self.assertEqual({k: v["blank_count"] for k, v in fields.items()}, {
            "MFHD_ID": 0, "BIB_ID": 0, "TITLE": 0, "AUTHOR": 3,
            "BEGIN_PUB_DATE": 1, "END_PUB_DATE": 11257, "PUBLISHER": 5496,
            "PUB_PLACE": 5431, "DISPLAY_CALL_NO": 11566,
        })

    def test_every_saved_group_and_its_holdings_ids(self):
        def groups(path):
            # The two formats have different headers and the same column order.
            with path.open(encoding="utf-8-sig", newline="") as stream:
                reader = csv.reader(stream)
                next(reader)
                return sorted(
                    (field, value, int(count), sorted(i.strip() for i in ids.split(",")))
                    for field, value, count, ids in reader
                )

        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "groups.csv"
            result = analyze("summarize_duplicates", EXPORT, "--output-csv", output)
            self.assertEqual(result["duplicate_value_counts"],
                             {"BIB_ID": 201, "TITLE": 202, "AUTHOR": 213})
            actual = groups(output)
            self.assertEqual(len(actual), 616)
            self.assertEqual(actual, groups(DATA / "duplicate-summary-by-value.csv"))


if __name__ == "__main__":
    unittest.main()
