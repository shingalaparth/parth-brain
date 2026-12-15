---
id: 82774497-e1e6-46f1-8388-9cdcfb78fba4
title: "Avatar 4 status girl decisions"
type: index
summary: "Avatar 4 status girl decisions: every note in 35-Work-for-Others/diorin/projects/avatar-4-status-girl/decisions, listed automatically."
up: "[[avatar-4-status-girl|Avatar 4 status girl]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[avatar-4-status-girl|Avatar 4 status girl]]

# Avatar 4 status girl decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/avatar-4-status-girl/decisions")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/avatar-4-status-girl")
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
