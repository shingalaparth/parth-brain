---
id: 6b99f5b2-fb58-491b-907c-69236b0ccba4
title: "Diorin tasks"
type: index
summary: "Diorin tasks: every note in 35-Work-for-Others/diorin/tasks, listed automatically."
up: "[[Diorin|Diorin]]"
status: active
created: "2026-12-14"
updated: "2026-12-14"
visibility: private
---
Up: [[Diorin|Diorin]]

# Diorin tasks

```base
filters:
  and:
    - file.inFolder("35-Work-for-Others/diorin/tasks")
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
