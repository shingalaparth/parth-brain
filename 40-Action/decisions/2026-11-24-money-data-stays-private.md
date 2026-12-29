---
id: 9c849360-d17f-4ebd-b4ee-e1bc75c2473a
title: "Money data stays private"
type: decision
summary: "Parth's money data (bank statements, Money Manager exports, money reports, who owes whom) is never shared, published or sent; raw data stays outside the brain."
area: me
reason: "Parth asked for a strict rule on 2026-11-24: money data must not be shared with anyone."
sources: ["10-Me/money.md"]
approved_by: Parth Shingala
effective: "2026-11-24"
status: active
created: "2026-11-24"
updated: "2026-11-24"
visibility: private
---
Up: [[40-Action/decisions/Decisions|Decisions]]

# Money data stays private

## Decision
**My money data is private. No AI and no person shares it with anyone.** (owner-confirmed 2026-11-24: "this data is you have to make strict rule to not share anyone")

**What counts as money data:** bank statements, Money Manager exports, account and UPI details, balances, salary and income amounts, money reports and workbooks, and who owes whom.

**Never:**
- send it, or paste it into WhatsApp, email or a chat for someone else;
- publish it: no Artifact, no shared link, no website;
- upload it to an outside tool or service;
- mark a money note `shareable`.

**Where it lives:**
- Raw files and full reports stay **outside the brain**, in `D:\App data\Money\` (the brain is backed up to GitHub).
- The brain keeps only summaries: totals and who owes how much. No account numbers, no UPI references, no transaction lists.

**The one exception:** Parth sends something himself, for example the settlement message to Ashish. An AI may prepare such a text in the chat only when Parth asks for it in that request.

## Why
- The data names friends and what they owe, and shows Parth's balance and income.
- The brain is copied to a GitHub backup, so raw files must not sit inside it.
- The 2026-11-24 money review showed how much private detail these files hold: [[10-Me/money|Money]].

## Check later
At every monthly money check:
- the vault has no bank statements, exports or UPI references;
- `git status` shows no money files.

## Linked from
<!-- links.py: notes that link here, kept by `python 90-System/tools/links.py fix`; do not edit by hand -->
- [[money-categories|Money categories]]
- [[money-manager|Money Manager app]]
- [[web-app-money-manager-on-my-pc|Money Manager web app on my PC]]
- [[money-scoreboard|Money scoreboard]]
- [[2026-12-15-no-real-business-data-in-public-videos-or-scripts-blur-numbe|No real business data in public videos or scripts; blur numbers on screen]]
<!-- /links.py -->
