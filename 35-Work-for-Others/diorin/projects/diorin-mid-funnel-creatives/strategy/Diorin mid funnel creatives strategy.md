---
id: eafeed56-3db4-4564-ac34-75644ddd93ee
title: "Diorin mid funnel creatives strategy"
type: index
summary: "Diorin mid funnel creatives strategy: every note in 35-Work-for-Others/diorin/projects/diorin-mid-funnel-creatives/strategy, listed automatically."
up: "[[diorin-mid-funnel-creatives|Diorin mid funnel creatives]]"
status: active
created: "2026-12-29"
updated: "2026-12-29"
visibility: private
---
Up: [[diorin-mid-funnel-creatives|Diorin mid funnel creatives]]

# Diorin mid funnel creatives strategy

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/diorin-mid-funnel-creatives/strategy")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/diorin-mid-funnel-creatives")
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
