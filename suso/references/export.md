# Data export

## Types
Tabular (.tab), Stata, SPSS main data; Binary (pictures, audio); Paradata; DDI metadata.
In Headquarters: Data Export -> questionnaire and version -> status -> type -> generate -> download.

## Files
- One main file named after the questionnaire variable, one file per roster.
- System files in the same format: `interview__actions`, `interview__comments`, `interview__diagnostics`, `interview__errors`, `assignment__actions`.
- `export__readme.txt` records version, date and variable placement. Read it first.
Docs: https://docs.mysurvey.solutions/headquarters/export/system-generated---export-file-anatomy/

## Identifiers and merging
- `interview__id` (32-character GUID), `interview__key` (XX-XX-XX-XX), `assignment__id`.
- Roster rows: `interview__id` plus `<roster>__id` (plus parent roster ids). Merge on the full compound key.
- Versions export separately: append them and keep a version variable.

## Columns and missing values (confirm on the actual export)
- Multi select: one column per option, `var__code`.
- Unanswered is commonly coded `##N/A##` (text) and `-999999999` (numeric). Recode after distinguishing it from disabled or not-applicable.

## Paradata
`paradata.tab` has one row per event; use it for timing and behaviour checks. https://docs.mysurvey.solutions/headquarters/export/paradata_file_format/

## Care
Exports may hold personal data. Store securely, limit access, and de-identify before sharing.
