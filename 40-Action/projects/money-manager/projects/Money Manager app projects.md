---
id: 1ada95eb-20be-44cf-b837-ba2baacef99b
title: "Money Manager app projects"
type: index
summary: "Money Manager app projects: every note in 40-Action/projects/money-manager/projects, listed automatically."
up: "[[money-manager|Money Manager app]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[money-manager|Money Manager app]]

# Money Manager app projects

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - and:
            - file.inFolder("40-Action/projects/money-manager")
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
