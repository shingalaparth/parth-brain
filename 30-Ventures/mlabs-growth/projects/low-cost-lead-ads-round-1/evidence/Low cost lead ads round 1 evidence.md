---
id: 82b7703a-ad0d-4d1b-88dd-7a6321424e93
title: "Low cost lead ads round 1 evidence"
type: index
summary: "Low cost lead ads round 1 evidence: every note in 30-Ventures/mlabs-growth/projects/low-cost-lead-ads-round-1/evidence, listed automatically."
up: "[[low-cost-lead-ads-round-1|Low cost lead ads round 1]]"
status: active
created: "2026-12-23"
updated: "2026-12-23"
visibility: private
---
Up: [[low-cost-lead-ads-round-1|Low cost lead ads round 1]]

# Low cost lead ads round 1 evidence

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/projects/low-cost-lead-ads-round-1/evidence")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/projects/low-cost-lead-ads-round-1")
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
