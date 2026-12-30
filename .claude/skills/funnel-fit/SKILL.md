---
name: funnel-fit
description: Check which funnel stage ad creatives belong to (TOF, MOF, BOF) and build the HTML funnel fit report. Use when Parth asks "is this content TOF, MOF or BOF", "check these creatives for the funnel", "funnel fit", "score these ad ideas", "which stage does this ad go in", "what creatives are we missing per stage", or gives a creative plan, script list or creatives HTML to judge by stage. Works for any brand that has a funnel card. Read-only; never changes an ad account.
---

> **Copied into Parth Shingala's brain on 2026-12-29 from Mehul's vault (read-only source). Paths on this Windows PC:**
> - Mehul's notes (`01-Diorin/`, `00-Shared/`, `06-MLabs/`…) → read them in Mehul's live brain `E:\Business\Brains\mehul_brain\` at the same path (read-only; updated by GitHub pull).
> - `/Users/mehulkalathiya/Downloads/Diorin Creative/` → `E:\Z temps\Diorin Creative\` · logos `D:\Editing Project\Diorin\Logo\` · Mac-only paths (CoWork, HyperFrames plugin cache, Mangasutra Edit) are not on this PC.
> - Write new work into Parth's brain (`30-Ventures/<venture>/` for own ventures, `35-Work-for-Others/<business>/` for Diorin, `30-Ventures/<venture>/clients/<client>/` for a venture's clients, `35-Work-for-Others/clients/<client>/` for Parth's own clients), tasks, projects and decisions into that business's own `tasks/`, `projects/`, `decisions/` (`add.py` does it); log every activity with `add.py log`. **Never write into `E:\Business\Brains\mehul_brain`.** Live ad-account changes need the owner's OK.
> - **Reading vs writing:** read Mehul's files where they are (read-only). When this skill says to append to or update a file in Mehul's brain, write that row or note into Parth's brain instead, using Parth's folders: `06-MLabs/...` → `30-Ventures/mlabs-growth/` (HiveBundles products → `30-Ventures/hivebundles/`), `01-Diorin/...` → `35-Work-for-Others/diorin/`. Data and scans go in `evidence/`, plans and reviews in `strategy/`, decisions in `decisions/` (`add.py new decision`). Create the folder with its folder note (named after the folder) if it is missing.

# Funnel fit

Runs the `funnel-fit-checker` agent on a set of ad ideas, scripts or a creative plan, then builds one HTML report. The rules live in `references/funnel-fit-method.md`; the brand's facts in `<brand>-funnel-card.md` beside its brand file. Do not sort creatives by hand in chat: the agent and the fixed rules are what keep the answer the same from run to run.

## When, and what comes first (Parth 2026-12-30)

- **Before any copy is written.** Judge idea cards, so no hooks or lines are written for ideas that drop out. In a full job this is step 5 of `creative-funnel-flow`.
- **Explain the stage first** when Parth has not seen it for this job: `.claude/skills/creative-funnel-flow/references/stage-guide.md`, with one real example per type.
- **Compare with our footage.** Put `footage.md` in `inputs/`; ideas that cannot be made now are named and not offered as ready.
- Never call a whole set "MOF" or "BOF" without this check: on 2026-12-29 all 12 Pardewale ideas were called MOF and 5 of the 14 versions were not.

## Steps

1. **Brand.** Find `<business or client folder>/context/<brand>-funnel-card.md`. Missing: tell Parth, and either write the card first (copy the sections of `30-Ventures/mlabs-growth/clients/pardewale/context/pardewale-funnel-card.md`, fill from the brand's own files only) or run without it; the report is then marked provisional.
2. **Job folder.** a working folder outside the brain (the session scratchpad), `funnel-fit/YYYY-MM-DD-<brand>-<topic>/`, with `00-brief.md` (brand, job, input, limits) and `inputs/`.
3. **Input.** Put the creatives in `inputs/` as text or markdown. An HTML page: `python .claude/skills/funnel-fit/scripts/funnel-fit-report.py extract <page.html> <job>/inputs/creative-plan.txt`. Ideas pasted in chat: save them as written. Keep the team's own stage labels if they gave any.
4. **Agent.** `Use the funnel-fit-checker agent. brand: <brand>. job folder: <path>. The creatives are in inputs/<file>.` It writes `funnel-fit-checker.json`.
5. **Report.** `python .claude/skills/funnel-fit/scripts/funnel-fit-report.py render <job>/funnel-fit-checker.json <business folder>/evidence/YYYY-MM-DD-<brand>-funnel-fit-<topic>.html`, and copy the JSON beside it. If the script prints `NOT WRITTEN`, send its list back to the agent (twice at most), never edit the JSON by hand.
6. **Check.** Open the HTML, confirm the count panel adds up to the number of creatives, and read three cards against the method.
7. **File.** Write a short summary note in `evidence/` (`add.py new note`), log it with `add.py log`, then run `links.py fix` and `brain.py check`.

## Tell Parth

The count by stage, what to make first, the biggest gap, where it disagrees with the team's own stage, and what it could not see. The scores say where a creative fits, not which ad will win.

## Limits

- Live Meta or store numbers only when Parth asks; otherwise the card's numbers.
- The brand's rule wins over the creator's rule; the report shows both.
- Internal by default. Do not send the report to a client without Parth's yes.

**HTML plan or research page:** use the fixed format in `50-How-To/creative-plan-page-format.md` (Parth 2026-12-30).
