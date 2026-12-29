---
id: 0e0b046c-3600-4def-b15e-488d52d49181
title: "Customer review videos execution"
type: index
summary: "Customer review videos execution: every note in 35-Work-for-Others/diorin/projects/customer-review-videos/execution, listed automatically."
up: "[[customer-review-videos|Customer review videos]]"
status: active
created: "2026-12-23"
updated: "2026-12-23"
visibility: private
---
Up: [[customer-review-videos|Customer review videos]]

# Customer review videos execution

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/customer-review-videos/execution")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/customer-review-videos")
            - 'type == "execution"'
views:
  - type: table
    name: All execution
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
