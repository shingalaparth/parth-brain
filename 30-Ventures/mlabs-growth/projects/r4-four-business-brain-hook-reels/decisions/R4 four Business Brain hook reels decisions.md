---
id: 9cd74a9f-fe4c-4e45-ac14-f78b376cb9fe
title: "R4 four Business Brain hook reels decisions"
type: index
summary: "R4 four Business Brain hook reels decisions: every note in 30-Ventures/mlabs-growth/projects/r4-four-business-brain-hook-reels/decisions, listed automatically."
up: "[[r4-four-business-brain-hook-reels|R4 four Business Brain hook reels]]"
status: active
created: "2026-12-17"
updated: "2026-12-17"
visibility: private
---
Up: [[r4-four-business-brain-hook-reels|R4 four Business Brain hook reels]]

# R4 four Business Brain hook reels decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/projects/r4-four-business-brain-hook-reels/decisions")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/projects/r4-four-business-brain-hook-reels")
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
