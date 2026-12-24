# Voyager holdings at `lsfmssr` with blank display call numbers

Will Nyarko · [RITM0394736](../README.md) · Recalculated December 17, 2026 from the [April 24, 2025 export](../data/spreadsheets/2025-04-24-mssa-diss-blank-mfhd.csv)

## Primary result

The 2025-04-24 export contains **11,566 Voyager holdings at `lsfmssr` with blank display call numbers**.

| Measure | Verified value |
|---|---:|
| Total rows | 11,566 |
| Unique `MFHD_ID` values | 11,566 |
| Unique `BIB_ID` values | 11,363 |
| Blank `DISPLAY_CALL_NO` values | 11,566 |

Each row represents one holdings record. A BIB can have more than one holdings record, which explains why 11,566 MFHDs connect to 11,363 BIBs.

## Corrections to the supplementary report

The original delivery gave the correct holdings count. The earlier GitHub README listed 11,564 in error. Recounting the CSV also corrects three figures in the submitted report’s summary.

| Field | Blanks originally reported | Blanks verified in the CSV |
| --- | ---: | ---: |
| `END_PUB_DATE` | 11,513 | 11,257 |
| `PUBLISHER` | 11,507 | 5,496 |
| `PUB_PLACE` | 11,507 | 5,431 |

## Field completeness

| Field | Blank values | Nonblank values |
|---|---:|---:|
| `MFHD_ID` | 0 | 11,566 |
| `BIB_ID` | 0 | 11,566 |
| `TITLE` | 0 | 11,566 |
| `AUTHOR` | 3 | 11,563 |
| `BEGIN_PUB_DATE` | 1 | 11,565 |
| `END_PUB_DATE` | 11,257 | 309 |
| `PUBLISHER` | 5,496 | 6,070 |
| `PUB_PLACE` | 5,431 | 6,135 |
| `DISPLAY_CALL_NO` | 11,566 | 0 |

The [CSV reader](../scripts/python-postprocessing/analysis_common.py) reads text without interpreting tokens such as `None` as missing. The checks trim surrounding whitespace and count empty strings as blanks.

## Publication-year check

Of the 11,566 `BEGIN_PUB_DATE` values, 11,551 are four-digit years within the original 1500–2025 bounds. They span 1878–2020. One cell is blank. The remaining 14 values fall into five patterns.

| Pattern | Records | Interpretation in this check |
|---|---:|---|
| `19uu` | 1 | Does not match four digits |
| `200u` | 6 | Does not match four digits |
| `2041` | 1 | Later than the 2025 boundary |
| `2080` | 1 | Later than the 2025 boundary |
| `9999` | 5 | Outside the plausibility boundary |

The boundary is a data-quality check. Values such as `19uu` carry uncertainty and shouldn't be called errors solely because they fail a four-digit-year test.

## Repeated values

| Field | Unique nonblank values | Values occurring more than once | Rows carrying repeated values |
|---|---:|---:|---:|
| `MFHD_ID` | 11,566 | 0 | 0 |
| `BIB_ID` | 11,363 | 201 | 404 |
| `TITLE` | 11,362 | 202 | 406 |
| `AUTHOR` | 11,347 | 213 | 429 |

The 201 repeated BIB IDs account for 404 holdings. Those groups explain all 203 holdings above the distinct BIB count (404 − 201). Repeated titles and authors alone do not justify merging records.

The [saved summary](../data/spreadsheets/duplicate-summary-by-value.csv) has 616 groups across three fields (201 + 202 + 213). The same holding can appear in more than one group. The revised [summary script](../scripts/python-postprocessing/summarize_duplicates.py) reproduced every group, occurrence count and set of holdings IDs.

| Historical CSV | Regenerated CSV |
| --- | --- |
| `ColumnName` | `column_analyzed` |
| `NonUniqueValue` | `duplicate_value` |
| `Count` | `occurrence_count` |
| `Associated_MFHD_IDs` | `associated_mfhd_ids` |

## Publisher and place

`PUBLISHER` contains 12 distinct nonblank values. `Yale University,` accounts for 5,901 of the 6,070 nonblank cells.

`PUB_PLACE` contains 49 distinct nonblank values. `[New Haven, Connecticut] :` accounts for 5,472 of the 6,135 nonblank cells, followed by `New Haven, Connecticut :` with 441.

These distributions help describe the population but do not affect the blank-call-number selection.

## Limits of the result

These figures describe the April 2025 extract. The query used location and display call number, with no filter for material type. The export cannot establish why a field was blank or whether anyone later corrected it.
