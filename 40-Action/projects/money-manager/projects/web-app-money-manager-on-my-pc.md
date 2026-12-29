---
id: f64284bd-f01a-4a0a-a3b2-9b09784a260a
title: "Money Manager web app on my PC"
type: project
summary: "Money Manager web app (from GitHub 6nq23/03_money-manager) set up and tested on this PC on 2026-11-30; runs locally only, not deployed."
state: done
owner: Parth Shingala
area: me
completion: "The app runs on this PC and an entry saved in it reaches the local database."
evidence: "2026-11-30 test: a test sign-up and a ₹250 test expense were saved in the app and found in the local database; production build, type check and lint passed."
up: "[[Money Manager app projects|Money Manager app projects]]"
status: active
created: "2026-11-30"
updated: "2026-12-01"
visibility: private
---
Up: [[Money Manager app projects|Money Manager app projects]]

# Money Manager web app on my PC

**Done when:** the app runs on this PC and an entry saved in it reaches the local database.

## What I asked for (owner-confirmed 2026-11-30)
- Make a new folder in `E:\web-site` and set up https://github.com/6nq23/03_money-manager.git there.
- Later the same day: transfer it into the folder I made, `E:\web-site\Money Manager`.
- For the database, I chose the portable option over the official installer.

## What it is (reported by the repo's README)
A private money manager "for Parth and friends": Next.js 16 and PostgreSQL, installable on a phone, works offline, sign-up by invite only. All 17 commits carry the author name "Parth Patel" (measured). Who owns the GitHub account `6nq23` is not confirmed. The README does not say which Parth it means.

## Where it lives (artifact-verified 2026-11-30)
- **Code:** directly in `E:\web-site\Money Manager` (branch `main`, commit `2d3204d` of 2026-11-23; no tracked files changed at setup). Later on 2026-11-30 the [[40-Action/projects/money-manager/projects/redesign-of-money-manager-app|redesign]] changed 32 files (committed and pushed as "update"). On 2026-12-01 the code was reorganised and Modify balance added ([[40-Action/projects/money-manager/projects/money-manager-modify-balance-and-code-cleanup|details]]).
- **Database:** `E:\web-site\Money Manager\database`, portable PostgreSQL 18.7 (npm package `@embedded-postgres/windows-x64` 18.7.0-beta.19; `postgres.exe` has a valid EnterpriseDB signature). No Windows service. The data is in its `data` folder.
- Git is told to ignore `database` and `start-app.ps1` through `.git/info/exclude` (this PC only). **Never run `git clean -x` in this folder:** it would delete the database.
- **Password:** only in `E:\web-site\Money Manager\.env.local` (ignored by git). Not recorded here.

## How to run it
- **Start:** run `& "E:\web-site\Money Manager\start-app.ps1"` in PowerShell, then open http://localhost:3100.
- **Stop:** Ctrl+C stops the app; `& "E:\web-site\Money Manager\database\stop-db.ps1"` stops the database.
- It listens on this PC only, so a phone on the same Wi-Fi cannot open it.
- I started the app myself and created my admin account on 2026-11-30 at 18:01 IST (the account was checked in the database). The password is not recorded here.

## Checked (artifact-verified 2026-11-30)
- Production build, type check (after the build) and lint passed. `npm audit`: 13 moderate, 0 high, 0 critical.
- In the browser: test sign-up and one ₹250 test expense; the database held 1 user and 1 transaction. Then it was reset to empty.
- **Not checked:** invites, importing old data, backup and export, offline mode, phone use, and running the production build.

After the final move (2026-11-30): the app started, the home page and its styles loaded, the database was up and git showed no changes. The sign-up and expense test was not repeated.

## Safety check before running (2026-11-30)
- The repo's `docs/DEPLOY.md` says forged commits were pushed to other repos on that GitHub account in Oct/Nov 2026 (reported).
- Checked: commit list, hidden long lines, risky code calls, web addresses in the code, package download sources, install scripts and image file types; the config files and database scripts were read. Nothing suspicious was found. This was not a line-by-line review of all the code.
- **Repeat this check after any `git pull`, before running the new code.**

## Keep in mind
- The database exists only on this PC. No backup is set up.
- **Money data:** run locally, entries stay on this PC. Deploying it with a hosted database would upload money data, which the [[40-Action/decisions/2026-11-24-money-data-stays-private|money privacy rule]] does not allow (interpretation); that needs a new decision from me.
- Nothing was deployed, committed or pushed.

## Tasks
Tasks with `project` = this note show on the business page and in the Tasks table.

## Read-only check of the live database (2026-12-28)
- Folder `E:\Tools\Money-manager` (cloned and set up that day). Its `.env` points to the **live** cloud database (Neon Postgres, Singapore). Secrets are not copied here.
- Read-only look (SELECT inside a read-only transaction; no connection or edit by an AI before that): 4 accounts. Parth Shingala's account is a **member**, not the admin, and holds 891 live entries (727 expense, 144 income, 20 transfer, 20 May 2024 to 28 Dec 2026), the same counts as the export of that day. Last change 17:18 IST; two devices logged in (Windows Chrome, Android Chrome).
- Only counts and times were read for the other accounts, no entries.
- Risk: that `.env` password has full write access. Direct edits would bypass the app's sync numbers, so phones may not see them. Safer: change categories in the app, or use a read-only database login for AI work.

## Linked from
<!-- links.py: notes that link here, kept by `python 90-System/tools/links.py fix`; do not edit by hand -->
- [[money-manager|Money Manager app]]
- [[money-manager-sync-stuck-as-offline-fix|Money Manager: sync stuck as offline fix]]
<!-- /links.py -->
