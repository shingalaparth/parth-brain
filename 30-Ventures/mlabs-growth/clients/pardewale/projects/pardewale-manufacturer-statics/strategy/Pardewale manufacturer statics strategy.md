---
id: 8abdfcb9-8ead-4acd-9c1d-35ffa2c8601a
title: "Pardewale manufacturer statics strategy"
type: index
summary: "Pardewale manufacturer statics strategy: every note in 30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-manufacturer-statics/strategy, listed automatically."
up: "[[pardewale-manufacturer-statics|Pardewale manufacturer statics]]"
status: active
created: "2026-12-19"
updated: "2026-12-19"
visibility: private
---
Up: [[pardewale-manufacturer-statics|Pardewale manufacturer statics]]

# Pardewale manufacturer statics strategy

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-manufacturer-statics/strategy")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-manufacturer-statics")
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
