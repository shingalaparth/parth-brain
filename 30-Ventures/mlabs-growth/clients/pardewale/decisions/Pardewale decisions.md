---
id: b34fc8dc-e5af-43b1-af6a-e6038e9d7f9f
title: "Pardewale decisions"
type: index
summary: "Pardewale decisions: every note in 30-Ventures/mlabs-growth/clients/pardewale/decisions, listed automatically."
up: "[[Pardewale|Pardewale]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[Pardewale|Pardewale]]

# Pardewale decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/decisions")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale")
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
