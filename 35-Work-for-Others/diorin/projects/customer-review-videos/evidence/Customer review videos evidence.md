---
id: 85922d18-460a-4762-88a5-ba61d9a2d69d
title: "Customer review videos evidence"
type: index
summary: "Customer review videos evidence: every note in 35-Work-for-Others/diorin/projects/customer-review-videos/evidence, listed automatically."
up: "[[customer-review-videos|Customer review videos]]"
status: active
created: "2026-12-30"
updated: "2026-12-30"
visibility: private
---
Up: [[customer-review-videos|Customer review videos]]

# Customer review videos evidence

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/customer-review-videos/evidence")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/customer-review-videos")
            - 'type == "evidence"'
views:
  - type: table
    name: All evidence
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
