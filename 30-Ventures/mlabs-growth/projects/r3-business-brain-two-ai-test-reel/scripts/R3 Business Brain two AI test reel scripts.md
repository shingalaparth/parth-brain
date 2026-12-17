---
id: 2a10a217-ee31-4e88-aefe-927275a7bf0f
title: "R3 Business Brain two AI test reel scripts"
type: index
summary: "R3 Business Brain two AI test reel scripts: every note in 30-Ventures/mlabs-growth/projects/r3-business-brain-two-ai-test-reel/scripts, listed automatically."
up: "[[r3-business-brain-two-ai-test-reel|R3 Business Brain two AI test reel]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[r3-business-brain-two-ai-test-reel|R3 Business Brain two AI test reel]]

# R3 Business Brain two AI test reel scripts

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/projects/r3-business-brain-two-ai-test-reel/scripts")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/projects/r3-business-brain-two-ai-test-reel")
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
