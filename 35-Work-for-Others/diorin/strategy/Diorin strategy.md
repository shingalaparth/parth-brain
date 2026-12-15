---
id: 5ff7a862-7c82-5dbf-a2d7-1885dfe548b4
title: Diorin — Strategy
type: index
summary: "Diorin strategy folder: Meta relaunch plan and remaining-footage backlog."
status: active
created: 2026-10-13
updated: 2026-10-13
visibility: private
---
Up: [[35-Work-for-Others/diorin/Diorin|Diorin]]

# Diorin — Strategy

- [[35-Work-for-Others/diorin/strategy/meta-relaunch-campaign-plan|Meta relaunch campaign plan (summary)]]
- [[35-Work-for-Others/diorin/strategy/remaining-footage-backlog|Remaining footage backlog]]

## Everything in this folder (automatic)
```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/strategy")
        - and:
            - file.inFolder("35-Work-for-Others/diorin")
            - 'type == "strategy"'
views:
  - type: table
    name: All strategy
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
