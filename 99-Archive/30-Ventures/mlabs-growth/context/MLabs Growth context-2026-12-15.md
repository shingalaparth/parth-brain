---
id: 1224557a-14e9-4b5e-aca1-15fbdb95f266
title: "MLabs Growth context"
type: index
summary: "MLabs Growth context: every note in 30-Ventures/mlabs-growth/context, listed automatically."
up: "[[MLabs Growth|MLabs Growth]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[MLabs Growth|MLabs Growth]]

# MLabs Growth context

```base
filters:
  and:
    - file.inFolder("30-Ventures/mlabs-growth/context")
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
