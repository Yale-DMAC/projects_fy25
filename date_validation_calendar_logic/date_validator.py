"""Check calendar dates and ranges in an Excel container list without editing it."""

import argparse
import calendar
import csv
import re
import sys
from pathlib import Path

from openpyxl import load_workbook

DEFAULT_SHEET = "ContainerList"
FIELDS = tuple(
    f"{part} {side}"
    for side in ("begin", "end")
    for part in ("year", "month", "day")
)


def parse_date(row, side, errors):
    """Return the known prefix of a date, preserving year and month precision."""
    keys = [f"{part} {side}" for part in ("year", "month", "day")]
    parts = []
    for key in keys:
        value = row.get(key)
        text = "" if value is None else str(value).strip()
        if not text:
            parts.append(None)
        elif re.fullmatch(r"[+-]?[0-9]{1,10}(?:\.0+)?", text):
            parts.append(int(text.split(".")[0]))
        else:
            errors.append(f"{key} must be a whole number.")
            parts.append(None)

    year, month, day = parts
    if year is None:
        if month is not None or day is not None:
            errors.append(f"{side} month or day requires a year.")
        return ()
    if not 1 <= year <= 9999:
        errors.append(f"year {side} must be between 1 and 9999.")
        return ()
    if month is None:
        if day is not None:
            errors.append(f"day {side} requires a month.")
        return (year,)
    if not 1 <= month <= 12:
        errors.append(f"month {side} must be between 1 and 12.")
        return ()
    if day is None:
        return (year, month)
    if not 1 <= day <= calendar.monthrange(year, month)[1]:
        errors.append(f"day {side} {day} is invalid for {year:04d}-{month:02d}.")
    return (year, month, day)


def validate_row(row):
    errors = []
    begin = parse_date(row, "begin", errors)
    end = parse_date(row, "end", errors)
    # Compare only the precision shared by the endpoints. Never invent a day.
    precision = min(len(begin), len(end))
    if not errors and end[:precision] < begin[:precision]:
        errors.append("End date precedes begin date.")
    return errors


def report_value(value):
    """Keep formulas and arbitrary text out of the CSV."""
    text = "" if value is None else str(value).strip()
    if not text or re.fullmatch(r"[+-]?[0-9]+(?:\.[0-9]+)?", text):
        return text
    return "[non-numeric]"


def validate_excel_dates(path, sheet_name=DEFAULT_SHEET):
    """Return the number of rows with date components and the affected rows."""
    workbook = load_workbook(path, read_only=True)
    try:
        if isinstance(sheet_name, int):
            sheet = workbook.worksheets[sheet_name]
        else:
            sheet = workbook[sheet_name]
        rows = sheet.values
        header = [str(v).strip().lower() for v in next(rows, ())]
        if not {"year begin", "year end"}.intersection(header):
            raise ValueError("Expected 'year begin' or 'year end' in the first row.")
        for field in FIELDS:
            if header.count(field) > 1:
                raise ValueError(f"Duplicate column: {field}")
        checked = 0
        issues = []
        for number, values in enumerate(rows, start=2):
            row = dict(zip(header, values))
            if all(row.get(k) is None or not str(row[k]).strip() for k in FIELDS):
                continue
            checked += 1
            errors = validate_row(row)
            if errors:
                issues.append({
                    "Excel Row": number,
                    **{k: report_value(row.get(k)) for k in FIELDS},
                    "issues": " ".join(errors),
                })
        if not checked:
            raise ValueError("No populated date components found.")
        return checked, issues
    finally:
        workbook.close()


def write_reports(path, sheet, output):
    """Return 0 for clean data, 1 for affected rows and 2 for a failed check."""
    output.mkdir(parents=True, exist_ok=True)
    summary = output / f"{path.stem}-summary.txt"
    detail = output / f"{path.stem}-issues.csv"
    heading = f"Workbook: {path.name}\nWorksheet: {sheet}\n"
    # A failed retry must never leave an earlier clean result for this input.
    summary.write_text(heading + "Validation incomplete.\n", encoding="utf-8")
    detail.unlink(missing_ok=True)
    try:
        checked, issues = validate_excel_dates(path, sheet)
    except Exception as exc:
        # Excel readers can raise parser, ZIP, worksheet and filesystem errors.
        message = f"Validation failed: {exc}"
        summary.write_text(heading + message + "\n", encoding="utf-8")
        print(message, file=sys.stderr)
        return 2

    if issues:
        with detail.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(
                stream, fieldnames=["Excel Row", *FIELDS, "issues"], lineterminator="\n"
            )
            writer.writeheader()
            writer.writerows(issues)
        for issue in issues:
            print(f"Row {issue['Excel Row']}: {issue['issues']}")
    result = f"Rows with dates checked: {checked}\nRows with errors: {len(issues)}\n"
    summary.write_text(heading + result, encoding="utf-8")
    print(result, end="")
    print(f"Summary: {summary}")
    if issues:
        print(f"Details: {detail}")
    return int(bool(issues))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", nargs="?", type=Path)
    parser.add_argument("--sheet", help="Worksheet name or zero-based index")
    parser.add_argument("--output-dir", type=Path, default=Path("runs"))
    args = parser.parse_args()
    if args.workbook is None:
        args.workbook = Path(input("Excel workbook (.xlsx): ").strip())
        if args.sheet is None:
            args.sheet = input(f"Worksheet [{DEFAULT_SHEET}]: ").strip()
    sheet = args.sheet or DEFAULT_SHEET
    if sheet.isdecimal():
        sheet = int(sheet)
    try:
        return write_reports(args.workbook.expanduser(), sheet, args.output_dir)
    except OSError as exc:
        print(f"Could not write validation reports: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
