---
id: 3dad253a-b687-4c49-a05b-ef7ef0ba54d5
title: "Low cost lead ads round 1 strategy"
type: index
summary: "Low cost lead ads round 1 strategy: every note in 30-Ventures/mlabs-growth/projects/low-cost-lead-ads-round-1/strategy, listed automatically."
up: "[[low-cost-lead-ads-round-1|Low cost lead ads round 1]]"
status: active
created: "2026-12-23"
updated: "2026-12-23"
visibility: private
---
Up: [[low-cost-lead-ads-round-1|Low cost lead ads round 1]]

# Low cost lead ads round 1 strategy

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/projects/low-cost-lead-ads-round-1/strategy")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/projects/low-cost-lead-ads-round-1")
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
