---
id: 9f37dd2f-d750-4efc-8ca4-aea51e3e82bd
title: "Send an update to Mehul's server brain"
type: method
summary: "The copy of Mehul's brain on this PC is read only; updates go PC -> my GitHub -> the server chat, with a change note and a paste-ready prompt"
area: all
up: "[[ai-skills|AI skills — what each one does]]"
status: active
created: "2026-12-30"
updated: "2026-12-30"
visibility: private
---
Up: [[ai-skills|AI skills — what each one does]]

# Send an update to Mehul's server brain

**Owner-confirmed (Parth 2026-12-30): "bro i have access update mehul brain".** His GitHub account `shingalaparth` can push to `kalathiyamehul/mehul_brain` (checked 2026-12-30: private, write yes, admin no). The server syncs with that repo every few minutes, so a push to `main` reaches Mehul's brain. Only when Parth asks for it in that request.

## Direct way (default when he asks)
1. `git fetch` in `E:\Business\Brains\mehul_brain`; it must be clean and equal to `origin/main`.
2. Read his `CLAUDE.md`, "Writing into the brain": work on `main` only, no side branches, never delete, new notes get a header, an `Up:` line and an index line.
3. **Additions only.** Never replace his files with ours. For an agent: one own section, so his workflows keep working. His folder names, "the owner" instead of Parth, his gates for money and launch.
4. Mark what comes from Parth, with the date.
5. Check: nothing private, headers valid, no removed lines, the flow check, his `05-Automation/vault-lint.py` (then put back the two files it writes in `00-Home/`; the server makes them itself).
6. Add files by name, one clear commit, `git pull --rebase`, `git push origin main`, and compare local with remote.
7. Tell Parth what was added, so he can tell Mehul.

## Other way: through the server chat
When Mehul's side should decide what to take: write a change note, push my own brain when Parth says so, and give him a paste-ready prompt. Used for the Pardewale notes on 2026-12-29.

