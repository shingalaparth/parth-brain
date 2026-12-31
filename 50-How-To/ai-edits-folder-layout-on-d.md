---
id: d9eff354-dcf6-4e7e-a17b-a6519049c940
title: "Ai edits folder layout on D"
type: method
summary: "Where video and image work goes on D: brand folders, 0 TO CHECK, and the check tool"
up: "[[ai-skills|AI skills — what each one does]]"
status: active
created: "2026-12-30"
updated: "2026-12-30"
visibility: private
---
Up: [[ai-skills|AI skills — what each one does]]

# Ai edits folder layout on D

**Use it for:** every video or image job on D:. Root: `D:\Exported video from capcut\1 Mehul_labs\Ai edits\` (Parth 2026-12-30, [[2026-12-30-ai-edits-folders-are-arranged-by-brand-then-job|decision]]).

```
0 TO CHECK\      new videos and images waiting for Parth's OK
1 Diorin\        Ad reports, Avatar 1-2, Avatar 3, Avatar 4 status girl, Content reels, Customer reviews,
                 Influencer, Making videos, MOF ads, Static ads, Website product videos
2 MLabs\         AI ads S1-S10, Clients\Pardewale, Competitor ads, Content reels, Reel projects
3 Personal\      Many Hands
8 Shared\        _mlabs_shared, _Project Analysis, References
9 Archive\       ALL FINAL VIDEOS, old settings, _move 2026-12-30 (move list and backups)
```

## Steps
1. A new job goes under its brand, never at the top. A MLabs client goes in `2 MLabs\Clients\<Client>\`.
2. A new job has `FINAL` (finished only), `raw` (footage Parth gave) and `work` or the kit's own folders (everything else).
3. A new render waiting for his yes: put a copy in `0 TO CHECK`. After his yes, the file goes to the job's `FINAL` and leaves `0 TO CHECK`.
4. A replaced file goes to `9 Archive`. Nothing is deleted.
5. Older jobs keep their own inside folders: their build scripts use them. Do not rearrange inside an old job without testing its scripts.

## Checks before done
- `python 90-System/tools/ai_edits_check.py` shows `layout ok`.
- Undo list for the 30 December move: `9 Archive\_move 2026-12-30\moves.csv` (old place → new place), with every edited file backed up beside it.
