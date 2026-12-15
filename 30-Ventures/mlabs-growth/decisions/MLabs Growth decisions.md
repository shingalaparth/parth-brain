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
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/decisions")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth")
            - 'type == "decision"'
            - not:
                - file.inFolder("30-Ventures/mlabs-growth/clients")
views:
  - type: table
    name: All decisions
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
