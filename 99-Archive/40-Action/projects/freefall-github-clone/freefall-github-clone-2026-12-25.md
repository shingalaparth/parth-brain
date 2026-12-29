---
id: d60f2c93-c293-4a2b-8370-09bb4fb22f9f
title: "Freefall (GitHub clone)"
type: project
summary: "Freefall voice agent on my PC with its own Windows app: hold Right Ctrl and speak, it clicks and types; started 2026-12-25."
state: doing
owner: Parth Shingala
area: me
completion: "I have run one real task with it on my PC using my own model key, or I decide to stop using it."
match: "freefall-github-clone"
up: "[[Projects|Projects]]"
status: active
created: "2026-12-25"
updated: "2026-12-25"
visibility: private
---
Up: [[Projects|Projects]]

# Freefall (GitHub clone)

**Done when:** I have run one real task with it on my PC using my own model key, or I decide to stop using it.

## Now: my own Windows app on top of Freefall (2026-12-25)
I asked for a window like Skydive with hold-to-talk like Wispr Flow (owner-confirmed 2026-12-25). The repo's ready-made app is Mac only, so a Windows one was added in `src/freefall/gui/`; the project's own planning, safety checks, voice and screen capture are reused.
- **Start:** double-click `E:\It-Project\freefall\Freefall.lnk`, or run `.\start.ps1`.
- **Use:** hold **Right Ctrl**, speak when the orange bars move, let go. Tap it twice for hands-free. Keyboard icon = type a task. **Esc twice** = stop. Right Ctrl was chosen because Wispr Flow runs on this PC.
- **Settings (three dots):** hands-free, ask before risky steps, practice mode, talk key, Gemini model.
- **Privacy:** the screen goes to Google Gemini only while a task runs, the voice only while listening. Password manager windows are painted black. Settings in `C:\Users\parth\.freefall\app.json`, logs in `runs\`.
- **Measured live:** Notepad opened and the line typed; Calculator showed 100 for 25 x 4 (16 s); YouTube search opened (14 s). My first own voice task also finished. 8 new tests and 39 related project tests passed.
- **Limits:** Gemini answers take 2 to 9 s and the key has a quota (HTTP 429 seen after many calls in a minute; which limit it is was not read). Hands-free with a real voice and long tasks are not tested. The first word can be lost if I speak before the bars move (the microphone takes about 0.5 s to open).
- `gemini-3.1-flash-lite` stays the default: in an offline test it picked the right calculator keys in 10 of 10 answered calls after the controls were renumbered from 201. `gemini-3.5-flash` was right but slow (6 to 31 s).

## First install 2026-12-25 (measured, history)
- Source: https://github.com/walidboulanouar/freefall, commit `3e3ff81`, version 0.3.1, MIT licence. `.git` folder removed. Code in `E:\It-Project\freefall`.
- Malware scan before install: 817 files, nothing found.
- Installed from source with Python 3.12 into `.venv` (with microphone and on-device speech packages; no speech model downloaded).
- `freefall doctor`: screen capture and microphone ok, both displays seen. Demo dry run captured my screen and finished; nothing was sent to apps.
- Test suite: one failure in 272 test files (`test_windows_names_a_process_by_its_executable`, expects `python.exe`, this PC's Store Python is `python3.12.exe`).
- **Not done:** no real task run. No AI model key is set, and live clicking and typing on my screen is untested.
- The official Windows app (MSI) was not installed: its README says it only plans and does not click or type yet. The command line can act with `--live`.

## Update 2026-12-25: key added (measured)
- My Gemini key is in `E:\It-Project\freefall\.env`; Google accepted it and lists `gemini-3.1-flash-lite`. Freefall does not read `.env` by itself, so `start.ps1` in the same folder loads it.
- First run command given failed on this PC, see the fix below.

## Fix 2026-12-25: nothing happened on start (measured)
- An empty file `C:\Windows\System32\powershell` (0 bytes, no extension, dated 2026-09-14) is found before the real `powershell.exe`, so `powershell -File ...` did nothing or opened "Select an app". File not removed.
- Use instead, inside `E:\It-Project\freefall`: `.\start.ps1` (add `-DryRun` or `-Voice`).
- A dry run through `start.ps1` with Gemini worked (plan ready in about 10 s, nothing clicked). Still no live task.

## First live run 2026-12-25 (measured from the run log)
- Task "open notebook and write hello parth": clicks happened, the text was never typed.
- Cause: it asks y/N before typing; moving the mouse to the terminal to answer counts as taking over, so the line is skipped.
- Added an opt-in `-NoAsk` switch to `start.ps1` (turns those questions off). Not tried yet.

## How to run (without the script)
In PowerShell, with my own key (never save the key here):
```powershell
$env:GEMINI_API_KEY = "my-key"
```
```powershell
Set-Location E:\It-Project\freefall; .\.venv\Scripts\freefall.exe run --live --provider gemini:gemini-3.1-flash-lite --decider local --text "open notepad and type hello"
```
Esc twice stops it. It sends the whole screen to the model, so close bank and money windows first.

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
