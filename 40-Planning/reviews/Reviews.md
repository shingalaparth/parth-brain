---
id: 1d769b38-2350-5563-a80a-da54c2bc155f
title: Reviews
type: index
summary: "Weekly and monthly reviews."
status: active
created: 2026-10-13
updated: 2026-10-13
visibility: private
---
Up: [[40-Planning/Planning|Planning]]

# Reviews

Weekly and monthly reviews live here (`YYYY-Www-weekly-review.md`, `YYYY-MM-monthly-review.md`). Add one: `add.py new weekly-review "Week 45"` or `add.py new monthly-review "November 2026"`.

```base
filters:
  and:
    - file.inFolder("40-Planning/reviews")
    - 'type != "index"'
views:
  - type: table
    name: In this folder
    order:
      - file.name
      - summary
    sort:
      - property: file.name
        direction: DESC
```
