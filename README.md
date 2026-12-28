# /suso: a Survey Solutions skill for Claude and ChatGPT (beta)

An unofficial assistant for the World Bank's Survey Solutions platform. It is not affiliated with or endorsed by the World Bank.

## What it helps with
- Requirements and installation
- Questionnaire design
- C# enabling conditions, validations, variables, rosters and lookup tables
- Headquarters management and fieldwork
- Data export
- API and automation
- Evaluating the platform's pros and cons

## Install
### Claude
Needs code execution turned on.
1. Download `suso.skill` from this repository.
2. In Claude, upload it under Customize > Skills, or on the Plugins page.
3. Start a new chat and type `/suso`.

### ChatGPT
Reported to work. Skill upload depends on your plan and workspace settings: if you see it, open Plugins > Skills > Add > Upload from your computer. Otherwise, use `prompt/master-prompt.md` as instructions in a project or custom GPT.

## Examples
- `/suso What tablet do I need?`
- `/suso Write a validation so age is between 0 and 120`
- `/suso How do I export data in Stata format?`

## Improve it
- `prompt/master-prompt.md` is the original master prompt. Use it with any AI tool and adapt it.
- `suso/` holds the skill's editable files.
- The skill updates some points in the original prompt (list item `.Text`, roster row codes, text piping), so the two differ.
- See `CONTRIBUTING.md`. After editing the skill, zip the `suso` folder again to rebuild `suso.skill`.

## Please note
- Reference material was compiled in December 2026 (Survey Solutions 26.11). Check the official documentation: https://docs.mysurvey.solutions
- AI answers can be wrong. Test all logic in a real questionnaire before fieldwork.
- `scripts/suso_export.py` has been tested against a mock server only. Try it on a test workspace first.
- Never paste passwords or respondent data into a chat.

## Feedback
Open an issue with your question, the answer you got and what you expected.

## Credits
- Master prompt and parts of the skill: [Survey Solutions AI Agent Prompt](https://github.com/lbruce-wq/survey-solutions-ai-agent-prompt), (c) 2026 Impact Engines, MIT License.
- Background reading: FAO and ADB (2020), Conducting Tablet-Based Field Data Collection with Survey Solutions: A Handbook. https://doi.org/10.4060/ca7691en
