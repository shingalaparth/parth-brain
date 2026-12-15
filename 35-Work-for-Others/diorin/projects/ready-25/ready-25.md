---
id: a4f59c9f-7b02-41d2-b8e6-c6ec8b13f817
title: "READY-25"
type: project
summary: "The first 25 single-product Diorin ad videos (October 2026) and their premium rebuild."
state: verify
owner: Parth Shingala
area: diorin
completion: "The videos on hold are resolved."
match: "ready-25, ready25"
up: "[[Diorin projects|Diorin projects]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[Diorin projects|Diorin projects]]

# READY-25

**Done when:** The videos on hold are resolved. *(written by the AI from the notes on 2026-12-15; change it if it is wrong)*

## Where it stands
- **Made (2026-10-13):** READY-25, then READY-25 PREMIUM. Use the premium cuts.
- **Open:** the task for the videos on hold.

## Everything in this project
All its notes are in this folder: decisions, execution, scripts, tasks, evidence.
```base
filters:
  and:
    - file.inFolder("35-Work-for-Others/diorin/projects/ready-25")
    - 'type != "index"'
views:
  - type: table
    name: In this project
    order:
      - title
      - type
      - state
      - summary
      - updated
    sort:
      - property: updated
        direction: DESC
```
