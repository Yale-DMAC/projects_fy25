# SCMS FY25 Project Repo
Last updated on 12/23/2026 by Will Nyarko.

## Overview
These are projects and tasks worked on by the SCMS unit during the Fiscal Year July 2024 - June 2025.  
- Please use the [Documentation Template](Doc_Template.md) as a README.md in your project folder for the creation of Project Documentation.
- Please add basic details about your project folders down below.

## Directory
| Name | Contributors | System | Notes |
| ---- | ------------ | ------ | ---- |
| [655$5 Report](/report_655_5) | Kylene Hutchinson | Voyager | Creates a Spreadsheet of bibnumber and mfhd ids for 655$5 fields. |
| [Access Restrictions Report](/access_restrictions_report) | Kylene Hutchinson | ArchivesSpace and Voyager | Returns a report on access restrictions in both Voyager and ArchivesSpace |
| [Container Summary Parentheses](/container_summary_parentheses) | Kylene Hutchinson | ArchivesSpace | Removes parentheses from the extent container summaries if the summary starts with a parenthesis. |
| [Controlled Values Cleanup](/controlled_value_cleanup) | Kylene Hutchinson | ArchivesSpace | Updates and merges the Controlled Values in the Enumeration tables in ArchivesSpace |
| [Curator Report](/curator_report) | Kylene Hutchinson | ArchivesSpace and Voyager | Returns a report of Special Collections Records with curator notes or certain database connections. |
| [Date Validation Calendar Logic](date_validation_calendar_logic/) | Will Nyarko | ArchivesSpace, oXygen XML Editor | Finds invalid calendar dates in an Excel-to-EAD workflow before ArchivesSpace import. |
| [Divinity Library Preferred Citation](/divinity_library_prefercite) | Kylene Hutchinson | ArchivesSpace | Updates 'Yale Divinity School Library' to 'Yale Divinity Library' in the Preferred Citation Field in ArchivesSpace |
| [EAD/oXygen PDF Component Order](ead_oxygen_pdf_display_issue/) | Will Nyarko | ArchivesSpace, oXygen XML Editor, Apache FOP | Traces a finding-aid PDF ordering problem back to the component sequence in its EAD3 source. |
| [ICCU 16th Century Report](/iccu_16thcentury_report) | Kylene Hutchinson | Voyager | Creates a csv report from Voyager using SQL |
| [LCNAF URIS](/lcnaf_uris) | Tyler Wade | ArchivesSpace | |
| [Lux Parent Query](/lux_parent_query) | Kylene Hutchinson | ArchivesSpace, Lux | Pulls a report of records that have both a child and a sibling without a child |
| [MUL Languages](/mul_languages) | Kylene Hutchinson | ArchivesSpace | Adds language subrecords to MUL language records with languages from the language notes field |
| [Machine-Actionable Restriction Notes](/machineactionable_restriction_notes) | Kylene Hutchinson | ArchivesSpace | Transforms free-text in access restriction notes into structured data dates. |
| [Medieval Collections Metadata](medieval_collections_metadata/) | Will Nyarko | Voyager | Provides call-number-led medieval manuscript metadata with holdings context and conservative Osborn date triage. |
| [Orphan Subject and Agent Records](/orphan_agents_and_subjects) | Kylene Hutchinson | ArchivesSpace | Deletes Agents and Subjects that are not linked to any records. |
| [Papyrus Report](/papyrus_report) | Kylene Hutchinson | ArchivesSpace | Returns a report for researchers on the Papyrus Collection. |
| [Preservica Compound Objects](/preservica_compound_objects) | Alicia Detelich | Preservica | |
| [Preservica Ingest Backlog](/preservica_ingest_backlog) | Alicia Detelich | Preservica | |
| [Preservica Notes for Records with DCS Images](/dcs_preservica_notes) | Kylene Hutchinson | ArchivesSpace | Deletes the A copy of this material is available in digital form from Manuscripts and Archives. Contact Manuscripts and Archives at [beinecke.library@yale.edu](mailto:beinecke.library@yale.edu) to request access to the digital copy." note from records with an Aviary or DCS digital object attached. |
| [Published Preservica Notes](/published_preservica_notes) | Kylene Hutchinson | ArchivesSpace | Unpublishes Preservica notes that were mistakenly published. |
| [Reassociation](/reassociation) | Tyler Wade | ArchivesSpace, DCS | |
| [Roadmap Multiple Languages](/roadmap_mul_language) | Kylene Hutchinson | ArchivesSpace | Adds additional languages to archival objects in ArchivesSpace |
| [Special Collections Assessment Backlog](/sc_assessment_backlog) | Kylene Hutchinson | ArchivesSpace | Creates a series of reports and summaries describing the status of the Backlog Survey 2023. |
| [Top container rooms report](/top_container_rooms_report) | Kylene Hutchinson | ArchivesSpace | Adds a custom report to the yale-archivesspace-reports plugin for reports on top containers by room and building location. |
| [Trailing Zeros](/trailing_zeros) | Kylene Hutchinson | ArchivesSpace | Removes the unnecessary .0 at the end of extent numbers. |
| [URL Checker](/url_checker) | Kylene Hutchinson | ArchivesSpace | Checks the notes for URLs then checks the URLs for broken links. |
| [Voyager MSSA Blank Holdings Report](voyager_mssa_blank_holdings_report/) | Will Nyarko | Voyager | Counts 11,566 holdings at `lsfmssr` with blank display call numbers for an Aeon retrieval investigation. Includes Voyager SQL and Python checks. |
| [YCBA Repository Merge](/ycba_repo_merge) | Kylene Hutchinson | ArchivesSpace | Transfers the records and merges the two repositories belonging to the YCBA in ArchivesSpace |
| [YCBA Title Update](/ycba_title_update) | Tyler Wade | ArchivesSpace | Removes emph html tags from titles in specific archival objects in ArchivesSpace |
