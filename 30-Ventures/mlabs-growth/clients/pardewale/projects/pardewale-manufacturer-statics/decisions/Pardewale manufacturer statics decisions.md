---
id: aafc3ebd-65ed-4337-9d07-d4d16e2e85a4
title: "Pardewale manufacturer statics decisions"
type: index
summary: "Pardewale manufacturer statics decisions: every note in 30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-manufacturer-statics/decisions, listed automatically."
up: "[[pardewale-manufacturer-statics|Pardewale manufacturer statics]]"
status: active
created: "2026-12-19"
updated: "2026-12-19"
visibility: private
---
Up: [[pardewale-manufacturer-statics|Pardewale manufacturer statics]]

# Pardewale manufacturer statics decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-manufacturer-statics/decisions")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-manufacturer-statics")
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
