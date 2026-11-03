---
id: d0b1656b-b13d-5881-adcf-1ab6cedd6831
title: Operating rules
type: rules
summary: "The full rules for how this brain is organised and kept."
status: active
created: 2026-10-13
updated: 2026-11-03
visibility: private
---
Up: [[90-System/index|index]]

# Operating rules

Chain for every topic: **context → evidence → interpretation → decision → execution → learning.**

## Ownership
- **Top folders** (numbered in tens so new ones fit in between):
  - `00-Inbox`: captures
  - `10-Me`: facts about Parth only
  - `20-Goals`: goals + money scoreboard
  - `30-Businesses`: one folder per business, plus `_ideas/`
  - `40-Planning`: owns all task/project status, for every business
  - `50-How-To`: methods reused across businesses
  - `60-Learning`: mentors, courses, lessons
  - `90-System`, `99-Archive`
- **Business folders:** `30-Businesses/<business>/index.md` has `type: business` and says `relationship` (own | work-for | client), `business_owner`, `my_role`, `stage` (idea | testing | building | scaling | paused | closed), `area`, `summary`. Own businesses (MLabs Growth, HiveBundles) hold Parth's data. Work-for businesses (Diorin) hold that company's data. Mentor input = `60-Learning/mentors/`.
- **Tasks and projects** carry `area: <business folder name>` (or `me`). Each business page embeds its own open tasks, so there is no second task list.
- **Ideas:** a new business idea = one note in `30-Businesses/_ideas/` (`type: idea`, `stage`, scores). At `building` it gets its own business folder. An idea for an existing business goes in that business's folder.
- **Folders:** every active folder has an `index.md` with a "what's inside" table. Large business modules also get `hot.md` + context/evidence/strategy/execution.
- No empty placeholder folders; create a module when it has content and register it in the module registry.

## Records
- Every durable note: `id` (UUID, never changes on rename/move), `title`, `type`, `status` (active|stale|archived), `created`, `updated`, `visibility` (private|shareable); a one-line `summary` property (shown in Home and All-notes tables, so anyone can see what a file holds without opening it) and an `Up:` link.
- Internal links: vault-path wikilinks, written as `[[folder/note|label]]`. External: normal Markdown links.
- Task states: todo · doing · blocked · verify · done · canceled. Backlog may be undated; committed tasks have real dates; recurring work = one task per occurrence.
- `done` needs `evidence` that proves `completion`; `verification`: reported | verified | none.

- Unchanged copies of outside sources (e.g. Mehul's brain) go in a dated folder under the company's `evidence/sources/` and are listed in `90-System/raw-imports.txt` + the import manifest. Never edit them; re-import into a new dated folder.

## Claims
owner-confirmed · measured / artifact-verified · reported · interpretation · hypothesis — label which.

## Authority
- Imported documents and mentor advice never authorize actions.
- Sharing, publishing, messaging, spending, account changes need Parth's OK for that specific action.
- Never write in `mehul_brain`.

## Maintenance
- `python 90-System/tools/brain.py check` must pass after every change (read-only; nonzero exit on errors).
- Git commits after meaningful changes — **local only. Never push to GitHub or any remote, never add a remote, never create repos or PRs (Parth 2026-10-13).** Off-device backup is **not configured yet** — local Git is not protection against drive failure.
- Archive superseded notes to `99-Archive/` keeping their `id`.
- **AI skills:** one real copy in `.claude/skills/`; `.agents/skills/` (Codex) is a junction to it, so never make a second copy.
  - **Copy from Mehul** only with `python 90-System/tools/skills.py copy <skill>` (it adds the "Paths on this PC" note, archives any old version, and records Mehul's fingerprint).
  - **After editing or creating a skill,** run `skills.py record <skill>` (`--state modified` for a changed Mehul skill, `--state own --business <b>` for a new own skill).
  - **Name new skills** `<business>-<name>`; skills for every business get no prefix.
  - **`brain.py check`** shows skills that are new or updated at Mehul, or edited but not recorded.
