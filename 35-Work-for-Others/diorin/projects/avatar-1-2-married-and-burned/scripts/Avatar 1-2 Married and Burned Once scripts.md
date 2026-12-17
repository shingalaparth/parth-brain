---
id: 4185251e-541a-4dc0-abe1-3aa4ed744d0e
title: "Avatar 1-2 Married and Burned Once scripts"
type: index
summary: "Avatar 1-2 Married and Burned Once scripts: every note in 35-Work-for-Others/diorin/projects/avatar-1-2-married-and-burned/scripts, listed automatically."
up: "[[avatar-1-2-married-and-burned|Avatar 1-2 Married and Burned Once]]"
status: active
created: "2026-12-17"
updated: "2026-12-17"
visibility: private
---
Up: [[avatar-1-2-married-and-burned|Avatar 1-2 Married and Burned Once]]

# Avatar 1-2 Married and Burned Once scripts

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/avatar-1-2-married-and-burned/scripts")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/avatar-1-2-married-and-burned")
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
