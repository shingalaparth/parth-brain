---
id: e57b91b2-85db-4d65-b927-7dad1beb300d
title: "Pardewale videos round 3 decisions"
type: index
summary: "Pardewale videos round 3 decisions: every note in 30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-videos-round-3/decisions, listed automatically."
up: "[[pardewale-videos-round-3|Pardewale videos round 3]]"
status: active
created: "2026-12-19"
updated: "2026-12-19"
visibility: private
---
Up: [[pardewale-videos-round-3|Pardewale videos round 3]]

# Pardewale videos round 3 decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-videos-round-3/decisions")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-videos-round-3")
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
