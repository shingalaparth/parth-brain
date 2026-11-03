---
id: 4f2f4256-07da-5836-8728-56e7f4f55bff
title: Learning
type: index
summary: "Learning: mentors, courses, books and applied lessons."
status: active
created: 2026-10-13
updated: 2026-10-13
visibility: private
---
Up: [[MAP|Map]]

# Learning

- [[60-Learning/mentors/mehul/Mentor Mehul|Mentor: Mehul Kalathiya]]
- Topics and applied lessons: add with [[90-System/templates/learning|the learning template]] (source → interpretation → application → observed result).

## Everything in this folder (automatic)
```base
filters:
  and:
    - file.inFolder("60-Learning")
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
