---
id: 4e7725e3-5829-58e8-aec1-f6b0cd0d176c
title: Tasks
type: index
summary: "List of every task, all businesses, with its state."
status: active
created: 2026-10-13
updated: 2026-11-03
visibility: private
---
Up: [[40-Planning/Planning|Planning]]

# Tasks

The only editable task system: one note per task, for every business. This table fills itself; open tasks per business also show on each business page and on [[HOME|Home]].

Add one: `python 90-System/tools/add.py new task "Title" --area <business>` (see [[90-System/how-to-add-data|How to add data]]).

```base
filters:
  and:
    - file.inFolder("40-Planning/tasks")
    - 'type != "index"'
views:
  - type: table
    name: In this folder
    order:
      - file.name
      - area
      - state
      - due
      - summary
    sort:
      - property: area
        direction: ASC
      - property: due
        direction: ASC
```
