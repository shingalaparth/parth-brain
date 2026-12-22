---
id: cbf785e7-ba92-4c13-b183-e3182e11e1f0
title: "Pardewale round 2 videos strategy"
type: index
summary: "Pardewale round 2 videos strategy: every note in 30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-round-2-videos/strategy, listed automatically."
up: "[[pardewale-round-2-videos|Pardewale round 2 videos]]"
status: active
created: "2026-12-19"
updated: "2026-12-19"
visibility: private
---
Up: [[pardewale-round-2-videos|Pardewale round 2 videos]]

# Pardewale round 2 videos strategy

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-round-2-videos/strategy")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-round-2-videos")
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
