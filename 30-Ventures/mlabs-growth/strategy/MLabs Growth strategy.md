---
id: 912ad7b1-ecb4-43b2-8f98-cb21051157d3
title: "MLabs Growth strategy"
type: index
summary: "MLabs Growth strategy: every note in 30-Ventures/mlabs-growth/strategy, listed automatically."
status: active
created: "2026-11-30"
updated: "2026-11-30"
visibility: private
---
Up: [[30-Ventures/mlabs-growth/MLabs Growth|MLabs Growth]]

# MLabs Growth strategy

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/strategy")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth")
            - 'type == "strategy"'
            - not:
                - file.inFolder("30-Ventures/mlabs-growth/clients")
views:
  - type: table
    name: All strategy
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
