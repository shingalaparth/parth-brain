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
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/execution")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth")
            - 'type == "execution"'
            - not:
                - file.inFolder("30-Ventures/mlabs-growth/clients")
views:
  - type: table
    name: All execution
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
