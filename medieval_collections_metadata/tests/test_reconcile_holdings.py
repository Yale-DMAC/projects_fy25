import csv
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.reconcile_holdings import EXAMPLE, read_rows, reconcile


class HoldingsTests(unittest.TestCase):
    def test_two_families(self):
        totals, families = reconcile(read_rows(EXAMPLE))
        self.assertEqual(totals, {
            "family_rows": 9, "direct_pairs": 4, "additional_pairs": 2,
            "distinct_pairs": 6, "extra_family_placements": 3,
            "distinct_bibs": 3, "direct_bibs": 3, "repeated_direct_bibs": 1,
            "direct_pairs_for_cohort": 2, "expanded_pairs_for_cohort": 3,
            "all_bibs_with_multiple_holdings": 2,
        })
        self.assertEqual([r["direct_pairs"] for r in families], [2, 2])
        self.assertEqual([r["family_rows"] for r in families], [5, 4])

    def test_counts_are_independent_of_row_order(self):
        rows = list(read_rows(EXAMPLE))
        self.assertEqual(reconcile(rows), reconcile(reversed(rows)))

    def test_count_pairs_when_two_bibs_share_an_mfhd(self):
        row = next(read_rows(EXAMPLE))
        totals, _ = reconcile([row, dict(row, bib_id="B99")])
        self.assertEqual(totals["distinct_pairs"], 2)

    def test_ambiguous_rows_need_review(self):
        row = next(read_rows(EXAMPLE))
        for rows in ([row, row], [dict(row, mfhd_id="")], [],
                     [row, dict(row, family="Beacon", call_number="Beacon 2")]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                reconcile(rows)

    def test_folder_mode_and_case_insensitive_match(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp) / "North_Wing"
            folder.mkdir()
            path = folder / "example-cleaned.csv"
            path.write_text("bib_id,mfhd_id,call_number\n01,04,NORTH Wing 12\n")
            totals, families = reconcile(read_rows(Path(tmp)))
            self.assertEqual(totals["direct_pairs"], 1)
            self.assertEqual(families[0]["family"], "North Wing")

    def test_family_summary(self):
        with (EXAMPLE.parent / "prefix-family-summary.csv").open() as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual(len({r["family"] for r in rows}), 24)
        for r in rows:
            self.assertEqual(int(r["direct_pairs"]) + int(r["other_rows"]),
                             int(r["family_rows"]))
        self.assertEqual(sum(int(r["direct_pairs"]) for r in rows), 22481)
        self.assertEqual(sum(int(r["other_rows"]) for r in rows), 2732)
        self.assertEqual(sum(int(r["family_rows"]) for r in rows), 25213)
