---
id: f4f9ed5a-c279-43fc-820f-a92bcae3f691
title: "Necklace static ads decisions"
type: index
summary: "Necklace static ads decisions: every note in 35-Work-for-Others/diorin/projects/necklace-static-ads/decisions, listed automatically."
up: "[[necklace-static-ads|Necklace static ads]]"
status: active
created: "2026-12-19"
updated: "2026-12-19"
visibility: private
---
Up: [[necklace-static-ads|Necklace static ads]]

# Necklace static ads decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/necklace-static-ads/decisions")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/necklace-static-ads")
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
