---
id: 6e3133fc-d362-4364-9280-ddb5176cf34e
title: "MLabs Growth context"
type: index
summary: "MLabs Growth context: every note in 30-Ventures/mlabs-growth/context, listed automatically."
up: "[[MLabs Growth|MLabs Growth]]"
status: active
created: "2026-12-21"
updated: "2026-12-21"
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
