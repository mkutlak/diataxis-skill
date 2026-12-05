# Evals

Two scenarios for checking a change to `SKILL.md`. Each scenario has a prompt to give a fresh agent and a list of pass criteria. Grading is manual. Read every output against the criteria.

Run each scenario at least three times. One run does not show whether the outputs agree with each other.

| Scenario | Mode tested | Files |
|---|---|---|
| `review-mixed-page` | Review or audit existing docs | `page.md`, `prompt.md`, `expected.md` |
| `readme-small-cli` | Write one document (README) | `fixture/`, `prompt.md`, `expected.md` |

In each `prompt.md`, replace `SKILL_DIR` with the absolute path of this repository and `WORK_DIR` with the absolute path of a scratch copy of the scenario's files. Give every run its own scratch copy.
