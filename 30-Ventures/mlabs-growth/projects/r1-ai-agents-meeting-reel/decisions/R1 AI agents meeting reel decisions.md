---
id: 0926da09-6d45-4023-bcab-3ded399db68b
title: "R1 AI agents meeting reel decisions"
type: index
summary: "R1 AI agents meeting reel decisions: every note in 30-Ventures/mlabs-growth/projects/r1-ai-agents-meeting-reel/decisions, listed automatically."
up: "[[r1-ai-agents-meeting-reel|R1 AI agents meeting reel]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[r1-ai-agents-meeting-reel|R1 AI agents meeting reel]]

# R1 AI agents meeting reel decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/projects/r1-ai-agents-meeting-reel/decisions")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/projects/r1-ai-agents-meeting-reel")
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
