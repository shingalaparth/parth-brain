---
id: 16f5d9c1-99ea-4445-9f58-de21a4b9d0db
title: "Marketian"
type: index
summary: "Marketian: every note in 60-Learning/courses/marketian, listed automatically."
up: "[[60-Learning/courses/Courses|Courses]]"
status: active
created: "2026-12-17"
updated: "2026-12-17"
visibility: private
---
Up: [[60-Learning/courses/Courses|Courses]]

# Marketian

```base
filters:
  and:
    - file.inFolder("60-Learning/courses/marketian")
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
