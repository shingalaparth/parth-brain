---
id: 4fe7d37d-9002-43ba-a38d-26a1391e923f
title: "Pardewale manufacturer statics execution"
type: index
summary: "Pardewale manufacturer statics execution: every note in 30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-manufacturer-statics/execution, listed automatically."
up: "[[pardewale-manufacturer-statics|Pardewale manufacturer statics]]"
status: active
created: "2026-12-19"
updated: "2026-12-19"
visibility: private
---
Up: [[pardewale-manufacturer-statics|Pardewale manufacturer statics]]

# Pardewale manufacturer statics execution

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-manufacturer-statics/execution")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-manufacturer-statics")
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
