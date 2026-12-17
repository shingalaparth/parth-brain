# R4 tools (2026-12-17): filmed first line + generated voice + motion cards

Made for the four R4 reels. Paths inside point at the R4 clips and at that session's scratch folder; change them for a new set.

| File | Does |
|---|---|
| `tts.py` | The voice prompts, checked for digits and Hindi number words |
| `words.py`, `words_hi.py` | Word times of each voice take (Hindi mode for Hinglish takes) |
| `prep.py` | Trims pauses, speeds slightly, times every script word (char alignment), writes `vo.wav` + `timing.json` |
| `hook.py` | The opening clip: HDR to normal colour, neutral grade, picture retimed to the voice (MFCC DTW), TV blur behind the speaker, rupee coins behind the speaker |
| `build.py` | Writes one HyperFrames project per reel from `timing.json` |
| `mix.py` | Voice + sound effects from `D:\EDITING raw` + ducked music, -14 LUFS |

Order (v1): `prep.py` → `hook.py` → `build.py` → render → `mix.py`. v1 was rejected (picture retimed to the voice).

Order (v2, use this): `vc_prep.py` → Voice Changer → `prep2.py` → `hook2.py` → `build2.py` → render → `vo2.py` → `mix2.py` → mux.

Lessons: the mouth-opening/loudness correlation is not a useful lip check (real footage scores near zero too); hide inactive scenes with `display:none` so capture stays light; break caption groups at sentence/beat changes.
