---
id: 2d135f3d-6ced-461e-9c06-f2b819214ac4
title: "Pardewale evidence"
type: index
summary: "Pardewale evidence: every note in 30-Ventures/mlabs-growth/clients/pardewale/evidence, listed automatically."
up: "[[Pardewale|Pardewale]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[Pardewale|Pardewale]]

# Pardewale evidence

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/evidence")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale")
            - 'type == "evidence"'
views:
  - type: table
    name: All evidence
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
