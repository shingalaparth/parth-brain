---
id: 81834717-4dfa-5446-a42b-7f9cc602bd95
title: Diorin — Execution
type: index
summary: "Diorin execution folder: batch records and the rendering toolkit."
status: active
created: 2026-10-13
updated: 2026-10-13
visibility: private
---
Up: [[35-Work-for-Others/diorin/Diorin|Diorin]]

# Diorin — Execution

- [[35-Work-for-Others/diorin/projects/ready-25/execution/2026-10-13-ready-25|READY-25 record]]
- [[35-Work-for-Others/diorin/projects/batch-2/execution/2026-10-13-batch-2|BATCH-2 record]]
- [[35-Work-for-Others/diorin/projects/motion-01/execution/2026-10-13-motion-01|MOTION-01 record]]
- [[35-Work-for-Others/diorin/execution/rendering-toolkit|Rendering toolkit]]
- [[35-Work-for-Others/diorin/projects/ready-25/execution/2026-10-13-ready-25-premium|READY-25 PREMIUM record]]
- [[35-Work-for-Others/diorin/projects/batch-2/execution/2026-10-14-batch-2-premium|BATCH-2 PREMIUM record]]

## Everything in this folder (automatic)
```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/execution")
        - and:
            - file.inFolder("35-Work-for-Others/diorin")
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
