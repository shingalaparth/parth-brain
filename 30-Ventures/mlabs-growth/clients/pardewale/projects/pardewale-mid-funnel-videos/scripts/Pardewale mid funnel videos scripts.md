---
id: 8a2dd07d-6b12-4b61-9ef0-35a1872bf408
title: "Pardewale mid funnel videos scripts"
type: index
summary: "Pardewale mid funnel videos scripts: every note in 30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-mid-funnel-videos/scripts, listed automatically."
up: "[[pardewale-mid-funnel-videos|Pardewale mid funnel videos]]"
status: active
created: "2026-12-29"
updated: "2026-12-29"
visibility: private
---
Up: [[pardewale-mid-funnel-videos|Pardewale mid funnel videos]]

# Pardewale mid funnel videos scripts

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-mid-funnel-videos/scripts")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-mid-funnel-videos")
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
