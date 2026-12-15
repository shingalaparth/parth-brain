---
id: f0e37bfe-8c28-42e4-a6f0-61914cf09e34
title: "MLabs Growth clients"
type: index
summary: "MLabs Growth clients: every client of MLabs Growth, one folder each, listed automatically."
up: "[[MLabs Growth|MLabs Growth]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[MLabs Growth|MLabs Growth]]

# MLabs Growth clients

```base
filters:
  and:
    - file.inFolder("30-Ventures/mlabs-growth/clients")
    - 'type == "business"'
views:
  - type: table
    name: Clients of MLabs Growth
    order:
      - title
      - stage
      - next_step
      - summary
    sort:
      - property: updated
        direction: DESC
```
