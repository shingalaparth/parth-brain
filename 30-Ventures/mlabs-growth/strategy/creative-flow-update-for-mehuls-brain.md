---
id: b5d116d5-1535-4efe-9309-8ee4e04f2547
title: "Creative flow update for Mehul's brain"
type: strategy
summary: "Exact list of what Mehul's server brain should add for the creative funnel flow: new files, additions per agent, name mapping, what stays Mehul's choice"
area: mlabs-growth
up: "[[MLabs Growth strategy|MLabs Growth strategy]]"
status: active
created: "2026-12-30"
updated: "2026-12-30"
visibility: private
---
Up: [[MLabs Growth strategy|MLabs Growth strategy]]

# Creative flow update for Mehul's brain

**DONE 2026-12-30: added directly to Mehul's brain, commit `8d59b08d` on `main`** (28 files: 15 new, 13 with added lines, 0 lines removed). Parth has write access. It was done a little differently from the list below: each agent got one own section "In a creative funnel flow job" in place of changed lines, `mlabs-client-research` and `pardewale-ad-creatives` were not copied, and the owner's words file is called `owner-words.md` there. Mehul has not reviewed it yet. The text below is the plan as it was.

**For the AI that works in Mehul's brain on the server.** Written 2026-12-30 in Parth Shingala's brain, after Parth said "i want to update in mehul brain also". It lists what was built here and what to add on Mehul's side. Nothing was written into Mehul's brain from this PC: the copy here is read only. Mehul's own rules win over this note. The agent texts below are from Parth's copies; paths that start with `E:/Business/Brains/mehul_brain/` there are plain paths on Mehul's side.

Background: [[2026-12-30-creative-funnel-flow-built-for-all-brands|what was built and why]] · [team page with one real example](2026-12-30-creative-flow-brief-for-team.html) · [[2026-12-30-pardewale-mid-funnel-work-record-28-to-30-december|the Pardewale work it came from]].

## 1. What it is
One flow of 11 steps to make a set of ads for any brand and funnel stage, with a stop each time the owner chooses: say back, competitors, own data, short summary, funnel-checked ideas, lines and hooks, making plan, making, second check, one page, launch. It is W12 seen from the creative side, with seven owner stops, the funnel check before any copy, and the rules from Parth's 24 corrections.

## 2. New files to copy (from Parth's repo, same content, your own paths)
| From Parth's repo | What it is | Note for Mehul's side |
|---|---|---|
| `.claude/skills/creative-funnel-flow/SKILL.md` | The manager skill, 11 steps | Change folder names to yours; job folder = your `agent-work/` convention; "Parth chooses" = the owner of the job |
| `.claude/skills/creative-funnel-flow/references/start-card.md` | What the owner gives at the start | As it is |
| `.claude/skills/creative-funnel-flow/references/stage-guide.md` | The three stages in simple words | As it is |
| `.claude/skills/creative-funnel-flow/references/making-rules.md` | Rules for every ad: his words, products, sizes, shot sources, AI clips | Could also become team rules in `00-Shared/Brain-Team-Workflows/ads-creative-team.md` |
| `.claude/skills/creative-funnel-flow/references/handoff.md` | Who reads and writes which file | **Map the file names to W12, see section 4** |
| `.claude/skills/creative-funnel-flow/references/hook-scorecard-product-ads.md` | Hook scorecard for product ads, 8 checks | Sits beside `00-Shared/Content-Expert-Kit/scorecard.md`, which stays for teaching reels |
| `.claude/skills/creative-funnel-flow/scripts/check_paths.py` | Checks that every named file exists and that the chain is connected | Change the root paths |
| `.claude/skills/static-ad-creatives/` (whole folder, with `references/formats.md`) | Parth's way of making statics, plus Fraser Cottrell's 15 formats | Not in Mehul's brain today. Step 7 and 8 use it |
| `.claude/skills/mlabs-client-research/SKILL.md` | Finding, counting and saving competitor ads | Not in Mehul's brain today. Step 2 uses it |
| `.claude/skills/pardewale-ad-creatives/` | Pardewale video and static recipe | Only if Pardewale ads are made from the server |
| `50-How-To/creative-plan-page-format.md` | The fixed HTML page format (the Pardewale creative guide) | Put it where your how-to notes live |

## 3. Additions to the ten agents Mehul already has
Do not replace Mehul's agent files with Parth's: Parth's copies have another header (his folders, no `agent-rules.md`). Add only the lines below, in the same sections. In Parth's copies the header also tells each agent to read the making rules and to write only for the ideas in `choices.md`; on Mehul's side that belongs in the team rules or in each agent's "Read".

### `ad-copywriter`  (`.claude/agents/ads/ad-copywriter.md`)
Add:
```
- **In a creative funnel flow job** also: `choices.md` (which ideas, and later which line he chose), `inputs/reviews.md` (buyers' words), `inputs/parth-words.md`, `inputs/products.md` (live prices and links), `competitor-ad-researcher.md` (lines that are crowded).
```
In place of:
```
6. For a still ad write the exact words on the image: headline of 7 words or fewer, one support line, button. The text and the image must not repeat each other. For a carousel ad write headline and body for each card, in swipe order.
7. The button and last line name the real destination (team rule 7).
8. Speak about the situation, not a private trait. "Tired after long drives?", not "You have a bad back".
9. Swap test: put a rival's name in. If the line still works, rewrite it.
```
write:
```
6. For a still ad write the exact words on the image: headline of 7 words or fewer, one support line, the next step in words. No drawn button and no "Shop now" on the picture (Parth); the button is only the one Meta shows. The text and the image must not repeat each other. For a carousel ad write headline and body for each card, in swipe order.
7. The button and last line name the real destination: ad and page show the same product, price, offer and next step. The first CTA is plain ("See the price", "Order yours"); clever ones are extra.
8. In a creative funnel flow job, step 6: only this, no primary texts yet. 5 lines per static, each with a line for the picture (7 words or fewer), one support line, a next step, and one line on which doubt it answers. Mark your best.
9. Final ad text comes last (step 9), in `ad-text-final.md`, after the picture or video is approved: open the finished files listed in `inputs/finished.md`, and write 2 primary texts and 2 headlines for each as in point 3. Open the finished file, then write the text above the ad and the headline so they add to it and do not repeat it. Never leave a finished ad without text.
10. Speak about the situation, not a private trait. "Tired after long drives?", not "You have a bad back".
11. Swap test: put a rival's name in. If the line still works, rewrite it.
```

### `competitor-ad-researcher`  (`.claude/agents/ads/competitor-ad-researcher.md`)
In place of:
```
2. Collect 10 to 20 live ads. An ad library page often does not open for a tool. If it does not, use the export; never describe an ad you did not see.
```
write:
```
2. Study the ads the lead saved: `inputs/competitor-ads.md` has one row per ad, with what is seen and said (the flow takes up to 20 videos and 20 statics for each of the top 3 rivals, fewer for the rest). No saved ads: collect 10 to 20 live ads yourself. An ad library page often does not open for a tool. If it does not, use the export; never describe an ad you did not see.
```
In place of:
```
4. Rank by days running. 60 days or more means `worth studying`. It does not prove profit. Several versions of one idea is a second sign.
```
write:
```
4. Rank by days running. 60 days or more means `worth studying`. It does not prove profit. Several versions of one idea is a second sign. For every ad you call strong, write why in one line: days, copies, or both.
```
In place of:
```
6. Build the grid: angles down, formats across. Mark each cell `crowded`, `some`, `empty`.
7. Name 3 to 5 gaps. For each, check the brand's claims file: can we say it truly and show proof?
8. Note one thing on their pages that our page lacks.
```
write:
```
6. Mark each ad TOF, MOF or BOF by what the viewer must already know, and show which types fit the stage in the brief.
7. Build the grid: angles down, formats across. Mark each cell `crowded`, `some`, `empty`.
8. Name 3 to 5 gaps. For each, check the brand's claims file: can we say it truly and show proof?
9. Note one thing on their pages that our page lacks.
```

### `hook-tester`  (`.claude/agents/content-team/hook-tester.md`)
In place of:
```
`06-hooks.md`, `04-hooks-found.md`, `01-voice.md`. `00-Shared/Content-Expert-Kit/scorecard.md`, the Hook section. `00-Shared/Hooks-Expert-Kit/00-Map/Hook-Map.md`. The brand's results file and claims file.
```
write:
```
`06-hooks.md`, `04-hooks-found.md`, `01-voice.md`. In a creative funnel flow job also `ad-copywriter.md` (lines for statics) and `ad-script-writer.md` (CTAs). `00-Shared/Content-Expert-Kit/scorecard.md`, the Hook section. `00-Shared/Hooks-Expert-Kit/00-Map/Hook-Map.md`. The brand's results file and claims file.
## Which scorecard
Product ad (hooks, first lines on statics, CTAs): `.claude/skills/creative-funnel-flow/references/hook-scorecard-product-ads.md`, all 8 checks, its verdict words and its CTA rule. MLabs or other teaching reels: the Content kit scorecard, as below. Name the one you used in the second line of your file.
```
In place of:
```
1. Score each hook with the scorecard's hook checks exactly as written there. Each check is yes or no. Show the points per check.
2. Then mark, without changing the score: `repeats a losing pattern`, `duplicate` (of another hook or the board), `needs context`, `not how they talk` (against `01-voice.md`).
```
write:
```
1. Score each hook with the scorecard's hook checks exactly as written there. Each check is yes or no, or 0, 1, 2 on the product-ad scorecard. Show the points per check.
2. Then mark, without changing the score: `repeats a losing pattern`, `duplicate` (of another hook or the board), `needs context`, `not how they talk` (against `01-voice.md` or `inputs/parth-words.md`), `too clever`.
```
In place of:
```
4. Pick the top 3 per post and one wild card (lower score, different family) worth testing.
5. For near misses write a fix note that says what is wrong. Do not rewrite the hook yourself.
6. Suggest one A/B pair per post: two hooks from different families.
```
write:
```
4. A line Parth gave is scored but never failed for style; say what worries you and leave it to him.
5. Pick the top 3 per post and one wild card (lower score, different family) worth testing.
6. For near misses write a fix note that says what is wrong. Do not rewrite the hook yourself.
7. Suggest one A/B pair per post: two hooks from different families.
```
In place of:
```
- Per post: table of # | score | points per check | marks | verdict (`top`, `wild card`, `keep`, `fix`, `fail`).
```
write:
```
- Per post: table of # | score | points per check | marks | verdict (`top`, `wild card`, `keep`, `fix`, `drop`, `fail`).
```

### `hook-writer`  (`.claude/agents/content-team/hook-writer.md`)
Add:
```
**In a creative funnel flow job** read these instead of the three numbered files: `creative-strategist.md` (only the ideas named in `choices.md`), `competitor-ad-researcher.md` (first lines rivals use: do not repeat the crowded ones), `inputs/reviews.md` (her own words), `inputs/parth-words.md` (his lines, kept as they are), `inputs/products.md`. The three numbered files belong to organic content jobs.
```
In place of:
```
For each post in the plan write 10 hooks:
```
write:
```
For each post in the plan write 10 hooks. For a product ad, write the number the brief gives (the flow asks for 5 per video) and follow "For a product ad" below:
```
In place of:
```
1. Use at least 4 different hook families. No two hooks share the same sentence shape.
```
write:
```
1. Use at least 4 different hook families (3 when only 5 hooks are asked). No two hooks share the same sentence shape.
```
In place of:
```
4. Meet as many of the scorecard's hook checks as the line allows.
```
write:
```
4. Meet as many of the scorecard's hook checks as the line allows (product ad: the product-ad scorecard named below).
```
Add:
```
## For a product ad
- The subject is her situation with this product, not a lesson. The product or the doubt is named within the first line.
- Match the stage in the brief: a stranger gets a new thing, a person who knows us gets her doubt, a person with a cart gets the last question.
- Say it as she would say it aloud. A clever line is an extra, not the first one.
- Score yourself against `.claude/skills/creative-funnel-flow/references/hook-scorecard-product-ads.md` before you hand over; it replaces the Content kit scorecard for product ads.
```
In place of:
```
Per post, a table: # | spoken hook in the brand's language | plain English meaning | first-frame text (6 words or fewer) | what the viewer sees in the first second | family | built on (file and line it comes from).
```
write:
```
Per post, a table: # | spoken hook in the brand's language | plain English meaning | first-frame text (6 words or fewer) | what the viewer sees in the first second | family | built on (file and line it comes from). In a flow job the first column is the idea id and hook id (`C03-H1`).
```
In place of:
```
10 hooks per post. 4 or more families per post. Every number has a source or the `sample` label. No hook repeats one already on the brand's board.
```
write:
```
The number the brief asks, or 10 per post. 4 or more families when there are 10, 3 or more when there are 5. Every number has a source or the `sample` label. No hook repeats one already on the brand's board.
```

### `ad-script-writer`  (`.claude/agents/creative/ad-script-writer.md`)
Add:
```
## In a creative funnel flow job
- Read also `choices.md`, `inputs/parth-words.md`, `inputs/products.md` and `inputs/footage.md`.
- **Step 6:** no hooks, `hook-writer` writes them. 2 bodies and 3 CTAs per selected video. The two bodies differ in how they persuade, not in words. The first CTA is plain and asks for one thing.
- **Step 7:** read `choices.md`, `06-hooks.md` and your own step 6 file, and join the hook, body and CTA he chose into the final script. Do not improve them. Write it to **`final-scripts.md`**; leave `ad-script-writer.md` as it is, so the options are not lost.
- **His points first.** Start the file with a table: his point (exact words) | my line | same, softer, left out or added. Everything that is not "same" is a question for him. Add no point he did not give.
- Products come from the set's product list, not from the page that is easiest to quote.
- Give each line a wished source: `our clip`, `photo`, `website`, `motion`, `AI clip`, `to film`. `video-maker` settles it.
- Numbers for the voice are written as spoken words.
```
In place of:
```
- The three hooks are different kinds and carry version ids.
```
write:
```
- The three hooks are different kinds and carry version ids (not in a flow job: there `hook-writer` owns the hooks).
```

### `creative-reviewer`  (`.claude/agents/creative/creative-reviewer.md`)
In place of:
```
- `.claude/skills/brand-creative-approval/SKILL.md` sections 1, 3 and 4: the profile, the seven checks, the verdict rules, the learning log.
- The brand's creative profile: the file named under "Creative review slots" in the brand file. None: judge claims, identity and destination only, and mark verdicts `PROVISIONAL`.
- `creative-strategist.md` for what each creative should do, and the files to judge: `ad-copywriter.md`, `ad-script-writer.md`, `ad-variation-maker.md`, `image-graphic-designer.md`, `carousel-designer.md`, `video-maker.md` or finished files in `inputs/`.
```
write:
```
- `.claude/skills/brand-creative-approval/SKILL.md` (our copy) sections 1, 3 and 4: the profile, the seven checks, the verdict rules, the learning log.
- The brand's creative profile: `<business or client folder>/context/<brand>-creative-profile.md`, or the file the brief names. None: judge claims, identity and destination only, and mark verdicts `PROVISIONAL`.
- `creative-strategist.md` for what each creative should do, and the files to judge: `ad-copywriter.md`, `ad-script-writer.md`, `ad-variation-maker.md`, `image-graphic-designer.md`, `carousel-designer.md`, `video-maker.md` or finished files in `inputs/`. **In a creative funnel flow job** `inputs/finished.md` lists every finished file with its size, frame sheet and transcript; `choices.md` says what he chose; `final-scripts.md` is the script each video must match word for word.
```
In place of:
```
5. Check the set: do the creatives test different ideas, or one idea several times?
6. Check that each does the job on its concept card and has all four parts.
7. Give the exact fix: the new line, second or position, and the agent that owns the file.
8. Write a prediction for each approved creative against a past result. No history: `no prediction`.
9. Law and platform rules are for `policy-compliance-checker`.
```
write:
```
5. Check the set: do the creatives test different ideas, or one idea several times? Is one product in every ad? Are both sizes there for every static (in the second round, after his ok on the 1:1)?
6. Go through "Before Parth sees it" in the making rules, line by line. Zoom in on faces, hands, prints and corners.
7. Check that each does the job on its concept card and has all four parts.
8. Give the exact fix: the new line, second or position, and the agent that owns the file.
9. Write a prediction for each approved creative against a past result. No history: `no prediction`.
10. Law and platform rules are for `policy-compliance-checker`.
```

### `creative-strategist`  (`.claude/agents/creative/creative-strategist.md`)
Add:
```
- **In a creative funnel flow job** `inputs/our-results.md` and `inputs/reviews.md` stand in for the analyst and voice-of-customer files. `inputs/footage.md`: what we have. `inputs/products.md`: products to show. `inputs/parth-words.md`: his own ideas, which become cards as he said them. `research-summary.md`: what Parth said yes to.
```
In place of:
```
6. Choose as many as the plan's money can judge, no more. Mix: one close to a proven idea, the rest new.
7. Give ids `C01`, `C02`. Continue from the highest id in the ad names of the export or in the brand's `experiment-log.md`. Neither at hand: write `id start unverified`.
8. Fill a card for each, with all four parts of team rule 6 and one question the result will answer.
9. Name the maker for each: `ad-copywriter` for words, `ad-script-writer` for video, then the designer or video agent.
10. Review mode: per concept, what we expected, what happened, keep, change. Drop an angle only after the number of fair tries the skill sets.
```
write:
```
6. Give the number in the brief plus about a third more, so Parth can choose. Mix: one or two close to a proven ad, the rest new. Every idea must fit the stage in the brief.
7. Each idea is possible with `inputs/footage.md`, store photos, website recordings, motion or an AI clip that only shows a feeling. If it needs a shoot we do not have, put it under "Needs a shoot", not in the list.
8. Give ids `C01`, `C02`. Continue from the highest id in the ad names of the export or in the brand's `experiment-log.md`. Neither at hand: write `id start unverified`.
9. Fill a card for each, with all four parts of "Every idea needs" in the making rules and one question the result will answer.
10. Name the maker for each: `ad-copywriter` for words, `ad-script-writer` for video, then the designer or video agent.
11. Review mode: per concept, what we expected, what happened, keep, change. Drop an angle only after the number of fair tries the skill sets.
```
In place of:
```
- Concept card: id | avatar | what they know | problem | angle | why this solves it | offer | proof and source | format and size | first-second idea | destination | question it answers | expected sign | maker.
```
write:
```
- Concept card: id | avatar | what they know | problem | angle | why this solves it | offer | proof and source | format and size | first-second idea | product shown | reference ad (link or file) | footage: `have`, `AI clip`, `photo`, `needs a shoot` | destination | question it answers | expected sign | maker.
```

### `funnel-fit-checker`  (`.claude/agents/creative/funnel-fit-checker.md`)
Add:
```
In a creative funnel flow you run **before** any copy is written, on the idea cards in `inputs/ideas.md`, so judge the idea and not missing words. Name every idea that fits another stage than the brief asks.
```
In place of:
```
8. Fill what each creative needs: proof, footage, offer, page.
```
write:
```
8. Fill what each creative needs: proof, footage, offer, page. If `inputs/footage.md` is in the job folder, compare: write in `footage` first `have`, `AI clip is fine` or `cannot make now`, then the reason. Something that must prove look, colour, darkness, size or fit can never be `AI clip is fine`. `cannot make now` gives Ready 0 and is named in the hand-back.
```
In place of:
```
Whether a finished ad is good enough is `creative-reviewer`'s job. Turning a chosen variation or idea into a full concept card is `creative-strategist`'s. Name them; do not do their work.
```
write:
```
Whether a finished ad is good enough is `creative-reviewer`'s job. Turning a chosen variation or idea into a full concept card is `creative-strategist`'s. Name them; do not do their work (those two agents are in Mehul's brain, not installed here).
```
In place of:
```
One JSON object, valid JSON, no comments, plain text in every string (no markdown, no HTML). The lead turns it into the HTML report with `05-Automation/funnel-fit-report.py`, which also counts, ranks and checks it, so do not add counts or ranks yourself.
```
write:
```
One JSON object, valid JSON, no comments, plain text in every string (no markdown, no HTML). The lead turns it into the HTML report with `.claude/skills/funnel-fit/scripts/funnel-fit-report.py`, which also counts, ranks and checks it, so do not add counts or ranks yourself.
```
In place of:
```
Three lines at most: the file you wrote, the main finding, and what blocks the set. Then one line for the lead: `Next: python3 05-Automation/funnel-fit-report.py render <path of the json> <path of the html>`.
```
write:
```
Three lines at most: the file you wrote, the main finding, and what blocks the set. Then one line for the lead: `Next: python .claude/skills/funnel-fit/scripts/funnel-fit-report.py render <path of the json> <path of the html>`.
```

### `image-graphic-designer`  (`.claude/agents/creative/image-graphic-designer.md`)
In place of:
```
- Ads: the concept card in `creative-strategist.md` and the words in `ad-copywriter.md`. Posts: `14-pack.md` or `08-scripts.md`. New versions: `ad-variation-maker.md`.
```
write:
```
- Ads: the concept card in `creative-strategist.md` and the words in `ad-copywriter.md`. Posts: `14-pack.md` or `08-scripts.md`. New versions: `ad-variation-maker.md`. **In a creative funnel flow job** the line he chose for each static is in `choices.md`; product photos and prices are in `inputs/products.md`.
```
In place of:
```
4. Set the order of the eye: focal point, headline, proof or product, button. Headline 7 words or fewer.
5. Ads: one layout per version id, for each size in the defaults file. Rebuild the layout for each size, not a crop. Posts: two layouts that differ in idea.
6. Check it at phone size: contrast at least 4.5 to 1, key content inside the safe area (team rule 8).
```
write:
```
4. Set the order of the eye: focal point, headline, proof or product, next step in words. No drawn buttons and no "Shop now" (Parth). Headline 7 words or fewer.
5. Ads: two options per static, A and B, that differ in picture idea. Choose the format first from `.claude/skills/static-ad-creatives/references/formats.md`. Name the person, clothes, room and light in each option, so Parth sees them before making. Sizes 1:1 and 9:16: rebuild the layout for each, not a crop. Posts: two layouts that differ in idea.
6. Check it at phone size: contrast at least 4.5 to 1, key content inside the safe area ("Sizes" in the making rules).
```
In place of:
```
- Per image: id | one message | layout, top to bottom | exact words | image prompt | source photo | colours and fonts with source | alt text.
```
write:
```
- Per image: id | option A or B | format number | one message | person, clothes, room | layout, top to bottom | exact words | image prompt | source photo | colours and fonts with source | alt text.
```

### `video-maker`  (`.claude/agents/creative/video-maker.md`)
In place of:
```
- The script: `ad-script-writer.md` for ads, `14-pack.md` or `08-scripts.md` for posts, `ad-variation-maker.md` for new versions. No script: stop and ask for one.
```
write:
```
- The script: `ad-script-writer.md` for ads, `14-pack.md` or `08-scripts.md` for posts, `ad-variation-maker.md` for new versions. No script: stop and ask for one. **In a creative funnel flow job** the script is `final-scripts.md`, what we have is in `inputs/footage.md`, and products with their photos are in `inputs/products.md`.
```
In place of:
```
6. Give each shot one source: existing file, film it (angle, light, action), `b-roll-finder`, `product-photo-maker` or `ai-presenter-maker`. A generated shot never stands for proof.
```
write:
```
6. Give each shot one source from the making rules: `our clip`, `photo`, `website`, `motion`, `AI clip` or `to film`. For an AI clip write the start picture and the action, and follow "AI clips". A generated shot never stands for proof.
```
In place of:
```
8. Mark safe areas (team rule 8). Sound goes to `voiceover-artist`, captions to `caption-subtitle-maker`.
```
write:
```
8. Mark safe areas ("Sizes" in the making rules). Sound goes to `voiceover-artist`, captions to `caption-subtitle-maker`.
```
Add:
```
- Product list for the whole set: video | products. No product in every video.
- Credits: number of AI clips, credits each, total.
```

## 4. File names: Parth's flow against W12
| Parth's flow | W12 | |
|---|---|---|
| `inputs/footage.md` | `inputs/assets.md` | Same thing: what we have to film or show |
| `inputs/reviews.md` | `inputs/customer-words.md`, `voice-of-customer-miner.md` | Buyers' own words |
| `inputs/our-results.md` | `inputs/past-ads.csv`, `ad-performance-analyst.md` | What worked before |
| `inputs/competitor-ads.md` | `inputs/competitor-ads.csv` | One row per saved ad, with what is seen and said |
| `inputs/products.md` | part of `inputs/offer-and-limits.md` | Products to show, live price, link, photo |
| `inputs/parth-words.md` | none | The owner's own lines, kept word for word |
| `inputs/ideas.md` | none | Idea cards without stage labels, for the funnel check |
| `choices.md` | none | Every answer the owner gave at a stop |
| `final-scripts.md` | `ad-script-writer.md` | The joined script, kept apart from the options |
| `inputs/finished.md` | "finished files in `inputs/`" | Finished files with frame sheet and transcript |
| `ad-text-final.md` | part of `ad-copywriter.md` | Written after the picture is approved |

Parth's flow leaves out W12's `ad-campaign-planner`, `policy-compliance-checker`, `ad-launcher`, `budget-guard` and `approval-desk`: on his side Mehul decides money and launch. On Mehul's side they stay, after step 9.

## 5. Mehul's choice, not decided here
1. One teacher for the funnel check (Chase Chappell) with own results first: kept.
2. The new product-ad scorecard: use it, or change it.
3. 20 videos and 20 statics for each of the top 3 competitors, where `competitor-ad-researcher` says 10 to 20 in all.
4. Statics: 1:1 first, 9:16 after the owner's ok (Parth's rule).
5. Whether this becomes its own workflow, or changes W12.

## 6. Not to do
- Do not change any ad account, store or live ad.
- Do not copy Parth's money notes, journal or personal folders. Only the files named here.
- Diorin work is on pause on Parth's side since 2026-12-30.
