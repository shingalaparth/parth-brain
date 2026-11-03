---
id: b0903923-c921-41e9-a407-85f401771924
title: People
type: index
summary: One note per important person in Parth's life and work — partners, friends, mentors — with Parth's own notes plus data refreshed from Mehul's brain.
status: active
created: 2026-11-03
updated: 2026-11-03
visibility: private
---
Up: [[MAP|Map]]

# People

```base
filters:
  and:
    - file.inFolder("15-People")
    - 'type != "index"'
views:
  - type: table
    name: In this folder
    order:
      - title
      - relationship
      - summary
```

## How a person note works
- **Top part ("My notes"):** you write it. Nothing ever overwrites it.
- **Bottom part ("From Mehul's brain"):** copied from Mehul's brain and kept fresh. After you pull Mehul's brain from GitHub, say "refresh people" or run `python 90-System/tools/people.py refresh`.
- **Stale check:** `brain.py check` warns when Mehul's file has changed and a refresh is due.
- **Adding a person:** `python 90-System/tools/add.py new person "Full Name"` (or copy [[90-System/templates/person|the person template]]). To also copy what Mehul's brain says about them, add a row to `90-System/people-sources.csv`.
