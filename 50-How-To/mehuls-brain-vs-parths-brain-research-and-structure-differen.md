---
id: 60356660-d5c1-4c46-b5ac-fbb6577c3bf4
title: "Mehul's brain vs Parth's brain: research and structure differences"
type: method
summary: "What Mehul's brain does for research and structure that Parth's brain does not (read 2026-12-15, reported)"
up: "[[ai-skills|AI skills — what each one does]]"
status: active
created: "2026-12-15"
updated: "2026-12-17"
visibility: private
---
Up: [[ai-skills|AI skills — what each one does]]

# Mehul's brain vs Parth's brain: research and structure differences

**Use it for:** deciding which of Mehul's research habits and skills Parth's brain should copy.
**Proven in:** not a tested method. A read-only comparison. Source: `E:\Business\Brains\mehul_brain` read on 2026-12-15 (last sync commit 2026-12-14). Everything below is **reported** (read from his files) unless marked *interpretation*. His brain changes daily, so re-read before relying on a number.

## Update 2026-12-17 (measured)
- Since this comparison, Parth's brain copied `prompt-upgrade`, `youtube-creator-research`, `ecom-brand-audit`, `d2c-ads-plan`, `diorin-m4-ads-check` and `gmail-filter`, and took Mehul's newer `diorin-quality-bar` and `verification-before-shipping`. The skill lines below are older than this; [[ai-skills]] has the live list.
- Markdown notes outside `99-Archive`: Parth 417, Mehul 6,006.

## What is different

| Area | Mehul's brain | Parth's brain |
|---|---|---|
| Size and shape | 6,478 notes. One pillar per world: `01-Diorin`, `06-MLabs`, `07-HabitMile`, `03-Clients`, `00-Shared` and more | 462 notes. Organised by life area (`10-Me` … `90-System`), one folder per business under `30-Ventures` / `35-Work-for-Others` |
| Purpose | Two goals only (Diorin to ₹100 Cr, mlabs Growth); "every task serves one of these" | Whole life: goals, journal, learning, three own ventures, work for others |
| Where research goes | `00-Shared/research-raw-content/` keeps **verbatim raw captures** (creator transcripts, SaaS creators, mobile-app creators). A pipeline turns them into cards, claims and topic pages. The Creator Marketing Brain: 955 videos → 7,722 cards → 3,600 claims → 15 topic pages; a script checks every quote matches the transcript | Research goes into a short `evidence/` note per business, labelled (owner-confirmed / measured / reported / interpretation / hypothesis). Learning goes to `60-Learning` with `## Parts you can use`, and `learning.py` records where each part was used |
| Research skills only he has | `youtube-creator-research` (list and transcribe a channel with yt-dlp, no API keys), `add-new-creator`, `creator-brain-refresh`, `running-daily-ai-trend-scan` (3 new, de-duplicated ideas a day), `failure-archaeology` (check what was already tried before proposing), `hardest-open-problem`, `prompt-upgrade`, `ecom-brand-audit`, `ecom-profit-engine` | none of these |
| Skills only Parth has | | `diorin-listing`, `mlabs-motion-edit`, `watch` (used only when asked) |
| Skills both have | `creative-lanes-roadmap`, `diorin-quality-bar`, `meta-audit`, `meta-research`, `mlabs-analytics`, `verification-before-shipping`: near-identical (6–12 changed lines; Parth's copies only add Windows path notes). `diorin-video-editing` has diverged (about 245 changed lines). `mlabs-revenue` was not compared (his copy is a single file) | same |
| Automation | Scheduled "Hermes" agent jobs on a server: daily learning-video watch, weekly D2C watch, SEO watchtower, escalation watcher, daily scans. Results go to Notion and Slack | Nothing scheduled in the brain. Research happens when Parth asks |
| Before the work | `prompt-upgrade`: a rough request becomes a short brief posted first, then the work | Parth's own phrases from `HOW TO USE`; no brief step |
| Save rules | Frontmatter plus a line in the folder `_index.md`, `vault-lint.py`, `hot.md` → `index.md` routing, work only on `main`, auto-sync from a server | `add.py new`, `links.py fix` so links go both ways, `brain.py check` must exit 0, a line in the activity log every turn, dated copy to `99-Archive/` before a change, no commits unless Parth asks |
| Tasks | Notion `#Actions` is the main channel (owner decision 2026-10-09), mirrored in `00-Home/tasks.md`; a daily `task-watch` agent closes tasks with evidence | One note per task in the business folder; `Tasks.md` is only a view; no second list in Notion |
| Durable facts | In the vault, not in `~/.claude` memory | In the vault, plus Claude memory files for how Parth likes to work |

## Researching one brand: Mehul's method (reported, read 2026-12-15)
His brain has no single "name + website" run. It has four pieces:
1. **Brand profiles (outside brands).** `00-Shared/Ecom Brand Breakdown Vault/`: 55 profiles from 66+ transcripts of one practitioner. Each profile: product and offer, landing pages and CRO, creative, a "Steal this" checklist, links to pattern notes. Revenue figures are the practitioner's claims.
2. **`ecom-brand-audit` (own or client brands).** One brand, one dated file, advisory only. Steps: resolve the brand and its Meta/store accounts → read the vault playbooks fresh → pull live evidence (Meta 30 and 90 days, store orders, AOV, conversion, pixel vs orders, mobile site) → score /100 in 8 sections with one line of evidence per item → top 5 break points → 30-day test backlog (each row with a kill threshold and a loss cap in the brand's currency) → 90-day roadmap → "What this audit could not see". An unreachable source is written `not verified` and is not scored 0.
3. **`meta-research` (competitor ads).** Same skill as Parth's copy: Ad Library, only ads running 60+ days, name the gap.
4. **`UNIVERSAL-BUSINESS-MARKETING-BRAIN-GUIDE`.** Every source gets an id and every claim a record. Confidence is four visible dimensions (authority, freshness, completeness, agreement), and every fact has a freshness class (volatile, operational, strategic, structural, policy-dependent).
Also: a weekly D2C watch of named competitors (each finding is STEAL NOW / WATCH / IGNORE, at most 2 STEAL NOW a week, a tactic seen at a second brand moves up), and `prompt-upgrade` first (a short brief is posted before the work).

**Main differences from a name + website run (*interpretation*):**
- His audit needs live data (Meta, Shopify, pixel). With only a name and a website most of it would be `not verified`, so it fits your own or a client's brand, not a stranger's.
- His method stores the method in the vault and the skill only runs it. A run reads the playbooks fresh and never answers from memory.
- It ends in decisions (ranked break points, a test backlog with kill rules, a roadmap). A pure outside-in report ends in findings and gaps.
- Rule "convert, don't import": thresholds written for US stores are restated in the brand's currency and economics (Diorin: breakeven ROAS 2.0, target 2.5) before they count.
- Parth's copy of `ecom-brand-audit` was skipped on 2026-10-13 with a blanket reason. The skill itself says it is read-only. Re-opening it is Parth's call.

## Worth borrowing (*interpretation*)
1. **Raw capture first, then a verified summary.** Keep a transcript or source untouched and check every quote against it. Parth's `evidence/sources/` allows this but it is rarely used.
2. **`youtube-creator-research`.** List and transcribe a creator. Check first that Parth's PC has yt-dlp, ffmpeg and whisper (the `watch` skill needs the same).
3. **`failure-archaeology` as a pattern only.** Parth has no list of what was tried and dropped per venture. Do not copy Mehul's version: it is built from his `04-Me/` files, and Parth's rule is never to copy `04-Me/`.
4. **`prompt-upgrade`.** Useful for long voice-typed requests. Needs a prompt brain (`00-Shared/Prompting-Master-Brain`, external, MIT).
5. **Daily trend scan and weekly D2C watch.** Only worth it for a venture Parth is actively growing, and it needs a scheduler.

## What `brain.py check` already reports (2026-12-15, measured)
- **New at Mehul, not copied or skipped yet:** `add-new-creator`, `brain-team`, `creator-brain-refresh`, `diorin-m4-ads-check`, `gmail-filter`, `prompt-upgrade`, `youtube-creator-research`.
- **Updated at Mehul:** `diorin-quality-bar` and `verification-before-shipping` (taking them with `--force` overwrites Parth's changes; the old version is archived).
- **People:** `15-People/mehul-kalathiya.md` is out of date; `people.py refresh` fixes it.
- **Skipped on purpose on 2026-10-13** (reason in `90-System/skills-registry.csv`: "Mehul's own or changes ad accounts"): `failure-archaeology`, `hardest-open-problem`, `running-daily-ai-trend-scan`, `ecom-brand-audit`, `ecom-profit-engine`, `project-orientation`, `decision-rules`, `d2c-ads-plan`, `d2c-ads-launch`, `meta-ads-stairway`, `meta-cycle`, `meta-launch`, `meta-scaling-optimizer`, `running-ai-app-pipeline`, `running-diorin-weekly-cycle`. Re-opening any of them is Parth's call.

## Steps to adopt one
1. Run `python 90-System/tools/skills.py status`, then `python 90-System/tools/skills.py copy <skill>`. Never write in Mehul's brain.
2. Change any Mac or server paths in the copy, then run `skills.py record <skill>` and update [[ai-skills]].

## Checks before done
- Source re-read the same day; numbers are dated snapshots.
- Nothing copied from his `04-Me/` and nothing written in his brain.
- Brain check exits 0 after saving.
