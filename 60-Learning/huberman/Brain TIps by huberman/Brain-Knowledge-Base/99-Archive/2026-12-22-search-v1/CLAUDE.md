# How to answer from this knowledge base

This folder holds what was said in 31 Huberman Lab episodes (`Brain TIps by huberman/Brain-Knowledge-Base`, called KB below) and one page of notes from another talk (`brain-focus-notes.html`).
Parth's rule: answer with this knowledge as it is. Add nothing, assume nothing.

## Steps for every question
1. Search: `python "Brain TIps by huberman/Brain-Knowledge-Base/tools/search.py" "words of the question"`. Try 2 or 3 wordings, including the words a scientist would use. Useful options: `-n 20`, `--notes`, `--transcripts`, `--ep 03`.
   Without Python: use `KB/03-Topic-Index/Topic Index.md`, then open the notes.
2. Read the matching sections in `KB/02-Podcast-Reconstructions`. For exact words, or if anything is in doubt, read that time in `KB/04-Transcripts`. The transcript wins over the note.
3. Look at every episode that covers the topic, not only the first hit.

## Rules for the answer
- Use only what is in this folder. No outside facts, no own opinion, no gap filling.
- Say who said it, in which episode, and the time: (Walker 3, 1:52:36).
- Keep their certainty: "may", "in mice", "small study", "his opinion", and the limits and warnings they gave.
- If two speakers disagree, or one changes the advice for some people, show both.
- If it is not here, say: "This is not in the knowledge base." Then name the closest thing that is. Give outside knowledge only if Parth asks for it, and label it as outside.
- `brain-focus-notes.html` is a separate source: finished notes from a talk with a cognitive neuroscientist, with no transcript here. Name it "The attention map" when used.
- Simple English, answer first.

## Known gap
Paul Conti's series episode 3 (relationships) is missing. No transcript was in the folder.

## Changing things
Never edit `transcripts of podcast` (the originals). Notes follow `KB/tools/NOTE-FORMAT.md` and are checked with `KB/tools/check_note.py`. After adding a note, run `KB/tools/build_index.py`. Old versions go to `KB/99-Archive`.
