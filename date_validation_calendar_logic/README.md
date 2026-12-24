# Date Validation Calendar Logic

Last updated on December 17, 2026 by Will Nyarko.

| Request opened | Resolved | SCMS contributor | Requester |
| --- | --- | --- | --- |
| May 30, 2025 | June 26, 2025 | Will Nyarko | Monika Lehmann |

## Why the import failed

The Living Theatre finding aid (YCAL MSS 1038) passed the available XML validation scenarios in oXygen. ArchivesSpace rejected the EAD during import. The checks we ran in oXygen had accepted strings such as `1968-11-31`, even though November has only 30 days.

I wrote a Python validator to check the begin and end fields in the source spreadsheet together. A single pass identified three impossible days and one reversed range. That let me address all four rows before trying the import again.

## What I corrected

| Excel row | Original range | Finding | Corrected end |
| ---: | --- | --- | --- |
| 171 | `1968-11-11` through `1968-11-31` | November has 30 days. | `1968-11-30` |
| 181 | `1969-02-01` through `1969-02-29` | 1969 was not a leap year. | `1969-02-28` |
| 214 | `1972-02-13` through `0007-09` | The range ends before it begins. | `1973-09` |
| 513 | `1993-04-10` through `1993-04-31` | April has 30 days. | `1993-04-30` |

Row 214 illustrates where the automated check ends. September of year 7 is a possible date. It cannot end a range that begins in 1972. The script flagged the reversal, but choosing 1973 required reviewing the description. I retained month precision because the end date supplied no day.

I corrected the workbook so the changes would carry through each subsequent export. The original validator reported zero errors on the corrected workbook. I regenerated the XML and EAD and completed the ArchivesSpace import.

## Reproduce the four cases

The [before](data/date-validation-before.xlsx) and [after](data/date-validation-after.xlsx) workbooks preserve the original Excel row numbers and date fields for these four cases. They use generic titles and omit the rest of the collection. Each workbook opens with an overview. The validator reads `ContainerList` by default.

The [script](date_validator.py) here is a December 2026 revision of the one I used in 2025. It adds stricter checks for incomplete dates and fractional values, distinguishes failed checks from clean results, and keeps the two examples’ reports separate. The [saved reports](validation_output/) and [tests](tests/test_date_validator.py) cover this revised version.

From this directory, create a virtual environment and install the [dependency](requirements.txt). Tested with Python 3.12.16 and openpyxl 3.1.5.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Run each example separately. The first command intentionally exits with status 1.

```bash
python date_validator.py data/date-validation-before.xlsx
python date_validator.py data/date-validation-after.xlsx
```

| Exit status | Meaning | Expected result |
| ---: | --- | --- |
| 1 | Check completed with issues | Before · [four affected rows](validation_output/date-integrity-issues-before.csv) and [summary](validation_output/date-integrity-summary-before.txt) |
| 0 | Check completed without issues | After · [zero affected rows](validation_output/date-integrity-summary-after.txt) |
| 2 | Check could not complete | Check the error message, input file, worksheet, headers and output location. |

New reports go to `runs/` as `<workbook-stem>-summary.txt` and, for affected rows, `<workbook-stem>-issues.csv`. A retry replaces reports for that workbook name. Use separate `--output-dir` directories to retain runs for different sheets or files with the same name.

Run `python date_validator.py` for interactive prompts or use `--sheet` with a worksheet name or zero-based index. Run the regression tests with `python -m unittest discover -s tests -v`.

## Date rules

- The first row supplies the column names. The validator reads `year begin`, `month begin`, `day begin`, `year end`, `month end` and `day end`. It requires at least one year column and skips rows with all six fields blank.
- Each populated endpoint can be a year, a year and month, or a complete date. Use whole numbers and years 1–9999. A month needs its own year, and a day needs both. The validator never assumes an end year from the start date.
- The range check compares only the precision shared by both endpoints. For example, an end of `1973-09` can follow `1973-09-12`. No specific end day is implied.
- The tool reads literal date components. It does not calculate formulas, interpret free-text dates, edit the workbook or test an ArchivesSpace import.

ServiceNow request RITM0403190.
