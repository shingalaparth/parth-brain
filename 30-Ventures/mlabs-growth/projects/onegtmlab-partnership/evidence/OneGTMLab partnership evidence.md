---
id: 821be3fa-da10-4e88-b5c1-df21348cbb94
title: "OneGTMLab partnership evidence"
type: index
summary: "OneGTMLab partnership evidence: every note in 30-Ventures/mlabs-growth/projects/onegtmlab-partnership/evidence, listed automatically."
up: "[[onegtmlab-partnership|OneGTMLab partnership]]"
status: active
created: "2026-12-29"
updated: "2026-12-29"
visibility: private
---
Up: [[onegtmlab-partnership|OneGTMLab partnership]]

# OneGTMLab partnership evidence

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/projects/onegtmlab-partnership/evidence")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/projects/onegtmlab-partnership")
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
