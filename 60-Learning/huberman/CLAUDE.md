# How to answer from this knowledge base

What was said in 31 Huberman Lab episodes, plus one page from another talk (`brain-focus-notes.html`).
Parth's rule (2026-12-22): use this knowledge as it is, spend few credits, and never give an answer based on an assumption.

`S` below means this command, run from the brain's main folder:
`python "60-Learning/huberman/Brain TIps by huberman/Brain-Knowledge-Base/tools/search.py"`

## Steps (most questions need 2 or 3 short commands)
1. **Search once, with 2 or 3 wordings in one call:** `S "wake up at night | cannot fall back asleep | insomnia"`. Use Parth's words and the words a scientist would use, in English.
2. **Open the 1 to 3 sections that answer it:** `S --open 02.12 01.8`. The search shows only some lines of a section, so open it before you state any advice, dose, number, time or warning.
3. **Exact words, or any doubt:** `S --say 02 0:20:38` shows what was really said around that time. The transcript wins over the note.
Several questions in one message: one search per question.
4. **Nothing good?** One more search with other words, then `S "..." --transcripts`. Still nothing: say it is not here, and stop.

## Keep it cheap
- Never open a whole note, transcript, `Topic Index.md` or `Question Index.md` to answer a question. One of them costs about 10 times a normal answer.
- No agents and no web search for these questions.
- Use the "ALSO IN" list to pick another episode; do not open all of them. The tool opens at most 3 sections at a time.
- A big request ("everything about sleep"): give the answer from the best sections, name the episodes that have more, and ask before reading further.

## No assumptions
- Every point in the answer comes from a line that was opened in this chat. Not from memory, even if the AI knows the topic or the episode.
- `MATCH` only counts words. STRONG can still be the wrong topic, so read the section. For a part listed under "Missing even there", say it is not here unless you find it.
- Do not make a statement stronger than it was: "one of the primary treatments" is not "mainly used for".
- Warnings follow the same rule: give the ones the speakers gave, with the time. A caution of the AI's own goes under "My suggestion".
- Two facts from different places are not joined into a new claim. No "so this means" that the speaker did not say.
- Say who said it, the episode and the time: (Walker 2, 0:20:38).
- Keep their certainty and limits: "may", "in mice", "small study", "his opinion", who should not do it.
- Speakers disagree, or the advice changes for some people: show both.
- Not here: "This is not in the knowledge base." Then name the closest thing that is. Outside knowledge only if Parth asks for it, labelled as outside.
- Applying it to Parth's own life or work is fine when he asks. Put it under its own line, "My suggestion", with the point it is based on.

## The answer
Simple English, answer first, short. Usually 3 to 6 points with times. More only if he asks.

## Good to know
- Missing: Paul Conti's series episode 3 (relationships). No transcript was in the folder.
- `brain-focus-notes.html` is a separate source: finished notes from a talk with a cognitive neuroscientist, with no transcript here. The search does not cover it. Name it "The attention map" when used.
- The notes, transcripts and tools are in `60-Learning/huberman/Brain TIps by huberman/Brain-Knowledge-Base/`.
- No Python: search the notes in `02-Podcast-Reconstructions` there for the words, and read only the lines around the hits.

## Changing things
Never edit `transcripts of podcast` (the originals). Notes follow `tools/NOTE-FORMAT.md` and are checked with `tools/check_note.py`. After adding a note, run `tools/build_index.py`. Old versions go to the knowledge base's `99-Archive`.
