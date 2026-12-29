---
id: 0c983227-98a7-43de-b6cc-e39b621ec4e3
title: "R5 team intro reel scripts"
type: index
summary: "R5 team intro reel scripts: every note in 30-Ventures/mlabs-growth/projects/r5-team-intro-reel/scripts, listed automatically."
up: "[[r5-team-intro-reel|R5 team intro reel]]"
status: active
created: "2026-12-23"
updated: "2026-12-23"
visibility: private
---
Up: [[r5-team-intro-reel|R5 team intro reel]]

# R5 team intro reel scripts

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/projects/r5-team-intro-reel/scripts")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/projects/r5-team-intro-reel")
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
