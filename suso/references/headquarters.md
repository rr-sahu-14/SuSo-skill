# Headquarters and fieldwork

## Roles
- Administrator: all workspaces; creates API users.
- Headquarters and Observer: one, several or all workspaces.
- Supervisor and Interviewer: one workspace each.
- Usernames are unique across workspaces.

## Workspaces
Separate projects on one server. Deleting a workspace permanently removes its supervisor and interviewer accounts and maps. Disabling blocks all activity. Docs: https://docs.mysurvey.solutions/headquarters/accounts/workspaces/

## Setup order
1. Workspace (if needed).
2. Users, individually or by batch upload (supervisors, then interviewers).
3. Import the questionnaire from Designer (sign in with the Designer account).
4. Create assignments: manually or by tab-delimited upload with identifying and preloaded values. Quantity -1 means unlimited.
5. Install apps, sign in with server URL and account, synchronize.
6. Upload maps if needed.
7. Run a dry run end to end.

## Interview flow
Interviewer completes and syncs -> Supervisor approves or rejects -> Headquarters approves or rejects. Comments travel with rejections.

## Monitoring
Status and speed reports, map report, interview errors and comments, paradata. Check early and often: duration, error counts, rejection rates, missing sync, GPS plausibility, between-interviewer differences.

## Web mode
Set up per questionnaire in Headquarters; distribute by link or email invitation; optional CAPTCHA. Version 26.11 copies web settings to a newly imported version.

## Troubleshooting
Ask for app and server version, exact message, device and Android version, and steps. Use the Interviewer diagnostics screen. Do not wipe or reinstall a tablet holding unsynchronized interviews.
