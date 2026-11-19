---
id: 
title: "{{title}}"
type: pattern
summary: ""
kind: ""
pattern_state: candidate
first_seen: "{{date:YYYY-MM-DD}}"
source: ""
area: me
status: active
created: "{{date:YYYY-MM-DD}}"
updated: "{{date:YYYY-MM-DD}}"
visibility: private
---
Up: [[KIND-PAGE]]

# {{title}}

## What happens
- **Trigger:**
- **What I feel / do:**

## The story I tell myself

## What it costs me

## What I get from it (payoff)

## Where it comes from (root)

## New action instead

## Log
<!-- The AI adds one line each time it runs, newest at the bottom:
     - YYYY-MM-DD · the moment (what happened) · caught it: yes/no · new action: … → link to that journal entry -->

## Times it ran
```base
filters:
  and:
    - file.inFolder("10-Me/journal")
    - 'type == "journal"'
    - 'patterns.contains("SLUG")'
views:
  - type: table
    name: Times it ran
    order:
      - file.name
      - summary
    sort:
      - property: file.name
        direction: DESC
```
