---
id: d0b1656b-b13d-5881-adcf-1ab6cedd6831
title: Operating rules
type: rules
summary: "The full rules for how this brain is organised and kept."
status: active
created: 2026-10-13
updated: 2026-12-14
visibility: private
---
Up: [[90-System/System|System]]

# Operating rules

Chain for every topic: **context → evidence → interpretation → decision → execution → learning.**

**Where each kind of data goes, how to name it, allowed values:** [[90-System/how-to-add-data|How to add data]] (the one guide). This note holds the rules behind it.

## Ownership
- **Top folders** (numbered in tens so new ones fit in between):
  - `00-Inbox`: captures
  - `10-Me`: facts about Parth only
  - `15-People`: one note per person; Parth's own part on top, and blocks copied from Mehul's brain below, refreshed by `people.py refresh` and never hand-edited
  - `20-Goals`: goals + money scoreboard
  - `30-Ventures`: Parth's own ventures (`relationship: own`), one folder each, plus `_ideas/`
  - `35-Work-for-Others`: other people's businesses Parth works for (`work-for`, e.g. Diorin), one folder each; `clients/` inside it holds only Parth's own personal freelance clients (`client`, e.g. Trivara). A client of one of his ventures has its own folder inside that venture: `30-Ventures/<venture>/clients/<client>/` (e.g. Pardewale in MLabs Growth, Parth 2026-12-15)
  - `40-Action`: personal and all-business tasks, projects and decisions (`area: me` or `all`), the reviews, the daily activity log (`activity/`), and the lists that show every task, project and decision in the brain. A business's own tasks, projects and decisions live in that business's folder (Parth 2026-12-14). The daily record of Parth's own day is the journal in `10-Me/journal/`
  - `50-How-To`: methods reused across businesses
  - `60-Learning`: `lessons/` (one note per lesson) and `mentors/<name>/` (sessions)
  - `90-System`, `99-Archive`
- **Folder notes:** each folder's main note is named after it, so the graph and search show real names (`MLabs Growth.md`, `Diorin context.md`, `Tasks.md`). Root: `HOME.md` (dashboard), `MAP.md` (folder map), `HOT.md` (what is live). A business's live note is `<Business> hot.md`.
- **Business folders:** the folder note `30-Ventures/<business>/<Business>.md` (own) or `35-Work-for-Others/<business>/<Business>.md` (work-for) or `30-Ventures/<venture>/clients/<client>/<Client>.md` (client of a venture) or `35-Work-for-Others/clients/<client>/<Client>.md` (Parth's own client) has `type: business` and says `relationship` (own | work-for | client), `business_owner`, `my_role`, `stage` (idea | testing | building | scaling | paused | closed), `area`, `summary`. Own ventures (MLabs Growth, HiveBundles, Techyy Trio, MenuMeets) hold Parth's data. Client folders (Pardewale, Trivara) hold everything about that client and have the same parts as a business. Work-for businesses (Diorin) hold that company's data. Mentor input = `60-Learning/mentors/`.
- **Tasks, projects and decisions** carry `area: <business folder name>` (or `me` / `all`) and live in that business's `tasks/`, `projects/`, `decisions/` (or in `40-Action/` for `me` / `all`). Each business page embeds its own; `40-Action` lists them all. One note per task, so there is no second task list.
- **Ideas:** a new business idea = one note in `30-Ventures/_ideas/` (`type: idea`, `stage`, scores). At `building` it gets its own business folder. An idea for an existing business goes in that business's folder.
- **Folders:** every active folder has a folder note whose table lists its notes automatically (no hand-kept lists). Every note has an `Up:` link to its folder note; that is what connects it. Business modules also get `<Business> hot.md` and these fixed sections, each made on first use: context/strategy/scripts/execution/evidence/tasks/projects/decisions (folder notes `<Business> context.md` etc.). All of a business's work stays inside its folder; connected notes link to each other both ways (Parth 2026-12-14).
- **One thing, one folder (Parth 2026-12-15):** every client, every person helped for free and every named project is a module: its own folder with the same parts as a business, and everything about it inside. `<home>/projects/<project>/<project>.md` is a project's own note; its `match` property lists the words that mean "this is about it". Full rule: `CLAUDE.md`.
- No empty placeholder folders; create a module when it has content and register it in the module registry.

## Records
- Every durable note: `id` (UUID, never changes on rename/move), `title`, `type`, `status` (active|stale|archived), `created`, `updated`, `visibility` (private|shareable); a one-line `summary` property (shown in Home and All-notes tables, so anyone can see what a file holds without opening it) and an `Up:` link.
- Internal links: **plain note name** wikilinks, `[[Diorin]]` or `[[Diorin|label]]`; use the full path `[[folder/note|label]]` only when two notes share a name (`brain.py check` warns on ambiguous names). Older notes keep their path links; no mass rewrite. External: normal Markdown links.
- Every note also has an `up` property (the same link as the `Up:` line) and is linked from its hub (its folder note lists it automatically), so it is never an orphan. `add.py` writes both.
- Task states: todo · doing · blocked · verify · done · canceled. Backlog may be undated; committed tasks have real dates; recurring work = one task per occurrence.
- `done` needs `evidence` that proves `completion`; `verification`: reported | verified | none.

- Unchanged copies of outside sources (e.g. Mehul's brain) go in a dated folder under the company's `evidence/sources/` and are listed in `90-System/raw-imports.txt` + the import manifest. Never edit them; re-import into a new dated folder.

## How I work (Parth 2026-12-04, owner-confirmed)
- **Fix the rule, not just the output:** when a process fails, update the instruction in the same turn.
- **Don't repeat the same mistake (2026-12-15):** fix it everywhere in the brain, add a check if one can catch it, and add it to [[mistakes|Don't repeat these mistakes]].
- **Save without asking** into the right note in the same turn; end with one line saying where.
- **Live numbers = dated snapshots**; save permanent IDs and links, not expiring ones.
- **Newer statements override older ones;** keep a conflict as a dated note, never overwrite silently.
- **Skip account-looking values** (account, card, IFSC, UPI numbers and references). Amounts and totals are kept as summaries under the money rule.
- **Never delete:** move to `99-Archive/`. **Nothing new in the root.**
- **Tasks stay in the vault** (each business's `tasks/`, personal ones in `40-Action/tasks`); not in Notion (decided 2026-12-04; homes changed 2026-12-14).
- **Save every activity (Parth 2026-12-14):** every turn with an AI in the brain is saved in its place and logged with `add.py log` in `40-Action/activity/YYYY-MM-DD.md`. Unsure whether or where to save: ask Parth. **Git stays manual** (decided 2026-12-04).

## Claims
owner-confirmed · measured / artifact-verified · reported · interpretation · hypothesis — label which.

## Learn, use, link (Parth 2026-11-27)
- A learning note lists its reusable pieces under `## Parts you can use` (`P1`, `P2`, …; never renumbered).
- Before work for any business: `python 90-System/tools/learning.py status --business <b>`, then use the parts that fit.
- After a real use: `learning.py use …` writes the business log (`<Business> learning used.md`, `type: context`), the learning note's `## Where I used it` and the work note's `## Learning used`. Don't add these rows by hand; only the log's Result cell is filled by hand.
- `brain.py check` fails if the links don't match. Suggestions and examples are not uses.

## Authority
- Imported documents and mentor advice never authorize actions.
- Sharing, publishing, messaging, spending, account changes need Parth's OK for that specific action.
- **Money data is private (Parth 2026-11-24, [[40-Action/decisions/2026-11-24-money-data-stays-private|decision]]):** bank statements, Money Manager exports, balances, income, money reports and who owes whom are never shared, sent, published (no Artifact or link), uploaded or made `shareable`. Raw files and full reports stay outside the brain in `D:\App data\Money\`; the brain keeps only summaries (no account, card, IFSC or UPI numbers, no references and no transaction lists; amounts and totals are fine). Parth sends any money message himself.
- **No real business data in public content (Parth 2026-12-15, [[2026-12-15-no-real-business-data-in-public-videos-or-scripts-blur-numbe|decision]]):** public scripts and videos carry no real spend, sales, ad results, account IDs or client and contact names; screens are blurred, cropped or cut and the render is checked. Full text in `CLAUDE.md`.
- Never write in `mehul_brain`.

## Maintenance
- `python 90-System/tools/links.py fix`, then `python 90-System/tools/brain.py check`, after every change; the check must pass (read-only; nonzero exit on errors). It fails when a link goes only one way or a business's task, project or decision sits outside its folder, or a note about a client, friend or project sits outside that folder (`modules.py`).
- **Git: no commits unless Parth asks in that request (Parth 2026-11-03). Backup: private GitHub repo `shingalaparth/parth-brain` (remote `origin`, branch `master`; published on Parth's request 2026-11-03). Push to it only when Parth asks; never make it public, never add other remotes, never push Mehul's brain.** Off-device backup = that private repo, up to date only as of the last push.
- Archive finished or dropped notes to `99-Archive/` (same path) keeping their `id`. Before changing a script, plan, fact, offer or decision, copy the old version there with the date in its name and link it from the live note as `Older version` (Parth 2026-12-14).
- **People data from Mehul's brain:** copy only through `90-System/people-sources.csv` + `python 90-System/tools/people.py refresh`, after each pull. Never copy from Mehul's `04-Me/` (he stopped sharing it on 2026-10-09). `brain.py check` flags blocks that are out of date.
- **AI skills:** one real copy in `.claude/skills/`; `.agents/skills/` (Codex) is a junction to it, so never make a second copy.
  - **Copy from Mehul** only with `python 90-System/tools/skills.py copy <skill>` (it adds the "Paths on this PC" note, archives any old version, and records Mehul's fingerprint).
  - **After editing or creating a skill,** run `skills.py record <skill>` (`--state modified` for a changed Mehul skill, `--state own --business <b>` for a new own skill).
  - **Name new skills** `<business>-<name>`; skills for every business get no prefix.
  - **`brain.py check`** shows skills that are new or updated at Mehul, or edited but not recorded.
