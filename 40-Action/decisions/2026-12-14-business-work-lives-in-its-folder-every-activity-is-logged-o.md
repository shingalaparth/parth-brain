---
id: 0828d508-ca91-491a-9f8c-e38c711933aa
title: "Business work lives in its folder, every activity is logged, old versions are archived"
type: decision
summary: "Parth 2026-12-14: all of a venture's work lives in its folder (fixed sections), links go both ways, every activity in the brain is saved and logged, unsure means ask, old versions go to 99-Archive."
area: all
reason: "Venture work was spread over 40-Action and a skill folder, links went one way, and not every talk in the brain was saved."
sources: []
approved_by: Parth Shingala
effective: "2026-12-14"
up: "[[Decisions|Decisions]]"
status: active
created: "2026-12-14"
updated: "2026-12-14"
visibility: private
---
Up: [[Decisions|Decisions]]

# Business work lives in its folder, every activity is logged, old versions are archived

## Decision
Owner-confirmed 2026-12-14 ("Whatever you have said is perfectly correct … Do it"). These are hard rules in [[CLAUDE]] (and `AGENTS.md`), the guide [[how-to-add-data|How to add data]] and [[operating-rules|Operating rules]]:

1. **Everything for a venture lives in its folder**: talks, creatives, scripts, research, tasks, projects, decisions. Work-for businesses (Diorin, Samaj Seva) and clients follow the same layout.
2. **Fixed sections only:** context, strategy, scripts, execution, evidence, tasks, projects, decisions (+ home, hot and learning-used notes). No new folder without Parth's OK.
3. **Links go both ways.** `links.py fix` adds a "Linked from" list; `brain.py check` fails while a link goes one way.
4. **Not sure where something goes, or whether to save it: ask Parth.**
5. **Save every activity:** each talk with an AI is saved in its place and logged in [[Activity log]] (`add.py log`).
6. **Archive, never delete:** before a script, plan, fact, offer or decision changes, its old version is copied to `99-Archive/` (same path, dated name) and linked as "Older version".

Parth's answers to the four open questions (he accepted the defaults): tasks and decisions move into each business (40-Action keeps only `me`/`all` and lists everything); Diorin and clients get the same structure; archive only when something is replaced; one local git restore point before moving (commit `e281006`, not pushed).

## Rules that contradicted this, and how each was solved
| Old rule | Where | Now |
|---|---|---|
| "One task system: `40-Action/tasks/`" | CLAUDE.md, AGENTS.md | One note per task in its home; `Tasks.md` lists every task in the brain, so there is still one task system |
| "`40-Action` owns all task, project and decision status, for every business" | operating rules, MAP, Action, Ventures, HOME, HOW TO USE | `40-Action` holds `me`/`all` items, reviews, the activity log and the lists of everything |
| Samaj Seva: "the job's project note stays in `40-Action/projects`" and "never move or cut existing notes" | Samaj Seva page, AI memory | The newer rule wins: jobs live in `samaj-seva/projects/`. They were **moved with their ids, not cut**; the friend notes still link to them |
| Skills: "tasks into `40-Action/tasks/`", "decisions … in `strategy/`" | 7 skills + `skills.py` | Into the business's own `tasks/`, `projects/`, `decisions/` |
| MLabs scripts kept inside the video skill folder | `mlabs-motion-edit` skill | Scripts live in [[MLabs Growth scripts]]; the skill keeps only code and a pointer |
| "Something finished or replaced → move it to 99-Archive" | guide | Finished or dropped: move whole. Changed: archive the old version first, then edit |
| `AGENTS.md` (Codex) was missing the 2026-12-11 decision rule | AGENTS.md | Copied from CLAUDE.md again, identical |
| Graph colour groups still used the old `30-Businesses/` paths | Obsidian graph settings | Paths fixed to `30-Ventures/` and `35-Work-for-Others/` |

## What was moved (2026-12-14, verified by `brain.py check`)
- 46 notes from `40-Action`: MLabs 3 tasks, 1 project, 7 decisions → [[MLabs Growth tasks]], [[MLabs Growth projects]], [[MLabs Growth decisions]]; Diorin 16 tasks, 1 project, 16 decisions → [[Diorin tasks]], [[Diorin projects]], [[Diorin decisions]]; Samaj Seva 1 project, 1 decision → [[Samaj Seva projects]], [[Samaj Seva decisions]].
- MLabs: [[motion-edits|motion edits]] and the R1 edit record → [[MLabs Growth execution]]; brain demo ad scripts and 10 motion-edit scripts (from the skill) → [[MLabs Growth scripts]].
- Every path link to a moved note was rewritten (36 files). Ids unchanged.

## Why
Parth wants one proper system: open a venture and find all of its work there, click between connected notes in both directions, and have every activity saved so nothing said in the brain is lost.

## Check later
At the next weekly review: are new tasks, scripts and decisions landing in the business folders, does the activity log have a line for every session, and is `brain.py check` at 0 errors?
