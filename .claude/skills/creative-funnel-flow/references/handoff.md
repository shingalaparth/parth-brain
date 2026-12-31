# Hand-over between agents

**Job folder** (work files, outside the brain, kept so a job can go on another day): a new folder `_flow\YYYY-MM-DD-<stage>\` in the brand's work folder on D: (Pardewale: `D:\Exported video from capcut\1 Mehul_labs\Ai edits\2 MLabs\Clients\Pardewale\`). Write its path in the project's **Flow status**. Finished ads go to the brand's normal batch folder, not here.

**Call an agent:** `brand: <brand>. job folder: <path>. stage: <stage>. Read 00-brief.md first. Do only: <one line>.` Name the files it may read. Give a checker the work, never your opinion of it.

**The chain.** "lead" is you, the one running the flow. Every file a step reads was written by a step above it. `scripts/check_paths.py` checks this table against the agent files.

| Step | Who | Reads | Writes |
|---|---|---|---|
| 1 | lead | his message, brand notes | `00-brief.md`, `inputs/footage.md`, `inputs/parth-words.md`, `choices.md` |
| 2 | lead | Ad Library, with `mlabs-client-research` | `inputs/competitor-ads.md` |
| 2 | competitor-ad-researcher | `inputs/competitor-ads.md` | `competitor-ad-researcher.md` |
| 3 | lead | Meta, store, website, read only | `inputs/our-results.md`, `inputs/reviews.md`, `inputs/products.md` |
| 4 | lead | everything above | `research-summary.md` |
| 5 | creative-strategist | `research-summary.md`, `competitor-ad-researcher.md`, `inputs/our-results.md`, `inputs/reviews.md`, `inputs/footage.md`, `inputs/products.md`, `inputs/parth-words.md` | `creative-strategist.md` |
| 5 | lead | `creative-strategist.md` | `inputs/ideas.md` |
| 5 | funnel-fit-checker | `inputs/ideas.md`, `inputs/footage.md` | `funnel-fit-checker.json` |
| 6 | ad-copywriter | `creative-strategist.md`, `choices.md`, `inputs/reviews.md`, `inputs/parth-words.md`, `inputs/products.md`, `competitor-ad-researcher.md` | `ad-copywriter.md` |
| 6 | hook-writer | `creative-strategist.md`, `choices.md`, `competitor-ad-researcher.md`, `inputs/reviews.md`, `inputs/parth-words.md`, `inputs/products.md` | `06-hooks.md` |
| 6 | ad-script-writer | `creative-strategist.md`, `choices.md`, `inputs/parth-words.md`, `inputs/products.md`, `inputs/footage.md` | `ad-script-writer.md` |
| 6 | hook-tester | `06-hooks.md`, `ad-copywriter.md`, `ad-script-writer.md`, `inputs/parth-words.md` | `07-hook-scores.md` |
| 7 | ad-script-writer | `choices.md`, `06-hooks.md` | `final-scripts.md` |
| 7 | image-graphic-designer | `creative-strategist.md`, `ad-copywriter.md`, `choices.md`, `inputs/products.md` | `image-graphic-designer.md` |
| 7 | video-maker | `final-scripts.md`, `inputs/footage.md`, `inputs/products.md` | `video-maker.md` |
| 8 | lead | `image-graphic-designer.md`, `video-maker.md`, `final-scripts.md` | `inputs/finished.md` |
| 9 | creative-reviewer | `inputs/finished.md`, `creative-strategist.md`, `choices.md`, `final-scripts.md` | `creative-reviewer.md` |
| 9 | ad-copywriter | `inputs/finished.md`, `choices.md` | `ad-text-final.md` |

**What the lead writes**
- `00-brief.md`: brand, stage, counts, language, sizes, date, what is already solved, where the funnel card is.
- `inputs/competitor-ads.md`: one row per saved ad: brand, link, start date, days running, copies, format, first line, what is seen, what is said. Agents cannot watch a video, so "seen" and "said" come from the frames and the transcript.
- `inputs/ideas.md`: the idea cards only (id, idea in two lines, format, product, footage), without the strategist's stage or reasons, so the checker judges freshly.
- `choices.md`: every answer he gave, with the step and the time. After step 5 the ideas he kept, after 6 the lines, after 7 A or B.
- `inputs/finished.md`: file, idea id, size, and for a video its frame sheet (one frame a second) and transcript.

**Rules**
- Agents of the same step run together; the next step waits.
- Read each file before showing it: the count asked, sources, no banned claim. Send it back with the exact fault, twice at most.
- Funnel card: `<brand folder>/context/<brand>-funnel-card.md`. None: write it first from the brand's own files (shape: Pardewale's card) and tell him. Today only Pardewale and Diorin have one.
- Brand profile for the reviewer: `<brand folder>/context/<brand>-creative-profile.md`. None exists in our brain yet, so verdicts are `PROVISIONAL` and cover claims, identity and destination. Diorin's draft is in Mehul's brain: `E:/Business/Brains/mehul_brain/01-Diorin/Diorin/Creative/creative-guidelines.md` (read only).
