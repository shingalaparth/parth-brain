---
id: 331c0324-9575-4121-a3a6-86dcd8484f74
title: "Diorin scripts"
type: index
summary: "Diorin scripts: every note in 35-Work-for-Others/diorin/scripts, listed automatically."
up: "[[Diorin|Diorin]]"
status: active
created: "2026-12-17"
updated: "2026-12-17"
visibility: private
---
Up: [[Diorin|Diorin]]

# Diorin scripts

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/scripts")
        - and:
            - file.inFolder("35-Work-for-Others/diorin")
            - 'type == "script"'
views:
  - type: table
    name: All scripts
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
