---
id: 69535be4-469c-4f92-9bfa-5b457e9f0737
title: "R3 Business Brain two AI test reel decisions"
type: index
summary: "R3 Business Brain two AI test reel decisions: every note in 30-Ventures/mlabs-growth/projects/r3-business-brain-two-ai-test-reel/decisions, listed automatically."
up: "[[r3-business-brain-two-ai-test-reel|R3 Business Brain two AI test reel]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[r3-business-brain-two-ai-test-reel|R3 Business Brain two AI test reel]]

# R3 Business Brain two AI test reel decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("30-Ventures/mlabs-growth/projects/r3-business-brain-two-ai-test-reel/decisions")
        - and:
            - file.inFolder("30-Ventures/mlabs-growth/projects/r3-business-brain-two-ai-test-reel")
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
