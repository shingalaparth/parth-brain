---
id: 0a6b9fa0-2a1c-4e14-9b2f-cd2dcc6a806b
title: "Avatar 1-2 Married and Burned Once execution"
type: index
summary: "Avatar 1-2 Married and Burned Once execution: every note in 35-Work-for-Others/diorin/projects/avatar-1-2-married-and-burned/execution, listed automatically."
up: "[[avatar-1-2-married-and-burned|Avatar 1-2 Married and Burned Once]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[avatar-1-2-married-and-burned|Avatar 1-2 Married and Burned Once]]

# Avatar 1-2 Married and Burned Once execution

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/avatar-1-2-married-and-burned/execution")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/avatar-1-2-married-and-burned")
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
