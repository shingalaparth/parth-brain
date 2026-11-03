---
id: 83bb8ffc-2f2f-5512-9039-6a001d575f46
title: Schema
type: schema
summary: "Which properties each note type must have."
status: active
created: 2026-10-13
updated: 2026-11-03
visibility: private
---
Up: [[90-System/index|index]]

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
| business (`30-Businesses/<business>/index.md`) | `relationship` (own / work-for / client), `business_owner`, `my_role`, `stage` (idea / testing / building / scaling / paused / closed), `area`, `website?`, `monthly_revenue?`, `next_step?` |
| idea (`30-Businesses/_ideas/`) | `stage`, `score_money/market/fit/effort/total` (1–5 each), `partners`, `next_test` |
| scoreboard | common only (monthly money table in the body) |
| index / hot / dashboard / profile / history / context / evidence / strategy / execution / method / rules / schema / registry | common only |
