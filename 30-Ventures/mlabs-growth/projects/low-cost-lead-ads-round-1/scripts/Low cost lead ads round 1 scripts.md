---
id: f6768df8-efa7-42ac-b779-2ebe727b15a3
title: "Low cost lead ads round 1 scripts"
type: index
summary: "Low cost lead ads round 1 scripts: every note in 30-Ventures/mlabs-growth/projects/low-cost-lead-ads-round-1/scripts, listed automatically."
up: "[[low-cost-lead-ads-round-1|Low cost lead ads round 1]]"
status: active
created: "2026-12-24"
updated: "2026-12-24"
visibility: private
---
Up: [[low-cost-lead-ads-round-1|Low cost lead ads round 1]]

# Low cost lead ads round 1 scripts

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/projects/low-cost-lead-ads-round-1/scripts")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/projects/low-cost-lead-ads-round-1")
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
