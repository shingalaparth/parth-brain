---
id: eb5d34fd-ceeb-40c0-b715-62fee10d827a
title: "Decisions"
type: index
summary: "Decisions: every note in 40-Planning/decisions, listed automatically."
status: active
created: "2026-11-24"
updated: "2026-11-24"
visibility: private
---
Up: [[40-Planning/Planning|Planning]]

# Decisions

```base
filters:
  and:
    - file.inFolder("40-Planning/decisions")
    - 'type != "index"'
views:
  - type: table
    name: In this folder
    order:
      - title
      - summary
      - updated
    sort:
      - property: updated
        direction: DESC
```
