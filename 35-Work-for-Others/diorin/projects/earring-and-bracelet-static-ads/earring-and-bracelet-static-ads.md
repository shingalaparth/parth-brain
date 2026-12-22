---
id: 74efb7cc-1983-4184-b667-50189c4d1c60
title: "Earring and bracelet static ads"
type: project
summary: "Static ads for diorin.com earrings and hard bracelets, outfit girl and salary girl"
state: doing
owner: Parth Shingala
area: diorin
completion: ""
match: "earring"
up: "[[Diorin projects|Diorin projects]]"
status: active
created: "2026-12-19"
updated: "2026-12-19"
visibility: private
---
Up: [[Diorin projects|Diorin projects]]

# Earring and bracelet static ads

**Done when:** (same as `completion` above)

## Everything in this project
All its notes are in this folder: decisions, execution, scripts, tasks, evidence.
```base
filters:
  and:
    - file.inFolder("35-Work-for-Others/diorin/projects/earring-and-bracelet-static-ads")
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
