---
id: cc94626a-6c18-457d-afd8-b598f894c385
title: "R5 team intro reel execution"
type: index
summary: "R5 team intro reel execution: every note in 30-Ventures/mlabs-growth/projects/r5-team-intro-reel/execution, listed automatically."
up: "[[r5-team-intro-reel|R5 team intro reel]]"
status: active
created: "2026-12-23"
updated: "2026-12-23"
visibility: private
---
Up: [[r5-team-intro-reel|R5 team intro reel]]

# R5 team intro reel execution

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/projects/r5-team-intro-reel/execution")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/projects/r5-team-intro-reel")
            - 'type == "execution"'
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
