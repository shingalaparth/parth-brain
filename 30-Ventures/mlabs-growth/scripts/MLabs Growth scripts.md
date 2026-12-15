---
id: 5ef423f0-3dc6-4b70-be47-bc0555864930
title: "MLabs Growth scripts"
type: index
summary: "MLabs Growth scripts: every note in 30-Ventures/mlabs-growth/scripts, listed automatically."
up: "[[MLabs Growth|MLabs Growth]]"
status: active
created: "2026-12-14"
updated: "2026-12-14"
visibility: private
---
Up: [[MLabs Growth|MLabs Growth]]

# MLabs Growth scripts

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/scripts")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth")
            - 'type == "script"'
            - not:
                - file.inFolder("30-Ventures/mlabs-growth/clients")
views:
  - type: table
    name: All scripts
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
