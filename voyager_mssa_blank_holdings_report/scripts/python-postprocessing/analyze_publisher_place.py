"""Analyze publisher and publication-place completeness and values."""

import argparse
import json

from analysis_common import blank_mask, clean_series, read_dataset, write_json


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("dataset", help="Path to the Voyager CSV export")
    parser.add_argument("--columns", nargs="+", default=["PUBLISHER", "PUB_PLACE"])
    parser.add_argument("--output", help="Optional JSON output path")
    args = parser.parse_args()

    frame = read_dataset(args.dataset, args.columns)
    result = {"total_records": len(frame), "columns": {}}
    for column in args.columns:
        values = clean_series(frame[column])
        blanks = blank_mask(frame[column])
        nonblank = values[~blanks]
        result["columns"][column] = {
            "blank_count": int(blanks.sum()),
            "nonblank_count": int((~blanks).sum()),
            "unique_nonblank_count": int(nonblank.nunique()),
            "value_counts": {str(value): int(count) for value, count in nonblank.value_counts().items()},
        }

    write_json(json.dumps(result, indent=2, ensure_ascii=False), args.output)


if __name__ == "__main__":
    main()
