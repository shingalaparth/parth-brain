---
id: 5c67da76-7260-48d5-9a97-c696ef7963ab
title: "Samaj Seva"
type: business
summary: "Free work Parth does for friends, their families and the community: websites, tech help and similar, unpaid."
relationship: work-for
business_owner: "Friends, their families and the community"
my_role: "Free help (seva)"
stage: building
website: ""
monthly_revenue: ""
next_step: "Rumit portfolio: get his videos and his OK on the content, then publish."
area: samaj-seva
status: active
created: "2026-12-04"
updated: "2026-12-04"
visibility: private
---
Up: [[35-Work-for-Others/Work for Others|Work for Others]]

# Samaj Seva

**Free work I do for friends, their families and others** (owner-confirmed 2026-12-04). Nobody pays for it. It sits in Work for Others because it is work for other people, not my own business.

## How it is organised (owner-confirmed 2026-12-04)
- `friends/<full-name>/` — one folder per friend: a main note named after them (`Rumit Dihora.md`) plus one note per job. See [[35-Work-for-Others/samaj-seva/friends/Friends|Friends]].
- Later groups follow the same pattern when needed: `family/<full-name>/`, `community/<name>/`.
- **Never move or cut existing notes to fill these folders.** Add a new note here that sums up the job and links to the original project and person notes.

## What goes here
- A website, app, design, tech fix or any other job done **free** for a friend, a friend's family, relatives or the community.
- One job = one project in `40-Action/projects` with `area: samaj-seva` (it then shows in the table below). Small jobs can be a single note in `execution/`.
- The person I helped gets a note in `15-People/`.
- Code stays outside the brain (websites in `E:\web-site\`, cloned repos in `E:\It-Project\`); the note says where.
- Paid jobs do **not** go here: they go in [[35-Work-for-Others/clients/Clients|Clients]].

## How to add
- New job: `python 90-System/tools/add.py new project "Name of the job" --area samaj-seva --summary "..."`
- A task for a job: `python 90-System/tools/add.py new task "..." --area samaj-seva`
- A small finished job: `python 90-System/tools/add.py new note "..." --business samaj-seva --section execution`
- Or just tell the AI: "add this to Samaj Seva: …"

## Jobs
```base
filters:
  and:
    - file.inFolder("40-Action/projects")
    - 'area == "samaj-seva"'
views:
  - type: table
    name: Jobs
    order:
      - file.name
      - state
      - summary
```

## Open tasks
```base
filters:
  and:
    - file.inFolder("40-Action/tasks")
    - 'area == "samaj-seva"'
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
