---
id: 1cde290d-350c-406c-a7c9-c3a42b243c41
title: "Pardewale tasks"
type: index
summary: "Pardewale tasks: every note in 30-Ventures/mlabs-growth/clients/pardewale/tasks, listed automatically."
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
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/tasks")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale")
            - 'type == "task"'
views:
  - type: table
    name: All tasks
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
