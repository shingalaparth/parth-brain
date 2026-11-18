---
id: 83bb8ffc-2f2f-5512-9039-6a001d575f46
title: Schema
type: schema
summary: "Which properties each note type must have."
status: active
created: 2026-10-13
updated: 2026-11-18
visibility: private
---
Up: [[90-System/System|System]]

# Schema — properties by type

Common: `id, title, type, status, created, updated, visibility` + `summary` (one line: what this file holds; the checker warns when it is missing).

| type | extra properties |
|---|---|
| task | `state, owner, project, area (business folder name or me), due?, waiting_on?, completion, evidence, verification` |
| project | `state, owner, area, completion` |
| goal | `outcome, measure, projects` |
| decision | `reason, sources, approved_by, effective` |
| learning | `source, interpretation, application, result` |
| source | `origin, captured, classification, review` |
| content | `content_state (draft|ready|published), url, proof` |
| mentor-session | `mentor, date` |
| business (`30-Ventures/<business>/<Business>.md` if own, `35-Work-for-Others/<business>/<Business>.md` if work-for, `35-Work-for-Others/clients/<client>/<Client>.md` if client; the folder note) | `relationship` (own / work-for / client), `business_owner`, `my_role`, `stage` (idea / testing / building / scaling / paused / closed), `area`, `website?`, `monthly_revenue?`, `next_step?` |
| idea (`30-Ventures/_ideas/`) | `stage`, `score_money/market/fit/effort/total` (1–5 each), `partners`, `next_test` |
| scoreboard | common only (monthly money table in the body) |
| person (`15-People/`) | `aliases`, `relationship`; body: "My notes" + `from-mehul` blocks (`people-sources.csv`) |
| decision (`40-Planning/decisions/`) | + `area` |
| learning (`60-Learning/lessons/`), mentor-session | + `area` |
| review (weekly / monthly), daily | common only |
| note (inbox, business notes) | + `area` for business notes |
| index / hot / dashboard / profile / history / context / evidence / strategy / execution / method / mentor / rules / schema / registry / guide | common only |

**Allowed types** are exactly the ones in this table (`brain.py` warns on any other). `area` must be a venture or client folder name, `me` or `all` (`brain.py` errors otherwise). A new type: add it here, to `TYPES` in `brain.py`, as a template and as a kind in `add.py` — see [[90-System/how-to-add-data|How to add data]].
