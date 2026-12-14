---
id: 2efe3cb8-4321-4ece-bfca-29fd6cb02cff
title: "Diorin projects"
type: index
summary: "Diorin projects: every note in 35-Work-for-Others/diorin/projects, listed automatically."
up: "[[Diorin|Diorin]]"
status: active
created: "2026-12-14"
updated: "2026-12-14"
visibility: private
---
Up: [[Diorin|Diorin]]

# Diorin projects

```base
filters:
  and:
    - file.inFolder("35-Work-for-Others/diorin/projects")
    - 'type != "index"'
views:
  - type: table
    name: In this folder
    order:
      - title
      - summary
      - updated
    sort:
      - property: updated
        direction: DESC
```
