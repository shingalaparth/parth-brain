---
name: creative-funnel-flow
description: Run the whole ad-making flow for any brand from one start message - say back, competitor and own-data research, short summary, funnel-checked ideas, hooks and copy, making plan, statics and videos, second-AI check, one HTML page - and stop at each point where Parth chooses. Use when Parth says "start creative flow", "make creatives for this brand", "I want 6 statics and 6 videos for BOF", "MOF / TOF / BOF creatives", "do it like Pardewale", "continue the flow", or gives a brand, a funnel stage and a number of ads. For one single part only (only hooks, only a funnel check, only one static) use that part's own skill or agent.
---

# Creative funnel flow

The manager. It runs 11 steps in order, calls the right agent, and stops when a person must decide. It comes from the Pardewale work of 28 to 30 December 2026: 12 steps, 24 mistakes ([[2026-12-30-pardewale-mid-funnel-work-record-28-to-30-december]]). Parth said yes to build it on 2026-12-30.

**The one rule:** never pass a stop without his answer. A yes at one stop is not a yes for the next. "Go with your picks" covers the open stop only.

## Read first
1. [references/start-card.md](references/start-card.md): what he must give, and the start message.
2. [references/making-rules.md](references/making-rules.md): the rules every agent and every ad follows.
3. The brand: its hot note, decisions, `context/<brand>-funnel-card.md`, and its own creative skill (Pardewale `pardewale-ad-creatives`, Diorin `diorin-video-editing`, `diorin-quality-bar`).
4. `90-System/mistakes.md`, and `python 90-System/tools/learning.py status --business <b>`.

## The 11 steps

| # | Step | Do | Stop |
|---|---|---|---|
| 1 | Say back | Repeat the job in 3 to 5 lines. Ask once, together, only for the must-haves that are missing. Say what you will read and what you cannot see | **"yes, start"** |
| 2 | Stage and competitors | Explain the stage from [references/stage-guide.md](references/stage-guide.md). Save competitor ads with `mlabs-client-research` (20 + 20 for the top 3 brands, fewer for the rest), then `competitor-ad-researcher` | - |
| 3 | Our own data | Read only: Meta results, store orders, carts, best sellers, reviews, ad comments, old winners. Check the connected store first and never switch it. Open each ad and every product picture before saying what is wrong with it | - |
| 4 | Research summary | One screen in chat: what stops buyers (top 3, with proof), what worked before, what competitors do, what we can make with our footage, how many AI clips and credits it may need | **"ok, next"** |
| 5 | Ideas | `creative-strategist` writes about a third more than asked, then `funnel-fit-checker` scores them. Drop what does not fit the stage or cannot be made. Show the rest: doubt, why, reference, product, funnel score, footage, your pick | **he selects** |
| 6 | Copy | Only for selected ideas. `ad-copywriter`: 5 lines per static. `hook-writer`: 5 hooks per video. `ad-script-writer`: 2 bodies and 3 CTAs per video, the plain CTA first. `hook-tester` scores with the product-ad scorecard | **he selects** |
| 7 | Making plan | Statics: `image-graphic-designer`, options A and B with a drawing and a Pinterest reference (`static-ad-creatives`). Videos: `ad-script-writer` joins his choices into the final script, then `video-maker` gives every shot a source. Show: his words beside our script, the product list for the set, credits | **he approves** (A or B, each script) |
| 8 | Make | Statics: the 1:1 of each in ChatGPT (`static-ad-creatives`). Clips in Google Flow, voice in ElevenLabs, video with the brand's video skill (none for this brand: the recipe in `pardewale-ad-creatives/references/video-build.md` and `flow-broll.md`, with this brand's facts). List every finished file in `inputs/finished.md` with a frame sheet and transcript for videos. A new look: one full-size sample first and wait. More credits than he approved: ask | - |
| 9 | Check | `creative-reviewer` in a fresh agent that did not make the ads, with `brand-creative-approval`. Fix, then show him the files. After his ok: make the 9:16 of every static, check those too, and `ad-copywriter` writes the final ad text from the finished files | **"all ok"** or changes |
| 10 | Page | One HTML page in the fixed format, `50-How-To/creative-plan-page-format.md` | **"good"** |
| 11 | Launch | Hand over files, ad texts and the first test plan. Upload or launch only after Mehul's yes for this launch. When results come, write them on the funnel card and in the learning log | **Mehul's yes** |

Steps 5 and 7 need pictures: put them on the page (the same page grows from step 5 on) and give a short list in chat. Steps 1, 4 and 6 are chat only.

## How to talk at a stop
- Three things: what I did, what I found, what I need from you. Short, simple English.
- Number everything, so he can answer "keep 2, drop 1, mix 3 and 4".
- Mark your own pick. Give one question, not five.
- A list of changes from him: say back what each one becomes, then do all of them.
- A remark about quality means "better", not "never". Do not turn it into a ban.

- If he says the ideas are bad or all the same, do not rewrite them. Go outside the category: show real ads of brands whose creatives look very different, and wait for his direction (Parth 2026-12-30, Diorin).

## Skills used inside the flow do not stop again
- `mlabs-client-research`: step 1 is the say-back. Use only its parts on finding, counting and saving competitor ads.
- `static-ad-creatives`: products come from the start card, and its board of two options with references **is** step 7. No extra product or reference stop.
- `pardewale-ad-creatives`, `diorin-video-editing`: their "one sample first" is the new-look sample of step 8. Their checks run before step 9.
- `funnel-fit`: step 5. Its HTML report is not needed; the scores go on the page.

## Agents
How to call each one, what it reads and writes: [references/handoff.md](references/handoff.md). An agent type that is not loaded in this session: run a general agent with "Read `.claude/agents/<team>/<name>.md` and do exactly that job", never do the job from memory. Checkers (`funnel-fit-checker`, `hook-tester`, `creative-reviewer`) never see the maker's reasons, only the work.

## Save and continue
- At the first yes: `add.py new project "<Brand> <stage> creatives <month>" --area <brand> --match ...`. Plan and page in `strategy/`, scripts in `scripts/`, finished ads in `execution/`, each choice in `decisions/` in the same turn.
- The project's home note has a section **Flow status**: step now, what he chose, what waits, the job folder. Update it at every stop.
- "Continue the flow": read that section, say in two lines where we are, and go on from that step. Do not start again.
- One chat per brand and stage. The page is shared: change the live file, only your own part, never from an old copy.

## After changing an agent or a skill
Run `python .claude/skills/creative-funnel-flow/scripts/check_paths.py` from the brain root (every named file must exist), then `skills.py record <skill>`.

## Never
- Money, launch, upload, message or account change without a yes for that action.
- A made-up review, a fake test, an AI before and after, a price not read that day.
- A changed word in his script. Write "your line -> my line -> why" and wait.
