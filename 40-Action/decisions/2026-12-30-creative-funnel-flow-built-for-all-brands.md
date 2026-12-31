---
id: 1e93ef8e-750b-40d1-b5fc-1fc864ebd500
title: "Creative funnel flow built for all brands"
type: decision
summary: "Parth 2026-12-30: one flow of 11 steps for ads of any brand; manager skill, 5 agents copied, 5 agents and 5 skills upgraded; not yet run on a real job"
area: all
reason: ""
sources: []
approved_by: Parth Shingala
effective: "2026-12-30"
up: "[[Decisions|Decisions]]"
status: active
created: "2026-12-30"
updated: "2026-12-30"
visibility: private
---
Up: [[Decisions|Decisions]]

# Creative funnel flow built for all brands

**Owner-confirmed, Parth 2026-12-30:** after the plan and the team page he said "ok now update". Read as: build the flow with the suggestions on the page. Mehul and Parth Bhanderi have not answered the team page yet; their answers can still change it.

## What was built (artifact-verified 2026-12-30)
- **New skill** `creative-funnel-flow`: 11 steps, a stop at 7 of them for Parth and one for Mehul, with a start card, a stage guide, shared making rules, a hand-over sheet, a hook scorecard for product ads and a path check.
- **Copied from Mehul's brain** (commit 5e1d1226, his brain untouched): agents `competitor-ad-researcher`, `creative-strategist`, `image-graphic-designer`, `video-maker`, `creative-reviewer`; skill `brand-creative-approval`.
- **Upgraded agents:** `funnel-fit-checker` (footage check, runs before copy), `hook-writer` and `hook-tester` (product ads, new scorecard), `ad-copywriter` (plain CTA first, final ad text after the picture), `ad-script-writer` (his points in a table, nothing added).
- **Upgraded skills:** `funnel-fit`, `mlabs-client-research` (20 + 20 for the top 3 brands, why an ad looks strong), `static-ad-creatives` (15 formats, both sizes), `pardewale-ad-creatives`, `diorin-video-editing`.
- **Knowledge choices, built as suggested by Claude:** Chase Chappell stays the method of the funnel check and the brand's own results win; new product-ad scorecard from Blue Sense Digital's five checks; Fraser Cottrell's 15 formats in statics.

## Checked, and not checked
- Checked by reading every changed file: headers, numbering, every named path, rules that disagree. Found and fixed: 4 paths that exist only in Mehul's brain, buttons on statics, two scorecards with different verdict words, hooks asked from two agents, id names.
- **Not run on a real job.** Parth stopped the trial runs ("dont test just double chekc all thing"). The first real job will show what is missing.

## Second check, same day (Parth: "all flow is connected right check it")
Traced all 11 steps file by file. The steps and agents were there, but the hand-overs were not all connected: agents copied from Mehul's team still looked for that team's file names. Fixed: hook writer, copywriter, strategist, designer, video planner and reviewer now read the flow's own files; the final script has its own file (`final-scripts.md`) so the options are not overwritten; skills used inside the flow no longer stop a second time; statics follow his rule "1:1 first, 9:16 after his ok"; a brand without a video skill uses the Pardewale recipe. `CLAUDE.md` now points to the skill. `scripts/check_paths.py` checks the whole chain: 18 hand-overs, 0 gaps, 24 files, 0 missing paths. Still not run on a real job.

## Also in Mehul's brain (Parth 2026-12-30: "bro i have access update mehul brain")
Pushed to his `main` as commit `8d59b08d`: the flow skill, the statics skill, the page format, and one added section in his 10 agents. Nothing of his was changed or removed; W12 stays as it was, and money and launch stay behind his gates. Status there: draft, waiting for Mehul's look. Undo: `git revert 8d59b08d`. -> [[creative-flow-update-for-mehuls-brain]]

## Open
- Answers of Mehul and Parth Bhanderi: [[creative-flow-brief-for-team-confirmation]].
- Which brand runs it first: [[2026-12-30-diorin-work-on-pause-for-now|Diorin is on pause]].
- Pardewale has no brand profile for the final checker; its first verdicts are provisional.

How to use it: `HOW TO USE.md`, "Start an ad set". Record of the work it came from: [[2026-12-30-pardewale-mid-funnel-work-record-28-to-30-december]]. Page format: [[creative-plan-page-format]].
