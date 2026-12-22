---
id: d3caf176-d82b-4321-9ea6-c40ee0ca38b5
title: "Pardewale English versions execution"
type: index
summary: "Pardewale English versions execution: every note in 30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-english-versions/execution, listed automatically."
up: "[[pardewale-english-versions|Pardewale English versions]]"
status: active
created: "2026-12-21"
updated: "2026-12-21"
visibility: private
---
Up: [[pardewale-english-versions|Pardewale English versions]]

# Pardewale English versions execution

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-english-versions/execution")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-english-versions")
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
