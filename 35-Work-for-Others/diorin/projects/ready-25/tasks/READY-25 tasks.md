---
id: 4d543a87-c64e-4992-864a-eb62ed5114a0
title: "READY-25 tasks"
type: index
summary: "READY-25 tasks: every note in 35-Work-for-Others/diorin/projects/ready-25/tasks, listed automatically."
up: "[[ready-25|READY-25]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[ready-25|READY-25]]

# READY-25 tasks

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/ready-25/tasks")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/ready-25")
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
