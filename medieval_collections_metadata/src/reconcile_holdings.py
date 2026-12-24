"""Count prefix matches, related holdings and repeated family placements."""

import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

EXAMPLE = Path(__file__).resolve().parents[1] / "data" / "holdings-examples.csv"


def read_rows(path):
    """Read one combined CSV or a directory of FAMILY/*-cleaned.csv files."""
    files = sorted(path.glob("*/*-cleaned.csv")) if path.is_dir() else [path]
    if not files:
        raise ValueError("No family files found.")
    for file in files:
        with file.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            required = {"bib_id", "mfhd_id", "call_number"}
            if not path.is_dir():
                required.add("family")
            missing = required.difference(reader.fieldnames or [])
            if missing:
                raise ValueError(f"{file.name}: missing {sorted(missing)}")
            for row in reader:
                if path.is_dir():
                    row["family"] = file.parent.name.replace("_", " ")
                yield row


def reconcile(rows):
    """Classify each pair once globally, retaining every family placement."""
    calls = {}
    direct = set()
    families = defaultdict(set)
    by_family = defaultdict(set)
    for row in rows:
        family, bib, mfhd, call = (
            (row.get(field) or "").strip()
            for field in ("family", "bib_id", "mfhd_id", "call_number")
        )
        if not (family and bib and mfhd):
            raise ValueError("A family, BIB ID and MFHD ID are required for each row.")
        pair = (bib, mfhd)
        if pair in families[family]:
            raise ValueError(f"Repeated pair within {family}: {pair}")
        if calls.setdefault(pair, call) != call:
            raise ValueError(f"Conflicting call numbers for {pair}")
        families[family].add(pair)
        if call.casefold().startswith(family.casefold()):
            direct.add(pair)
            by_family[family].add(pair)
    if not calls:
        raise ValueError("No holdings to reconcile.")

    hits = Counter(bib for bib, _ in direct)
    expanded = Counter(bib for bib, _ in calls)
    cohort = {bib for bib, count in hits.items() if count > 1}
    placements = sum(map(len, families.values()))
    totals = {
        "family_rows": placements,
        "direct_pairs": len(direct),
        "additional_pairs": len(calls) - len(direct),
        "distinct_pairs": len(calls),
        "extra_family_placements": placements - len(calls),
        "distinct_bibs": len(expanded),
        "direct_bibs": len(hits),
        "repeated_direct_bibs": len(cohort),
        "direct_pairs_for_cohort": sum(hits[bib] for bib in cohort),
        "expanded_pairs_for_cohort": sum(expanded[bib] for bib in cohort),
        "all_bibs_with_multiple_holdings": sum(n > 1 for n in expanded.values()),
    }
    summary = []
    for family, pairs in sorted(families.items()):
        matched = by_family[family]
        summary.append({
            "family": family,
            "direct_pairs": len(matched),
            "other_rows": len(pairs - matched),
            "family_rows": len(pairs),
            "distinct_bibs": len({bib for bib, _ in pairs}),
        })
    return totals, summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path, default=EXAMPLE)
    parser.add_argument("--families", action="store_true", help="Include per-family counts")
    args = parser.parse_args()
    try:
        totals, families = reconcile(read_rows(args.input))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    result = {"totals": totals, "families": families} if args.families else totals
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
