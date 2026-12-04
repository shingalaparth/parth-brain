---
id: 6b0f7c1e-3f4a-4d8e-9b21-5a7c2e9d4f10
title: Journal
type: index
summary: Parth's daily journal — one entry per day, written at night from what Parth tells the AI, filed by year and month, with month and year summaries.
status: active
created: 2026-11-18
updated: 2026-12-04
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

**Sections:** Summary · **Landmark check** · Questions and answers · What I did (one `###` per area) · Wins · Problems · What I learned · Mind and feelings · Health · Money · People · Tomorrow · Filed elsewhere · Later notes · **My original words** (always last).
Leave out a section or check line that has nothing in it.

## How the AI writes the entry (rules)
1. **Date:** use the day Parth is describing. A message after midnight about "today" usually means the day before; ask if it is unclear.
2. **Create or open** the entry with `add.py new journal <date>`. If it already exists, add to it. Never make a second file for the same day.
3. **Write in Parth's voice** (first person, "I …"), in simple English. His exact words are kept separately at the bottom (see "Save his original words" below). Keep his meaning and fix voice-typing mistakes (see his voice-typing words). Do not add feelings or events he did not say.
4. **Labels:** what Parth says about his own day is owner-confirmed. Claims about other people or numbers from elsewhere are labelled **reported**, with where they came from.
5. **Fill the properties** (`summary`, `mood`, `energy`, `areas`, `people`) from what he said. Leave a property empty rather than guess.
6. **Landmark check (every entry), see below.**
7. **File the rest in its proper place and link back.** A new task goes to `40-Planning/tasks/`, a lesson to `60-Learning/lessons/`, money to [[20-Goals/money-scoreboard|the money scoreboard]], and business news to that business's hot note. List each one under **Filed elsewhere**. The journal tells the day; the other notes keep the facts.
8. **Past entries are not rewritten.** A correction goes under **Later notes** with its date.
9. **Summaries:** at the end of each month, write the month note's Summary: themes, wins, problems, average mood and energy, **which patterns ran most and which got weaker, integrity % (kept ÷ made)**, what to change. At the end of the year, write the year note's Summary. This is part of the monthly and yearly reviews.
10. **Private:** the journal is always `visibility: private`. Never share, publish or send an entry (the original words included), or quote it outside this brain, without Parth's OK for that action.
11. Run `python 90-System/tools/brain.py check`. It must say 0 errors.

### Save his original words (Parth 2026-12-02, owner-confirmed)
His whole day, in his own words, is useful later. So every entry ends with **My original words**:
- **Exactly as he said or pasted it**, one collapsed box per message: his journal, his answers to the question list, his replies, and any note he adds about that day. Nothing is fixed, shortened or reordered, voice-typing mistakes included. Only the paste wrapper is removed.
- **Put them at the very bottom**, after **Later notes**, as Obsidian callouts: `> [!quote]- My words (journal, told on 2 Dec)`, with every line starting `> `. Start from the template, which has the section.
- **The cleaned entry above stays the main text** and is what the AI reads first. It opens the original only when it needs the exact words: to check a voice-typing reading, to quote him, or in a review.
- **The original is never edited.** A correction goes under **Later notes**.
- **If the exact text is not available** (for example, only the AI's version exists), leave the box out. Never rebuild the original from memory.
- It is the most personal part of the entry. The privacy rule above covers it.

## The Landmark check: how the AI does it
Parth just talks about his day. He does not have to name the ideas; the AI finds them, first from the journal and then from his answers to the [[10-Me/journal/Journal#After the entry: the question list (Parth 2026-11-29, owner-confirmed)|question list]].
1. **Read first:** [[60-Learning/courses/landmark/forum/distinctions|distinctions]] (what each idea means and the *Spot it* question), the [[10-Me/patterns/Patterns|pattern library]] (his known patterns) and [[10-Me/patterns/identity-map|identity map]].
2. **Map the day** onto the eight check lines: story · racket · filter · looking good · excuse/assumption · identity/winning formula · integrity · new action. Quote the moment briefly ("4 pm, Mom came in during the client call"). Leave a line empty if nothing fits. Never force it.
3. **Who named it:** if Parth named it himself, write it plainly. If the AI is reading it from his words, end the line with *(AI read)*, so he can confirm or correct it next time.
4. **Known pattern?** Link its note and add its file name to `patterns:`. If Parth caught it in the moment and took the new action, also add it to `patterns_handled:`. **New pattern?** If it is clearly a repeat ("every time", "again") or the AI has seen it in 2 entries, create it: `add.py new pattern "Name" --as racket|story|filter|looking-good|excuse|identity|winning-formula`, with `pattern_state: candidate` until Parth confirms. **Exception (Parth 2026-12-04): if Parth names it himself** (he says "my story", "my racket", "my excuse", "my pattern" or "as per Landmark"), create the candidate the same day, even the first time. Before sending the result, search his words (journal and answers) for those phrases and check that each one is logged. Any other one-off stays only in the entry, and the result says so in one line.
5. **Integrity:** count the promises he mentions (to others and to himself, like "I'll finish by 9 pm"): `promises_made`, `promises_kept`. If one was broken, note how he will clean it up.
6. **New action:** for the main pattern of the day, write *what's so → so what → now what*: one concrete action for tomorrow. Put it under **Tomorrow** too.
7. **Log it in the pattern's own note:** add one line under **Log**, newest at the bottom: `- 2026-11-19 · 4 pm, Mom came in during the client call · caught it: no · new action: tell her calmly "2 minutes" → [[10-Me/journal/2026/2026-11/2026-11-19|19 Nov]]`. New facts about a pattern (a trigger, cost, payoff, root or age) go into that note or the identity map, labelled with the date.
8. **Update the counts:** run `python 90-System/tools/patterns.py report`. It rebuilds the one-page-per-kind pages (Rackets, Stories, Excuses …) and [[10-Me/patterns/Pattern report|Pattern report]] (this week, month, year, all time; top racket, story and excuse; month-by-month trend; integrity). `brain.py check` warns if you forget.

## After the entry: the question list (Parth 2026-11-29, owner-confirmed)
Parth's detailed day is only the starting point. A blind spot is not in the journal, because he has not seen it yet. So the AI questions him about the day to find it. It must be quick, without losing depth.

1. **Parth shares his day** in detail.
2. **The AI saves it** as he told it (all the rules above).
3. **The AI gives one list of 5 to 7 questions**, all at once, **never one question at a time**. He answers them together, by voice if he likes, and may skip any. **This is the only round of questions.**
4. **The AI analyses the journal and the answers together.**
5. **The AI tells him what it found.**
6. **The AI updates the records:** the entry, the pattern notes and logs, the [[10-Me/patterns/identity-map|identity map]], then `patterns.py report` and `brain.py check`.

### One round only, kept short (Parth 2026-11-29, owner-confirmed)
He journals every day. If it gets long or goes back and forth, he starts avoiding it. For now, while he builds the daily habit:
- **No follow-up questions** and no follow-up list. After his answers, give the result and stop. Do not end with a question or ask him to confirm.
- **Make the one list cover everything**, because there is no second chance to ask. Pick the day's one or two main moments and ask about them in short, plain questions, in this order:
  1. What happened, and the exact words said (facts, listening filter).
  2. What he told himself right then, and how he felt (story, racket).
  3. What he got from it, what it cost, and whether he acted or held back because of how someone would see him (payoff, cost, looking good).
  4. The first time he remembers this, what he decided then, and what mattered most to him in that moment (identity genesis, winning formula).
  5. What he had given his word on today, by what time, and what he kept (integrity).
- Fit the words to the real moment. Add a question (up to 7) only if the day has a second moment that matters.
- **What he does not answer is "not found".** Do not chase it. If the same thing comes up on another day, that day's list can cover it.

### What the questions look for
| Concept ([[60-Learning/courses/landmark/forum/distinctions|distinctions]]) | What to find |
|---|---|
| What happened vs story | The facts, and the meaning he added |
| Listening filter and looking good | What he heard instead of what was said; where he acted or held back because of other people |
| Racket | What keeps repeating with the same feeling; what he gets from it and what it costs him |
| Identity genesis | When he first remembers this, and what he decided then |
| Winning formula | What he is trying to prove, and to whom |

Also his **excuses and assumptions, integrity and authenticity**.

### How to ask
- Tie each question to a real moment from the day, or to something connected to it: a past incident, a repeated habit, or something he mentioned only briefly or left out.
- Ask for facts and exact words before meaning. Do not put the answer inside the question (not "did the 10 km irritate you?" but "what did you tell yourself then?").
- If you ask about the earlier Improve lines, write each one out in full inside the question. He may not remember them (Parth 2026-12-04: "I don't know what you are trying to say").
- Put the most questions where something shows up. **Never force all five concepts into one day.**
- Be direct and kind, and don't preach. If his words do not match each other, or he seems to be avoiding something, say so; before his answers put it in the question list, and after them put it in the result.

### Truth rule
**His answers decide what is true.** A guess by the AI is never recorded as his racket or identity: in the entry it ends with *(AI read)*, a pattern the AI spotted stays `candidate` until he confirms it, and the identity map gets only what he said.

### Where the answers go
Add them to that day's entry under **Questions and answers**, in his voice, then complete the Landmark check from them. His exact answers go into a box under **My original words**. If he answers on a later day, write the date he answered; the earlier text stays, and changed findings go under **Later notes**.

## What the AI says back in chat (every night)
**First reply, after saving:** short. Say what was saved, then give the question list. Leave the analysis until he has answered, so it does not steer his answers.

**After his answers:** keep the result **short**: the **Today's state** below, with the AI's guesses marked *(my reading)* and missing things marked *not found*, then the one main **blind spot** (if one showed up). **End with Improve tomorrow** (below). If he corrects or confirms a reading on his own, record it. If he says nothing, a reading stays *(AI read)*.
```
Today's state: 2026-11-19
Story:      …
Racket:     …   (ran 3× this month, caught 1×)
Filter:     …
Looking good: …
Identity / winning formula: …
Excuse:     …
Integrity:  4 made · 3 kept (75%)
This week so far: top racket … ×2 · top excuse … ×3   (from the Pattern report)
Saved: 10-Me/journal/2026/2026-11/2026-11-19.md · filed: 1 task, 1 pattern update

Improve tomorrow (don't repeat → do instead):
1. Don't …  → …
```
If he does not answer or says to skip the questions, give the Today's state from the journal alone. It still ends with Improve tomorrow.

### The ending: Improve tomorrow (Parth 2026-11-29, owner-confirmed)
The last thing in the result is **never a question or a follow-up list**. It is the improvement he should know, so he does not repeat it the next day.
- **1 to 3 lines**, the most important first: *don't do this → do this instead*. Keep each line short and plain, so he can remember it.
- Take them only from what happened that day: his words or readings he confirmed. Never add a line just to reach three.
- The first line is the Landmark check's **new action**. Put the same lines under **Tomorrow** in the entry.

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
