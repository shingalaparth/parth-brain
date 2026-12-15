---
id: 2d135f3d-6ced-461e-9c06-f2b819214ac4
title: "Pardewale evidence"
type: index
summary: "Pardewale evidence: every note in 35-Work-for-Others/clients/pardewale/evidence, listed automatically."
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
    - file.inFolder("35-Work-for-Others/clients/pardewale/evidence")
    - 'type != "index"'
views:
  - type: table
    name: In this folder
    order:
      - title
      - summary
      - updated
    sort:
      - property: updated
        direction: DESC
```
