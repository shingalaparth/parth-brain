---
id: 19c61d19-4dac-4b0b-9d3d-5fe4dc9f96ea
title: "Mangalsutra product videos evidence"
type: index
summary: "Mangalsutra product videos evidence: every note in 35-Work-for-Others/diorin/projects/mangalsutra-product-videos/evidence, listed automatically."
up: "[[mangalsutra-product-videos|Mangalsutra product videos]]"
status: active
created: "2026-12-21"
updated: "2026-12-21"
visibility: private
---
Up: [[mangalsutra-product-videos|Mangalsutra product videos]]

# Mangalsutra product videos evidence

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/mangalsutra-product-videos/evidence")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/mangalsutra-product-videos")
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
