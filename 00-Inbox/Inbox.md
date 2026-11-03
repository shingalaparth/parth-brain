---
id: 0f671392-346f-59ae-b870-cddeb89faf53
title: Inbox
type: index
summary: "Drop zone for quick thoughts and captures; sort them into the right folder every week."
status: active
created: 2026-10-13
updated: 2026-10-13
visibility: private
---
Up: [[MAP|Map]]

# Inbox

Drop quick captures here (one note each, or a line in today's daily note). Triage daily: move into a task, project, learning or source note, or archive.

## Everything in this folder (automatic)
```base
filters:
  and:
    - file.inFolder("00-Inbox")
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
