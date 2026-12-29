---
id: 92cb0987-e1a7-49c6-adcc-c2cdab1e8138
title: "Ring listings strategy"
type: index
summary: "Ring listings strategy: every note in 35-Work-for-Others/diorin/projects/ring-listings/strategy, listed automatically."
up: "[[ring-listings|Ring listings]]"
status: active
created: "2026-12-24"
updated: "2026-12-24"
visibility: private
---
Up: [[ring-listings|Ring listings]]

# Ring listings strategy

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/ring-listings/strategy")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/ring-listings")
            - 'type == "strategy"'
views:
  - type: table
    name: All strategy
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
