# When a BIB ID repeats

A bibliographic record describes material. A holdings record gives a particular holdings context. Following one bibliographic record to several holdings can produce multiple rows even when the catalog contains a single bibliographic description.

In the historical investigation I found a record associated with two call-number families. Its two holdings had different creation dates and different textual holdings statements. A single row chosen by BIB ID would have hidden one of them. I used the BIB ID and MFHD ID together to distinguish those relationships.

## A worked example

The [nine example rows](../data/holdings-examples.csv) are invented. Run `python3 src/reconcile_holdings.py --families` from the case directory.

| BIB | Direct matches | Other linked holdings | Appearances across family files |
| --- | --- | --- | ---: |
| B01 | Atlas 10, Beacon 24 | Reserve 9 | 6 |
| B02 | Atlas 18 | Reserve 21 | 2 |
| B03 | Beacon 44 | None | 1 |

B01 enters both the Atlas and Beacon files. Each file carries all three of its holdings. The pair for Reserve 9 therefore appears twice, even though its call number matches neither prefix.

The program finds four direct pairs and two additional pairs. The three holdings of B01 each have a second appearance, giving nine rows in all. Only B01 has multiple direct matches. B02 joins it when the question broadens to any BIB with multiple holdings.

## How to review a real case

First compare the display call number with the structured 852 call-number fields. Prefixes and suffixes can explain differences. Next compare the holdings statements in 866, the locations and any item enumeration. A change in call number, a split holding and a volume bound with another work can leave different patterns in the catalog.

The rows identify relationships worth investigating. Determining the physical arrangement or deciding whether a record needs correction requires additional evidence from the catalog and, when appropriate, the collection.

[Dataset accounting](dataset-accounting.md) · [Return to the case](../README.md)
