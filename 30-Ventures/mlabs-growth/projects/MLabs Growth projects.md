---
id: e2844c75-9787-4643-bbcc-739809a29637
title: "MLabs Growth projects"
type: index
summary: "MLabs Growth projects: every note in 30-Ventures/mlabs-growth/projects, listed automatically."
up: "[[MLabs Growth|MLabs Growth]]"
status: active
created: "2026-12-14"
updated: "2026-12-14"
visibility: private
---
Up: [[MLabs Growth|MLabs Growth]]

# MLabs Growth projects

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - and:
            - file.inFolder("30-Ventures/mlabs-growth")
            - 'type == "project"'
            - not:
                - file.inFolder("30-Ventures/mlabs-growth/clients")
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
