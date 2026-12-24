"""Analyze publication-year completeness and plausible ranges."""

import argparse
import json
import re
from collections import Counter, defaultdict

from analysis_common import blank_mask, clean_series, read_dataset, write_json


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("dataset", help="Path to the Voyager CSV export")
    parser.add_argument("--column", default="BEGIN_PUB_DATE")
    parser.add_argument("--id-column", default="MFHD_ID")
    parser.add_argument("--min-year", type=int, default=1500)
    parser.add_argument("--max-year", type=int, default=2025)
    parser.add_argument("--output", help="Optional JSON output path")
    args = parser.parse_args()

    frame = read_dataset(args.dataset, [args.id_column, args.column])
    values = clean_series(frame[args.column])
    blanks = blank_mask(frame[args.column])
    invalid = defaultdict(list)
    valid_years = []
    year_pattern = re.compile(r"^\d{4}$")

    for index, value in values[~blanks].items():
        identifier = frame.at[index, args.id_column]
        if year_pattern.fullmatch(value):
            year = int(value)
            if args.min_year <= year <= args.max_year:
                valid_years.append(year)
                continue
        invalid[value].append(identifier)

    decades = Counter((year // 10) * 10 for year in valid_years)
    result = {
        "total_records": len(frame),
        "column": args.column,
        "blank_count": int(blanks.sum()),
        "blank_ids": frame.loc[blanks, args.id_column].tolist(),
        "valid_year_count": len(valid_years),
        "valid_year_range": [min(valid_years), max(valid_years)] if valid_years else None,
        "plausible_range": [args.min_year, args.max_year],
        "invalid_record_count": sum(len(ids) for ids in invalid.values()),
        "invalid_patterns": dict(sorted(invalid.items())),
        "counts_by_decade": {str(year): count for year, count in sorted(decades.items())},
    }
    write_json(json.dumps(result, indent=2, ensure_ascii=False), args.output)


if __name__ == "__main__":
    main()
