# Voyager MSSA Blank Holdings Report

**Will Nyarko · Special Collections Metadata Services · Beinecke Rare Book and Manuscript Library**

Requested February 21, 2025 · Work completed April 25, 2025 · Analysis revised December 17, 2026 · RITM0394736

**11,566 Voyager holdings at `lsfmssr` had blank display call numbers in the April 24, 2025 export.** They belonged to 11,363 distinct bibliographic records. Counting bibliographic records would have understated the number of holdings affected by 203.

## The retrieval question

Missing call numbers were causing retrieval problems in Aeon. Todd Fell asked how many holdings at this Manuscripts and Archives (MSSA) location lacked a call number. The example he supplied showed MARC field 852 with the location in `$b` and neither a classification in `$h` nor an item portion in `$i`.

The distinction between a missing value and the literal text `None` mattered. Some online holdings used `None` deliberately. I kept that value separate from a blank call number.

## How I counted the holdings

1. **Resolve the location.** I [looked up the location code](scripts/sql-processing/get_location_id_by_code.sql) in Voyager. In this database, `lsfmssr` mapped to `LOCATION_ID = 248`.
2. **Count at the holdings level.** Searching the stored MARC segment for the subfield notation shown in the client was unreliable. I used `MFHD_MASTER.DISPLAY_CALL_NO` as a proxy for the missing call number. The holdings query returned 11,566 records.
3. **Add bibliographic context.** The [historical extraction query](scripts/sql-processing/get_blank_call_num_mssa_holdings.sql) joined `BIB_MFHD` and `BIB_TEXT` for titles, authors and publication details. I checked that the export still contained 11,566 distinct holdings identifiers (MFHD IDs) and that every display call number was blank.
4. **Check the interpretation.** In roughly 20 Voyager records I inspected, the 852 matched the example. The location was present and both call-number subfields were absent.

I delivered the CSV and a supplementary report. ServiceNow records the request as **Closed Complete**. The report measured the extent of the retrieval problem. Assigning call numbers would require a separate review.

The [investigation journal](reports/investigation-journal.md) explains how the sample, the database structure and my experience with off-site storage shaped the query.

## What the export establishes

The [recalculated report](reports/report-mssa-dissertation-blank-holdings.md) corrects three supplementary blank counts and explains why a bibliographic record can appear several times. The original count supplied to the requester remains 11,566.

The selection used location and display call number. It did not test each record for dissertation status. The [export](data/spreadsheets/2025-04-24-mssa-diss-blank-mfhd.csv) supports independent checks of identifiers and call numbers. It omits the location field and raw MARC, so verifying those requires the source system.

## Reproduce the analysis

Run these commands from this directory with Python 3.12. The CSV analysis and tests run without a Voyager connection.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v

data=data/spreadsheets/2025-04-24-mssa-diss-blank-mfhd.csv
scripts=scripts/python-postprocessing
python "$scripts/analyze_blanks.py" "$data"
python "$scripts/analyze_uniqueness.py" "$data"
python "$scripts/analyze_pub_date.py" "$data"
python "$scripts/analyze_publisher_place.py" "$data"
output_dir=$(mktemp -d)
python "$scripts/summarize_duplicates.py" "$data" --output-csv "$output_dir/duplicate-check.csv"
echo "$output_dir/duplicate-check.csv"
```

Each script prints JSON. Add `--output PATH` to save a copy. The summary script writes a fresh CSV to the temporary directory shown at the end. Expect 616 groups. The [historical summary](data/spreadsheets/duplicate-summary-by-value.csv) uses different headings. Row order is immaterial. Compare the field, normalized value, count and set of MFHD IDs for each group.

## Reusing the Oracle query

The extraction SQL preserves the 2025 query. In Oracle, `TRIM(display_call_no) = ''` cannot identify values made entirely of spaces because the empty string is treated as null. To include those values in a new count, use `TRIM(display_call_no) IS NULL`. See Oracle’s documentation on [null comparisons](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/Nulls.html) and [TRIM](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/TRIM.html).

The [comparison query](scripts/sql-processing/compare_blank_call_numbers.sql) counts nulls and space-only values separately before any bibliographic joins. It has not been run against the historical database. The export alone cannot tell us whether including space-only values would have changed the count.
