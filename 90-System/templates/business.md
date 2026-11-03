---
id: 
title: "{{title}}"
type: business
summary: ""
relationship: own
business_owner: ""
my_role: ""
stage: idea
website: ""
monthly_revenue: ""
next_step: ""
area: ""
status: active
created: "{{date:YYYY-MM-DD}}"
updated: "{{date:YYYY-MM-DD}}"
visibility: private
---
Up: [[30-Businesses/Businesses|Businesses]]

# {{title}}

What this business is, who owns it, what Parth does in it, where its files live outside the vault.
Live state: `<Business> hot.md` · Plans/tasks: 40-Planning (area: same as `area` above)

## Founders / owner
| Person | Role | Basis |
|---|---|---|

## Folders (add only when they have content)
| Folder | Holds |
|---|---|
| context | who/what/rules (brand, offers, people) |
| evidence | data, reports, source copies |
| strategy | plans, backlogs |
| execution | what was made/done, toolkits |

## Open tasks
```base
filters:
  and:
    - file.inFolder("40-Planning/tasks")
    - 'area == "CHANGE-ME"'
    - 'state != "done"'
    - 'state != "canceled"'
views:
  - type: table
    name: Tasks
    order:
      - file.name
      - state
      - due
      - summary
```
