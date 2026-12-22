---
id: aefef2ad-99bd-4852-a634-3b7488b0aa19
title: "Add a knowledge base (playlist or course)"
type: method
summary: "Steps to save a playlist, course or set of talks word for word, the same way as Huberman, and to add more episodes later."
up: "[[ai-skills|AI skills — what each one does]]"
status: active
created: "2026-12-22"
updated: "2026-12-22"
visibility: private
---
Up: [[ai-skills|AI skills — what each one does]]

# Add a knowledge base (playlist or course)

**Use it for:** a playlist, course or set of talks Parth wants kept word for word and asked from later (Parth 2026-12-22: "the same type, I will add some other next, like Meta ads or creative things").
**Proven in:** [[2026-12-22-huberman-knowledge-base|Huberman knowledge base]] (31 episodes, `60-Learning/huberman/`).

## A new topic (new playlist or course)
1. From the brain's main folder, make the folder: `python 90-System/tools/kb_new.py "Meta Ads"`. It makes `60-Learning/meta-ads/` with the tools, and `sources/`, `transcripts/`, `notes/`, `index/`.
2. Copy the transcript files into `sources/` (leave Parth's own files where they are). They need time stamps (tactiq or YouTube transcript text). Only video links given: get the captions first. No transcript possible: tell Parth, do not write notes from memory.
3. Write one line per file in `episodes.txt`: `01 | Guest — Title | start of the file name`. One speaker only: use that speaker's name. The title becomes a file name: keep it under 80 characters and without `| : ? * / \ " < >`.
4. From that folder run `python tools/build_transcripts.py`. Every line must say "same words".
5. Write one note per episode in `notes/`, named `01 Guest — Title.md`, following `tools/NOTE-FORMAT.md`. Read the transcript in `transcripts/` in parts; never write from memory. For many episodes: one subagent per episode on Sonnet, at most 8 at a time (Parth's PC has 8 GB RAM).
6. Run `python tools/check_note.py all` and fix what it lists. Only advert gaps may stay. A "numbers not heard" entry is fine when the number is only a list or section number.
7. Run `python tools/build_index.py`.
8. Entry note: `python 90-System/tools/add.py new lesson "<Name> knowledge base" --area me`, with what it covers, where it is, and the parts table.
9. Add the new knowledge base to the list in rule 5 of "Learn, use, link" in `CLAUDE.md` and `AGENTS.md` (name, folder, topics).
10. `links.py fix`, `brain.py check`, `add.py log`.

## More episodes for one that exists
- Made with `kb_new.py`: steps 2 to 7 for the new files only; continue the numbers (the next free id) (step 4 rebuilds all transcripts; that is fine).
- Huberman (older layout): put the file in `60-Learning/huberman/Brain TIps by huberman/transcripts of podcast/`, add one line to `EP` in `Brain-Knowledge-Base/tools/episodes.py`, then run the same three tools from `Brain-Knowledge-Base/`, and write the note in `02-Podcast-Reconstructions/`.

## Asking questions
Each knowledge base has its own `CLAUDE.md` with the steps: one search, open at most 3 sections, answer only from what was said.

## Checks before done
- Every transcript says "same words".
- `check_note.py all` shows only advert gaps.
- A test question finds the new episode with `tools/search.py`.
- The originals in `sources/` are unchanged.
