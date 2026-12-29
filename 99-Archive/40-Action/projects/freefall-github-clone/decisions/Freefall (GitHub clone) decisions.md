---
id: 35ec8549-f0ba-4ece-b705-b7bccb8601ce
title: "Freefall (GitHub clone) decisions"
type: index
summary: "Freefall (GitHub clone) decisions: every note in 40-Action/projects/freefall-github-clone/decisions, listed automatically."
up: "[[freefall-github-clone|Freefall (GitHub clone)]]"
status: active
created: "2026-12-25"
updated: "2026-12-25"
visibility: private
---
Up: [[freefall-github-clone|Freefall (GitHub clone)]]

# Freefall (GitHub clone) decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("40-Action/projects/freefall-github-clone/decisions")
        - and:
            - file.inFolder("40-Action/projects/freefall-github-clone")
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
