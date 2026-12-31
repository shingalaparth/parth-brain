---
id: 55621e1d-0578-4169-bfa3-c004adefb7de
title: How to add data
type: guide
summary: The one guide for adding anything to the brain — where it goes, which template, how to name it, which values are allowed. Humans and AIs follow this.
status: active
created: 2026-11-03
updated: 2026-12-14
visibility: private
---
Up: [[90-System/System|System]]

# How to add data

**This is the only guide.** Every other note points here. If something is not covered, see "A new kind of data" at the end.

## The same 4 steps, every time
1. **Find its place** in the table below. **Search first.** If a note already exists, update it instead of making a second one.
2. **Create it** with the tool: it picks the folder, file name, id, dates, Up link and business tag for you.
   `python 90-System/tools/add.py new <kind> "Title" [--area <business>] [--summary "one line"]`
   Or just tell the AI, for example "add a task for MLabs: …". It uses the same tool.
3. **Fill it in:**
   - **Keep the properties the tool wrote** (`id`, `up`, dates). Fill the body with Edit, or Read the file first and keep its `id:` line. A full overwrite that drops `id` fails `brain.py check` (2026-12-09).
   - **Summary:** write a one-line `summary`.
   - **Claims:** label each claim (see "Allowed values").
   - **Sources:** link where every number came from.
4. **Keep the live notes true, then check:**
   - If what is live changed, update `HOT.md` and the business's `<Business> hot.md`.
   - Update the business's `stage` and `next_step` too.
   - Run `python 90-System/tools/links.py fix` (every link goes both ways), then `python 90-System/tools/brain.py check`. It must say **0 errors**.
   - Log it: `python 90-System/tools/add.py log "what happened → [[note]]"` (every activity, Parth 2026-12-14).

## Where everything goes
| I have… | Kind (`add.py new …`) | Goes to | File name |
|---|---|---|---|
| A quick thought, not sure where it goes | `inbox` | `00-Inbox/` | `2026-11-03-short-title.md` |
| A fact about me (profile, history, how I work) | — edit the existing note | `10-Me/` (`profile`, `professional-history`, `working-preferences`) | — |
| A life area (health, money habits, family) | — new note in `10-Me/`, copied from a template | `10-Me/` | `short-title.md` |
| A person (friend, partner, mentor, client contact) | `person` | `15-People/` | `full-name.md` |
| A goal | `goal` | `20-Goals/` | `short-title.md` |
| A money number (income, savings, net worth) | — add a row | `20-Goals/money-scoreboard.md` | — |
| A new business **I own** (venture) | `business --relationship own --role "…"` | `30-Ventures/<name>/` + `<Name>.md` + `<Name> hot.md` | folder `lowercase-dashes` |
| A business **someone else owns** that I work for | `business --relationship work-for --role "…"` | `35-Work-for-Others/<name>/` + `<Name>.md` + `<Name> hot.md` | folder `lowercase-dashes` |
| A **client or company of one of my ventures** (Pardewale in MLabs Growth; a company served through HiveBundles) | `business --relationship client --of <venture> --role "…"` | `30-Ventures/<venture>/clients/<client>/` + `<Client>.md` + `<Client> hot.md`, with the same sections as a business | folder `lowercase-dashes` |
| My **own personal** freelance client (not through a venture) | `business --relationship client --of me --role "…"` | `35-Work-for-Others/clients/<name>/` + `<Name>.md` + `<Name> hot.md` | folder `lowercase-dashes` |
| A person I help for **free** (friend, family, community) | `friend "Full Name" [--group friends\|family\|community]` | `35-Work-for-Others/samaj-seva/friends/<full-name>/` → shows on [[35-Work-for-Others/samaj-seva/Samaj Seva\|Samaj Seva]] | folder `full-name` |
| A free job for that person (website, tech help) | `project --area <full-name>` | `…/friends/<full-name>/projects/<job>/` | folder `short-title` |
| Facts about a business (brand, offer, customers, team) | `note --business <b> --section context` | `<b's folder>/context/` | `short-title.md` |
| Numbers, reports, checks, research about a business | `note --business <b> --section evidence` | `<b's folder>/evidence/` | `2026-11-03-short-title.md` |
| A plan, backlog, avatar map or content idea for a business | `note --business <b> --section strategy` | `<b's folder>/strategy/` | `short-title.md` |
| An ad, reel or video **script** (one note per script; the project folder's `SCRIPT.md` on D: is only a build copy) | `note --business <b> --section scripts` | `<b's folder>/scripts/` | `short-title.md` |
| What was made or done (a video batch, creatives, a launch, an edit record) | `note --business <b> --section execution` | `<b's folder>/execution/` | `2026-11-03-short-title.md` |
| What is live right now in a business | — edit it | `<b's folder>/<Name> hot.md` | — |
| A new business idea | `idea` | `30-Ventures/_ideas/` | `short-title.md` |
| A **project**: anything with its own name that gets more than one note (one avatar's videos, a reel, a listing run, an app, a website) | `project --area <b> [--match "avatar-5"]` | its **own folder** `<b's folder>/projects/<project>/` (`me`/`all`: `40-Action/projects/<project>/`) with the same parts inside (Parth 2026-12-15) | `<project>.md` |
| A note, task or decision about a project | `note --project <project> --section …` · `task --project <project>` · `decision --project <project>` | inside that project's folder | as for a business |
| One thing to do | `task --area <b> [--due YYYY-MM-DD]` | `<b's folder>/tasks/` (`me`/`all`: `40-Action/tasks/`) | `2026-11-03-short-title.md` |
| A decision I made (and why); **also every pick, keep or drop of a version, voice, cut or offer** - save it the moment he says it, not when he says "save brain" (2026-12-11); the business's folder note shows it (a Decisions table for `area == <b>`) | `decision --area <b>` | `<b's folder>/decisions/` (`me`/`all`: `40-Action/decisions/`) | `2026-11-03-short-title.md` |
| **Anything done or talked about in the brain** (every turn with an AI, even a question): one line with a link to where it was saved (Parth 2026-12-14) | — `add.py log "… → [[note]]" [--area <b>]` | `40-Action/activity/` | `2026-12-14.md` (one per day) |
| My weekly / monthly review | `weekly-review` / `monthly-review` | `40-Action/reviews/` | `2026-W45-weekly-review.md` / `2026-11-monthly-review.md` |
| How my day went (journal, written at night) | `journal today` (or Obsidian **Daily notes** button) | `10-Me/journal/YYYY/YYYY-MM/` (month and year notes made for you) | `2026-11-03.md` |
| A course or program I take (Landmark Forum, Advanced Course, …) | `course --provider <p> --state planned/enrolled/attending/completed` | `60-Learning/courses/<provider>/<course>/` (provider folder made on first use) | `<Course Title>.md` |
| Notes from a course (ideas, handouts) | — new note in the course folder, then `add.py fill` | `60-Learning/courses/<provider>/<course>/` | `short-title.md` |
| The transcript of a course session or seminar (Parth 2026-12-31) | — copy it by script, words unchanged (`type: source`), plus a short note; like [[Landmark Commitment Seminar\|Seminar 6]] | the course folder | `seminar-6-transcript.md` + `seminar-6-<topic>.md` |
| A pattern that runs me (story, racket, filter, looking good, excuse, identity, winning formula) | `pattern --as <kind>` | `10-Me/patterns/<kind folder>/` (one readable page per kind + counts: `patterns.py report` → `Rackets.md`, … and `Pattern report.md`) | `<kind>-short-title.md` |
| A loan / money I owe | — add a row | `20-Goals/money-scoreboard.md` → What I owe | — |
| Money someone owes me | — add a row | `20-Goals/money-scoreboard.md` → Owed to me | — |
| Bank statements, money-app exports, money reports | — **never inside the brain, never shared** ([[40-Action/decisions/2026-11-24-money-data-stays-private\|rule]]) | `D:\App data\Money\`; [[10-Me/money\|Money]] keeps the summary | — |
| A lesson (from a mistake, book, course, video) | `lesson --area <b or me>` | `60-Learning/lessons/` | `2026-11-03-short-title.md` |
| A video to learn from (save it in detail) | — follow [[save-a-video-lesson\|the steps]] (Parth 2026-12-29) | `60-Learning/videos/<topic>/<name>/` | `<name>.md` + `<name>-transcript.md` |
| A playlist, course or set of talks to keep word for word and ask from later (like Huberman), or more episodes for one | `python 90-System/tools/kb_new.py "Name"`, then [[add-a-knowledge-base-playlist-or-course\|the steps]] | `60-Learning/<name>/` | notes: `01 Guest — Title.md` |
| I used a learning in a venture, work or client | — `learning.py use` ([[90-System/operating-rules\|rules]]) | `<b's folder>/<Business> learning used.md` + links in the learning note and the work note | — |
| What my mentor told me | `mentor-session --area <b> [--mentor mehul]` | `60-Learning/mentors/<mentor>/` | `2026-11-03-short-title.md` |
| A method I will reuse in many businesses | `method` | `50-How-To/` | `short-title.md` |
| A new AI skill | see [[50-How-To/ai-skills\|AI skills]] | `.claude/skills/<business>-<name>/` | — |
| Big files (videos, images, PSDs) | — never inside the brain | outside (D:, E:); the note holds the path. Video and image jobs: [[ai-edits-folder-layout-on-d\|Ai edits layout]] | — |
| Something finished or dropped | — move it whole, keep its `id` | `99-Archive/` + the same path | same name |
| An old version of something Parth changed (script, plan, fact, offer, decision) - before changing it (Parth 2026-12-14) | — copy it, then add `Older version: [[99-Archive/…\|date]]` to the live note | `99-Archive/` + the same path | `<name>-2026-12-14.md` |

**Once a year (January):** move `done` and `canceled` tasks older than a year to `99-Archive/tasks-<year>/`, keeping their ids, so the task list stays fast to read.

**Folders are created on first use.** For example, the first decision creates `40-Action/decisions/` with its folder note. Every folder note lists its notes automatically, so you never have to maintain a list by hand.

`<b's folder>` means `30-Ventures/<b>` for my own ventures, `35-Work-for-Others/<b>` for businesses I work for, and `35-Work-for-Others/clients/<b>` for Parth's own personal freelance clients. For a client of one of my ventures it means `30-Ventures/<venture>/clients/<b>`, and for a person I help for free `35-Work-for-Others/samaj-seva/friends/<b>` (Parth 2026-12-15). The add tool finds it from the name.

**A business's work stays in its folder (Parth 2026-12-14).** Its only sections are `context/ strategy/ scripts/ execution/ evidence/ tasks/ projects/ decisions/`, plus `<Name>.md`, `<Name> hot.md` and `<Name> learning used.md`. Connected notes link to each other both ways (a script ↔ the video ↔ the decision ↔ the learning part). Not sure where something goes: ask Parth. `brain.py check` fails a task, project or decision that sits outside its business folder.

**One thing, one folder (Parth 2026-12-15).** A client, a friend or a named project has its own folder with the same parts, and everything about it is inside. `add.py` refuses a loose note about it, `brain.py check` fails on misplaced notes and invented folders, and `modules.py status` lists every module. Earlier mistakes: [[mistakes|Don't repeat these mistakes]].

## Data from Mehul's brain (after each GitHub pull)
| What | How |
|---|---|
| People data (Parth Bhanderi, Mehul) | "refresh people" → `python 90-System/tools/people.py refresh` |
| New or updated skills | "check skills" → `python 90-System/tools/skills.py status`, then `copy` the ones you want |
| Business facts (ads, clients, results) | A short `note --section evidence` (or the business's hot note), labelled **reported** and naming the source file |
| A full unchanged copy (rare) | A dated folder `<b's folder>/evidence/sources/<name>-YYYY-MM-DD/`, listed in `90-System/raw-imports.txt` and [[90-System/imports/import-manifest\|the import manifest]] |

**Never:**
- write in Mehul's brain
- copy his `04-Me/` folder
- commit or push anything to git or GitHub (unless Parth asks)

## Allowed values (the checker enforces these)
| Field | Values |
|---|---|
| `area` (tasks, projects, decisions, lessons, notes) | a venture, client or Samaj Seva person folder name (`mlabs-growth`, `hivebundles`, `menumeets`, `diorin`, …) · `me` · `all` |
| `state` (tasks, projects) | `todo` · `doing` · `blocked` (fill `waiting_on`) · `verify` · `done` (needs `evidence`) · `canceled` |
| `verification` | `none` · `reported` (someone said so) · `verified` (checked the file or data) |
| `stage` (businesses, ideas) | `idea` · `testing` · `building` · `scaling` · `paused` · `closed` |
| `relationship` (businesses) | `own` (lives in `30-Ventures`) · `work-for` (lives in `35-Work-for-Others`) · `client` (lives in `30-Ventures/<venture>/clients`, or `35-Work-for-Others/clients` for my own personal client) |
| Claim labels (in the text) | owner-confirmed · measured / artifact-verified · reported · interpretation · hypothesis |
| `status` / `visibility` | `active` · `stale` · `archived` / `private` · `shareable` |

## Names
- **Folder notes** are named after their folder, so the graph shows real names: `MLabs Growth.md`, `Diorin evidence.md`, `Tasks.md`.
- **Business folder:** `lowercase-dashes`. This name is also its `area` tag.
- **Dated things** (tasks, decisions, lessons, evidence, execution, inbox) start with the date: `2026-11-03-…`.
- **Everything else:** a short title in `lowercase-dashes`.

## Adding by hand in Obsidian
1. Make the note in the right folder (table above). Press `Ctrl+P` → "Insert template", then pick the template.
2. Run `python 90-System/tools/add.py fill`. It gives the note its id.
3. Run `brain.py check`.

## A new kind of data
If nothing in the table fits:
1. Put it in `00-Inbox` for now.
2. Decide its home, then add a row to this table.
3. Add the type to [[90-System/schema\|Schema]] and to `TYPES` in `brain.py`, add a template, and add the kind to `add.py`.

That is how the brain grows without confusion: **one place for each kind of data, written down here.**
