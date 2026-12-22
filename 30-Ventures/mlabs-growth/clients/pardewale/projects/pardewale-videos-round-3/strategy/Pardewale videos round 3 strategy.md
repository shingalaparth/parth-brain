---
id: d1e0875f-4505-4135-89c5-d89b25b3a82e
title: "Pardewale videos round 3 strategy"
type: index
summary: "Pardewale videos round 3 strategy: every note in 30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-videos-round-3/strategy, listed automatically."
up: "[[pardewale-videos-round-3|Pardewale videos round 3]]"
status: active
created: "2026-12-19"
updated: "2026-12-19"
visibility: private
---
Up: [[pardewale-videos-round-3|Pardewale videos round 3]]

# Pardewale videos round 3 strategy

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-videos-round-3/strategy")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-videos-round-3")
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
