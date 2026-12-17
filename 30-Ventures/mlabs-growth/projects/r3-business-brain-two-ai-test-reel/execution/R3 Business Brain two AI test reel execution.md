---
id: fdc5d2bc-a107-4576-bc55-54097d457046
title: "R3 Business Brain two AI test reel execution"
type: index
summary: "R3 Business Brain two AI test reel execution: every note in 30-Ventures/mlabs-growth/projects/r3-business-brain-two-ai-test-reel/execution, listed automatically."
up: "[[r3-business-brain-two-ai-test-reel|R3 Business Brain two AI test reel]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[r3-business-brain-two-ai-test-reel|R3 Business Brain two AI test reel]]

# R3 Business Brain two AI test reel execution

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/projects/r3-business-brain-two-ai-test-reel/execution")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/projects/r3-business-brain-two-ai-test-reel")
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
