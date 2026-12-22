---
id: f157f783-00e5-457e-9975-a8e2cc10bf16
title: "Pardewale execution"
type: index
summary: "Pardewale execution: every note in 30-Ventures/mlabs-growth/clients/pardewale/execution, listed automatically."
up: "[[Pardewale|Pardewale]]"
status: active
created: "2026-12-18"
updated: "2026-12-18"
visibility: private
---
Up: [[Pardewale|Pardewale]]

# Pardewale execution

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/execution")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale")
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
