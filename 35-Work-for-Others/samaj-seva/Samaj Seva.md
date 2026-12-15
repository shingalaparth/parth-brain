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
updated: "2026-12-14"
visibility: private
---
Up: [[35-Work-for-Others/Work for Others|Work for Others]]

# Samaj Seva

**Free work I do for friends, their families and others** (owner-confirmed 2026-12-04). Nobody pays for it. It sits in Work for Others because it is work for other people, not my own business.

## How it is organised (owner-confirmed 2026-12-15)
- **One folder per person:** `friends/<full-name>/` (later `family/<full-name>/`, `community/<name>/`). Everything I do for them is inside, like a module: each job is a project in their `projects/`, with its decisions and tasks. See [[35-Work-for-Others/samaj-seva/friends/Friends|Friends]].
- The pages [[Samaj Seva projects|projects]] and [[Samaj Seva decisions|decisions]] list every job and decision of every person automatically.
- *Until 2026-12-15* the jobs and decisions sat in Samaj Seva's own folders, apart from the person. They were moved whole, nothing was cut ([[2026-12-15-one-thing-one-folder-in-the-whole-brain|decision]]).

## What goes here
- A website, app, design, tech fix or any other job done **free** for a friend, a friend's family, relatives or the community.
- One job = one project in that person's folder; it shows in the table below.
- The person I helped gets a note in `15-People/`.
- Code stays outside the brain (websites in `E:\web-site\`, cloned repos in `E:\It-Project\`); the note says where.
- Paid jobs do **not** go here: they go in [[35-Work-for-Others/clients/Clients|Clients]].

## How to add
- New person: `python 90-System/tools/add.py new friend "Full Name"` (`--group family` or `community` for others)
- New job: `python 90-System/tools/add.py new project "Name of the job" --area <full-name> --summary "..."`
- A task or decision for that job: `python 90-System/tools/add.py new task "..." --project <job>`
- Or just tell the AI: "add this to Samaj Seva: …"

## Jobs
```base
filters:
  and:
    - 'type == "project"'
    - file.inFolder("35-Work-for-Others/samaj-seva")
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
    - 'type == "task"'
    - file.inFolder("35-Work-for-Others/samaj-seva")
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
