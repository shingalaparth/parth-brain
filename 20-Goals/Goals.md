---
id: 4c50e7cf-fe8e-5f88-8498-09b04ed2f4ee
title: Goals
type: index
summary: Parth's goals (millionaire goal, 10-year to quarter ladder) and the monthly money scoreboard.
status: active
created: 2026-10-13
updated: 2026-11-03
visibility: private
---
Up: [[MAP|Map]]

# Goals

```base
filters:
  and:
    - file.inFolder("20-Goals")
    - 'type != "index"'
views:
  - type: table
    name: In this folder
    order:
      - title
      - summary
```

New goal: `add.py new goal "Title"` (template: [[90-System/templates/goal|goal]]) and link it to the projects that serve it ([[40-Planning/projects/Projects|Projects]]).
