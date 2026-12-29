---
id: 6769b580-afda-4496-a8f3-694436f5e6be
title: "January 2027 content plan strategy"
type: index
summary: "January 2027 content plan strategy: every note in 30-Ventures/mlabs-growth/projects/january-2027-content-plan/strategy, listed automatically."
up: "[[january-2027-content-plan|January 2027 content plan]]"
status: active
created: "2026-12-25"
updated: "2026-12-25"
visibility: private
---
Up: [[january-2027-content-plan|January 2027 content plan]]

# January 2027 content plan strategy

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/projects/january-2027-content-plan/strategy")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/projects/january-2027-content-plan")
            - 'type == "strategy"'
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
