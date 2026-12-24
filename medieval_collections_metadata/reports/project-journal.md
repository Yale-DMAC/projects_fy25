# How the extraction changed

## February and March 2025 · Start with the curators’ question

A previous incunabula project could start with a local 690 phrase, “Incunabula in Yale Library.” The new curators needed to learn their way around a larger collection spread across many cataloging traditions. They could name the sequences they wanted to explore much more confidently than they could specify a single date filter.

Their list described roughly 35 sequences in 25 starts. One word could stand for a main sequence, supplements and other variants. I kept the starts broad during discovery and recorded the exact call numbers before retrieving the descriptive fields.

## May 14 · Separate discovery from extraction

My first attempt to combine the starts in Oracle failed with `ORA-00923`. The literal rows of my `UNION ALL` query needed `FROM dual`. Once the query ran, the next uncertainty was whether DBeaver had loaded all the results. I saved the discovery results as a tab-delimited file and split it by prefix. That gave me stable inputs for the slower MARC retrieval.

## May 15 · Recover the second occurrence

The first MARC helper I tried returned one occurrence of a tag. A perfectly readable output could still be missing a second 500 note or an 856 link. I switched to repeat-aware functions and moved the export into Python so I could write directly to disk and retry failed fields.

The VoySearch fallback solved one problem and exposed another. A field recovered through the API looked different from its Oracle counterpart. I had to normalize repeat and subfield conventions before the same formatting rules could work for both.

## May 22 · Follow a repeated identifier

I traced one repeated BIB ID into holdings in two distinct call-number families. They had different histories and different textual holdings. Keeping the first row would have made the spreadsheet smaller and erased the very relationship I needed to explain. That case shaped the [multi-holdings review](holdings-interpretation.md).

## June · Give the curators a way to narrow the set

I supplied a revised delivery with improved formatting and analysis. The Osborn family was especially broad. For the June 26 follow-up I used the date type and two date positions in MARC 008 to apply the requested through-1599 cutoff. I kept the broader file available so the curators could revisit exclusions and uncertain cases.

## December 2026 · Reconstruct the counts

The June summary reported 22,481 rows. I could count 25,213 in the family files. The difference became explainable when I asked two questions separately. Which call numbers admitted a description to the selection? Which other holdings became visible once I followed that description?

Matching the historical set of 284 repeated IDs and all their occurrence counts gave me a stronger check than matching the grand total alone. The [reconciliation](dataset-accounting.md) shows the calculation.

[Return to the case](../README.md)
