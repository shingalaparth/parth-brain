---
id: 
title: "{{title}}"
type: index
summary: ""
status: active
created: "{{date:YYYY-MM-DD}}"
updated: "{{date:YYYY-MM-DD}}"
visibility: private
---
Up: 

# {{title}}

```base
filters:
  and:
    - file.inFolder("FOLDER-PATH")
    - 'type != "index"'
views:
  - type: table
    name: In this folder
    order:
      - title
      - summary
      - updated
    sort:
      - property: updated
        direction: DESC
```
