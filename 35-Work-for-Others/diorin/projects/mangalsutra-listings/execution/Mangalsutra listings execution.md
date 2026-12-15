---
id: 82d597dc-9c7e-4a51-9865-dfedb7900068
title: "Mangalsutra listings execution"
type: index
summary: "Mangalsutra listings execution: every note in 35-Work-for-Others/diorin/projects/mangalsutra-listings/execution, listed automatically."
up: "[[mangalsutra-listings|Mangalsutra listings]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[mangalsutra-listings|Mangalsutra listings]]

# Mangalsutra listings execution

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/mangalsutra-listings/execution")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/mangalsutra-listings")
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
