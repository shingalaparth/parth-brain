---
id: 2ed3c5dc-7733-48e6-bd62-bc74a4afad4f
title: "Avatar 1-2 Married and Burned Once evidence"
type: index
summary: "Avatar 1-2 Married and Burned Once evidence: every note in 35-Work-for-Others/diorin/projects/avatar-1-2-married-and-burned/evidence, listed automatically."
up: "[[avatar-1-2-married-and-burned|Avatar 1-2 Married and Burned Once]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[avatar-1-2-married-and-burned|Avatar 1-2 Married and Burned Once]]

# Avatar 1-2 Married and Burned Once evidence

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/avatar-1-2-married-and-burned/evidence")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/avatar-1-2-married-and-burned")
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
