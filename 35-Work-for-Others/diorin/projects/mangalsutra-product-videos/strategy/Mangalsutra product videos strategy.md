---
id: dfa30bb8-7566-41e1-b910-5c9fe1655896
title: "Mangalsutra product videos strategy"
type: index
summary: "Mangalsutra product videos strategy: every note in 35-Work-for-Others/diorin/projects/mangalsutra-product-videos/strategy, listed automatically."
up: "[[mangalsutra-product-videos|Mangalsutra product videos]]"
status: active
created: "2026-12-21"
updated: "2026-12-21"
visibility: private
---
Up: [[mangalsutra-product-videos|Mangalsutra product videos]]

# Mangalsutra product videos strategy

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/mangalsutra-product-videos/strategy")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/mangalsutra-product-videos")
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
