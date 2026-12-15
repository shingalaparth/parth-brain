---
id: 9a948f04-98a1-47a8-8b96-09919b820b61
title: "READY-25 execution"
type: index
summary: "READY-25 execution: every note in 35-Work-for-Others/diorin/projects/ready-25/execution, listed automatically."
up: "[[ready-25|READY-25]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[ready-25|READY-25]]

# READY-25 execution

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/ready-25/execution")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/ready-25")
            - 'type == "execution"'
views:
  - type: table
    name: All execution
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
