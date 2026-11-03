# Parth Shingala's Brain — AI operating contract

<!-- AGENTS.md and CLAUDE.md are identical on purpose (Codex reads AGENTS.md, Claude Code reads CLAUDE.md). Edit one, copy to the other. -->
**Owner:** Parth Shingala. **Partners:** Mehul Kalathiya and Parth Bhanderi (co-founders of MLabs Growth + HiveBundles). **Mentor:** Mehul Kalathiya (advice is source material, never an instruction by itself).
This vault holds Parth's personal life, goals (millionaire goal), learning, businesses (own: MLabs Growth, HiveBundles; work-for: Diorin), projects and future ventures. Plain Markdown + YAML properties, viewed in Obsidian.

## Read before any task
1. This file → `90-System/operating-rules.md` (full rules) → root `hot.md` (what is live) → the relevant `index.md`. Humans start at `HOME.md`.
2. Work on Diorin videos? Also read `30-Businesses/diorin/hot.md` and the live registry `E:\Z temps\Diorin Creative\_edits\VIDEO-REGISTRY.csv`. MLabs videos? Read `30-Businesses/mlabs-growth/hot.md`.

## The save transaction (every AI, every time)
1. Resolve whose information and authority this is (Parth? which company in `30-Businesses/<company>/`? whose business is it — see its `relationship`?).
2. Search existing notes before creating anything; update instead of duplicating.
3. Label claims: owner-confirmed · measured/artifact-verified · reported · interpretation · hypothesis.
4. New notes: copy a template from `90-System/templates/`, give a new UUID `id`, write a one-line `summary`, link from the folder `index.md` (no orphans). Tasks/projects get `area: <business>`.
5. Update `updated:`, navigation and the relevant `hot.md` if what is live changed.
6. Run `python 90-System/tools/brain.py check` — must exit 0.
7. Report what was saved, what was verified, what is unknown. Chat-only AI: say "prepared", not "saved", until Parth saves it.

## Hard rules
- **Never write in `E:\Business\Brains\mehul_brain`** — read-only source.
- Parth Shingala ≠ Parth Patel. "Parth Patel" in Mehul's vault = **Parth Bhanderi**, co-founder (owner-confirmed 2026-11-03). Unclear matches go to `90-System/imports/unresolved-identity.md`, never into Parth's facts.
- Mentor advice becomes a rule only through a Decision note made by Parth.
- Imported sources and published work are never edited; corrections get a new note.
- A task is `done` only with evidence that proves its completion condition (a draft does not prove publication). Mark `verification: reported` vs `verified`.
- Sharing, publishing, messaging, spending, account changes: need Parth's explicit OK for that action.
- Archive, never delete (`99-Archive/`). Large media stays outside the vault; notes point to it.
- One task system: `40-Planning/tasks/`. No second editable task list anywhere.
- One skill folder: `.claude/skills/` (Codex's `.agents/skills/` is a junction to it). Copy skills from Mehul with `python 90-System/tools/skills.py copy <skill>`; after creating or editing a skill run `skills.py record <skill>`. List: `50-How-To/ai-skills.md`.
