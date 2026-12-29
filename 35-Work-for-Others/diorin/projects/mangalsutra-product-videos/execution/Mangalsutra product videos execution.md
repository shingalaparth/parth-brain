---
id: 30402868-72d6-40ae-8346-f9da35dd52a8
title: "Mangalsutra product videos execution"
type: index
summary: "Mangalsutra product videos execution: every note in 35-Work-for-Others/diorin/projects/mangalsutra-product-videos/execution, listed automatically."
up: "[[mangalsutra-product-videos|Mangalsutra product videos]]"
status: active
created: "2026-12-23"
updated: "2026-12-23"
visibility: private
---
Up: [[mangalsutra-product-videos|Mangalsutra product videos]]

# Mangalsutra product videos execution

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/mangalsutra-product-videos/execution")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/mangalsutra-product-videos")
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
