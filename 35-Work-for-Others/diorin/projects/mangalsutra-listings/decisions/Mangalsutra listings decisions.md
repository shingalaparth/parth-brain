---
id: e33b380b-d7b8-41e5-8df4-5a0da4a74265
title: "Mangalsutra listings decisions"
type: index
summary: "Mangalsutra listings decisions: every note in 35-Work-for-Others/diorin/projects/mangalsutra-listings/decisions, listed automatically."
up: "[[mangalsutra-listings|Mangalsutra listings]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[mangalsutra-listings|Mangalsutra listings]]

# Mangalsutra listings decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/mangalsutra-listings/decisions")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/mangalsutra-listings")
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
