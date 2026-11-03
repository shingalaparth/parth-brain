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
Up: [[40-Planning/Planning|Planning]]

# Projects

Bigger outcomes made of many tasks. Add one: `add.py new project "Title" --area <business>`.

```base
filters:
  and:
    - file.inFolder("40-Planning/projects")
    - 'type != "index"'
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
