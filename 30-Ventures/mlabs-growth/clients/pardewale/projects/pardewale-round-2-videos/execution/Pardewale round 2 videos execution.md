---
id: 10532bd8-a71f-4f51-a324-25634fd7453b
title: "Pardewale round 2 videos execution"
type: index
summary: "Pardewale round 2 videos execution: every note in 30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-round-2-videos/execution, listed automatically."
up: "[[pardewale-round-2-videos|Pardewale round 2 videos]]"
status: active
created: "2026-12-19"
updated: "2026-12-19"
visibility: private
---
Up: [[pardewale-round-2-videos|Pardewale round 2 videos]]

# Pardewale round 2 videos execution

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-round-2-videos/execution")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-round-2-videos")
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
