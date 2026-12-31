---
id: 0840d686-bd99-40d4-90c5-9fc53b045cbb
title: "Diorin mid funnel creatives decisions"
type: index
summary: "Diorin mid funnel creatives decisions: every note in 35-Work-for-Others/diorin/projects/diorin-mid-funnel-creatives/decisions, listed automatically."
up: "[[diorin-mid-funnel-creatives|Diorin mid funnel creatives]]"
status: active
created: "2026-12-30"
updated: "2026-12-30"
visibility: private
---
Up: [[diorin-mid-funnel-creatives|Diorin mid funnel creatives]]

# Diorin mid funnel creatives decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/diorin-mid-funnel-creatives/decisions")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/diorin-mid-funnel-creatives")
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
