---
id: f3115468-39f9-45bf-a99c-9ee4be038097
title: "BATCH-2 tasks"
type: index
summary: "BATCH-2 tasks: every note in 35-Work-for-Others/diorin/projects/batch-2/tasks, listed automatically."
up: "[[batch-2|BATCH-2]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[batch-2|BATCH-2]]

# BATCH-2 tasks

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/batch-2/tasks")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/batch-2")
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
