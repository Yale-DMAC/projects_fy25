# Medieval Collections Metadata

**Will Nyarko · Special Collections Metadata Services · Beinecke Rare Book and Manuscript Library**

Requested February 26, 2025 · Last delivery June 26, 2025 · Case study revised December 17, 2026 · INC2989576

How can a curator find medieval material when the catalog’s dates, formats and call numbers each tell only part of the story?

The curators needed an overview of early books and manuscripts as they learned the collections. A pre-1500 filter would miss material, and a change in MARC leader coding could make a single-item manuscript appear as a book in Quicksearch. I used the curators’ knowledge of call-number sequences to select records in Voyager, then kept every format attached to those selections.

**The main selection identified 22,163 bibliographic records.** Following those records to their holdings explains why the 24 family files contain 25,213 rows. A separate search for three exact call numbers added 14 bibliographic records.

## From the request to the delivery

1. **Discover the call numbers.** I searched the holdings display field for 25 starts. For example, `Arabic` could find both a main manuscript sequence and its supplements. I combined the two requested Osborn starts into a broader Osborn family, then ran a separate date analysis for that family.
2. **Trace the holdings.** I joined each confirmed call number to its holdings identifier (MFHD ID) and bibliographic identifier (BIB ID). I then retained the other holdings associated with those BIB IDs so curators could see how materials were described and located.
3. **Retrieve the MARC fields.** I moved extraction from an interactive SQL grid to Python, retrieved repeatable fields from Oracle and used VoySearch to recover fields that encountered encoding or buffer errors. I normalized the two representations before formatting them for readers.
4. **Deliver both views.** The curators received MARC-oriented and readable files, summaries and review sets. A revised delivery superseded the earlier attachments. The ticket closed. June 26 dates the Osborn analysis, and the exact closure date is unknown.

## Why the totals differ

| What is being counted | Count |
| --- | ---: |
| BIB–MFHD pairs whose call number starts with the family name | 22,481 |
| Additional distinct pairs reached through the same BIB IDs | 2,717 |
| **Distinct BIB–MFHD pairs** | **25,198** |
| Extra appearances of those pairs in a second family file | 15 |
| **Rows across the 24 files** | **25,213** |

Of the selected BIB IDs, 284 had more than one directly matching holding. Those 284 IDs account for 602 direct matches and 843 distinct pairs after expansion. Across the full expanded population, 1,805 BIB IDs have multiple holdings. The [accounting report](reports/dataset-accounting.md) explains how I verified each population.

## The Osborn cutoff

For the broader Osborn selection, the curators accepted a fallback of manuscripts dated through 1599. Applying the MARC 008 rules to 8,843 holdings rows produced 477 inclusions, 8,137 exclusions and 229 cases for manual review. Those 229 rows represent **107 distinct bibliographic records**. [Date triage](reports/osborn-date-triage.md) explains the rules and the cases where a human decision still matters.

## Try the analysis

The two Python programs are December 2026 reconstructions. They demonstrate the counting and selection methods on invented examples. The aggregate CSVs summarize the historical delivery. The original catalog extracts, workbook, database access and 2025 production code are outside this package.

From this directory, run these commands with Python 3.10 or later. Only the standard library is required.

```bash
python3 src/reconcile_holdings.py --families
python3 src/classify_008_dates.py
python3 -m unittest discover -s tests -v
```

The holdings example produces nine rows from six distinct pairs and three BIB IDs. The date example prints a decision and reason for each input row. The tests check those examples and the published aggregate totals. Recomputing the historical counts from individual records requires the private delivery.

| Explore | What to look for |
| --- | --- |
| [Project journal](reports/project-journal.md) | How findings in the catalog changed the extraction |
| [Technical workflow](reports/technical-workflow.md) | Prefix discovery, repeatable MARC fields and fallback retrieval |
| [Holdings interpretation](reports/holdings-interpretation.md) · [Example rows](data/holdings-examples.csv) | One description can lead to several call numbers |
| [Dataset accounting](reports/dataset-accounting.md) · [Family totals](data/prefix-family-summary.csv) | Direct matches, additional holdings and overlap |
| [Osborn date triage](reports/osborn-date-triage.md) · [Examples](data/osborn-date-examples.csv) · [Totals](data/osborn-date-summary.csv) | How date uncertainty affects the cutoff |
