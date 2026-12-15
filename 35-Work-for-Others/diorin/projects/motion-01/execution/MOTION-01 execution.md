---
id: a91af4f4-d912-474b-b5cf-8b011bb9c78a
title: "MOTION-01 execution"
type: index
summary: "MOTION-01 execution: every note in 35-Work-for-Others/diorin/projects/motion-01/execution, listed automatically."
up: "[[motion-01|MOTION-01]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[motion-01|MOTION-01]]

# MOTION-01 execution

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/motion-01/execution")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/motion-01")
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
