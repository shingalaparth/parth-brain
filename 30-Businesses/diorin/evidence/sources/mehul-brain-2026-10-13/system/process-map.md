# Process Map — Diorin Scaling: Current vs New

> Source: Process of Work.md (3–8 PM Diorin block, ~5 hrs/day = ~25 hrs/week) + Diorin/Diorin.md CEO responsibilities.
> CEO time: **4h/day on Diorin** (Mehul, 2026-07-10). Decisions are batched into the Monday sheet, done at the start of that day's block; the rest of every block is founder-only execution — see "Where the 4h/day goes" below. The sheet replaces monitoring, not work.

## Current process, step by step

| # | Step (what Mehul does today) | Time/wk | Verdict | Replaced by |
|---|---|---|---|---|
| 1 | Check keyword rankings + GSC manually | ~2h | **AUTOMATE** | Weekly report prompt pulls GSC exports → one-pager section |
| 2 | Review Meta Ads performance, decide budgets per campaign | ~4h | **AUTOMATE (rules)** | ad-rules.md — mechanical scale/kill/refresh thresholds; team executes |
| 3 | Monitor Instagram growth, influencer activity | ~2h | **TEMPLATE** | Jahan fills 5 lines in weekly report; CEO reads it |
| 4 | Review creative concepts / Reels one by one | ~4h | **TEMPLATE** | creative-briefs-prompt + quality-bar.md checklist; CEO approves batch weekly, doesn't ideate |
| 5 | Plan campaigns/content ideas from scratch | ~3h | **AUTOMATE** | Hook Lab findings → creative-briefs-prompt generates briefs |
| 6 | SEO content planning | ~2h | **AUTOMATE** | seo-briefs-prompt from GSC data |
| 7 | Customer support / packaging / dispatch review | ~3h | **KEEP HUMAN (not CEO)** | Delegated fully to Om via team-owner-checklist; escalation rules only |
| 8 | Team coordination, ad-hoc questions | ~3h | **TEMPLATE** | Escalation rules: what interrupts CEO vs waits for weekly cycle |
| 9 | Funnel/analytics deep dives | ~2h | **AUTOMATE** | KPI tracker + thresholds; report flags anomalies, CEO only sees reds |
| 10 | Strategy, pricing, new market/product calls | variable | **KEEP HUMAN (CEO)** | The Monday decision sheet — this IS the CEO decision job now |

## The new weekly cycle (Monday)

1. **Team/AI (before Monday 3 PM, zero CEO time):** Om + Jahan + marketplace team fill their checklist numbers → **Om** (owner per ../system-adoption.md; Mehul trains him weeks 1–2) pastes exports into `prompts/weekly-report-prompt.md` → AI produces the filled `ceo-decision-sheet.md` with pre-made recommendations, applying `ad-rules.md` automatically.
2. **CEO (start of Monday's 4h block):** read one-pager → tick approve/reject on each pre-made decision → write max 3 lines of direction → move to execution for the rest of the block.
3. **Team executes** decisions Tuesday–Sunday. Anything urgent mid-week follows `escalation-rules.md`.

## What the CEO stops doing

Watching dashboards, reviewing individual Reels, adjusting individual campaign budgets, answering routine team questions, planning content from scratch. The rules and prompts encode Mehul's judgment (from 01-Diorin/Diorin/context/: breakeven ROAS 2.0, quality bar, audience, positioning) so the team + AI can act without him.

## What only the CEO still does

Approve/kill decisions above thresholds, pricing/margin moves, new product bets, monthly strategy review (separate 60-min block, first Monday of month), anything in escalation-rules.md marked CEO-only.

## Where the CEO's 4h/day goes (execution, directed by the Monday sheet)

The old 5h/day was monitoring + reviewing + deciding. The new 4h/day is founder-only execution, in priority order set by each week's decision sheet:

1. **Funnel & conversion work** — checkout fixes, landing pages, Shopify improvements (hardest-open-problem: ATC→purchase leak)
2. **Creative direction** — setting the bar for the week's approved briefs, not reviewing every Reel
3. **Internal tech leverage** — SyncX/Hook Lab/automation features that remove team bottlenecks
4. **Monthly strategy block** (first Monday, 60 min) — pricing, margin (50%→60% push with Piyush), product bets
5. **Whatever the week's 🔴 flags demand**

Not allowed in the 4 hours: dashboard-watching, per-campaign budget fiddling (ad-rules.md owns that), routine team questions (escalation-rules.md owns that).

Up: [system index](README.md)
