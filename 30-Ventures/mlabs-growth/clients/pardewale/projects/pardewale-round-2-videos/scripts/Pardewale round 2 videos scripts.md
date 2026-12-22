---
id: 543b40ce-d869-47f3-918c-983ef0ba7a9a
title: "Pardewale round 2 videos scripts"
type: index
summary: "Pardewale round 2 videos scripts: every note in 30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-round-2-videos/scripts, listed automatically."
up: "[[pardewale-round-2-videos|Pardewale round 2 videos]]"
status: active
created: "2026-12-19"
updated: "2026-12-19"
visibility: private
---
Up: [[pardewale-round-2-videos|Pardewale round 2 videos]]

# Pardewale round 2 videos scripts

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-round-2-videos/scripts")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-round-2-videos")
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
