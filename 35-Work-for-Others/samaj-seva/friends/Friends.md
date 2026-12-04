---
id: 7ac1e75e-b2de-4b70-be19-d03cb20ee21d
title: "Samaj Seva — Friends"
type: index
summary: "Free work for friends: one folder per friend with notes about what I did for them."
status: active
created: "2026-12-04"
updated: "2026-12-04"
visibility: private
---
Up: [[35-Work-for-Others/samaj-seva/Samaj Seva|Samaj Seva]]

# Samaj Seva — Friends

Free work I do for friends. **One folder per friend** (`friends/<full-name>/`), with a main note named after the friend and one note per job.

## Friends
- [[35-Work-for-Others/samaj-seva/friends/rumit-dihora/Rumit Dihora|Rumit Dihora]]: portfolio website (2026-11-30, not published yet)

## Everything in the friends folders (automatic)
```base
filters:
  and:
    - file.inFolder("35-Work-for-Others/samaj-seva/friends")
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
