---
id: 08c5e224-38df-4bdf-94d1-d71be2f33a18
title: "MLabs Growth tasks"
type: index
summary: "MLabs Growth tasks: every note in 30-Ventures/mlabs-growth/tasks, listed automatically."
up: "[[MLabs Growth|MLabs Growth]]"
status: active
created: "2026-12-14"
updated: "2026-12-14"
visibility: private
---
Up: [[MLabs Growth|MLabs Growth]]

# MLabs Growth tasks

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/tasks")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth")
            - 'type == "task"'
            - not:
                - file.inFolder("30-Ventures/mlabs-growth/clients")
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
