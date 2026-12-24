# How I counted blank call numbers in Voyager

Will Nyarko · April 23–25, 2025 · Revisited December 17, 2026 · [RITM0394736](../README.md)

The request took one sentence. How many holdings at `lsfmssr` had no call number? Before I could answer, I had to decide what a blank looked like in Voyager and which record to count.

## How could an item reach storage without a call number?

I had worked at Manuscripts and Archives (MSSA) and at the Library Shelving Facility (LSF). I knew that a barcode could identify an item as it moved through storage. That helped me understand how a physical item could be on a shelf while a missing call number still caused trouble for someone requesting it through Aeon.

I also remembered that some online holdings used the literal value `None`. I went back to the example supplied with the request. The location appeared in MARC 852 `$b`, and the call-number subfields `$h` and `$i` were absent. That gave me a concrete condition to look for.

An older account of MSSA dissertation workflows described bound copies, microfilm and digital access. It gave me a reason to expect multiple holdings for one title. It left open how any particular call number came to be blank.

## What the Voyager client showed me

This was my first direct connection to the Voyager Oracle reports database. DBeaver initially returned `ORA-12541`. I could reach the host, but the database connection failed. The same configuration worked later. I never established the cause.

Once connected, I tried to match the text I could see in the client. My first attempt included these conditions on `MFHD_DATA.RECORD_SEGMENT`.

```sql
WHERE record_segment LIKE '%$b lsfmssr%'
  AND record_segment NOT LIKE '%$h%'
```

The client displays subfields with dollar signs. The stored MARC uses control characters. That made a text search for the displayed notation unreliable. The request gave me two other points of entry into Voyager, the location code and the display call number.

## Why I counted before joining

I [looked up `lsfmssr`](../scripts/sql-processing/get_location_id_by_code.sql) and got location 248. I ran the count against the holdings table first.

```sql
SELECT COUNT(*)
FROM mfhd_master
WHERE location_id = 248
  AND (display_call_no IS NULL OR TRIM(display_call_no) = '');
```

That returned **11,566**. This is the historical predicate. I later documented [how to check for space-only values in Oracle](../README.md#reusing-the-oracle-query).

I then [joined the bibliographic tables](../scripts/sql-processing/get_blank_call_num_mssa_holdings.sql) so the requester could use the list. I wanted to know whether the joins had changed what I was counting. The export had 11,566 rows and 11,566 distinct MFHD IDs. All the display call numbers were empty. I opened roughly 20 examples in Voyager and saw the same 852 pattern as in the request.

Only 11,363 BIB IDs appeared. The difference made sense once I looked at the repeated identifiers. A single bibliographic record could lead to several holdings, each of which mattered for retrieval.

## What I learned from rerunning the analysis

I delivered the count, the CSV and a supplementary report. On revisiting the export, I found that the summary overstated the number of empty end dates, publishers and publication places. The [recalculated report](report-mssa-dissertation-blank-holdings.md) records the corrections alongside the unchanged holdings count.

I also found a problem that was easy to miss in the script log. The script counted repeated titles and authors after trimming spaces, then searched for those trimmed values in the original, padded columns. It could announce 213 repeated author names and still write no author groups to the output. I now check the groups and the MFHD IDs in the file itself. The revised scripts use the same cleaned values for both operations.

## What I carried into Medieval Collections Metadata

This investigation taught me to ask which set of records a join should preserve. Here I started with a set of holdings and wanted to keep exactly that set when I added titles and authors.

In the [Medieval Collections Metadata](../../medieval_collections_metadata/README.md) project, I also started with holdings, this time selected by call number. The curators needed to see the other holdings attached to the same bibliographic records. I followed the BIB IDs back out to those holdings and counted the additional pairs separately. The same Voyager relationship answered two different questions.
