---
id: 717a73ca-fb8b-4382-884e-17cca2b81b7f
title: "Mangalsutra listings evidence"
type: index
summary: "Mangalsutra listings evidence: every note in 35-Work-for-Others/diorin/projects/mangalsutra-listings/evidence, listed automatically."
up: "[[mangalsutra-listings|Mangalsutra listings]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[mangalsutra-listings|Mangalsutra listings]]

# Mangalsutra listings evidence

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/mangalsutra-listings/evidence")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/mangalsutra-listings")
            - 'type == "evidence"'
views:
  - type: table
    name: All evidence
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
