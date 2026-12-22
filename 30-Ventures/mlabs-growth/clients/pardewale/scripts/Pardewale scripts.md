---
id: cb29453a-c1b5-4f3c-b198-513a78cfdaef
title: "Pardewale scripts"
type: index
summary: "Pardewale scripts: every note in 30-Ventures/mlabs-growth/clients/pardewale/scripts, listed automatically."
up: "[[Pardewale|Pardewale]]"
status: active
created: "2026-12-18"
updated: "2026-12-18"
visibility: private
---
Up: [[Pardewale|Pardewale]]

# Pardewale scripts

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/scripts")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale")
            - 'type == "script"'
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
