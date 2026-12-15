---
id: 6650dda9-b450-4523-8cbc-7df7b6ccefe9
title: "Avatar 3 Mansi execution"
type: index
summary: "Avatar 3 Mansi execution: every note in 35-Work-for-Others/diorin/projects/avatar-3-mansi/execution, listed automatically."
up: "[[avatar-3-mansi|Avatar 3 Mansi]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[avatar-3-mansi|Avatar 3 Mansi]]

# Avatar 3 Mansi execution

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/avatar-3-mansi/execution")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/avatar-3-mansi")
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
