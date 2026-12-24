"""Demonstrate the Osborn through-1599 selection rules on MARC 008 date fields."""

import argparse
import csv
import re
import sys
from pathlib import Path

EXAMPLE = Path(__file__).resolve().parents[1] / "data" / "osborn-date-examples.csv"
CUTOFF = 1599
REVIEW = "Manual Review"


def bounds(token):
    """Expand unknown digits, leaving wholly unknown and invalid years unresolved."""
    token = token.strip().lower()
    if not re.fullmatch("[0-9u]{4}", token) or token in {"0000", "uuuu", "9999"}:
        return None
    return max(1, int(token.replace("u", "0"))), int(token.replace("u", "9"))


def classify(code, date1, date2=""):
    """Return a decision and the rule that determined it, never an inferred date."""
    code = code.strip().lower()
    first = bounds(date1)
    if code not in {"s", "e", "i", "k", "m", "r", "q", "c"} or not first:
        return REVIEW, "unresolved"
    start, end = first
    if code == "c":
        # An open publication can be too late, but has no known upper bound.
        return ("Exclude", "after") if start > CUTOFF else (REVIEW, "unresolved")
    if code == "q":
        # Date 1 alone sets the earliest possible year for this decision.
        if start > CUTOFF:
            return "Exclude", "questionable_after"
        return REVIEW, "questionable"
    if code == "r":
        # Date 2 is the original. The historical report expanded four unknown
        # digits to the widest interval, but treated a blank original as absent.
        if date2.strip().lower() == "uuuu":
            return ("Exclude", "crosses") if end > CUTOFF else (REVIEW, "unresolved")
        original = bounds(date2)
        if not original:
            return REVIEW, "unresolved"
        start = original[0]

    # Selection precedence in the retained results: a known late start excludes
    # the row even if its other endpoint is incomplete or inconsistent.
    if start > CUTOFF:
        return "Exclude", "after"
    if code in {"i", "k", "m"}:
        second = bounds(date2)
        if not second:
            return REVIEW, "unresolved"
        end = second[1]
    if start > end:
        return REVIEW, "unresolved"
    if end <= CUTOFF:
        return "Include", "within"
    return "Exclude", "crosses"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path, default=EXAMPLE)
    args = parser.parse_args()
    try:
        with args.input.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            fields = ("date_type", "date1", "date2")
            if not set(fields).issubset(reader.fieldnames or []):
                parser.error("Expected date_type, date1 and date2 columns.")
            output = csv.writer(sys.stdout, lineterminator="\n")
            output.writerow(["input_row", "decision", "rule"])
            for row in reader:
                decision, rule = classify(*(row[key] or "" for key in fields))
                output.writerow([reader.line_num, decision, rule])
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
