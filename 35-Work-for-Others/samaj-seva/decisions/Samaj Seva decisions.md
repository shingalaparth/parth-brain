---
id: 4fcfb381-e712-4fed-b7e6-bd994d8bad6b
title: "Samaj Seva decisions"
type: index
summary: "Samaj Seva decisions: every note in 35-Work-for-Others/samaj-seva/decisions, listed automatically."
up: "[[Samaj Seva|Samaj Seva]]"
status: active
created: "2026-12-14"
updated: "2026-12-14"
visibility: private
---
Up: [[Samaj Seva|Samaj Seva]]

# Samaj Seva decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/samaj-seva/decisions")
        - and:
            - file.inFolder("35-Work-for-Others/samaj-seva")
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
