---
id: 2b44c737-c00c-4daf-a286-33331993d77c
title: "Pardewale English versions decisions"
type: index
summary: "Pardewale English versions decisions: every note in 30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-english-versions/decisions, listed automatically."
up: "[[pardewale-english-versions|Pardewale English versions]]"
status: active
created: "2026-12-21"
updated: "2026-12-21"
visibility: private
---
Up: [[pardewale-english-versions|Pardewale English versions]]

# Pardewale English versions decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-english-versions/decisions")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-english-versions")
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
