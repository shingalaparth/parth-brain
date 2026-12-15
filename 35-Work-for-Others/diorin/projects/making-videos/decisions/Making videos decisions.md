---
id: d004a709-4880-4c1a-8aee-3aa55ee696b2
title: "Making videos decisions"
type: index
summary: "Making videos decisions: every note in 35-Work-for-Others/diorin/projects/making-videos/decisions, listed automatically."
up: "[[making-videos|Making videos]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[making-videos|Making videos]]

# Making videos decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/making-videos/decisions")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/making-videos")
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
