# From display call number to curator files

## 1. Discover the forms in use

The curators supplied condensed starts for related sequences. I used the display call number on the holdings record to see which forms actually occurred. This simplified query illustrates discovery for one start.

```sql
SELECT DISTINCT display_call_no
FROM mfhd_master
WHERE UPPER(display_call_no) LIKE UPPER(:stem) || '%'
ORDER BY display_call_no;
```

I inspected the returned strings and checked examples in Voyager before selecting exact call numbers. A format restriction would have lost some single-item manuscripts. For the three separately named GEN MSS volumes, I used exact call numbers.

## 2. Keep the route back to the holding

The first stage finds BIB IDs for the selected holdings. The second retrieves their other holdings. Here is the relationship expressed in SQL, with `selected_calls` standing for a list of reviewed values.

```sql
WITH chosen_bibs AS (
    SELECT DISTINCT link.bib_id
    FROM selected_calls s
    JOIN mfhd_master h ON h.display_call_no = s.display_call_no
    JOIN bib_mfhd link ON link.mfhd_id = h.mfhd_id
)
SELECT b.bib_id, h.mfhd_id, h.display_call_no
FROM chosen_bibs b
JOIN bib_mfhd link ON link.bib_id = b.bib_id
JOIN mfhd_master h ON h.mfhd_id = link.mfhd_id;
```

I retained both identifiers. An MFHD can also connect to more than one BIB, so counting only holdings identifiers would collapse some relationships. Item enumeration helped interpret selected cases. The delivery counted BIB–MFHD pairs rather than individual items.

## 3. Preserve repeated fields

| Purpose | MARC fields |
| --- | --- |
| Former call numbers, names and titles | 099, 100, 110, 111, 130, 240, 245 |
| Production, publication and physical description | 260, 264, 300 |
| Notes, references, language and provenance | 500, 510, 520, 546, 561, 581 |
| Local access points and links | 690, 692, 693, 856 |
| Holdings and diagnostic context | MFHD 852, MFHD 866 and bibliographic 090 |

A first-occurrence lookup could silently discard a second note or link. I used repeat-aware Voyager functions, including `YALEDB.GetAllBibTagRepeats`, and handled the Oracle output as UTF-8. I added 090 for earlier local call numbers and 866 for textual holdings.

## 4. Recover fields without dropping records

I used Python to write the Oracle results directly. When an individual field exceeded a buffer or failed character conversion, I retrieved the record through VoySearch and replaced the affected field. The database returned control characters and pipe-separated repeats. The API used readable subfield labels. I normalized both forms before applying the presentation rules and used `⸙` between repeated values.

For each family the curators received a MARC-oriented CSV, a readable CSV and a summary. Removing subfield labels can leave their contents in place. The examples here were constructed independently, so they carry no catalog notes or local record identifiers.

## 5. Reconcile the selections

The [holdings utility](../src/reconcile_holdings.py) accepts a CSV with `family`, `bib_id`, `mfhd_id` and `call_number`. It can also read a directory containing one `FAMILY/*-cleaned.csv` per family. Folder mode takes the family from the directory name and replaces underscores with spaces. The tool reads identifiers as strings.

It flags repeated pairs within one family and conflicting call numbers for a pair. Across families it counts each pair once globally and records additional placements separately. The approach assumes one display call number per pair in the input snapshot. Resolve conflicts before interpreting the totals.

[Dataset accounting](dataset-accounting.md) · [Date analysis](osborn-date-triage.md) · [Return to the case](../README.md)
