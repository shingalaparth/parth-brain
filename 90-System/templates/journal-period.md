---
id: 
title: "{{title}}"
type: journal-period
period: "{{period}}"
unit: "{{unit}}"
summary: ""
status: active
created: "{{date:YYYY-MM-DD}}"
updated: "{{date:YYYY-MM-DD}}"
visibility: private
---
Up: 

# {{title}}

## Summary
<!-- written at the end of the {{unit}}: main themes, biggest wins, biggest problems, average mood and energy, what to change -->
Not written yet.

## {{list_heading}}
```base
filters:
  and:
    - file.inFolder("FOLDER-PATH")
    - 'type == "{{list_type}}"'
    - 'period != "{{period}}"'
views:
  - type: table
    name: {{list_heading}}
    order:
      - file.name
      - mood
      - energy
      - summary
    sort:
      - property: file.name
        direction: ASC
```
