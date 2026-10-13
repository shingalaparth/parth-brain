---
id: d0b1656b-b13d-5881-adcf-1ab6cedd6831
title: Operating rules
type: rules
status: active
created: 2026-10-13
updated: 2026-10-13
visibility: private
---
Up: [[90-System/index|index]]

# Operating rules

Chain for every topic: **context → evidence → interpretation → decision → execution → learning.**

## Ownership
- `01-Parth` = facts about Parth only. `02-Planning` owns all task/project/goal status. `03-Work/<company>/` = one folder per company/brand/client; the folder's `index.md` says `relationship` (work-for | own | client) and `business_owner`. Mentor input = `04-Learning/mentors/`.
- Every active folder has an `index.md`. Large business modules also get `hot.md` + context/evidence/strategy/execution.
- No empty placeholder folders; create a module when it has content and register it in the module registry.

## Records
- Every durable note: `id` (UUID, never changes on rename/move), `title`, `type`, `status` (active|stale|archived), `created`, `updated`, `visibility` (private|shareable); a one-line purpose and an `Up:` link.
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
