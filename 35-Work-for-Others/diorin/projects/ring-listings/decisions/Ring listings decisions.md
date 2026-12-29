---
id: 6d03917d-be88-4847-8437-e6b3b5e67ffe
title: "Ring listings decisions"
type: index
summary: "Ring listings decisions: every note in 35-Work-for-Others/diorin/projects/ring-listings/decisions, listed automatically."
up: "[[ring-listings|Ring listings]]"
status: active
created: "2026-12-24"
updated: "2026-12-24"
visibility: private
---
Up: [[ring-listings|Ring listings]]

# Ring listings decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/ring-listings/decisions")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/ring-listings")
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
