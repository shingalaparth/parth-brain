---
id: 135033a0-de74-4474-8fe9-999d0899c24b
title: "January 2027 content plan evidence"
type: index
summary: "January 2027 content plan evidence: every note in 30-Ventures/mlabs-growth/projects/january-2027-content-plan/evidence, listed automatically."
up: "[[january-2027-content-plan|January 2027 content plan]]"
status: active
created: "2026-12-25"
updated: "2026-12-25"
visibility: private
---
Up: [[january-2027-content-plan|January 2027 content plan]]

# January 2027 content plan evidence

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/projects/january-2027-content-plan/evidence")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/projects/january-2027-content-plan")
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
