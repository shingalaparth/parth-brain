---
id: c93feefc-9906-4521-8836-df5dd12d29d4
title: "OneGTMLab partnership decisions"
type: index
summary: "OneGTMLab partnership decisions: every note in 30-Ventures/mlabs-growth/projects/onegtmlab-partnership/decisions, listed automatically."
up: "[[onegtmlab-partnership|OneGTMLab partnership]]"
status: active
created: "2026-12-29"
updated: "2026-12-29"
visibility: private
---
Up: [[onegtmlab-partnership|OneGTMLab partnership]]

# OneGTMLab partnership decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/projects/onegtmlab-partnership/decisions")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/projects/onegtmlab-partnership")
            - 'type == "decision"'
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
