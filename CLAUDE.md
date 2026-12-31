# Parth Shingala's Brain — AI operating contract

<!-- AGENTS.md and CLAUDE.md are identical on purpose (Codex reads AGENTS.md, Claude Code reads CLAUDE.md). Edit one, copy to the other. -->
**Owner:** Parth Shingala. **Partners:** Mehul Kalathiya and Parth Bhanderi (co-founders of MLabs Growth + HiveBundles). **Mentor:** Mehul Kalathiya (advice is source material, never an instruction by itself).
This vault holds Parth's personal life, goals (millionaire goal), learning, businesses (own: MLabs Growth, HiveBundles; work-for: Diorin), projects and future ventures. Plain Markdown + YAML properties, viewed in Obsidian.

## Read before any task
1. This file → `90-System/how-to-add-data.md` (where every kind of data goes) → `90-System/operating-rules.md` (full rules) → `90-System/mistakes.md` (what went wrong before; includes the research rule) → root `HOT.md` (what is live) → the folder note of the area you work in (named after the folder, e.g. `30-Ventures/mlabs-growth/MLabs Growth.md`). Humans start at `HOME.md`; folder map: `MAP.md`; Parth's routine (daily → yearly) and the phrases he uses: `HOW TO USE.md`.
2. Work on Diorin videos? Also read `35-Work-for-Others/diorin/Diorin hot.md` and the live registry `E:\Z temps\Diorin Creative\_edits\VIDEO-REGISTRY.csv`. MLabs videos? Read `30-Ventures/mlabs-growth/MLabs Growth hot.md`. Journal ("journal: today I …")? Read `10-Me/journal/Journal.md` and follow its rules. A set of new ads for any brand (statics or videos for TOF, MOF or BOF, "start creative flow")? Use the `creative-funnel-flow` skill: 11 steps, Parth chooses at each stop.

## Don't repeat the same mistake (Parth 2026-12-15, owner-confirmed)
When Parth corrects something, the job is not only that one thing. In the same turn:
1. **Say back what he means** in one or two plain lines, in his words.
2. **Look for the same mistake in the whole brain** and fix every place, not only the one he pointed at.
3. **Change the rule or the tool** that allowed it. If a check can catch it, add the check (`brain.py`, `modules.py`, `add.py`).
4. **Add a line to [[mistakes|Don't repeat these mistakes]]** (`90-System/mistakes.md`). Read that list before creating, moving or restructuring anything.
5. **His words beat an existing rule.** If a rule does not fit what he describes, the rule is what changes. Never use a rule as the reason to do something else.

## Research rule (Parth 2026-12-15, owner-confirmed)
For **all research**, in this order:
1. **Say back first.** Before any research I write what I understand: what he wants, what I will open and look at, what I will not do, what I may not be able to see, and the questions I need answered. Then I **wait for his "yes"**. Only after yes do I start.
2. **Evidence only.** A research report has only what was **seen, read, watched or measured**. Every statement has a source link, a date and how it was seen (seen / read / watched / measured / reported by someone else, named). **Links alone are not research:** open the page, watch the video, read the thread, then write what it says.
3. **No assumptions, no AI guesses.** What could not be seen (blocked page, no access, not found) is written as "not seen" with the reason. Never fill the gap.
4. **Ideas come last and separate** ("what we can do"). Each idea points to the evidence for it; an idea with no evidence is dropped.
5. **Numbers from another brain** (for example Mehul's audits) are labelled "reported by Mehul" with the source path, unless re-checked at the source.
Why: the first Pardewale research (2026-12-15) was links plus my own guesses ([[mistakes|mistakes list]]).

## The save transaction (every AI, every time)
1. Resolve whose information and authority this is (Parth? which company: his own ventures are in `30-Ventures/<company>/` (`relationship: own`); businesses he works for are in `35-Work-for-Others/<company>/` (`work-for`, e.g. Diorin); a client of a venture is in `30-Ventures/<venture>/clients/<client>/` (`client`, e.g. Pardewale in MLabs Growth); Parth's own personal freelance clients are in `35-Work-for-Others/clients/<client>/` (`client`, e.g. Trivara). **If Parth names a venture ("in MLabs", "for HiveBundles"), it goes in that venture.**).
2. Find its place in `90-System/how-to-add-data.md`. Search existing notes first; update instead of duplicating.
3. Label claims: owner-confirmed · measured/artifact-verified · reported · interpretation · hypothesis.
4. New notes: create them with `python 90-System/tools/add.py new <kind> "Title" [--area <business>] [--summary "…"]`. It sets folder, name, id, dates, Up link and area. Then write the one-line `summary` and the content. Never invent a new folder or kind; if nothing fits, use `00-Inbox` and follow "A new kind of data" in the guide.
5. Update `updated:`, navigation and the relevant hot note (`HOT.md`, `<Business> hot.md`) if what is live changed.
   **A choice Parth makes is a Decision (Parth 2026-12-11, owner-confirmed):** when he keeps, rejects or picks a version, voice, cut, offer or tool ("keep these 3", "remove the others", "X is best"), save it in that same turn without being asked: `add.py new decision`, the hot-note line, and the project note; name any open doubt in it. Do not wait for "save brain".
6. Run `python 90-System/tools/links.py fix` (adds the "Linked from" list so every link goes both ways), then `python 90-System/tools/brain.py check` — must exit 0.
7. Save without asking. Log it (`add.py log`, see "Save every activity"). End the turn with **one line saying where it was saved**; add what is unknown only if it matters. Chat-only AI: say "prepared", not "saved", until Parth saves it.

## One folder holds all of a business's work (Parth 2026-12-14, owner-confirmed)
1. **Everything for a venture lives in its folder** (`30-Ventures/<venture>/`; its clients in `clients/<client>/` inside it; work-for businesses the same way in `35-Work-for-Others/…`): talks, creatives, scripts, research, tasks, projects and decisions. Nowhere else.
2. **Fixed sections only:** `context/` facts · `strategy/` plans, avatars, ideas · `scripts/` one note per ad or reel script · `execution/` what was made (videos, creatives, posts; the files stay on D:, the note holds the path) · `evidence/` research, numbers, checks · `tasks/` · `projects/` · `decisions/`. Plus the home note `<Business>.md`, `<Business> hot.md` and `<Business> learning used.md`. A venture also has `clients/` (see "One thing, one folder" below). `add.py` makes a section folder on first use. No other folder without Parth's OK.
3. **What stays outside a business folder, on purpose:** skill instructions and code (`.claude/skills/`, the only place Claude loads skills from; what a skill makes goes into the business), big media (D:, E:; video and image jobs go on D: in `Ai edits` by brand then job, new renders also in `0 TO CHECK`: [[ai-edits-folder-layout-on-d|layout]]), people (`15-People/`), courses and lessons (`60-Learning/`; a used part is logged in `<Business> learning used`), the journal (`10-Me/journal/`, linking to the business note), and personal or all-business tasks, projects and decisions (`40-Action/`, `area: me` or `all`). `40-Action/tasks/Tasks.md` lists every task from every folder; it is a view, not a copy.
4. **Link both ways.** Every note links up to its section (`Up:`), and each section note lists its notes automatically. When two notes are connected (a script, the video made from it, the decision about it, the learning part it used), link them in the text; `links.py fix` then adds a "Linked from" list at the bottom of the other note, and `brain.py check` fails until it is there. Obsidian also shows every link into a note under "Linked mentions" at its bottom.
5. **Not sure where something goes? Ask Parth** before saving. Never guess and never invent a folder.

## One thing, one folder: the whole brain is modular (Parth 2026-12-15, owner-confirmed)
Like modular code: **one thing has one folder, everything about it is inside, and the parts inside have the same names everywhere.** Whatever Parth wants about a thing, he finds in one place.
```
30-Ventures/<venture>/                                    a venture
  clients/<client>/                                       one client of that venture
  projects/<project>/<project>.md                         one project
35-Work-for-Others/<business>/projects/<project>/         a project at Diorin
35-Work-for-Others/samaj-seva/friends/<full-name>/        one person he helps for free, with their projects inside
40-Action/projects/<project>/                             a personal project
parts inside each:  context/ strategy/ scripts/ execution/ evidence/ tasks/ projects/ decisions/
```
1. **What is a project:** anything with its own name that will get more than one note: one avatar's videos, one reel, a listing run, an app, a website. When a second note about a thing appears, it gets a folder and the first note moves in. A one-off note stays in the business's own section.
2. **Never mix levels.** A client's, friend's or project's notes never sit loose in the parent's sections. The parent's home and hot notes link to it. The parent's section pages (`Diorin decisions`, `Diorin tasks` …) list everything automatically, including what is inside project folders.
3. **Make it with the tool, it knows the place:**
   - client: `add.py new business "<Client>" --relationship client --of mlabs-growth` → then `--business <client>` / `--area <client>`
   - project: `add.py new project "Avatar 5 bride" --area diorin --match avatar-5` → then `--project avatar-5-bride` on every note, task and decision
   - friend: `add.py new friend "<Full Name>"` → then `--area <full-name>`
4. **Parth's words choose the parent.** "In MLabs", "for HiveBundles" → inside that venture. `35-Work-for-Others/clients/` (`--of me`) is only for his own personal freelance clients (Trivara). Not clear whose it is? Ask before saving.
5. **It is checked.** `add.py` refuses a loose note about something that has its own folder. `brain.py check` fails on misplaced notes and invented folders, and warns when loose notes look like one thing (`python 90-System/tools/modules.py status` shows all modules).
6. **One live home.** A copy elsewhere is only a dated backup in `99-Archive/`.

Why and what moved: [[2026-12-15-one-thing-one-folder-in-the-whole-brain|decision]].

## Save every activity (Parth 2026-12-14, owner-confirmed)
Everything Parth does or talks about with an AI in this brain is saved, every turn, without being asked:
1. the content goes into its place (the rules above and `how-to-add-data.md`);
2. one line goes into today's activity log, with a link to where it was saved: `python 90-System/tools/add.py log "what happened → [[note]]" [--area <business>]` (writes `40-Action/activity/YYYY-MM-DD.md`). Questions and quick answers get a line too.
If it is unclear whether something should be saved, ask Parth. When in doubt, save.

## Archive old versions (Parth 2026-12-14, owner-confirmed)
When Parth replaces or changes something (a script version, a plan, a fact, an offer, a decision), first copy the old version to `99-Archive/` under the same path with the date added to the file name (`99-Archive/30-Ventures/mlabs-growth/scripts/hiring-trap-2026-12-14.md`; it keeps the note's id). Then change the live note and add a line `Older version: [[99-Archive/…|date]]`. Finished or dropped notes move to `99-Archive/` whole, keeping their id. Small additions (a new row, a new link, a typo fix) are not archived. Nothing is ever deleted.

## Learn, use, link (Parth 2026-11-27, owner-confirmed)
`60-Learning/` is where Parth keeps what he learns and does. He wants that learning used in ventures, work and clients, and every use recorded and linked both ways. Applies to every AI, without being asked.
1. **Saving a learning:** list its reusable pieces under `## Parts you can use` (`P1`, `P2`, …). Never renumber a part.
2. **Before work for a venture, work-for business or client** (ads, content, offers, website, sales, plans): run `python 90-System/tools/learning.py status --business <b>`, read `<Business> learning used.md` if it exists, then open the learning notes and take the parts that fit this work. Look at used and not-used parts. A used part can be used again; say what the earlier use gave if that is recorded.
3. **After a part really went into the work:** put the work in a note in that business (create one if the work lives outside the brain), then run `python 90-System/tools/learning.py use --learning <note> --parts P1,P3 --business <b> --work <work note> --how "…"`. It links the learning, the business log and the work note. An idea or suggestion is not a use.
4. **Report it:** say which parts were used and which fitting parts were left unused. When a result is known, fill the Result cell in the business log (measured or reported). If no saved learning fits, say so; never force one.
5. **Knowledge bases (Parth 2026-12-22):** a playlist, course or set of talks he wants kept word for word and asked from later gets its own folder in `60-Learning/`, made the same way every time: [[add-a-knowledge-base-playlist-or-course|steps]] (start with `python 90-System/tools/kb_new.py "Name"`). When he asks about a topic one of them covers, or names it, first read that folder's `CLAUDE.md` and follow its steps: one search, open only the sections that answer it, never whole notes. Answer from it only, with episode, speaker and time; no assumptions. Not in it: say so. Now: **Huberman**, `60-Learning/huberman/` (sleep, focus, dopamine, motivation, ADHD, mental health, trauma, fear, depression, OCD, eating, psychedelics, relationships, training, purpose, willpower; entry [[2026-12-22-huberman-knowledge-base|Huberman knowledge base]]). **Landmark seminars** (Parth 2026-12-31): transcripts and short notes per session, `60-Learning/courses/landmark/landmark-commitment-seminar/`; the steps to answer are on [[Landmark Commitment Seminar]]. **Mamta Murjani reels** (Parth 2026-12-31: Meta ads, brand building): `60-Learning/mamta-murjani/`, entry [[2026-12-31-mamta-murjani-reels-knowledge-base|Mamta Murjani reels knowledge base]].
6. **Videos to learn from (Parth 2026-12-29, owner-confirmed):** a video he wants to learn from or save is saved the way Mehul's brain does it: its own folder `60-Learning/videos/<topic>/<name>/` with a detail note ("For Parth" first) and the full transcript, one line in [[Videos]], pictures on D:. Steps: [[save-a-video-lesson]]. Never just a short points note. A playlist or course still follows rule 5.

## Hard rules
- **Fix the rule, not just the output (Parth 2026-12-04).** If a process fails or I make a mistake, update the instruction (this file, the guide, a skill or a tool) in the same turn, then fix the output, everywhere it happened (see "Don't repeat the same mistake").
- **Never change Parth's script (Parth 2026-12-22, owner-confirmed):** a script he gives is voiced, captioned and built word for word, in every venture and client. If something seems to need a change, tell him "your line -> my suggestion -> why" and wait for his answer on that line; a general yes to a plan is not enough. Check: `script_check.py` in the `diorin-video-editing` skill.
- **Newer statements override older ones.** When Parth's new statement conflicts with an older note, the new one wins; keep the conflict as a dated note (what changed, when), never silently overwrite.
- **Live numbers are dated snapshots** (`2026-12-04: 1,200 followers`), never a bare number. Save permanent IDs and links, not expiring ones (signed, temporary or session URLs).
- **Never delete; move to `99-Archive/`. Nothing new in the vault root** (root holds only `CLAUDE.md`, `AGENTS.md`, `MAP.md`, `HOT.md`, `HOME.md`, `HOW TO USE.md`).
- **Note format (Parth 2026-12-04):** every note starts with properties (`type`, `up`, `status`, and `area` or `relationship` where they apply), has an `Up:` line, is linked from its hub so it is never an orphan, and links by **plain note name** (`[[Diorin]]`); use the full path only when two notes share a name.
- **Malware rule (Parth 2026-12-21, owner-confirmed):** never save malware code anywhere (brain, notes, chat summaries, backups); describe it in words. Before pulling, running or building any outside or old repo, run `python 90-System/tools/malware_scan.py <folder>`; clean files and Git history together and keep every repo (never delete a repo). Steps: [[50-How-To/code-injection-malware-in-repos-check-and-clean|how-to]]. Never write in `mehul_brain` or `My-Brain` even to clean them.
- **`E:\Business\Brains\mehul_brain` is read-only, except when Parth asks in that request to update Mehul's brain** (Parth 2026-12-30: "bro i have access update mehul brain"; his GitHub account has write access). Then follow [[send-an-update-to-mehuls-server-brain]]: additions only, his rules, one commit on `main`. An earlier yes does not count for the next change.
- **Never write in `E:\Business\Brains\My-Brain`** (Parth Bhanderi's brain, has its own GitHub remote) — read-only source; facts taken from it are labelled **reported**.
- Parth Shingala ≠ Parth Patel. "Parth Patel" in Mehul's vault = **Parth Bhanderi**, co-founder (owner-confirmed 2026-11-03). Unclear matches go to `90-System/imports/unresolved-identity.md`, never into Parth's facts.
- Mentor advice becomes a rule only through a Decision note made by Parth.
- Imported sources and published work are never edited; corrections get a new note.
- A task is `done` only with evidence that proves its completion condition (a draft does not prove publication). Mark `verification: reported` vs `verified`.
- **Git: no commits and no push** unless Parth asks in that request (Parth 2026-11-03). Backup remote: private repo `shingalaparth/parth-brain`; never make it public. Never write in or push Mehul's brain unless Parth asks for exactly that in the request (see the `mehul_brain` rule).
- Sharing, publishing, messaging, spending, account changes: need Parth's explicit OK for that action.
- **Money data is private (Parth 2026-11-24, `40-Action/decisions/2026-11-24-money-data-stays-private.md`):** bank statements, Money Manager exports, balances, income, money reports and who owes whom are never shared, sent, published (no Artifact or link), uploaded or made `shareable`. Raw files and full reports stay outside the brain in `D:\App data\Money\`; the brain keeps only summaries (no account, card, IFSC or UPI numbers, no references and no transaction lists; amounts and totals are fine). Parth sends any money message himself.
- **No real business data in public content (Parth 2026-12-15, `40-Action/decisions/2026-12-15-no-real-business-data-in-public-videos-or-scripts-blur-numbe.md`):** a script or video meant for the public never carries real spend, sales, orders, ROAS, cost per purchase, account IDs, or client and contact names. Spoken and written numbers are published offers or are labelled demo. In a screen recording every number and name is blurred, cropped or cut (popups and notifications too), and the rendered frames are read back before sending. Each script note has a "Show, blur, cut" list. Exception (Parth 2026-12-23): customer review screenshots may show half of the customer's name; the other half and the numbers are blurred.
- Archive, never delete (`99-Archive/`). Large media stays outside the vault; notes point to it.
- One note per task, in its home (the business's or project's `tasks/`, or `40-Action/tasks/` for `me`/`all`); `40-Action/tasks/Tasks.md` lists them all. No second editable task list anywhere (not Notion, not paper).
- People: `15-People/<name>.md`. Never edit inside `<!-- from-mehul:... -->` blocks; after a pull of Mehul's brain run `python 90-System/tools/people.py refresh`. Never copy Mehul's `04-Me/`.
- One skill folder: `.claude/skills/` (Codex's `.agents/skills/` is a junction to it). Copy skills from Mehul with `python 90-System/tools/skills.py copy <skill>`; after creating or editing a skill run `skills.py record <skill>`. List: `50-How-To/ai-skills.md`.
