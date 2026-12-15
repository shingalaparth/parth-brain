---
id: a9265cb8-460d-4fcf-9f86-a93059746cd4
title: "Avatar 4 status girl execution"
type: index
summary: "Avatar 4 status girl execution: every note in 35-Work-for-Others/diorin/projects/avatar-4-status-girl/execution, listed automatically."
up: "[[avatar-4-status-girl|Avatar 4 status girl]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[avatar-4-status-girl|Avatar 4 status girl]]

# Avatar 4 status girl execution

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/avatar-4-status-girl/execution")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/avatar-4-status-girl")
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
