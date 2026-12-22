---
id: 7c1337b1-34cc-494b-8b3c-087f599251fb
title: "Pardewale round 2 videos decisions"
type: index
summary: "Pardewale round 2 videos decisions: every note in 30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-round-2-videos/decisions, listed automatically."
up: "[[pardewale-round-2-videos|Pardewale round 2 videos]]"
status: active
created: "2026-12-19"
updated: "2026-12-19"
visibility: private
---
Up: [[pardewale-round-2-videos|Pardewale round 2 videos]]

# Pardewale round 2 videos decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-round-2-videos/decisions")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-round-2-videos")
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
