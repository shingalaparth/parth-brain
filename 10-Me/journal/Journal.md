---
id: 6b0f7c1e-3f4a-4d8e-9b21-5a7c2e9d4f10
title: Journal
type: index
summary: Parth's daily journal — one entry per day, written at night from what Parth tells the AI, filed by year and month, with month and year summaries.
status: active
created: 2026-11-18
updated: 2026-11-19
visibility: private
---
Up: [[10-Me/Me|Me]]

# Journal

**One entry per day.** At night I tell the AI how my day went, and the AI writes it here. Every entry includes a **Landmark check**: the stories, rackets and filters that ran that day ([[60-Learning/courses/landmark/forum/The Landmark Forum|why]]). The journal is the record of my life and work, day by day. It is also the daily note: there is no second daily file.

![[90-System/views/Journal.base#Recent]]

## The structure
```
10-Me/journal/
├── Journal.md                  ← this note: how the journal works
└── 2026/
    ├── 2026.md                 ← year note: the year's summary + its months
    └── 2026-11/
        ├── 2026-11.md          ← month note: the month's summary + its days
        ├── 2026-11-18.md       ← one entry per day
        └── 2026-11-19.md
```
- **One folder per year and one per month.** A month never holds more than 31 files, so it stays fast even after 10 years.
- **Each year and month folder has its own note.** It is named after the folder and holds that period's summary. An AI reads the summaries first and opens single days only when it needs detail.
- **File name = the date** (`YYYY-MM-DD.md`), so the entries sort by themselves.

## An entry
Template: `90-System/templates/journal.md`. Create one with `python 90-System/tools/add.py new journal today` (or a date `2026-11-18`), or with the Obsidian **Daily notes** button.

| Property | Holds |
|---|---|
| `date` | the day the entry is **about** (not the day it was typed) |
| `summary` | one line: the day in a sentence |
| `mood`, `energy` | 1–5 (1 = very bad, 3 = normal, 5 = great); empty if Parth did not say |
| `sleep_hours`, `work_hours` | numbers, if Parth said them |
| `areas` | venture / work-for / client folders touched that day (`mlabs-growth`, `diorin`, …) or `me` |
| `people` | `15-People` file names of the people in the day (`parth-bhanderi`, …) |
| `patterns` | `10-Me/patterns` file names of the patterns that ran today (`racket-irritated-when-mom-interrupts-my-call`, …) |
| `patterns_handled` | the ones from `patterns` I **caught** and answered with the new action (must also be in `patterns`) |
| `promises_made`, `promises_kept` | whole numbers: my word given today, and kept (integrity) |

**Sections:** Summary · **Landmark check** · What I did (one `###` per area) · Wins · Problems · What I learned · Mind and feelings · Health · Money · People · Tomorrow · Filed elsewhere · Later notes.
Leave out a section or check line that has nothing in it.

## How the AI writes the entry (rules)
1. **Date:** use the day Parth is describing. A message after midnight about "today" usually means the day before; ask if it is unclear.
2. **Create or open** the entry with `add.py new journal <date>`. If it already exists, add to it. Never make a second file for the same day.
3. **Write in Parth's voice** (first person, "I …"), in simple English. Keep his meaning and fix voice-typing mistakes (see his voice-typing words). Do not add feelings or events he did not say.
4. **Labels:** what Parth says about his own day is owner-confirmed. Claims about other people or numbers from elsewhere are labelled **reported**, with where they came from.
5. **Fill the properties** (`summary`, `mood`, `energy`, `areas`, `people`) from what he said. Leave a property empty rather than guess.
6. **Landmark check (every entry), see below.**
7. **File the rest in its proper place and link back.** A new task goes to `40-Planning/tasks/`, a lesson to `60-Learning/lessons/`, money to [[20-Goals/money-scoreboard|the money scoreboard]], and business news to that business's hot note. List each one under **Filed elsewhere**. The journal tells the day; the other notes keep the facts.
8. **Past entries are not rewritten.** A correction goes under **Later notes** with its date.
9. **Summaries:** at the end of each month, write the month note's Summary: themes, wins, problems, average mood and energy, **which patterns ran most and which got weaker, integrity % (kept ÷ made)**, what to change. At the end of the year, write the year note's Summary. This is part of the monthly and yearly reviews.
10. **Private:** the journal is always `visibility: private`. Never share, publish or send an entry, or quote it outside this brain, without Parth's OK for that action.
11. Run `python 90-System/tools/brain.py check`. It must say 0 errors.

## The Landmark check: how the AI does it
Parth just talks about his day. He does not have to name the ideas; the AI finds them.
1. **Read first:** [[60-Learning/courses/landmark/forum/distinctions|distinctions]] (what each idea means and the *Spot it* question), the [[10-Me/patterns/Patterns|pattern library]] (his known patterns) and [[10-Me/patterns/identity-map|identity map]].
2. **Map the day** onto the eight check lines: story · racket · filter · looking good · excuse/assumption · identity/winning formula · integrity · new action. Quote the moment briefly ("4 pm, Mom came in during the client call"). Leave a line empty if nothing fits. Never force it.
3. **Who named it:** if Parth named it himself, write it plainly. If the AI is reading it from his words, end the line with *(AI read)*, so he can confirm or correct it next time.
4. **Known pattern?** Link its note and add its file name to `patterns:`. If Parth caught it in the moment and took the new action, also add it to `patterns_handled:`. **New pattern?** If it is clearly a repeat ("every time", "again") or the AI has seen it in 2 entries, create it: `add.py new pattern "Name" --as racket|story|filter|looking-good|excuse|identity|winning-formula`, with `pattern_state: candidate` until Parth confirms. A one-off stays only in the entry.
5. **Integrity:** count the promises he mentions (to others and to himself, like "I'll finish by 9 pm"): `promises_made`, `promises_kept`. If one was broken, note how he will clean it up.
6. **New action:** for the main pattern of the day, write *what's so → so what → now what*: one concrete action for tomorrow. Put it under **Tomorrow** too.
7. **Log it in the pattern's own note:** add one line under **Log**, newest at the bottom: `- 2026-11-19 · 4 pm, Mom came in during the client call · caught it: no · new action: tell her calmly "2 minutes" → [[10-Me/journal/2026/2026-11/2026-11-19|19 Nov]]`. New facts about a pattern (a trigger, cost, payoff, root or age) go into that note or the identity map, labelled with the date.
8. **Update the counts:** run `python 90-System/tools/patterns.py report`. It rebuilds the one-page-per-kind pages (Rackets, Stories, Excuses …) and [[10-Me/patterns/Pattern report|Pattern report]] (this week, month, year, all time; top racket, story and excuse; month-by-month trend; integrity). `brain.py check` warns if you forget.

## What the AI says back in chat (every night)
After saving, reply with a short **Today's state**:
```
Today's state: 2026-11-19
Story:      …
Racket:     …   (ran 3× this month, caught 1×)
Filter:     …
Looking good: …
Excuse:     …
Integrity:  4 made · 3 kept (75%)
This week so far: top racket … ×2 · top excuse … ×3   (from the Pattern report)
New action for tomorrow: …
Saved: 10-Me/journal/2026/2026-11/2026-11-19.md · filed: 1 task, 1 pattern update
```
Then ask **one** question at most, only if it helps him see something (for example, "What did that irritation get you: being right?"). Be honest and kind, and don't preach.

## Years
```base
filters:
  and:
    - file.inFolder("10-Me/journal")
    - 'type == "journal-period"'
    - 'unit == "year"'
views:
  - type: table
    name: Years
    order:
      - file.name
      - summary
    sort:
      - property: file.name
        direction: DESC
```
