---
id: d60f2c93-c293-4a2b-8370-09bb4fb22f9f
title: "Freefall (GitHub clone)"
type: project
summary: "Freefall voice agent on my PC: the untouched original from GitHub, terminal version, working since 2026-12-25."
state: dropped
owner: Parth Shingala
area: me
completion: "I have run one real task with it on my PC using my own model key, or I decide to stop using it."
match: "freefall-github-clone"
up: "[[Projects|Projects]]"
status: archived
created: "2026-12-25"
updated: "2026-12-25"
visibility: private
---
Up: [[Projects|Projects]]

# Freefall (GitHub clone)

**Done when:** I have run one real task with it on my PC using my own model key, or I decide to stop using it.

## Removed from my PC 2026-12-25 (owner-confirmed)
I asked to remove everything related to this project. The Windows app was uninstalled (measured: program folder, Start menu entry, PATH entry gone). `E:\It-Project\freefall`, the installer folder, `C:\Users\parth\.freefall` and `.config\freefall` were removed; most of it is in the Recycle Bin until I empty it (the `.git` copy of the public code was deleted outright). The sections below are history.

## Before removal: the untouched original, terminal version (2026-12-25, my choice)
I had the custom Windows app (floating bar, hold-to-talk) deleted and chose "Original, terminal" (owner-confirmed 2026-12-25). There is no copy of the custom app.
- **Code:** fresh clone of https://github.com/walidboulanouar/freefall, commit `c89fa5c`, version 0.3.1, in `E:\It-Project\freefall`. `git status` shows 0 changed files. The `.git` folder is kept this time, to prove nothing is changed and to update with `git pull`. Malware scan: 975 files, nothing found.
- **Settings outside the code:** model, checker and speech in `C:\Users\parth\.config\freefall\config.toml`. My Gemini key stays in `.env` in the project folder; the run command loads it.
- **Run** (in PowerShell, inside `E:\It-Project\freefall`):
```powershell
uv run --no-project --env-file .env freefall run --live --text "open calculator and calculate 12 times 12"
```
  Use `--voice` in place of `--text "..."` to speak. `--no-confirm` stops the y/N questions, but it may then send or delete without asking. Esc twice stops it.
- **Measured:** `freefall doctor` says "All good". Live task: Calculator showed 144 in 20 s. The try before it failed (Calculator never opened) while tests were loading the PC. `--voice` not tested in this install.
- **Limits:** no window and no hold-to-talk on Windows in the original; moving the mouse pauses it.

Older version: [[99-Archive/40-Action/projects/freefall-github-clone/freefall-github-clone-2026-12-25|2026-12-25]] (custom app and first install).

## Everything in this project
All its notes are in this folder: decisions, execution, scripts, tasks, evidence.
```base
filters:
  and:
    - file.inFolder("40-Action/projects/freefall-github-clone")
    - 'type != "index"'
views:
  - type: table
    name: In this project
    order:
      - title
      - type
      - state
      - summary
      - updated
    sort:
      - property: updated
        direction: DESC
```

## Linked from
<!-- links.py: notes that link here, kept by `python 90-System/tools/links.py fix`; do not edit by hand -->
- [[2026-12-25-freefall-use-the-original-terminal-version-custom-windows-ap|Freefall: use the original terminal version, custom Windows app deleted]]
<!-- /links.py -->
