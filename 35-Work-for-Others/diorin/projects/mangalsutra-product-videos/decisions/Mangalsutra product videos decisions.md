---
id: ce8278bd-190d-4331-baaa-8a3583082fde
title: "Mangalsutra product videos decisions"
type: index
summary: "Mangalsutra product videos decisions: every note in 35-Work-for-Others/diorin/projects/mangalsutra-product-videos/decisions, listed automatically."
up: "[[mangalsutra-product-videos|Mangalsutra product videos]]"
status: active
created: "2026-12-21"
updated: "2026-12-21"
visibility: private
---
Up: [[mangalsutra-product-videos|Mangalsutra product videos]]

# Mangalsutra product videos decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/mangalsutra-product-videos/decisions")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/mangalsutra-product-videos")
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
