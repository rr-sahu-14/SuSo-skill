# Questionnaire design

## Settle first
Objective, respondents, mode (CAPI, CAWI, CATI), languages, interview length, sample and preloaded data, units that repeat.

## Specification table
Section | variable | text | type | codes | enabling condition | validation | message | error/warning | scope

## Question types
Single select (radio, combo box, cascading, linked); multi select (checkbox, yes/no, ordered); numeric (integer, decimal); text (with pattern); text list; date (including current-time timestamp); GPS; barcode; picture; audio; geography.
Also: static text, calculated variables, sections and sub-sections, rosters.

## Scope
Interviewer (default), Supervisor, Hidden (preloaded, not shown), Identifying (shown, not editable).

## Rosters
Sources: fixed list, numeric answer, multi-select answer, text list answer. They can be nested; keep nesting shallow. Give large rosters their own section and set a sensible maximum.

## Good practice
- Draft on paper or in a spreadsheet first, in the master language.
- Short, unique, meaningful variable names; variable labels for analysts.
- Put the enabling condition on the skipped item.
- Errors for impossible values, warnings for unusual ones. Messages tell the interviewer what to check.
- `%variable%` and `%rostertitle%` pipe text.
- Use reusable categories, macros and lookup tables instead of repeating code.
- Translate only after the master is stable.

## Limits (check https://docs.mysurvey.solutions/questionnaire-designer/limits/survey-solutions-limits/)
Question text 2,000 characters; variable label 80; variable name 32 (20 for GPS and some types); categorical options 2 to 15,000; text list items 200; error message 250.

## Test
Compile in Designer, run the web tester, test on a tablet like the field one, then pilot. Test boundaries, skips, unanswered values, roster add/remove and every language.

## Changes during fieldwork
A changed questionnaire is imported as a new version. Data exports per version and must be appended. Decide whether to upgrade unstarted assignments.
