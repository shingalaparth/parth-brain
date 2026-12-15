---
id: f78b86d5-691c-4fe0-b141-0be4e0108304
title: "MLabs Growth evidence"
type: index
summary: "MLabs Growth evidence: every note in 30-Ventures/mlabs-growth/evidence, listed automatically."
up: "[[MLabs Growth|MLabs Growth]]"
status: active
created: "2026-12-14"
updated: "2026-12-14"
visibility: private
---
Up: [[MLabs Growth|MLabs Growth]]

# MLabs Growth evidence

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/evidence")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth")
            - 'type == "evidence"'
            - not:
                - file.inFolder("30-Ventures/mlabs-growth/clients")
views:
  - type: table
    name: All evidence
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
