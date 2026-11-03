# system/ — Diorin Scaling

The CEO's scaling job, redesigned: rules and prompts encode Mehul's judgment (from 01-Diorin/Diorin/context/), the team + AI run the loop, Mehul only makes decisions machines and checklists can't.

## The weekly cycle

```
Mon AM   Team owners submit their checklist lines   (checklists/team-owner-checklist.md)
Mon 2PM  AI session: paste data into weekly-report-prompt → filled decision sheet
Mon      CEO opens the 4h Diorin block with the sheet: read scoreboard, tick decisions, write 3 lines of direction — then executes for the rest of the block
Tue–Sun  Team executes; ad-rules.md handles budget moves; escalation-rules.md guards emergencies
```

## Files

| File | What it is |
|---|---|
| [[process-map]] | Old process → new; what got automated/templated/delegated |
| [[ad-rules]] | Mechanical scale/kill/refresh budget rules (breakeven ROAS 2.0) |
| [[escalation-rules]] | What interrupts the CEO vs waits for Monday |
| [[weekly-report-prompt]] | Generates the filled decision sheet from raw exports |
| [[creative-briefs-prompt]] | Hook Lab findings → 5 ready-to-shoot Reels briefs |
| [[seo-briefs-prompt]] | GSC export → quick wins + 2 content briefs |
| [[ceo-decision-sheet]] | The one-pager the CEO actually reads |
| [[team-owner-checklist]] | Om / Jahan / marketplace / content daily duties, no CEO |
| `trackers/kpi-tracker.csv` | Weekly KPI log with target thresholds |
| [[example-cycle-2026-07-10]] | A real filled cycle — use as the reference standard |

## CEO time budget: 4h/day on Diorin (Mehul, 2026-07-10)

- Daily block: open with an escalation glance, then founder-only execution — funnel/conversion fixes, creative direction, internal tech, strategy. Allocation list: process-map.md "Where the 4h/day goes"
- Monday's block opens with the decision sheet; first Monday of the month adds the strategy review (pricing, margin, product bets, updating 01-Diorin/Diorin/context/economics.md)
- The sheet + rules replace the old ~25h/week of monitoring/reviewing, freeing the whole 4h/day for real work

## Improving the system (the 70% rule)

When an output is wrong, don't fix the output — fix the prompt/rule/checklist that produced it, so it's right forever. Every edit makes next week's sheet better.
