---
id: 320a2f66-f951-44b4-848c-24b9618e7916
title: "Making videos execution"
type: index
summary: "Making videos execution: every note in 35-Work-for-Others/diorin/projects/making-videos/execution, listed automatically."
up: "[[making-videos|Making videos]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[making-videos|Making videos]]

# Making videos execution

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/making-videos/execution")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/making-videos")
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
