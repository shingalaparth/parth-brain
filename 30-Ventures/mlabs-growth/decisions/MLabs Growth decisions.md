---
id: a9ebdff6-7b6b-418d-bc09-44f7019ab76f
title: "MLabs Growth decisions"
type: index
summary: "MLabs Growth decisions: every note in 30-Ventures/mlabs-growth/decisions, listed automatically."
up: "[[MLabs Growth|MLabs Growth]]"
status: active
created: "2026-12-14"
updated: "2026-12-14"
visibility: private
---
Up: [[MLabs Growth|MLabs Growth]]

# MLabs Growth decisions

```base
filters:
  and:
    - file.inFolder("30-Ventures/mlabs-growth/decisions")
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
