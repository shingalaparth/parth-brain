---
id: b69b0361-b483-48bb-90e6-7c501d0e0085
title: "Avatar 1-2 Married and Burned Once strategy"
type: index
summary: "Avatar 1-2 Married and Burned Once strategy: every note in 35-Work-for-Others/diorin/projects/avatar-1-2-married-and-burned/strategy, listed automatically."
up: "[[avatar-1-2-married-and-burned|Avatar 1-2 Married and Burned Once]]"
status: active
created: "2026-12-22"
updated: "2026-12-22"
visibility: private
---
Up: [[avatar-1-2-married-and-burned|Avatar 1-2 Married and Burned Once]]

# Avatar 1-2 Married and Burned Once strategy

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/avatar-1-2-married-and-burned/strategy")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/avatar-1-2-married-and-burned")
            - 'type == "strategy"'
views:
  - type: table
    name: All strategy
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
