---
id: e530839b-7d68-48c4-8191-42bb5eb4ed9e
title: "Diorin mid funnel creatives scripts"
type: index
summary: "Diorin mid funnel creatives scripts: every note in 35-Work-for-Others/diorin/projects/diorin-mid-funnel-creatives/scripts, listed automatically."
up: "[[diorin-mid-funnel-creatives|Diorin mid funnel creatives]]"
status: active
created: "2026-12-29"
updated: "2026-12-29"
visibility: private
---
Up: [[diorin-mid-funnel-creatives|Diorin mid funnel creatives]]

# Diorin mid funnel creatives scripts

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/projects/diorin-mid-funnel-creatives/scripts")
        - and:
            - file.inFolder("35-Work-for-Others/diorin/projects/diorin-mid-funnel-creatives")
            - 'type == "script"'
views:
  - type: table
    name: All scripts
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
