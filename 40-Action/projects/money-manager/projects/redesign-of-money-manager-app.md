---
id: ddde415a-39a2-45de-9094-e87922b84edb
title: "Redesign of Money Manager app"
type: project
summary: "Money Manager made easier to use on a phone: all four phases built and put into my app on 2026-11-30 (committed and pushed as \"update\"). My phone check is left."
state: verify
owner: Parth Shingala
area: me
completion: "All four phases are built and I have checked them on my phone."
up: "[[Money Manager app projects|Money Manager app projects]]"
status: active
created: "2026-11-30"
updated: "2026-12-01"
visibility: private
---
Up: [[Money Manager app projects|Money Manager app projects]]

# Redesign of Money Manager app

**Done when:** all four phases are built and I have checked them on my phone.

App and setup: [[40-Action/projects/money-manager/projects/web-app-money-manager-on-my-pc|Money Manager web app on my PC]]. Code: `E:\web-site\Money Manager`.

## What I asked for (owner-confirmed 2026-11-30)
- Analyse the whole app and its design, look at similar apps, and make a plan first. I review the plan, then the changes start.
- I use it mostly on my phone. A non-technical person must understand every screen.
- The charts have many UI bugs; fix them. Colours may change if needed.
- After seeing the plan: do all of it without stopping, and decide any open question itself.

## Choices (made by the AI because I told it to decide)
1. Bottom bar: Home, Transactions, +, Stats, Accounts.
2. Accent colour: **Ink** (black in light mode, white in dark mode). Indigo and Teal are still in Appearance.
3. Home's main number: money left to spend this month if there is a monthly budget, otherwise money spent this month.

## Built (2026-11-30, all four phases)
- **Charts:** the old chart library is gone. New donut, month bars, day-by-day line and total-money line, each with one plain sentence and values in a fixed line above the chart.
- **Home screen:** the main number, money in and out, category budgets, lend & borrow, latest entries.
- **Navigation:** the + sits in the bottom bar. Transactions shows Daily, Calendar, Months; Stats shows Spending, Trends, Budgets. The other tabs can be switched back on; the Notepad tab stays visible if it already has notes.
- **Words and layout:** Money in, Money out, Left, Total money; More & settings in four groups; bigger tap targets; no text under 12 px; stronger contrast.
- **Fixed after a second AI reviewed the changes:** comparisons count only up to the same day, and say "Up to today ₹…" when later-dated entries change the big number; the total-money sentence matches its months; By note, By tag and By account show the same total as Spending and say why the rows differ (transfer fees, two tags); lend & borrow says "You owe others"; Back no longer shows Home twice; the calendar and date picker fit the Extra large size; no stray "·"; a new phone shows "Getting your entries…" instead of "Welcome" while it first loads.
- The reviewer found no new way for stored entries to be changed or damaged (reported). No database or server change.

## Checked (artifact-verified on a test copy with made-up data, 2026-11-30)
- Type check, lint and production build passed.
- At phone width: 23 screens showed no sideways scrolling and no tiny text; light and dark; add, save, delete and undo; filter; opening a category; settling a loan; changing the accent colour; Back; offline start; text contrast.
- After the review fixes: Back from Home, the week and year comparisons, the By note and By tag notes, the six-month totals, the Notepad tab, the Extra large calendar and date picker, and the "Getting your entries…" screen.
- **Put into my app:** 32 changed or new files, identical to the tested copy. My running app answered on `/`, `/home` and the health check (database up). My account and data were not opened.
- **Not checked:** a real phone, iPhone Safari, landscape.

## Check on my phone (left to do)
- Not tried yet: connect the phone by USB with USB debugging on, run `& "D:\App data\platform-tools\adb.exe" reverse tcp:3100 tcp:3100`, then open http://localhost:3100 on the phone. The app stays closed to the Wi-Fi.

## Left as it is
- Budgets ignore two Preferences that are off by default (count card spending when the bill is paid; count transfers into savings or loans as spending). This is the older calculation.
- A later-dated entry shows first under Latest entries, with its date.
- **Older bug, not from the redesign, not fixed:** with two tabs of the app open, logging into a second account in one tab makes the other tab show that account's money and save it on the device under the first account (reproduced on the test copy). By the code, unsent edits could also go to the wrong account (not reproduced). It needs two tabs and switching accounts; one account on one device cannot cause it.

## Problems found at the start (measured / artifact-verified on the test copy)
**Charts (Stats)**
1. A white box appears around a chart when it is tapped.
2. The page is 3 px wider than the phone (378 vs 375), so the whole app can slide sideways. The Week/Month/Year and Expense/Income switches and the bottom bar cause it.
3. The pop-up with the values covers the bars it describes and stays on screen.
4. Axis numbers mix units and have no rupee sign: 35K, 70K, 1.1L, 1.4L.
5. Month labels skip unevenly (Aug, then Nov). The legend order is the opposite of the bar order.
6. 24 thin bars in one chart; hard to tap.
7. The donut has no labels, and with 14 categories its biggest slice is a grey "Other".
8. On Trends and Budget the Week/Month/Year and Expense/Income switches do nothing.
9. The tab row is cut off at both edges ("ategory", "Acc") with no sign that it scrolls.

**Layout**
10. The round + button covers amounts in every list.
11. On Total, the floating Month/Year/All switch covers a row.
12. Budgets shows "for 1 days".
13. Tap targets are small: arrows and switches are 32 px, top icons 36 px (44 px is the usual minimum).
14. Some text is 10-11 px (calendar amounts, labels). The faintest grey text has a contrast of 2.56:1 on white (4.5:1 is the usual minimum).

**Hard to understand (interpretation)**
15. There is no Home screen. The app opens on a list.
16. Six tabs under Transactions and six under Stats. The first bottom tab is labelled "Trans.".
17. Five icons without labels in the top bar.
18. Income, Expense and Total are shown twice on the Total tab. "Total" means three different things.
19. Words a non-technical person may not know: Liabilities, Net worth, Carried over, Not counted.
20. "vs last" uses blue and red for good and bad, the same colours as income and expense.
21. More & settings has 21 rows. "Reminders: coming in a later phase" is a placeholder. Lend & borrow appears there and in the bottom bar.
22. In Lend & borrow, the person's name is cut off ("Sample Frie...").

## How the plan was made (2026-11-30)
- The AI read the code of the main screens and looked at 11 screens at phone size on a separate test copy with its own database `money_manager_design_test` (638 made-up entries).
- **What similar apps do (reported, research 2026-11-30):** Money Manager (Realbyte), Cashew, Monefy, YNAB, Copilot, Bluecoins, Spendee, Wallet, Fold and axio; part of this came from search results only. Four or five bottom tabs with one add button always visible; Home starts with one number, then budgets, then recent entries; adding asks only for amount and category; category spending is a donut with a list below. Complaints to avoid: unexplained functions, key features hidden in menus, too much on the first screen, big redesigns that break habits.

## Keep in mind
- The code is a clone of someone else's GitHub repo (`6nq23/03_money-manager`). Pulling their updates may clash with these changes.
- Update 2026-12-01: these changes are committed as `1792481` ("update", 2026-11-30, my git name) and pushed to `origin/main` (checked in git). The version from before them is `2d3204d`. Later work: [[40-Action/projects/money-manager/projects/money-manager-modify-balance-and-code-cleanup|modify balance and code cleanup]].
- The test database `money_manager_design_test` holds only made-up entries and can be deleted at any time. The temporary work copy was removed.

## Tasks
Tasks with `project` = this note show on the business page and in the Tasks table.
