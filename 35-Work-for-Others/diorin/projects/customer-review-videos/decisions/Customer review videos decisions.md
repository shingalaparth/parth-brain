---
id: 1763368c-fc3e-4d23-9aad-dc9abf8b56a6
title: "Customer review videos decisions"
type: index
summary: "Customer review videos decisions: every note in 35-Work-for-Others/diorin/projects/customer-review-videos/decisions, listed automatically."
up: "[[customer-review-videos|Customer review videos]]"
status: active
created: "2026-12-23"
updated: "2026-12-23"
visibility: private
---
Up: [[customer-review-videos|Customer review videos]]

# Customer review videos decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/customer-review-videos/decisions")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/customer-review-videos")
            - 'type == "decision"'
views:
  - type: table
    name: All decisions
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
