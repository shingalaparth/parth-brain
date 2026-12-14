---
id: 9f486855-ac24-4e41-9914-dbe0de9620b0
title: "MLabs Growth execution"
type: index
summary: "MLabs Growth execution: every note in 30-Ventures/mlabs-growth/execution, listed automatically."
up: "[[MLabs Growth|MLabs Growth]]"
status: active
created: "2026-12-14"
updated: "2026-12-14"
visibility: private
---
Up: [[MLabs Growth|MLabs Growth]]

# MLabs Growth execution

```base
filters:
  and:
    - file.inFolder("30-Ventures/mlabs-growth/execution")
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
