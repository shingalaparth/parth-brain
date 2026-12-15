---
id: efc35dce-5ffb-5029-ace5-ae2d8c8c5311
title: Projects
type: index
summary: "List of all projects across businesses."
status: active
created: 2026-10-13
updated: 2026-11-03
visibility: private
---
Up: [[40-Action/Action|Action]]

# Projects

Bigger outcomes made of many tasks, from every business folder and from here (`me`/`all`). Add one: `add.py new project "Title" --area <business>`; it gets its own folder in that business's `projects/`, and everything about it goes inside (`--project <project>`).

```base
filters:
  and:
    - 'type == "project"'
    - not:
        - file.inFolder("90-System/templates")
        - file.inFolder("99-Archive")
views:
  - type: table
    name: In this folder
    order:
      - title
      - area
      - state
      - completion
    sort:
      - property: area
        direction: ASC
```
