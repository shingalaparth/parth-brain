---
id: a1cc1baa-ba8a-41e6-b83a-7ea56f2b2d2e
title: "Earring and bracelet static ads strategy"
type: index
summary: "Earring and bracelet static ads strategy: every note in 35-Work-for-Others/diorin/projects/earring-and-bracelet-static-ads/strategy, listed automatically."
up: "[[earring-and-bracelet-static-ads|Earring and bracelet static ads]]"
status: active
created: "2026-12-19"
updated: "2026-12-19"
visibility: private
---
Up: [[earring-and-bracelet-static-ads|Earring and bracelet static ads]]

# Earring and bracelet static ads strategy

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/earring-and-bracelet-static-ads/strategy")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/earring-and-bracelet-static-ads")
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
