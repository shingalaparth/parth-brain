---
id: 4eb3ea42-9b07-49b9-bafb-d8a02c99f6c4
title: "Pardewale projects"
type: index
summary: "Pardewale projects: every note in 30-Ventures/mlabs-growth/clients/pardewale/projects, listed automatically."
up: "[[Pardewale|Pardewale]]"
status: active
created: "2026-12-19"
updated: "2026-12-19"
visibility: private
---
Up: [[Pardewale|Pardewale]]

# Pardewale projects

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale")
            - 'type == "project"'
views:
  - type: table
    name: All projects
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
