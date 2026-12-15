---
id: 31caeb77-ee6e-4f34-9567-98e5c958b01b
title: "Mangalsutra listings"
type: project
summary: "Listing new mangalsutras on Diorin, Sanskruti by Diorin and other platforms: batch records, platform facts and the price and stock decisions."
state: doing
owner: Parth Shingala
area: diorin
completion: "Every new mangalsutra is listed on the stores and platforms Parth chose."
match: "listing, sanskruti-by-diorin-copy"
up: "[[Diorin projects|Diorin projects]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[Diorin projects|Diorin projects]]

# Mangalsutra listings

**Done when:** Every new mangalsutra is listed on the stores and platforms Parth chose. *(written by the AI from the notes on 2026-12-15; change it if it is wrong)*

## Where it stands
- **Batch 118-124 (2026-12-14):** created on diorin.com as drafts; someone set them Active on 2026-12-15.
- **Sanskruti copy of 107-124:** files ready on 2026-12-15, not created yet.
- **How to do it:** skill `diorin-listing`.

## Everything in this project
All its notes are in this folder: decisions, execution, scripts, tasks, evidence.
```base
filters:
  and:
    - file.inFolder("35-Work-for-Others/diorin/projects/mangalsutra-listings")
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
