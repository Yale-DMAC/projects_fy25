"""Analyze identifier and descriptive-field uniqueness."""

import argparse
import json
from pathlib import Path

import pandas as pd

from analysis_common import blank_mask, clean_series, read_dataset, write_json


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("dataset", help="Path to the Voyager CSV export")
    parser.add_argument("--columns", nargs="+", default=["MFHD_ID", "BIB_ID", "TITLE", "AUTHOR"])
    parser.add_argument("--id-column", default="MFHD_ID")
    parser.add_argument("--output", help="Optional JSON summary path")
    parser.add_argument("--output-csv", help="Optional CSV containing rows with duplicate values")
    args = parser.parse_args()

    required = list(dict.fromkeys([args.id_column, *args.columns]))
    frame = read_dataset(args.dataset, required)
    result = {"total_records": len(frame), "columns": {}}
    duplicate_frames = []

    for column in args.columns:
        values = clean_series(frame[column])
        blanks = blank_mask(frame[column])
        nonblank = values[~blanks]
        counts = nonblank.value_counts()
        duplicate_values = counts[counts > 1]
        result["columns"][column] = {
            "blank_count": int(blanks.sum()),
            "nonblank_count": len(nonblank),
            "unique_nonblank_count": int(nonblank.nunique()),
            "duplicate_value_count": len(duplicate_values),
            "rows_with_duplicate_values": int(nonblank.isin(duplicate_values.index).sum()),
        }
        if not duplicate_values.empty:
            rows = frame.loc[values.isin(duplicate_values.index)].copy()
            rows["duplicate_in_column"] = column
            duplicate_frames.append(rows)

    if args.output_csv and duplicate_frames:
        path = Path(args.output_csv)
        path.parent.mkdir(parents=True, exist_ok=True)
        pd.concat(duplicate_frames, ignore_index=True).to_csv(path, index=False)

    write_json(json.dumps(result, indent=2, ensure_ascii=False), args.output)


if __name__ == "__main__":
    main()
