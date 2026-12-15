---
id: 
title: "{{title}}"
type: project
summary: ""
state: doing
owner: Parth Shingala
area: ""
completion: ""
status: active
created: "{{date:YYYY-MM-DD}}"
updated: "{{date:YYYY-MM-DD}}"
visibility: private
---
Up: [[40-Action/projects/Projects|Projects]]

# {{title}}

**Done when:** (same as `completion` above)

## Everything in this project
All its notes are in this folder: decisions, execution, scripts, tasks, evidence.
```base
filters:
  and:
    - file.inFolder("FOLDER-PATH")
    - 'type != "index"'
views:
  - type: table
    name: In this project
    order:
      - title
      - type
      - state
      - summary
      - updated
    sort:
      - property: updated
        direction: DESC
```
