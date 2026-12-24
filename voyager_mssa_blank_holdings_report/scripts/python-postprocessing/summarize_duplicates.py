"""Create a compact value-to-MFHD duplicate summary."""

import argparse
import json
from pathlib import Path

import pandas as pd

from analysis_common import blank_mask, clean_series, read_dataset, write_json


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("dataset", help="Path to the Voyager CSV export")
    parser.add_argument("--columns", nargs="+", default=["BIB_ID", "TITLE", "AUTHOR"])
    parser.add_argument("--id-column", default="MFHD_ID")
    parser.add_argument("--output", help="Optional JSON summary path")
    parser.add_argument("--output-csv", help="Optional grouped duplicate CSV")
    args = parser.parse_args()

    required = list(dict.fromkeys([args.id_column, *args.columns]))
    frame = read_dataset(args.dataset, required)
    summary_rows = []
    counts_by_column = {}

    for column in args.columns:
        values = clean_series(frame[column])
        nonblank = values[~blank_mask(frame[column])]
        counts = nonblank.value_counts()
        duplicate_values = counts[counts > 1].index
        counts_by_column[column] = len(duplicate_values)
        for value in sorted(duplicate_values):
            mask = values.eq(value)
            identifiers = frame.loc[mask, args.id_column].astype(str).drop_duplicates().tolist()
            summary_rows.append(
                {
                    "column_analyzed": column,
                    "duplicate_value": value,
                    "occurrence_count": int(mask.sum()),
                    "associated_mfhd_ids": ", ".join(identifiers),
                }
            )

    if args.output_csv:
        path = Path(args.output_csv)
        path.parent.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(summary_rows).to_csv(path, index=False)

    result = {
        "total_records": len(frame),
        "duplicate_value_counts": counts_by_column,
        "summary_row_count": len(summary_rows),
    }
    write_json(json.dumps(result, indent=2, ensure_ascii=False), args.output)


if __name__ == "__main__":
    main()
