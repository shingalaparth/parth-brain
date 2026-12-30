---
id: b1d65ea7-265c-458a-a384-e587e5296f87
title: "Pardewale mid funnel videos execution"
type: index
summary: "Pardewale mid funnel videos execution: every note in 30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-mid-funnel-videos/execution, listed automatically."
up: "[[pardewale-mid-funnel-videos|Pardewale mid funnel videos]]"
status: active
created: "2026-12-29"
updated: "2026-12-29"
visibility: private
---
Up: [[pardewale-mid-funnel-videos|Pardewale mid funnel videos]]

# Pardewale mid funnel videos execution

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-mid-funnel-videos/execution")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-mid-funnel-videos")
            - 'type == "execution"'
views:
  - type: table
    name: All execution
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
