---
id: f093561e-4079-41de-8ab5-ea5bd906d859
title: "Samaj Seva projects"
type: index
summary: "Samaj Seva projects: every note in 35-Work-for-Others/samaj-seva/projects, listed automatically."
up: "[[Samaj Seva|Samaj Seva]]"
status: active
created: "2026-12-14"
updated: "2026-12-14"
visibility: private
---
Up: [[Samaj Seva|Samaj Seva]]

# Samaj Seva projects

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - and:
            - file.inFolder("35-Work-for-Others/samaj-seva")
            - 'type == "project"'
views:
  - type: table
    name: All projects
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
