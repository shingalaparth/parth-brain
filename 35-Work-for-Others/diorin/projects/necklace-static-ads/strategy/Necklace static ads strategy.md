---
id: 42629741-4223-4267-9529-865bcdb0f669
title: "Necklace static ads strategy"
type: index
summary: "Necklace static ads strategy: every note in 35-Work-for-Others/diorin/projects/necklace-static-ads/strategy, listed automatically."
up: "[[necklace-static-ads|Necklace static ads]]"
status: active
created: "2026-12-19"
updated: "2026-12-19"
visibility: private
---
Up: [[necklace-static-ads|Necklace static ads]]

# Necklace static ads strategy

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/necklace-static-ads/strategy")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/necklace-static-ads")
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
