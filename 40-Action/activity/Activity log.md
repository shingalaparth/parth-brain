---
id: f55053fa-429b-494a-955c-897c142ecc65
title: "Activity log"
type: index
summary: "Activity log: every note in 40-Action/activity, listed automatically."
up: "[[Action|Action]]"
status: active
created: "2026-12-14"
updated: "2026-12-14"
visibility: private
---
Up: [[Action|Action]]

# Activity log

```base
filters:
  and:
    - file.inFolder("40-Action/activity")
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
