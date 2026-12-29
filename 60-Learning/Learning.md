---
id: 4f2f4256-07da-5836-8728-56e7f4f55bff
title: Learning
type: index
summary: "Learning: mentors, courses, books and applied lessons."
status: active
created: 2026-10-13
updated: 2026-12-22
visibility: private
---
Up: [[MAP|Map]]

# Learning

- [[60-Learning/mentors/mehul/Mentor Mehul|Mentor: Mehul Kalathiya]]
- [[60-Learning/courses/Courses|Courses]]: one folder per provider and course. Now: [[60-Learning/courses/landmark/Landmark|Landmark]] → [[60-Learning/courses/landmark/forum/The Landmark Forum|the Forum]] (Oct 2026) and its [[60-Learning/courses/landmark/forum/distinctions|distinctions]]
- [[2026-12-22-huberman-knowledge-base|Huberman knowledge base]]: ask anything from 31 Huberman Lab episodes
- [[Videos|Videos]]: one folder per video, with the detail note and transcript
- Topics and applied lessons: add with [[90-System/templates/learning|the learning template]] (source → interpretation → application → observed result).

## How learning gets used
Learn → save it here with its **parts** → use a part in a venture, work or client → it is logged and linked both ways.
- In each business: `<Business> learning used.md` shows what was used there and what is not used yet.
- In each learning note: **Where I used it** lists every use.
- All parts, used and not used: `python 90-System/tools/learning.py status` (add `--business diorin` for one business).
- Just say: "use my learning for Diorin ads" or "what learning have we used for MLabs?"

## Everything in this folder (automatic)
```base
filters:
  and:
    - file.inFolder("60-Learning")
    - 'type != "index"'
    - '!file.inFolder("60-Learning/huberman")'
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
