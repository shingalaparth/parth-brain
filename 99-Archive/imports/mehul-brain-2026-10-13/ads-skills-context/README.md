---
title: Ads Skills — Dynamic Context
type: skill-context
updated: 2026-09-24
---

# Ads skills: dynamic context

This folder is where the two ad skills get **brand-specific, changeable facts**:
- `d2c-ads-plan` (`.claude/skills/d2c-ads-plan/`)
- `d2c-ads-launch` (`.claude/skills/d2c-ads-launch/`)

How the pieces split:
- **The skills** hold only the method. The method itself lives in `00-Shared/Marketing-Expert-Kit/` and the skills read it by file number on every run.
- **This folder** holds pointers and gotchas. It does not copy numbers that live elsewhere: economics stay in `Diorin/context/economics.md`, account routing in `01-Diorin/META-ADS-ACCOUNT-ROUTING.md`, and so on.
- **So when a vault file changes, the next skill run uses the new version.** Nothing needs re-editing.

| File | Read by | Update when |
|---|---|---|
| `diorin.md` | both skills, brand Diorin | account, pixel, catalog, store, target or folder changes |
| `sanskruti-by-diorin.md` | both skills, brand Sanskruti by Diorin | same |
| `incident-log.md` | both skills, every run | **anything goes wrong in a launch.** Add a row with a **Check** line; the launch skill then tests for it automatically |
| `experiment-log.md` | both skills | after every launch and every review decision |

**Adding a brand or client:** copy `diorin.md`, fill in the slots, and save it as `<brand>.md`. Clients go in `03-Clients/<client>/ads-skills-context/`. The skills need no change.
