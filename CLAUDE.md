# Parth Shingala's Brain — AI operating contract

<!-- AGENTS.md and CLAUDE.md are identical on purpose (Codex reads AGENTS.md, Claude Code reads CLAUDE.md). Edit one, copy to the other. -->
**Owner:** Parth Shingala. **Partners:** Mehul Kalathiya and Parth Bhanderi (co-founders of MLabs Growth + HiveBundles). **Mentor:** Mehul Kalathiya (advice is source material, never an instruction by itself).
This vault holds Parth's personal life, goals (millionaire goal), learning, businesses (own: MLabs Growth, HiveBundles; work-for: Diorin), projects and future ventures. Plain Markdown + YAML properties, viewed in Obsidian.

## Read before any task
1. This file → `90-System/how-to-add-data.md` (where every kind of data goes) → `90-System/operating-rules.md` (full rules) → root `HOT.md` (what is live) → the folder note of the area you work in (named after the folder, e.g. `30-Ventures/mlabs-growth/MLabs Growth.md`). Humans start at `HOME.md`; folder map: `MAP.md`; Parth's routine (daily → yearly) and the phrases he uses: `HOW TO USE.md`.
2. Work on Diorin videos? Also read `35-Work-for-Others/diorin/Diorin hot.md` and the live registry `E:\Z temps\Diorin Creative\_edits\VIDEO-REGISTRY.csv`. MLabs videos? Read `30-Ventures/mlabs-growth/MLabs Growth hot.md`. Journal ("journal: today I …")? Read `10-Me/journal/Journal.md` and follow its rules.

## The save transaction (every AI, every time)
1. Resolve whose information and authority this is (Parth? which company: his own ventures are in `30-Ventures/<company>/` (`relationship: own`); businesses he works for are in `35-Work-for-Others/<company>/` (`work-for`, e.g. Diorin) and clients in `35-Work-for-Others/clients/<client>/` (`client`)).
2. Find its place in `90-System/how-to-add-data.md`. Search existing notes first; update instead of duplicating.
3. Label claims: owner-confirmed · measured/artifact-verified · reported · interpretation · hypothesis.
4. New notes: create them with `python 90-System/tools/add.py new <kind> "Title" [--area <business>] [--summary "…"]`. It sets folder, name, id, dates, Up link and area. Then write the one-line `summary` and the content. Never invent a new folder or kind; if nothing fits, use `00-Inbox` and follow "A new kind of data" in the guide.
5. Update `updated:`, navigation and the relevant hot note (`HOT.md`, `<Business> hot.md`) if what is live changed.
   **A choice Parth makes is a Decision (Parth 2026-12-11, owner-confirmed):** when he keeps, rejects or picks a version, voice, cut, offer or tool ("keep these 3", "remove the others", "X is best"), save it in that same turn without being asked: `add.py new decision`, the hot-note line, and the project note; name any open doubt in it. Do not wait for "save brain".
6. Run `python 90-System/tools/brain.py check` — must exit 0.
7. Save without asking. End the turn with **one line saying where it was saved**; add what is unknown only if it matters. Chat-only AI: say "prepared", not "saved", until Parth saves it.

## Learn, use, link (Parth 2026-11-27, owner-confirmed)
`60-Learning/` is where Parth keeps what he learns and does. He wants that learning used in ventures, work and clients, and every use recorded and linked both ways. Applies to every AI, without being asked.
1. **Saving a learning:** list its reusable pieces under `## Parts you can use` (`P1`, `P2`, …). Never renumber a part.
2. **Before work for a venture, work-for business or client** (ads, content, offers, website, sales, plans): run `python 90-System/tools/learning.py status --business <b>`, read `<Business> learning used.md` if it exists, then open the learning notes and take the parts that fit this work. Look at used and not-used parts. A used part can be used again; say what the earlier use gave if that is recorded.
3. **After a part really went into the work:** put the work in a note in that business (create one if the work lives outside the brain), then run `python 90-System/tools/learning.py use --learning <note> --parts P1,P3 --business <b> --work <work note> --how "…"`. It links the learning, the business log and the work note. An idea or suggestion is not a use.
4. **Report it:** say which parts were used and which fitting parts were left unused. When a result is known, fill the Result cell in the business log (measured or reported). If no saved learning fits, say so; never force one.

## Hard rules
- **Fix the rule, not just the output (Parth 2026-12-04).** If a process fails or I make a mistake, update the instruction (this file, the guide, a skill or a tool) in the same turn, then fix the output.
- **Newer statements override older ones.** When Parth's new statement conflicts with an older note, the new one wins; keep the conflict as a dated note (what changed, when), never silently overwrite.
- **Live numbers are dated snapshots** (`2026-12-04: 1,200 followers`), never a bare number. Save permanent IDs and links, not expiring ones (signed, temporary or session URLs).
- **Never delete; move to `99-Archive/`. Nothing new in the vault root** (root holds only `CLAUDE.md`, `AGENTS.md`, `MAP.md`, `HOT.md`, `HOME.md`, `HOW TO USE.md`).
- **Note format (Parth 2026-12-04):** every note starts with properties (`type`, `up`, `status`, and `area` or `relationship` where they apply), has an `Up:` line, is linked from its hub so it is never an orphan, and links by **plain note name** (`[[Diorin]]`); use the full path only when two notes share a name.
- **Never write in `E:\Business\Brains\mehul_brain`** — read-only source.
- **Never write in `E:\Business\Brains\My-Brain`** (Parth Bhanderi's brain, has its own GitHub remote) — read-only source; facts taken from it are labelled **reported**.
- Parth Shingala ≠ Parth Patel. "Parth Patel" in Mehul's vault = **Parth Bhanderi**, co-founder (owner-confirmed 2026-11-03). Unclear matches go to `90-System/imports/unresolved-identity.md`, never into Parth's facts.
- Mentor advice becomes a rule only through a Decision note made by Parth.
- Imported sources and published work are never edited; corrections get a new note.
- A task is `done` only with evidence that proves its completion condition (a draft does not prove publication). Mark `verification: reported` vs `verified`.
- **Git: no commits and no push** unless Parth asks in that request (Parth 2026-11-03). Backup remote: private repo `shingalaparth/parth-brain`; never make it public. Never write in or push Mehul's brain (it has a GitHub remote).
- Sharing, publishing, messaging, spending, account changes: need Parth's explicit OK for that action.
- **Money data is private (Parth 2026-11-24, `40-Action/decisions/2026-11-24-money-data-stays-private.md`):** bank statements, Money Manager exports, balances, income, money reports and who owes whom are never shared, sent, published (no Artifact or link), uploaded or made `shareable`. Raw files and full reports stay outside the brain in `D:\App data\Money\`; the brain keeps only summaries (no account, card, IFSC or UPI numbers, no references and no transaction lists; amounts and totals are fine). Parth sends any money message himself.
- Archive, never delete (`99-Archive/`). Large media stays outside the vault; notes point to it.
- One task system: `40-Action/tasks/`. No second editable task list anywhere.
- People: `15-People/<name>.md`. Never edit inside `<!-- from-mehul:... -->` blocks; after a pull of Mehul's brain run `python 90-System/tools/people.py refresh`. Never copy Mehul's `04-Me/`.
- One skill folder: `.claude/skills/` (Codex's `.agents/skills/` is a junction to it). Copy skills from Mehul with `python 90-System/tools/skills.py copy <skill>`; after creating or editing a skill run `skills.py record <skill>`. List: `50-How-To/ai-skills.md`.
