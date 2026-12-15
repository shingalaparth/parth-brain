---
id: a71ce5a8-31e5-5bfa-a114-ba62e01019d5
title: Ventures
type: index
summary: Parth's own ventures (founder / co-founder / co-creator), one folder each, plus the ideas pipeline. Other people's businesses are in 35-Work-for-Others.
status: active
created: 2026-10-13
updated: 2026-11-18
visibility: private
---
Up: [[MAP|Map]]

# Ventures

**My own ventures**: every business I founded, co-founded or co-created, with one folder each. Most are shared with partners, so "own" means *I am an owner*, not the only owner.
A client of a venture goes in that venture's `clients/` folder. Businesses where I work myself, and my own personal freelance clients, go in [[35-Work-for-Others/Work for Others|Work for Others]]. New business ideas: [[30-Ventures/_ideas/Ideas|Ideas]].

![[90-System/views/Businesses.base#Ventures]]

## Every venture folder looks the same
| Part | Holds |
|---|---|
| `<Name>.md` | The business card: what it is, owners, my role, `stage`, `next_step`, open tasks (automatic) |
| `<Name> hot.md` | What is live right now |
| `context/` | Brand, offers, customers, team, rules |
| `evidence/` | Numbers, reports, checks, research, source copies |
| `strategy/` | Plans, backlogs, business reviews |
| `execution/` | What was made or done |
| `clients/<client>/` | One full folder per client of the venture, with these same parts (Parth 2026-12-15) |

Sub-folders appear on first use and are only these: `context/ strategy/ scripts/ execution/ evidence/ tasks/ projects/ decisions/` (Parth 2026-12-14) and `clients/` (Parth 2026-12-15). **All of a venture's work lives in its folder**, its tasks, projects and decisions too. Folders in `35-Work-for-Others` use the same layout.

## Values
- **`relationship`:** `own` for a venture (founder / co-founder / co-creator), `client` inside a venture's `clients/`. `work-for` and my own personal clients belong in [[35-Work-for-Others/Work for Others|Work for Others]]; the checker enforces this.
- **`stage`:** `idea` · `testing` · `building` · `scaling` · `paused` · `closed`

## Adding, stopping
- **New venture:** `python 90-System/tools/add.py new business "Acme Store" --relationship own --role "Co-founder"`. It goes into `30-Ventures/` because the relationship is `own`. The tool makes the folder, the business card, its hot note and the registry row. Add a column in [[20-Goals/money-scoreboard|the money scoreboard]] once it earns.
- **New client of a venture:** `python 90-System/tools/add.py new business "Client Name" --relationship client --of mlabs-growth --role "…"`. It makes `30-Ventures/mlabs-growth/clients/client-name/`.
- **An idea becomes real:** create it with the command above, then link the old idea note to it.
- **Notes about it:** see [[90-System/how-to-add-data|How to add data]].
- **When it stops:** set `stage: paused` or `closed` and write why. Finished for good → move the folder to `99-Archive/`.
