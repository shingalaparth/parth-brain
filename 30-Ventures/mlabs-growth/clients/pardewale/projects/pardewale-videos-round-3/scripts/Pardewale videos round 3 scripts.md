---
id: 9de65dc2-184e-458d-b4f8-d4aee128b752
title: "Pardewale videos round 3 scripts"
type: index
summary: "Pardewale videos round 3 scripts: every note in 30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-videos-round-3/scripts, listed automatically."
up: "[[pardewale-videos-round-3|Pardewale videos round 3]]"
status: active
created: "2026-12-19"
updated: "2026-12-19"
visibility: private
---
Up: [[pardewale-videos-round-3|Pardewale videos round 3]]

# Pardewale videos round 3 scripts

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-videos-round-3/scripts")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/clients/pardewale/projects/pardewale-videos-round-3")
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
