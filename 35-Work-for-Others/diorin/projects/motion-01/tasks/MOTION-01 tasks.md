---
id: 619a60b2-5de4-4b9e-a514-f57fb0139cec
title: "MOTION-01 tasks"
type: index
summary: "MOTION-01 tasks: every note in 35-Work-for-Others/diorin/projects/motion-01/tasks, listed automatically."
up: "[[motion-01|MOTION-01]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[motion-01|MOTION-01]]

# MOTION-01 tasks

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/motion-01/tasks")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/motion-01")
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
