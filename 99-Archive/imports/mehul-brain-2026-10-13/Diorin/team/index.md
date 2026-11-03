---
title: Diorin Team — Index
type: index
status: active
updated: 2026-10-11
---

# Diorin Team

Who works on Diorin, what each person owns, and how daily work is tracked.
Up: [Diorin Brain Index](../system/index.md)

## Roster (owner-given 2026-10-11)

| # | Name | Group | Owns |
|---|---|---|---|
| 1 | Kothiya Dhara Rasikbhai | Ops | Customer calls (COD confirmation) + handmade work |
| 2 | Jodhani Juli | Ops | Order processing + handmade work |
| 3 | Jeenal | Ops | Order processing + handmade work |
| 4 | Parth Patel | Tech | SEO, Diorin website blog, Instagram for Diorin + Rakhi by Diorin |
| 5 | Parth Shingala | Content | AI listing on Shopify, research, daily creatives + videos |
| 6 | Harsh Mangukiya | Content + ops | AI videos, AI creatives, order packing |
| 7 | Jahan | Growth | Social media, influencers, Shopify stock, Myntra — not tracked for now |
| 8 | Om | Ops | Order packing, office work, Ajio · Etrenz · Myntra · Meesho · Flipkart |
| 9 | Mitul | Kelviqu (separate brand) | Kelviqu ops: website · Myntra · Amazon · Meesho · Flipkart, market visits |
| 10 | Zadafiya Bhargav Dilipbhai | Design | Graphic design, product image generation |

Roles updated by Mehul 2026-10-11 (v2). Open: Jeenal's full name.

## Live Google Sheets (created 2026-10-11)

Folder: [Diorin Team - Daily Trackers](https://drive.google.com/drive/folders/1Vpy5aUQpvS_g9PH2afeRLFTj0fEGkBrh) — one spreadsheet per person, dates Mon–Sat from 12-Oct-2026, timezone Asia/Kolkata.

| Person | Sheet |
|---|---|
| Dhara | [open](https://docs.google.com/spreadsheets/d/12hHXMunSgZ75OBMtCGhNifOFIhJqTpVCrSsvVmOOfvM) |
| Juli | [open](https://docs.google.com/spreadsheets/d/108LRUPqGAyFGfBhT49pB6YWQkicFkgHYbfduQDrxX1s) |
| Jeenal | [open](https://docs.google.com/spreadsheets/d/1SHu-GgzdMhhGeYEhaWuv-b_XG6-v4pfBYZlkG-0soNQ) |
| Parth Patel | [open](https://docs.google.com/spreadsheets/d/1mYfiC7QNYnQBW53UhIxsJQWeFmjuPrN3rb_qnW5EgzY) |
| Parth Shingala | [open](https://docs.google.com/spreadsheets/d/1lghv3Ho-4KJgabLN07Ig5VsMYpOdXx-4QVb3RGk6cKc) |
| Harsh | [open](https://docs.google.com/spreadsheets/d/1ubTErJ22JMNMPrivXxjWl4jW7b6LjwETObsMjejSy3Q) |
| Om | [open](https://docs.google.com/spreadsheets/d/1wnbXFTtBUgcNlM6XW6BTiXfL0RLHsaTEHMj9bYAcHcc) |
| Mitul (Kelviqu) | [open](https://docs.google.com/spreadsheets/d/1WDf95KSsODbFbpifeRHytw3P68jGlqjNFN72wMo8qEI) |
| Bhargav | [open](https://docs.google.com/spreadsheets/d/1b72rq74yQE-LfLXHGBtoTjB97MCov7pcpdE_ueY_Mbk) |

Not shared with team yet. Summary view across sheets: not built yet (next step).

## Notes

- **Live routine (2026-10-13):** Claude scheduled task `diorin-team-daily-report`, 7 PM IST Mon–Sat → reads all active sheets via the Team tab → `send_report.py` sends WhatsApp template `report_date` to 4 numbers (config + API key in `~/.config/diorin-team/getgabs.env`, not the vault) → appends to the Control sheet Log tab. Runs only while the Claude app is open.
- `send_report.py` — builds the summary and sends via Getgabs (`--selftest`, `--dry-run`).
- `daily-check.gs` — Apps Script alternative (backup; not installed) — Apps Script for the nightly check + WhatsApp report (Getgabs). Lives in the [Control sheet](https://docs.google.com/spreadsheets/d/1a-TEWJwtHBvaIUZIuSukDuk4eoGi2mRBjA9tW9I5MYU) (Team list + Log). API key goes in Script properties only.
- [WhatsApp reminder templates](whatsapp-reminder-templates.md) — utility templates for missed daily updates + owner report.
- [Daily task tracker plan](daily-task-tracker-plan.md) — how the per-person sheet works and the daily/weekly check rhythm.
- `daily-team-tracker.xlsx` — the workbook: one tab per person + Summary tab. Upload to Google Sheets.
