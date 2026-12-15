---
id: b5899890-8930-440b-94d9-a50c72fa75aa
title: "Avatar 3 Mansi decisions"
type: index
summary: "Avatar 3 Mansi decisions: every note in 35-Work-for-Others/diorin/projects/avatar-3-mansi/decisions, listed automatically."
up: "[[avatar-3-mansi|Avatar 3 Mansi]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[avatar-3-mansi|Avatar 3 Mansi]]

# Avatar 3 Mansi decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/avatar-3-mansi/decisions")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/avatar-3-mansi")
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
