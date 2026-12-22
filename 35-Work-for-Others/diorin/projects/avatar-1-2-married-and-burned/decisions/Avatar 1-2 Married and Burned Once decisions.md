---
id: 312389a7-5ca7-4b07-afe8-40d2199a0d17
title: "Avatar 1-2 Married and Burned Once decisions"
type: index
summary: "Avatar 1-2 Married and Burned Once decisions: every note in 35-Work-for-Others/diorin/projects/avatar-1-2-married-and-burned/decisions, listed automatically."
up: "[[avatar-1-2-married-and-burned|Avatar 1-2 Married and Burned Once]]"
status: active
created: "2026-12-22"
updated: "2026-12-22"
visibility: private
---
Up: [[avatar-1-2-married-and-burned|Avatar 1-2 Married and Burned Once]]

# Avatar 1-2 Married and Burned Once decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/avatar-1-2-married-and-burned/decisions")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/avatar-1-2-married-and-burned")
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
