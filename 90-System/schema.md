---
id: 83bb8ffc-2f2f-5512-9039-6a001d575f46
title: Schema
type: schema
status: active
created: 2026-10-13
updated: 2026-10-13
visibility: private
---
Up: [[90-System/index|index]]

# Schema — properties by type

Common: `id, title, type, status, created, updated, visibility`.

| type | extra properties |
|---|---|
| task | `state, owner, project, area, due?, waiting_on?, completion, evidence, verification` |
| project | `state, owner, area, completion` |
| goal | `outcome, measure, projects` |
| decision | `reason, sources, approved_by, effective` |
| learning | `source, interpretation, application, result` |
| source | `origin, captured, classification, review` |
| content | `content_state (draft|ready|published), url, proof` |
| mentor-session | `mentor, date` |
| work index (`03-Work/<company>/index.md`) | `relationship` (work-for / own / client), `business_owner` |
| index / hot / dashboard / profile / history / context / evidence / strategy / execution / method / rules / schema / registry | common only |
