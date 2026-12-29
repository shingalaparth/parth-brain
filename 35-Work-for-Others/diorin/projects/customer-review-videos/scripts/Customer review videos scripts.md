---
id: 6d55e586-232b-47f1-9d8b-0fe64a1c6b2b
title: "Customer review videos scripts"
type: index
summary: "Customer review videos scripts: every note in 35-Work-for-Others/diorin/projects/customer-review-videos/scripts, listed automatically."
up: "[[customer-review-videos|Customer review videos]]"
status: active
created: "2026-12-23"
updated: "2026-12-23"
visibility: private
---
Up: [[customer-review-videos|Customer review videos]]

# Customer review videos scripts

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/customer-review-videos/scripts")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/customer-review-videos")
            - 'type == "script"'
views:
  - type: table
    name: All scripts
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
