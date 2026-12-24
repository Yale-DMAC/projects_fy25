"""Report blank cells in the retained Voyager holdings export."""

import argparse
import json

from analysis_common import blank_mask, read_dataset, write_json


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("dataset", help="Path to the Voyager CSV export")
    parser.add_argument("--id-column", default="MFHD_ID")
    parser.add_argument("--output", help="Optional JSON output path")
    args = parser.parse_args()

    frame = read_dataset(args.dataset, [args.id_column])
    total = len(frame)
    columns = {}
    for column in frame.columns:
        mask = blank_mask(frame[column])
        identifiers = frame.loc[mask, args.id_column].tolist()
        columns[column] = {
            "blank_count": int(mask.sum()),
            "blank_percentage": round((int(mask.sum()) / total * 100), 4) if total else 0,
            "example_ids": identifiers[:20],
        }

    result = {"total_records": total, "columns": columns}
    write_json(json.dumps(result, indent=2, ensure_ascii=False), args.output)


if __name__ == "__main__":
    main()
