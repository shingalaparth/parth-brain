---
id: c37dc0b7-e9ea-4b76-b659-19cb72870e17
title: Patterns
type: index
summary: My pattern library — the stories, rackets, filters, looking-good habits, excuses, identity patterns and winning formulas that run me (Landmark Forum), one folder and one readable page per kind, counted from the journal.
status: active
created: 2026-11-19
updated: 2026-11-19
visibility: private
---
Up: [[10-Me/Me|Me]]

# Patterns

**The automatic patterns that run my life.** I learned to see them in [[60-Learning/courses/landmark/forum/The Landmark Forum|the Landmark Forum]]; the meaning of each kind is in [[60-Learning/courses/landmark/forum/distinctions|the distinctions]]. My life map of where they come from: [[10-Me/patterns/identity-map|Identity map]].

## Open one page per kind
Each page shows **every pattern of that kind in one place**: what it is, its story, the new action, how often it ran this week, month, year and all time, and its latest log lines.

| Kind | Page | It is |
|---|---|---|
| Rackets | [[10-Me/patterns/rackets/Rackets\|Rackets]] | The same reaction, every time, that bothers me |
| Stories | [[10-Me/patterns/stories/Stories\|Stories]] | What happened, plus the meaning I added |
| Excuses | [[10-Me/patterns/excuses/Excuses\|Excuses]] | Excuses and assumptions I keep using ("not the right time") |
| Filters | [[10-Me/patterns/filters/Filters\|Filters]] | Always-already listening: what I hear instead of what is said |
| Looking good | [[10-Me/patterns/looking-good/Looking good\|Looking good]] | Holding back to look good or avoid looking bad |
| Identity | [[10-Me/patterns/identity/Identity\|Identity]] | A trait built by an early incident (identity genesis) |
| Winning formula | [[10-Me/patterns/winning-formula/Winning formula\|Winning formula]] | A moment or sentence I keep living to prove |

**All the counts together** (top racket, top story, top excuse; month-by-month trend; integrity): [[10-Me/patterns/Pattern report|Pattern report]].

![[10-Me/patterns/Pattern report#At a glance]]

## How it is built
```
10-Me/patterns/
├── Patterns.md            ← this page
├── Pattern report.md      ← all counts (generated)
├── identity-map.md        ← my life map: age 5–10, 10–15, 15–25, winning formula
├── rackets/
│   ├── Rackets.md         ← the one page for all rackets (generated)
│   ├── racket-irritated-when-mom-interrupts-my-call.md
│   └── racket-who-is-he-to-correct-me.md
├── stories/  Stories.md + story-….md
├── excuses/  Excuses.md + excuse-….md
├── filters/  …   looking-good/  …   identity/  …   winning-formula/  …
```
- **A small note per pattern** (`racket-….md`) holds its trigger, story, cost, payoff, root, new action and a dated **Log**, with one line for each day it ran. It is the one place the AI writes, so the counting stays exact and the journal can link to it.
- **The kind page** (`Rackets.md` …) is rebuilt from those notes every night by `python 90-System/tools/patterns.py report`. Read it, but don't edit it.
- **When a log gets long** (about 200 lines, roughly a year of a daily pattern), the AI moves the older lines into `<pattern> log <year>.md` next to the note and links it from the note. The kind page always shows the latest 5 lines.

## Every night
The journal lists the patterns that ran that day (`patterns:`) and the ones I caught and answered with a new action (`patterns_handled:`). The AI adds a dated line to each pattern's **Log** and rebuilds the pages. Over months I can see a pattern getting weaker. That is the proof that the knowledge is becoming character.

## All my patterns
![[90-System/views/Patterns.base#Patterns]]

## States (`pattern_state`)
- `candidate`: the AI spotted it and I have not confirmed it yet
- `active`: I confirm it runs me
- `dissolving`: I catch it and take the new action more and more
- `dissolved`: it has not run for a long time (keep the note as history)

New pattern: `python 90-System/tools/add.py new pattern "Name" --as racket` (or story, excuse, filter, looking-good, identity, winning-formula). It goes into its kind folder and onto the kind page by itself.
