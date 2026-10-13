---
id: a71ce5a8-31e5-5bfa-a114-ba62e01019d5
title: Work
type: index
status: active
created: 2026-10-13
updated: 2026-10-13
visibility: private
---
Up: [[index|index]]

# Work

**One folder per company / brand / client, directly here.** Whose business it is lives inside the folder's `index.md` (`relationship`), not in the folder path.

| Folder | Company | Relationship | State |
|---|---|---|---|
| [[03-Work/diorin/index\|diorin]] | Diorin (diorin.com) — owned by Mehul Kalathiya | work-for (Parth works for this brand) | active |

**Relationship values:** `work-for` = someone else's business Parth works in · `own` = Parth's own business · `client` = a paid job for a client.

## Adding a new company (e.g. mlabs, HiveBundles, your own brand, a client)
1. Make `03-Work/<company>/` (lowercase, dashes) with `index.md` + `hot.md` from [[90-System/templates/work-module|the work-module template]]; set `relationship`.
2. Big company → add `context/ evidence/ strategy/ execution/` (like Diorin). Small one → just a few notes, add folders only when they have content.
3. Add a row to the table above and to [[90-System/module-registry|the module registry]].
4. Plans and to-dos go in [[02-Planning/projects/index|Projects]] / [[02-Planning/tasks/index|Tasks]] with `area: <company>` — never inside the company folder.
5. Stopped working with it → registry `paused`, its tasks `canceled`/`blocked`. Finished for good → move the folder to `99-Archive/`.
