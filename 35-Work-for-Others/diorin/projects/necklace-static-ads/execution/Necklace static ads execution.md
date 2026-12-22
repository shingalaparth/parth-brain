---
id: 6def736e-7d8a-4351-b44e-6b47ce5f02b6
title: "Necklace static ads execution"
type: index
summary: "Necklace static ads execution: every note in 35-Work-for-Others/diorin/projects/necklace-static-ads/execution, listed automatically."
up: "[[necklace-static-ads|Necklace static ads]]"
status: active
created: "2026-12-19"
updated: "2026-12-19"
visibility: private
---
Up: [[necklace-static-ads|Necklace static ads]]

# Necklace static ads execution

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/necklace-static-ads/execution")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/necklace-static-ads")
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
