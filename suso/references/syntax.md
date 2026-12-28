# C# logic
Guides: https://docs.mysurvey.solutions/syntax-guide/cslanguage/syntax-overview/ and .../data-types/ and .../namespaces/

## Conditions
- Enabling: Boolean; empty means enabled. Items inside a disabled section stay disabled. Can be set on questions (not the cover page), static text, sections and rosters (whole roster or chosen rows with `@rowcode`).
- Validation: true means accepted; runs only when answered. Several rules per question, each with a message.
- Variables: a single expression (right side of `=`). No validation or enabling condition.
- `self` is the current question, in validations (not enabling).
- An exception (e.g. division by zero) is false in a condition and null in a calculation.

## Environment rules
- One inline expression: no declarations or assignments (no `var x = ...`). Lambdas such as `x => x.age > 5` are fine.
- Namespaces: System, System.Collections, System.Collections.Generic, System.Linq, System.Text.RegularExpressions, plus Survey Solutions functions. Console, Environment, GC, AppDomain, AppContext, Activator are blocked (errors WB0272-WB0275).
- No `DateTime.Now`, `.UtcNow`, `.Today`. Capture the date with a current-time date question at the start.
- Logic must work offline.
- Do not write validations to force an answer. Use `IsAnswered(x)`, not `x != null`, when a condition depends on an answer. Variables stay empty until inputs exist.

## Types
| Object | Type |
|---|---|
| Single select (incl. combo, cascading, linked to text list) | int? |
| Single select linked to a roster | int[] (roster vector) |
| Multi select; linked to text list | int[] |
| Multi select linked to a roster | int[][] |
| Yes/No multi select | object with int[] All, Yes, No, Missing |
| Numeric; integer | double?; long? |
| Date | DateTime? |
| Text, barcode, picture (file name) | string |
| List | array of {int Value; string Text} |
| GPS | Latitude, Longitude, Accuracy, Altitude |
| Geography | Area, Length, PointsCount |
| Audio | FileName, Length |
| Variables | bool?, double?, DateTime?, long?, string |

System variables: `@rowcode` int, `@rowindex` int, `@rowname` string, `@optioncode` int, `@current` row object. `@roster` is obsolete: use the roster ID.

## Patterns (names are examples)
- `age >= 16 && sex == 2`
- `self >= 0 && self <= 120` (120 is accepted; use `<` to exclude it)
- `q.InList(1,3,5)`, `self.InRange(10,20)`
- `IsAnswered(age) || IsAnswered(dob)`
- Multi select: `q.Contains(1)`, `q.ContainsAny(1,3)`, `q.ContainsAll(1,3)`, `q.ContainsOnly(2)`, `!q.Contains(4)`
- Roster: `members.Any(x => x.age < 5)`, `members.All(x => x.age >= 0)`, `members.Count(x => x.relation == 1) == 1`
- Invalid-first style: `!(CONDITION)` where CONDITION describes the bad case
- Dates: `FullYearsBetween(dob, interview_date)` or `interview_date.FullYearsSince(dob)`. Test 29 February birthdays (reported problem on the forum).
- GPS: `gpsA.GpsDistance(gpsB)` (metres), `gpsA.GpsDistanceKm(gpsB)`
- Random: `Quest.IRnd() < 0.5` (one draw per interview)

## @rowcode by roster source
| Source | Value |
|---|---|
| Numeric | starts at 0 |
| Text list | starts at 1, but do not assume consecutive: removals leave gaps and codes can be any positive number |
| Multi select | selected option code |
| Fixed | codes set in the roster |

## Selecting a person from a roster
The "bind to" choice decides the syntax. `RESPONDENT` is the single-select question.

Linked to the text list `names` (no option filtering); value is `int?`:
```csharp
names.First(x => x.Value == RESPONDENT).Text
```
Linked to the roster `hhroster` (allows filters such as `age >= 18`); value is a roster vector:
```csharp
RESPONDENT[0]                               // long variable resp_code
hhroster[(int)resp_code].sex
hhroster[(int)resp_code].age
names.First(x => x.Value == resp_code).Text // name
```
Do not look names up by position (`names[code-1]`): it breaks after a list item is removed. `.Item2` is the older form; current data types use `.Text`.

## Lookup tables
- Tab-delimited file. First column `rowcode` (unique integers); all other columns numeric, no text.
- Limits: 15,000 rows, 10 data columns.
- `self <= prices[@rowcode].maxprice` (table name, key, column). The key is usually `@rowcode`.

## Section functions (sections and sub-sections, not rosters)
`IsSectionAnswered(s)`, `EnabledQuestionsCount(s)`, `NumberUnansweredQuestions(s)`, `EnabledAnsweredQuestionsCount(s)`.
Example: `EnabledAnsweredQuestionsCount(s1) >= NumberUnansweredQuestions(s1)`.
Inside a roster row: `IsSectionAnswered(hhroster[i].subsect)`.

## Text, messages, labels
- Pattern mask: `~` letter, `#` digit, `*` letter or digit. E.g. `##/##/####`, `AA####`, `~*-###-~###`.
- Pipe text with `%variable%` or `%rostertitle%`: "%rostertitle%'s age must be under 110". Max 250 characters.
- Link to a question in a message: `[date of birth](dob)`.
- Option labels cannot be read directly (multilingual design). Build a string variable with a ternary chain.

## Answering format
Give the expression, where to paste it, the message, and test cases. Always tell the user to test it. If a function is not listed here or in the official docs, do not use it.
