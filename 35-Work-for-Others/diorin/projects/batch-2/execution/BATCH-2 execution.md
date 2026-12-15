---
id: 15f98045-e9c3-4174-b37d-bc31f06b5437
title: "BATCH-2 execution"
type: index
summary: "BATCH-2 execution: every note in 35-Work-for-Others/diorin/projects/batch-2/execution, listed automatically."
up: "[[batch-2|BATCH-2]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[batch-2|BATCH-2]]

# BATCH-2 execution

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/batch-2/execution")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/batch-2")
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
