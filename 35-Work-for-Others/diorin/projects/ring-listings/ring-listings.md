---
id: 20073621-8b05-4cd8-b4a6-81abdee8d2f4
title: "Ring listings"
type: project
summary: "Listing Diorin rings R-01 onwards on diorin.com: plan, SKU rule, photos and batch records."
state: doing
owner: Parth Shingala
area: diorin
completion: "Rings R-01 to R-06 are on diorin.com with the right photos, price and stock that Parth confirmed."
match: "ring-listing"
up: "[[Diorin projects|Diorin projects]]"
status: active
created: "2026-12-24"
updated: "2026-12-24"
visibility: private
---
Up: [[Diorin projects|Diorin projects]]

# Ring listings

**Done when:** Rings R-01 to R-06 are on diorin.com with the right photos, price and stock that Parth confirmed. *(written by the AI 2026-12-24; change it if it is wrong)*

## Where it stands
- **2026-12-24:** plan ready, nothing created in the store. Waiting for Parth's answers: [[ring-listing-plan-r-01-to-r-06]].
- **SKU rule:** [[2026-12-24-ring-skus-use-the-r-01-format]].
- **How to list:** skill `diorin-listing` (made for mangalsutras; the script needs a ring mode first).

## Everything in this project
All its notes are in this folder: decisions, execution, scripts, tasks, evidence.
```base
filters:
  and:
    - file.inFolder("35-Work-for-Others/diorin/projects/ring-listings")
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
