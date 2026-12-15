---
id: 94fab199-38f5-5cc1-83e4-6c164ed883ba
title: System
type: index
summary: "System folder: rules, schema, templates, views, imports, tools."
status: active
created: 2026-10-13
updated: 2026-11-19
visibility: private
---
Up: [[MAP|Map]]

# System

- [[90-System/how-to-add-data|How to add data]] — **start here**: where every kind of data goes, names, allowed values
- [[90-System/operating-rules|Operating rules]] — the full contract (AGENTS.md is the short version)
- [[mistakes|Don't repeat these mistakes]] — what went wrong before and what stops it now; read before restructuring anything
- [[90-System/schema|Schema]] — properties per record type
- [[90-System/module-registry|Module registry]] — active / paused modules
- Templates: `90-System/templates/` (business, business-note, hot, folder-note, idea, person, goal, task, project, decision, weekly-review, monthly-review, journal, journal-period, course, pattern, learning, mentor-session, method, inbox, source)
- Views (Obsidian Bases tables used on [[HOME|Home]]): `90-System/views/` — Today, Backlog, Waiting, Review, Active Projects, Businesses, Ideas, [[90-System/views/All Notes.base|All Notes]]
- Imports: [[90-System/imports/import-manifest|import manifest]] · [[90-System/imports/unresolved-identity|unresolved identity register]]
- Tools: `90-System/tools/add.py` — `kinds` / `new` / `fill` (add any note the right way) · `brain.py` — `check` (read-only validation) · `modules.py` — `status` (one thing, one folder: shows every client, friend and project folder and finds scattered notes) · `people.py` — `status` / `refresh` (people data from Mehul's brain, sources in `90-System/people-sources.csv`) · `patterns.py` — `report` / `status` (counts how often each racket, story and excuse ran, from the journal → `10-Me/patterns/Pattern report.md`)
- AI skills: real files in `.claude/skills/` (Claude Code). `.agents/skills/` (Codex) is a Windows junction to the same folder, so there is one copy. List and how-to: [[50-How-To/ai-skills|AI skills]]. Registry: `90-System/skills-registry.csv`. Tool: `90-System/tools/skills.py` (status · copy · record · list). The old Codex copy is archived in `99-Archive/skills/codex-copy-2026-10-20/`.
