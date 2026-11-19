---
id: 4f2f4256-07da-5836-8728-56e7f4f55bff
title: Learning
type: index
summary: "Learning: mentors, courses, books and applied lessons."
status: active
created: 2026-10-13
updated: 2026-11-19
visibility: private
---
Up: [[MAP|Map]]

# Learning

- [[60-Learning/mentors/mehul/Mentor Mehul|Mentor: Mehul Kalathiya]]
- [[60-Learning/courses/Courses|Courses]]: one folder per provider and course. Now: [[60-Learning/courses/landmark/Landmark|Landmark]] → [[60-Learning/courses/landmark/forum/The Landmark Forum|the Forum]] (Oct 2026) and its [[60-Learning/courses/landmark/forum/distinctions|distinctions]]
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
