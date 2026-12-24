# EAD/oXygen PDF Component Order

Last updated on 12/16/2026 by Will Nyarko.

**Tag(s):** archivesspace, ead3, oxygen-xml-editor, apache-fop, pdf-generation, component-ordering, source-order-propagation

| Start Date | Resolution Supplied | Contributors | Informed Stakeholders |
| ---------- | ------------------- | ------------ | --------------------- |
| 2025-06-18 | 2025-07-09 | Will Nyarko | Stephanie Bredbenner, Alicia Detelich |

## Overview

### Problem statement

The staff PDF preview for GEN MSS 2158 began with box 1, folders 6-7, continued through folders 15-16, and then returned to folders 1-5. The requester reported entering the archival objects in folder order. She asked whether the same problem could affect public finding-aid PDFs.

### Goal

I needed to identify the first layer where the incorrect sequence appeared and give the requester a reliable way to regenerate the PDF.

## Method

On June 27, I tested the EAD3 export available to me using the documented PDF scenarios and an older oXygen project. Each produced a correctly ordered PDF. Those tests used a later export, so I asked for the original PDF and the exact EAD3 file used to generate it.

The requester supplied both files on July 7 and confirmed which oXygen project she used. I compared the direct children of `<dsc>` in each export with the entries on the **Collection Contents** page of its PDF.

| EAD3 export | PDF generated | Collection Contents | Positions matching the export |
| --- | --- | --- | ---: |
| June 18 | June 18 | Page 6 | 12 of 12 |
| June 26 | June 27 | Page 5 | 12 of 12 |

## Component sequence

I matched all 12 top-level components across the two exports by their EAD identifiers. Two groups of box 1 folders switched places. The order within each group stayed the same, and box 2 remained last.

```text
June 18 EAD → June 18 PDF    [ folders 6–16 ][ folders 1–5  ][ box 2 ]
June 26 EAD → June 27 PDF    [ folders 1–5  ][ folders 6–16 ][ box 2 ]
```

The machine-readable comparison is in [`data/component-order-comparison.csv`](data/component-order-comparison.csv).

| Position | June 18 EAD and June 18 PDF | June 26 EAD and June 27 PDF |
| -------: | -------------------------------- | ---------------------------- |
| 1 | Box 1, folders 6-7 | Box 1, folders 1-2 |
| 2 | Box 1, folder 8 | Box 1, folder 3 |
| 3 | Box 1, folder 9 | Box 1, folder 4 |
| 4 | Box 1, folders 10-12 | Box 1, folder 5 |
| 5 | Box 1, folder 13 | Box 1, folders 6-7 |
| 6 | Box 1, folder 14 | Box 1, folder 8 |
| 7 | Box 1, folders 15-16 | Box 1, folder 9 |
| 8 | Box 1, folders 1-2 | Box 1, folders 10-12 |
| 9 | Box 1, folder 3 | Box 1, folder 13 |
| 10 | Box 1, folder 4 | Box 1, folder 14 |
| 11 | Box 1, folder 5 | Box 1, folders 15-16 |
| 12 | Box 2 | Box 2 |

## Finding and resolution

The unexpected sequence was already present in the June 18 EAD3 export. The oXygen transformation and Apache FOP preserved the source order in both PDFs.

I verified that the June 26 export and the PDF I generated from it on June 27 followed the expected folder order. On July 9, I sent the requester both file pairs and advised her to download a fresh EAD3 export from ArchivesSpace, check the sequence under `<dsc>`, and regenerate the PDF in the same oXygen project. I have no record of a subsequent retest by the requester.

## Limits of the findings

**Public PDFs.** I found no comparable ordering problem in the public PDFs I checked for other collections. Those examples cannot establish how the public workflow would have handled the June 18 file.

**ArchivesSpace.** The later export also contains changes to descriptive text and container metadata. The files alone cannot distinguish a transient export problem from a change to the underlying record.

If a fresh export repeats the problem, preserve the record state, export time, EAD, transformation scenario, output, and relevant logs before changing the source.

## Reference

- ServiceNow request: RITM0405228
