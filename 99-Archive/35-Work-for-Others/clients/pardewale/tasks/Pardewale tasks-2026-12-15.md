---
id: 1cde290d-350c-406c-a7c9-c3a42b243c41
title: "Pardewale tasks"
type: index
summary: "Pardewale tasks: every note in 35-Work-for-Others/clients/pardewale/tasks, listed automatically."
up: "[[Pardewale|Pardewale]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[Pardewale|Pardewale]]

# Pardewale tasks

```base
filters:
  and:
    - file.inFolder("35-Work-for-Others/clients/pardewale/tasks")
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
