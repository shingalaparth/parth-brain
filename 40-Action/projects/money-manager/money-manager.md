---
id: a8d1c783-a28e-4ef4-84f8-784a8d09db44
title: "Money Manager app"
type: project
summary: "My private Money Manager web app: setup on my PC, redesign, modify balance and the sync fix."
state: verify
owner: Parth Shingala
area: me
completion: "The sync fix is live and I have checked the app on my phone."
match: "money-manager"
up: "[[Projects|Projects]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[Projects|Projects]]

# Money Manager app

**Done when:** The sync fix is live and I have checked the app on my phone. *(written by the AI from the notes on 2026-12-15; change it if it is wrong)*

## Where it stands
- **Code:** `E:\web-site\Money Manager`.
- **Start here:** [[web-app-money-manager-on-my-pc|how it is set up and started]].
- **Open (2026-12-01):** my phone check, and the sync fix was not live because Vercel refused the deploy.
- **Privacy:** real money data never goes in the brain ([[2026-11-24-money-data-stays-private|rule]]).

## Everything in this project
All its notes are in this folder: decisions, execution, scripts, tasks, evidence.
```base
filters:
  and:
    - file.inFolder("40-Action/projects/money-manager")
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

## Linked from
<!-- links.py: notes that link here, kept by `python 90-System/tools/links.py fix`; do not edit by hand -->
- [[2026-12-15-one-thing-one-folder-in-the-whole-brain|One thing one folder in the whole brain]]
<!-- /links.py -->
