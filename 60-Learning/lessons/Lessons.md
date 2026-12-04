---
id: 1247e2bf-a1bb-4d72-8948-8a4b512df498
title: "Lessons"
type: index
summary: "Lessons: every note in 60-Learning/lessons, listed automatically."
status: active
created: "2026-12-02"
updated: "2026-12-02"
visibility: private
---
Up: [[60-Learning/Learning|Learning]]

# Lessons

```base
filters:
  and:
    - file.inFolder("60-Learning/lessons")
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
