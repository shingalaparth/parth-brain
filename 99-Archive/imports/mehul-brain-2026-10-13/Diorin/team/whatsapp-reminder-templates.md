---
title: WhatsApp Reminder Templates — Daily Tracker
type: spec
status: active
updated: 2026-10-11
---

# WhatsApp Reminder Templates — Daily Tracker

Meta WhatsApp utility templates: reminders when a team member's daily row is empty, and a nightly team report to Mehul. Submit in WhatsApp Manager (or AiSensy / Interakt / WATI) before automating.
Up: [Diorin Team](index.md)

## Template 1 — First reminder (to team member)

- Name: `team_daily_update_reminder` · Category: **Utility** · Language: English
- Send: 7:00 pm IST, Mon–Sat, only if today's row is empty

Body:
```
Hi {{1}}, your Diorin daily work sheet for {{2}} is not updated yet.

Please fill today's row before you leave. It takes 2 minutes.
```
Button (URL, dynamic): `Open my sheet` → `https://docs.google.com/spreadsheets/d/{{1}}`
Samples for approval: {{1}} = `Dhara`, {{2}} = `Mon 12-Oct` · button {{1}} = the person's sheet ID.

## Template 2 — Final reminder (to team member)

- Name: `team_daily_update_final` · Category: **Utility** · Language: English
- Send: 9:30 pm IST, only if still empty

Body:
```
Hi {{1}}, today's work sheet ({{2}}) is still empty. Please update it now. If you had a problem today, write it in the "Problem / need help" column.
```
Same URL button as Template 1.

## Template 3 — Daily team report to Mehul (ONE message, name-free)

### Current version (4 variables, passes static-word ratio) — use this

Provider check: static words must be > 2× the example-value words. This body has ~64 static words; examples ~15.
```
Hi Mehul, here is the daily work report of the Diorin team.

Report date: {{1}}
Team members who updated their sheet today: {{2}}

Work summary of each team member: {{3}}

Blockers or problems reported by the team today: {{4}}

Please open the team sheets folder to see the full details of each person. Members marked NOT UPDATED have not filled their sheet today and need a follow up.
```
Examples for approval (keep short): {{1}} `12-Oct` · {{2}} `7 of 9` · {{3}} `Dhara: 18 yes, 3 no | Juli: 15 pieces | Jeenal: NOT UPDATED` · {{4}} `None`.
Send-time rule: {{3}} must be ONE line — join people with ` | `, no line breaks or tabs (Meta rejects the send otherwise); keep it under ~600 chars.

### Older slot version (12 member variables) — superseded

Owner decision 2026-10-11: one message per night, names not written in the template.
WhatsApp variables cannot hold line breaks, so the template has **12 numbered slots**. The script puts `Name: work` into each slot from the Team list; unused slots get `-`. Team up to 12 → no re-approval. Team grows past 12 → submit a version with more slots.

- Name: `team_daily_work_report` · Category: **Utility** · Language: English · Send 10:00 pm IST, Mon–Sat
```
Diorin team report - {{report_date}}
Updated: {{updated_count}}

1) {{member_1}}
2) {{member_2}}
3) {{member_3}}
4) {{member_4}}
5) {{member_5}}
6) {{member_6}}
7) {{member_7}}
8) {{member_8}}
9) {{member_9}}
10) {{member_10}}
11) {{member_11}}
12) {{member_12}}

Problems: {{problems}}

Tap below to open all sheets.
```
Button (URL, static): `Open team sheets` → Drive folder link.

| Var | Value |
|---|---|
| `report_date` | `Mon 12-Oct` |
| `updated_count` | `7 of 9` |
| `member_1` … `member_12` | `Name: Header value · Header value`, max **55 chars**; not filled → `Name: ❌ NOT UPDATED`; unused slot → `-` |
| `problems` | `Name - problem; Name - problem`, max 120 chars; none → `None` |

Length: static ~230 + 12 × 55 + 120 ≈ 1,010 (limit 1,024).

What Mehul receives:
```
Diorin team report - Mon 12-Oct
Updated: 7 of 9

1) Dhara: YES 18 · NO 3 · No ans 5 · Handmade 15
2) Juli: Handmade 15 · Other: Packed 10 orders
3) Jeenal: ❌ NOT UPDATED
4) Parth Patel: Blogs 1 · IG Diorin 2 · IG Rakhi 1
5) Parth Shingala: Listings 6 · Images 4 · Videos 2
6) Harsh: AI videos 2 · AI creatives 5
7) Om: Ajio: 5 listings · Office: bank deposit
8) Mitul: ❌ NOT UPDATED
9) Bhargav: SKUs 8 · Images 32
10) -
11) -
12) -

Problems: Juli - Gold clasp stock low

Tap below to open all sheets.
```

Free alternative: if Mehul messages the business number within 24 h (e.g. sends "report"), the script can send the same report as normal text — no slots, no `-` lines, no 55-char cut, no fee.

### Team list (control sheet, not the template)

`Team` tab in a control spreadsheet in the Drive folder: `Name | WhatsApp number | Sheet ID | Active (Y/N)`. Slot order = row order. Add member = new sheet + one row. Phone numbers stay in Drive, never in this vault.

## Variable format

Named variables (e.g. `{{member_name}}` in the reminders) work on WhatsApp Cloud API (`parameter_format: NAMED`). If the chosen provider (AiSensy / Interakt / WATI) only supports positional, use `{{1}}`, `{{2}}`… in the same order. URL-button variables are always positional `{{1}}`.

## Approval rules (Meta)

- No promotional words or offers, or Meta reclassifies to Marketing (paid at a higher rate).
- Body cannot start or end with a variable; keep text longer than the variables.
- Each team member must opt in to WhatsApp messages from the business number.
- Hinglish/Gujarati versions: submit as separate templates (Gujarati = language `gu`).

## Trigger (to build)

Google Apps Script on a time trigger: for each sheet, find today's row; if every input cell is empty → call the WhatsApp provider API with that person's name, date, and sheet ID. Needs: provider choice, business number, each member's phone (store in the script's properties, not in this vault).

### Feasibility check 2026-10-11

- All 9 sheets readable via the Google Sheets connector (headers, example row, Mon 12-Oct row).
- Mehul has edited sheets after creation: Harsh gained 2 "Instagram/Facebook comment reply" columns (Diorin, Rakhi By Diorin); Om gained 2 "Getgabs message reply" columns and now runs past column I. → The checker must read each sheet's header row live, never fixed column letters. Headers can contain line breaks; collapse them to spaces.
- Chosen design: Google Apps Script time trigger (runs inside Google, free, no laptop needed) + a Control spreadsheet (`Team` tab: Name, WhatsApp number, Sheet ID, Active; `Log` tab: one row per person per day — date, name, updated Y/N, summary, problem). WhatsApp send step added after Mehul shares the sending method.


### Live send test 2026-10-13

Getgabs accepted a test of approved template `report_date` (en_US), sender 918849658998, campaign 24366, to Mehul — response `message_status: accepted`. Success responses carry no `status` field; failures return `status: false` (e.g. "Wrong Template Name!", "Wrong Sender Number").
