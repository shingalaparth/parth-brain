---
id: a71ce5a8-31e5-5bfa-a114-ba62e01019d5
title: Businesses
type: index
summary: Every business Parth owns or works for — one folder each — plus the ideas pipeline.
status: active
created: 2026-10-13
updated: 2026-11-03
visibility: private
---
Up: [[MAP|Map]]

# Businesses

**One folder per business**, all built the same way. Whose business it is lives in the business's folder note (`relationship`), not in the folder path. New business ideas: [[30-Businesses/_ideas/Ideas|Ideas]].

![[90-System/views/Businesses.base]]

## Every business folder looks the same
| Part | Holds |
|---|---|
| `<Name>.md` | The business card: what it is, owners, my role, `stage`, `next_step`, open tasks (automatic) |
| `<Name> hot.md` | What is live right now |
| `context/` | Brand, offers, customers, team, rules |
| `evidence/` | Numbers, reports, checks, research, source copies |
| `strategy/` | Plans, backlogs, business reviews |
| `execution/` | What was made or done |

Sub-folders appear on first use. Tasks, projects and decisions live in `40-Planning`, tagged `area: <folder name>`.

## Values
- **`relationship`:**
  - `own` = Parth's own business (founder / co-founder)
  - `work-for` = someone else's business Parth works in
  - `client` = a paid job for a client
- **`stage`:** `idea` · `testing` · `building` · `scaling` · `paused` · `closed`

## Adding, stopping
- **New business:** `python 90-System/tools/add.py new business "Acme Store" --relationship own --role "Co-founder"`. This makes the folder, the business card, its hot note and the registry row. Add a column in [[20-Goals/money-scoreboard|the money scoreboard]] once it earns.
- **Notes about it:** see [[90-System/how-to-add-data|How to add data]].
- **When it stops:** set `stage: paused` or `closed` and write why. Finished for good → move the folder to `99-Archive/`.
