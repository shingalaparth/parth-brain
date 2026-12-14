---
id: 4e7725e3-5829-58e8-aec1-f6b0cd0d176c
title: Tasks
type: index
summary: "List of every task in the brain (business folders and 40-Action), with its state."
status: active
created: 2026-10-13
updated: 2026-11-03
visibility: private
---
Up: [[40-Action/Action|Action]]

# Tasks

Every task in the brain, wherever it lives: a business's tasks are in its own `tasks/` folder, personal ones here (Parth 2026-12-14). One note per task, so this is still the only task system. This table fills itself; open tasks per business also show on each business page and on [[HOME|Home]].

Add one: `python 90-System/tools/add.py new task "Title" --area <business>` (see [[90-System/how-to-add-data|How to add data]]).

```base
filters:
  and:
    - 'type == "task"'
    - not:
        - file.inFolder("90-System/templates")
        - file.inFolder("99-Archive")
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
