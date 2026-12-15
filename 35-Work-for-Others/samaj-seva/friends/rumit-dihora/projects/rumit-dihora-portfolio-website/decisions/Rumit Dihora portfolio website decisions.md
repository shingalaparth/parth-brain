---
id: f7b799e8-24a6-4a1f-8c04-4222c7fc192d
title: "Rumit Dihora portfolio website decisions"
type: index
summary: "Rumit Dihora portfolio website decisions: every note in 35-Work-for-Others/samaj-seva/friends/rumit-dihora/projects/rumit-dihora-portfolio-website/decisions, listed automatically."
up: "[[rumit-dihora-portfolio-website|Rumit Dihora portfolio website]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[rumit-dihora-portfolio-website|Rumit Dihora portfolio website]]

# Rumit Dihora portfolio website decisions

```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/samaj-seva/friends/rumit-dihora/projects/rumit-dihora-portfolio-website/decisions")
        - and:
            - file.inFolder("35-Work-for-Others/samaj-seva/friends/rumit-dihora/projects/rumit-dihora-portfolio-website")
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
