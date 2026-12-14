---
id: eb5d34fd-ceeb-40c0-b715-62fee10d827a
title: "Decisions"
type: index
summary: "Every decision in the brain: business ones live in their business folder, personal and all-business ones here."
status: active
created: "2026-11-24"
updated: "2026-11-24"
visibility: private
---
Up: [[40-Action/Action|Action]]

# Decisions

```base
filters:
  and:
    - 'type == "decision"'
    - not:
        - file.inFolder("90-System/templates")
        - file.inFolder("99-Archive")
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
