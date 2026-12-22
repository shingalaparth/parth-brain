---
id: 81cf72db-e2ba-49f7-8be4-f2307272e328
title: "Pardewale videos round 3 execution"
type: index
summary: "Pardewale videos round 3 execution: every note in 30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-videos-round-3/execution, listed automatically."
up: "[[pardewale-videos-round-3|Pardewale videos round 3]]"
status: active
created: "2026-12-19"
updated: "2026-12-19"
visibility: private
---
Up: [[pardewale-videos-round-3|Pardewale videos round 3]]

# Pardewale videos round 3 execution

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-videos-round-3/execution")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-videos-round-3")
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
