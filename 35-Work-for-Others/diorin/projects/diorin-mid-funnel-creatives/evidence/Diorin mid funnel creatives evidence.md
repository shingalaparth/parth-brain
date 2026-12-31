---
id: d2e550b0-bd1d-405c-9d48-db36b103043c
title: "Diorin mid funnel creatives evidence"
type: index
summary: "Diorin mid funnel creatives evidence: every note in 35-Work-for-Others/diorin/projects/diorin-mid-funnel-creatives/evidence, listed automatically."
up: "[[diorin-mid-funnel-creatives|Diorin mid funnel creatives]]"
status: active
created: "2026-12-30"
updated: "2026-12-30"
visibility: private
---
Up: [[diorin-mid-funnel-creatives|Diorin mid funnel creatives]]

# Diorin mid funnel creatives evidence

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/diorin-mid-funnel-creatives/evidence")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/diorin-mid-funnel-creatives")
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
