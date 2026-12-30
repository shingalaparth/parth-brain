---
id: 6e081e47-28a0-4323-b75e-532d31814510
title: "Pardewale mid funnel videos decisions"
type: index
summary: "Pardewale mid funnel videos decisions: every note in 30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-mid-funnel-videos/decisions, listed automatically."
up: "[[pardewale-mid-funnel-videos|Pardewale mid funnel videos]]"
status: active
created: "2026-12-29"
updated: "2026-12-29"
visibility: private
---
Up: [[pardewale-mid-funnel-videos|Pardewale mid funnel videos]]

# Pardewale mid funnel videos decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-mid-funnel-videos/decisions")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-mid-funnel-videos")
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
