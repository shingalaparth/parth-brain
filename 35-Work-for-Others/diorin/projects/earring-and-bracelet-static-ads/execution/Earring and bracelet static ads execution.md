---
id: d29a7b25-a984-4a5e-ab7c-72930dd301d5
title: "Earring and bracelet static ads execution"
type: index
summary: "Earring and bracelet static ads execution: every note in 35-Work-for-Others/diorin/projects/earring-and-bracelet-static-ads/execution, listed automatically."
up: "[[earring-and-bracelet-static-ads|Earring and bracelet static ads]]"
status: active
created: "2026-12-19"
updated: "2026-12-19"
visibility: private
---
Up: [[earring-and-bracelet-static-ads|Earring and bracelet static ads]]

# Earring and bracelet static ads execution

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/earring-and-bracelet-static-ads/execution")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/earring-and-bracelet-static-ads")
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
