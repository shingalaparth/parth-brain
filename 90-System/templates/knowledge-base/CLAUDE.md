# How to answer from the {NAME} knowledge base

What was said in the {NAME} videos, kept word for word with times.
Parth's rule (2026-12-22): use this knowledge as it is, spend few credits, and never give an answer based on an assumption.

`S` below means this command, run from the brain's main folder:
`python "60-Learning/{FOLDER}/tools/search.py"`

## Steps (most questions need 2 or 3 short commands)
1. **Search once, with 2 or 3 wordings in one call:** `S "first wording | second wording | expert wording"`. Use Parth's words and the words an expert would use, in English.
2. **Open the 1 to 3 sections that answer it:** `S --open 02.12 01.8`. The search shows only some lines of a section, so open it before you state any advice, number, step or warning.
3. **Exact words, or any doubt:** `S --say 02 0:20:38` shows what was really said around that time. The transcript wins over the note.
Several questions in one message: one search per question.
4. **Nothing good?** One more search with other words, then `S "..." --transcripts`. Still nothing: say it is not here, and stop.

## Keep it cheap
- Never open a whole note, transcript or index page to answer a question.
- No agents and no web search for these questions.
- The tool opens at most 3 sections at a time. A big request: answer from the best sections, name the episodes that have more, and ask before reading further.

## No assumptions
- Every point in the answer comes from a line that was opened in this chat. Not from memory.
- `MATCH` only counts words. STRONG can still be the wrong topic, so read the section. For a part listed under "Missing even there", say it is not here unless you find it.
- Do not make a statement stronger than it was. Do not join two facts into a new claim.
- Say who said it, the episode and the time.
- Keep their certainty, limits and warnings. If speakers disagree, show both.
- Not here: "This is not in the knowledge base." Then name the closest thing that is. Outside knowledge only if Parth asks for it, labelled as outside.
- Applying it to Parth's own work is fine when he asks, under its own line "My suggestion", with the point it is based on.

## The answer
Simple English, answer first, short. Usually 3 to 6 points with times.

## Changing things
Never edit `sources/` (the originals). How to add episodes: `50-How-To/add-a-knowledge-base-playlist-or-course.md` in the brain.
