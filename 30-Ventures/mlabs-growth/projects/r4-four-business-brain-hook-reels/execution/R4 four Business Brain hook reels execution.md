---
id: c3e5d71c-721f-42f5-a783-3b2d44c68911
title: "R4 four Business Brain hook reels execution"
type: index
summary: "R4 four Business Brain hook reels execution: every note in 30-Ventures/mlabs-growth/projects/r4-four-business-brain-hook-reels/execution, listed automatically."
up: "[[r4-four-business-brain-hook-reels|R4 four Business Brain hook reels]]"
status: active
created: "2026-12-17"
updated: "2026-12-17"
visibility: private
---
Up: [[r4-four-business-brain-hook-reels|R4 four Business Brain hook reels]]

# R4 four Business Brain hook reels execution

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/projects/r4-four-business-brain-hook-reels/execution")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/projects/r4-four-business-brain-hook-reels")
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
