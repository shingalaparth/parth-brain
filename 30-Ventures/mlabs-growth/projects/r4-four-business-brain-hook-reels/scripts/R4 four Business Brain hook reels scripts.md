---
id: b33f65c9-49ad-4c7e-9971-a23e7c665b5f
title: "R4 four Business Brain hook reels scripts"
type: index
summary: "R4 four Business Brain hook reels scripts: every note in 30-Ventures/mlabs-growth/projects/r4-four-business-brain-hook-reels/scripts, listed automatically."
up: "[[r4-four-business-brain-hook-reels|R4 four Business Brain hook reels]]"
status: active
created: "2026-12-17"
updated: "2026-12-17"
visibility: private
---
Up: [[r4-four-business-brain-hook-reels|R4 four Business Brain hook reels]]

# R4 four Business Brain hook reels scripts

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/projects/r4-four-business-brain-hook-reels/scripts")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/projects/r4-four-business-brain-hook-reels")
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
