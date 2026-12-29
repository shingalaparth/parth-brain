---
id: 7752acfd-ec2d-4fc1-a1db-995332c28527
title: "R5 team intro reel decisions"
type: index
summary: "R5 team intro reel decisions: every note in 30-Ventures/mlabs-growth/projects/r5-team-intro-reel/decisions, listed automatically."
up: "[[r5-team-intro-reel|R5 team intro reel]]"
status: active
created: "2026-12-23"
updated: "2026-12-23"
visibility: private
---
Up: [[r5-team-intro-reel|R5 team intro reel]]

# R5 team intro reel decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/projects/r5-team-intro-reel/decisions")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/projects/r5-team-intro-reel")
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
