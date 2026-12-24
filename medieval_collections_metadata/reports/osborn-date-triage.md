# Osborn manuscripts through 1599

The original request named two Osborn call-number starts. The delivery included a broader Osborn family, so I also applied the curators’ alternative date criterion to help them narrow the results. All 8,843 pairs from the Osborn file entered this analysis, including holdings reached through a selected BIB ID.

## Count the unit you plan to review

| Decision | Holdings rows | Share of rows | Distinct BIB IDs |
| --- | ---: | ---: | ---: |
| Include | 477 | 5.4% | 337 |
| Exclude | 8,137 | 92.0% | 5,644 |
| Manual Review | 229 | 2.6% | 107 |
| **Total** | **8,843** | **100%** | **6,088** |

The decision was consistent across all holdings attached to each BIB ID. For a first pass through uncertain descriptions, a curator can therefore start with 107 bibliographic records and consult the related holdings as needed. [Aggregate CSV](../data/osborn-date-summary.csv)

## How uncertainty changes the decision

The [demonstration](../src/classify_008_dates.py) takes the extracted date type (008/06), date 1 (07–10) and date 2 (11–14). The fields are strings. Expanding unknown digits turns `15uu` into 1500–1599 and `1uuu` into 1000–1999. The first range fits entirely within the cutoff. The second crosses it.

| Rule in the example output | Historical reason | Rows | Interpretation |
| --- | --- | ---: | --- |
| `unresolved` | A-1 | 223 | Manual review for unusable or unsupported information |
| `questionable` | A-1.q | 6 | Manual review because a questionable date could qualify |
| `questionable_after` | A-2.q | 50 | Exclude because even the earliest questionable date is too late |
| `after` | A-2 | 8,034 | Exclude because the start is after 1599 |
| `within` | A-3 | 477 | Include because the whole interval fits |
| `crosses` | A-4 | 53 | Exclude because the interval extends beyond 1599 |

The cutoff favors a narrower selection. An exclusion can still be relevant to a different research question.

## Reading the demonstration

Run `python3 src/classify_008_dates.py` from the case directory. The program prints the source row number, decision and rule for each [invented example](../data/osborn-date-examples.csv). It accepts another CSV path with the same three input columns.

- For `s` and `e`, the year comes from date 1. A detailed date’s month and day in date 2 are outside this year-level comparison.
- For `i`, `k` and `m`, date 1 supplies the start and date 2 the end. A definite start after 1599 is sufficient for exclusion even if the end is missing or inconsistent.
- For `q`, the earliest possible start after 1599 excludes the record. All other questionable dates need review, even if both dates precede the cutoff.
- For `r`, the original date is in date 2 and the reprint date in date 1. The historical results distinguish a blank original date from four unknown digits. A blank goes to review. With `uuuu` and a reprint after 1599, the possible interval crosses the cutoff. A known late original also triggers exclusion before any check for reversed years.
- For `c`, a late start rules the record out. Otherwise the open end needs review. Unsupported codes, missing essential years and unresolved values go to review.

I compared this reconstruction with the June 2025 workbook in December 2026. All 8,843 decisions and reason categories matched. This is a selection rule for the observed data. A match does not establish that the dates are internally consistent or that the reconstruction handles every MARC 008 encoding.

[Return to the case](../README.md)
