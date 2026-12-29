---
id: 1bf75c10-1419-48ea-aa57-0aa33fb89f91
title: "Opensky (GitHub clone)"
type: project
summary: "Voice desktop agent with a real Windows app (saadkamal/opensky 0.9.14), installed on my PC 2026-12-25; AI setup inside the app is mine to do."
state: dropped
owner: Parth Shingala
area: me
completion: "I have set up an AI in the app and run one real task with it, or I decide to stop using it."
match: "opensky-github-clone"
up: "[[Projects|Projects]]"
status: archived
created: "2026-12-25"
updated: "2026-12-25"
visibility: private
---
Up: [[Projects|Projects]]

# Opensky (GitHub clone)

**Done when:** I have set up an AI in the app and run one real task with it, or I decide to stop using it.

## Removed from my PC 2026-12-25 (owner-confirmed)
I asked to remove everything of Opensky. The app was uninstalled; the code, installer, `%APPDATA%\Opensky` settings and updater folder went to the Recycle Bin; no app-list or run-at-login entry left (measured). The sections below are history.

## Status before removal (measured)
- **Source:** https://github.com/saadkamal/opensky, commit `1740d9e`, version 0.9.14, MIT. Cloned to `E:\It-Project\opensky`, `.git` removed. Malware scan: 510 files, nothing found.
- **App:** official signed Windows installer (checksum OK, signature valid, Monstar Lab Pte Ltd) installed to `E:\It-Project\Opensky-App`; installer kept in `E:\It-Project\opensky-installer`.
- **Running:** the app started and its setup window is open. Start menu entry: Opensky.
- **Use:** Ctrl + Space opens the bar; Esc stops.
- **Not done:** AI not chosen in setup, no task or voice run yet.
- Replaces [[99-Archive/40-Action/projects/freefall-github-clone/freefall-github-clone|Freefall]], which has no window on Windows.

## Everything in this project
All its notes are in this folder: decisions, execution, scripts, tasks, evidence.
```base
filters:
  and:
    - file.inFolder("40-Action/projects/opensky-github-clone")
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
