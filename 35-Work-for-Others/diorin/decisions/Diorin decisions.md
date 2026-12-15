---
id: 7ec1ef64-6a0b-4658-8372-7678e4cc6a6e
title: "Diorin decisions"
type: index
summary: "Diorin decisions: every note in 35-Work-for-Others/diorin/decisions, listed automatically."
up: "[[Diorin|Diorin]]"
status: active
created: "2026-12-14"
updated: "2026-12-14"
visibility: private
---
Up: [[Diorin|Diorin]]

# Diorin decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/decisions")
        - and:
            - file.inFolder("35-Work-for-Others/diorin")
            - 'type == "decision"'
views:
  - type: table
    name: All decisions
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
