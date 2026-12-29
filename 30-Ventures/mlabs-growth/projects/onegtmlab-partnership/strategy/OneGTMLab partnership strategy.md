---
id: ca2232b8-78cf-481c-a243-9eb3e14b7c94
title: "OneGTMLab partnership strategy"
type: index
summary: "OneGTMLab partnership strategy: every note in 30-Ventures/mlabs-growth/projects/onegtmlab-partnership/strategy, listed automatically."
up: "[[onegtmlab-partnership|OneGTMLab partnership]]"
status: active
created: "2026-12-29"
updated: "2026-12-29"
visibility: private
---
Up: [[onegtmlab-partnership|OneGTMLab partnership]]

# OneGTMLab partnership strategy

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/projects/onegtmlab-partnership/strategy")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/projects/onegtmlab-partnership")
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
