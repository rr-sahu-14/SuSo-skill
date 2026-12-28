# API and automation

## Access
- An administrator must create an API user. Assign it only the workspaces it needs.
- Live reference for your server's version: `https://SERVER/apidocs/index.html` (REST) and `https://SERVER/graphql` (GraphQL). Confirm every endpoint there.
- Authentication: HTTP Basic with the API user (confirm in apidocs). HTTPS only.
- Workspace goes in the path: `https://SERVER/WORKSPACE/api/...`; the default workspace is `primary`.

## Export (REST v2, as used by the susoapi R package)
- `POST /api/v2/export` with `ExportType` (Tabular, STATA, SPSS, Binary, DDI, Paradata), `QuestionnaireId` (`guid$version`), `InterviewStatus`; optional `From`, `To`, `TranslationId`, `IncludeMeta`. Returns `JobId`.
- `GET /api/v2/export/{id}` -> `ExportStatus`: Created, Running, Completed, Fail, Canceled; `HasExportFile`.
- `GET /api/v2/export/{id}/file` (may redirect). `DELETE /api/v2/export/{id}` cancels.
- Statuses: All, SupervisorAssigned, InterviewerAssigned, Completed, RejectedBySupervisor, ApprovedBySupervisor, RejectedByHeadquarters, ApprovedByHeadquarters.

Script: `scripts/suso_export.py`.

## Other operations
Questionnaires, assignments, users, interview approval/rejection and maps are also available. Lists such as interviews are increasingly served by GraphQL. Take paths and schema from the server's own docs.

## Libraries
- R: susoapi (https://arthur-shaw.github.io/susoapi/), SurveySolutionsAPI (https://michael-cw.github.io/SurveySolutionsAPI/)
- Python: ssaw
- Official docs also list .NET and PowerShell clients: https://docs.mysurvey.solutions/headquarters/api/
These are mostly community packages; check maintenance status.

## Coding rules
Read credentials from environment variables; set timeouts; check HTTP status; poll with a delay and an overall limit; make bulk changes idempotent with a dry-run and a log; try on a test workspace first.
