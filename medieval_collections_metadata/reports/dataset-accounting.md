# Reconciling the medieval collections counts

The June 2025 summary counted 22,481 rows. Concatenating all 24 cleaned family files gives 25,213. Both populations contain exactly the same 22,163 bibliographic identifiers.

## Reconstructing the selection

In December 2026 I used the family assigned to each file and compared its name with the beginning of each display call number, ignoring case. I treated the family name `Hartford_Seminary` as two words and used the full Osborn family. I kept each BIB ID and MFHD ID together as the key.

| Step | Calculation | Result |
| --- | --- | ---: |
| Select direct matches | Count distinct pairs matching their own family | 22,481 |
| Follow the selected BIB IDs to all retained holdings | Add 2,717 pairs outside the direct matches | 25,198 |
| Count file appearances | Add 15 pairs appearing in two families | 25,213 |

The extra appearances come from EAL and YAJ (7), Arabic and Persian (4), and EAL and Japanese (4). These are identical rows across files. The raw and cleaned files give the same pair set and represent parallel versions of the delivery.

## Checking the repeated BIB IDs

I grouped the 22,481 direct matches by BIB ID. The 284 IDs with multiple matches reproduced the original review list, including every individual occurrence count.

| Direct matches per BIB | BIB IDs | Direct rows |
| ---: | ---: | ---: |
| 2 | 258 | 516 |
| 3 | 20 | 60 |
| 4 | 5 | 20 |
| 6 | 1 | 6 |
| **Total** | **284** | **602** |

Looking up the same 284 IDs among all distinct pairs adds 241 holdings. The resulting 843 pairs match the expanded review file exactly. They are a subset of the 25,198 pairs. If the question is instead “Which BIB IDs have several holdings anywhere in the expanded data?”, the answer is 1,805 IDs accounting for 4,840 pairs.

The reconstruction establishes a repeatable way to recover the counts and memberships. The exact 2025 script revision is unknown.

## Reading the family summary

Each row in the [family CSV](../data/prefix-family-summary.csv) represents one file. `direct_pairs` counts its own prefix matches. `other_rows` counts the remaining rows in that file. Their sum is `family_rows`. The `distinct_bibs` count is local to that file.

Across families, the 2,732 other rows include the 15 extra appearances. Adding family-level BIB counts gives 22,170 because seven BIB IDs appear in two families. Use 22,163 for the global BIB count.

## Which totals can be combined?

| Population | Distinct pairs | Distinct BIB IDs | Relationship to main selection |
| --- | ---: | ---: | --- |
| Expanded prefix selection | 25,198 | 22,163 | Main set |
| Three exact GEN MSS selections | 14 | 14 | Separate supplement |
| MARC 090 populated | 2,146 | 1,068 | Subset of main set |
| Repeated direct matches after expansion | 843 | 284 | Subset of main set |
| Osborn date analysis | 8,843 | 6,088 | One family within the main set |

The exact selections yielded one pair each for GEN MSS VOL 215 and 839, plus twelve for GEN MSS VOL 1204. None of their BIB IDs occur in the prefix files. Combining the main set and this supplement gives **25,212 distinct pairs and 22,177 BIB IDs**.

[Walk through an example](holdings-interpretation.md) · [Return to the case](../README.md)
