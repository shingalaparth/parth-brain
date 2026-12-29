---
id: 485a4350-33f5-40ec-9c33-bd46889c9929
title: "Customer review videos strategy"
type: index
summary: "Customer review videos strategy: every note in 35-Work-for-Others/diorin/projects/customer-review-videos/strategy, listed automatically."
up: "[[customer-review-videos|Customer review videos]]"
status: active
created: "2026-12-24"
updated: "2026-12-24"
visibility: private
---
Up: [[customer-review-videos|Customer review videos]]

# Customer review videos strategy

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/customer-review-videos/strategy")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/customer-review-videos")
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
