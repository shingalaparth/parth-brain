---
id: 2a39845d-400a-4276-b7dc-0db88c01441c
title: "Necklace static ads"
type: project
summary: "Static ads for diorin.com necklaces, by avatar (first round: outfit girl and salary-day girl)"
state: doing
owner: Parth Shingala
area: diorin
completion: ""
match: "necklace"
up: "[[Diorin projects|Diorin projects]]"
status: active
created: "2026-12-19"
updated: "2026-12-19"
visibility: private
---
Up: [[Diorin projects|Diorin projects]]

# Necklace static ads

**Done when:** (same as `completion` above)

## Everything in this project
All its notes are in this folder: decisions, execution, scripts, tasks, evidence.
```base
filters:
  and:
    - file.inFolder("35-Work-for-Others/diorin/projects/necklace-static-ads")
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
