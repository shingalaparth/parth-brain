---
id: 6e581578-1d24-4237-a31c-e0175a72e6e4
title: "Mangalsutra product videos tasks"
type: index
summary: "Mangalsutra product videos tasks: every note in 35-Work-for-Others/diorin/projects/mangalsutra-product-videos/tasks, listed automatically."
up: "[[mangalsutra-product-videos|Mangalsutra product videos]]"
status: active
created: "2026-12-24"
updated: "2026-12-24"
visibility: private
---
Up: [[mangalsutra-product-videos|Mangalsutra product videos]]

# Mangalsutra product videos tasks

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/mangalsutra-product-videos/tasks")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/mangalsutra-product-videos")
            - 'type == "task"'
views:
  - type: table
    name: All tasks
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
