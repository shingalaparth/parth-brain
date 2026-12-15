---
id: 927800e9-735d-40b5-a409-767f5e10a9a9
title: "Pardewale strategy"
type: index
summary: "Pardewale strategy: every note in 30-Ventures/mlabs-growth/clients/pardewale/strategy, listed automatically."
up: "[[Pardewale|Pardewale]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[Pardewale|Pardewale]]

# Pardewale strategy

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/strategy")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale")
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
