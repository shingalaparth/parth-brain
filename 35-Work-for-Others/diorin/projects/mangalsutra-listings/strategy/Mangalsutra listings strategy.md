---
id: c1eb922a-4651-4d88-b89e-ec2c0398ea51
title: "Mangalsutra listings strategy"
type: index
summary: "Mangalsutra listings strategy: every note in 35-Work-for-Others/diorin/projects/mangalsutra-listings/strategy, listed automatically."
up: "[[mangalsutra-listings|Mangalsutra listings]]"
status: active
created: "2026-12-28"
updated: "2026-12-28"
visibility: private
---
Up: [[mangalsutra-listings|Mangalsutra listings]]

# Mangalsutra listings strategy

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/mangalsutra-listings/strategy")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/mangalsutra-listings")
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
