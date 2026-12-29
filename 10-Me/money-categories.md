---
id: 69964d03-c467-41d6-b531-66dcf23076d2
title: Money categories
type: note
summary: "Money Manager export of 2026-12-28 (891 entries, 20 May 2024 - 28 Dec 2026): how messy the categories are, the groups that mean the same thing, and 6 structure ideas. Summary only, no transactions."
area: me
status: active
created: 2026-12-28
updated: 2026-12-28
visibility: private
---
Up: [[10-Me/Me|Me]]

# Money categories

> **Private.** Summary only: counts and totals, no transaction list, no names of people. Raw file stays in `C:\Users\parth\Downloads\Mobile Devices\money-manager-2026-12-28.xlsx`. Rule: [[40-Action/decisions/2026-11-24-money-data-stays-private|money data stays private]]. Related: [[10-Me/money|Money]].

## What was measured (2026-12-28, from the export)
- 891 entries: 727 expense (Rs 238,404), 144 income (Rs 321,758), 20 transfers. 32 months.
- 23 expense categories, 64 category + subcategory pairs. 12 of the 23 categories are used 10 times or less; 24 of the 42 subcategories are used twice or less.
- 476 of 727 expenses (65%) have no subcategory. Tags are empty on all 891 entries.
- The Note is the clean part (266 different notes). Of 67 notes used 3+ times, 54 are filed under more than one place; 226 of their 490 entries are not in the note's usual place.
- Exact repeats (same day, account, amount, note, category): only 3 pairs. Duplicates are not the problem; similar places are.

## Groups that mean the same thing
| Meaning | Places | Entries | Rs |
|---|---|---|---|
| Food or outing with friends | 5 (Food/Trit, Food/Friends trit, Festivals & Social/Trit, Food/With Friends (Soljari), Soljari with friends) | 90 | 20,640 |
| Nasto | 13 | 84 | 9,334 |
| Ice cream | 12 | 36 | 3,753 |
| Petrol (by note) | 5 | 39 | 11,677 |
| Bike (2 names) | 2 | 34 | 11,294 |
| Home and Home things | 2 | 74 | 20,711 |
| Balance fixes (4 names) | 4 | 10 | - |
| Friends paying back (2 names, income) | 2 | 58 | 53,849 |
- Festivals & Social holds 168 entries (Rs 61,737, 26% of expenses); 42 have a food or drink note.
- Other 19 entries (Rs 14,826); the "unknown" and balance-fix names 13 entries (Rs 2,991).
- Built-in categories never used in this data: Bills, Education, Travel, Family, Finance.

## Money that is not income or expense (my definitions in [[10-Me/money|Money]])
Jota hata = a loan to a friend (expense Rs 34,965, 30 entries). Friends na baki hoy = a friend paying back (income Rs 53,849, 58 entries, 17% of all income). Trit = a gift, not a loan.

## Six ideas (first principles: a category answers one question)
1. What only: about 12 categories, no subcategories; who goes in the Note.
2. What + who: the same 12 plus Tags (friends / family / alone). Tags are unused today.
3. Your caps: categories follow the monthly caps in Money (own snacks, friends' treats, fun, shopping, rest).
4. Money moves first: separate Lent, Paid back to me, Borrowed, Balance fix from real spending and earning.
5. Fast 6 + More: the 5 most used places cover 74% of expenses; put them first.
6. Four buckets: Need, Want, Friends, Money; the Note carries the item.

## Chosen (2026-12-28): idea 4, with Parth's corrections (v2)
Decision: [[2026-12-28-money-categories-use-idea-4-money-moves-first-treat-is-i-pai|Money categories decision]] (has the corrections). Chart workbook (private, outside the brain): `D:\App data\Money\Category cleanup\categories-chart-v2-2026-12-28.xlsx`.
- Structure v2: 18 expense categories and 9 income categories used (today 23 and 11); 34 subcategories (today 42). All food is in Food. Bike is separate from Transport. Social and Festival are separate.
- Of 891 entries: 646 change (375 move or rename category, 226 only get a subcategory added, 45 rename a subcategory), 245 stay exactly as they are (incl. 20 transfers). 223 need his decision, 189 of them among the changed ones.
- Not changed: the Type column. Open: whether to fill the 226 subcategory-only additions.

Older version: [[99-Archive/10-Me/money-categories-2026-12-28-v1|v1 (Friends category)]].

## How the new categories could be applied (read from the app code on 2026-12-28; not tested)
- The category screen can add, rename, hide and delete. No merge or bulk-change button was found. Renaming a category changes all its entries at once.
- Importing the corrected file is not safe: an imported entry's id includes the old category text, so changed entries would arrive as new ones next to the old ones.
- Ways: (1) by hand or through Parth's logged-in browser, one entry at a time; (2) direct database edit, which needs a backup first and the app's own change-counter rules; read-only verification afterwards.
- **Applied 2026-12-28 (74 clear entries, measured):** see the decision [[2026-12-28-money-categories-use-idea-4-money-moves-first-treat-is-i-pai|Money categories decision]]. Done by one checked database transaction after two tests in the browser; verified read-only; undo copy kept outside the brain.
- **Unused categories removed 2026-12-28:** 62 empty ones (135 became 73 live categories); details in the decision note.
- **Round 2 (2026-12-28 night):** 79 more entries fixed (153 in total): Groceries, Business, Friend ne apya hoy, balance fix and duplicate Bike merged; Festivals & Social renamed Social with its food moved to Food; live categories now 62. Details in the decision note.
- **Round 3 (late 2026-12-28):** full re-read; 18 of my own mistakes fixed (petrol, box cricket, Khabar nai); 171 entries changed in total; plain Food untouched; list of open confusions in the decision note.
- **Round 4 (late 2026-12-28):** Home + Home things merged into Home things; Fun with friend created; Bills restored; ice cream and home food sorted; 228 entries changed in total; 60 live categories. Details in the decision note.
- **Round 5 (evening 2026-12-28):** Parth went through every expense category: Proper jamvanu and Needed Things removed, Friends soljari renamed, recharges in Bills, common subcategory in each category; 34 entries; 70 live categories. Details in the decision note.
- **Round 6 (evening 2026-12-28):** all 727 expense entries organized; the last 332 moved into the common subcategory of their own category; checked in the database.
- **Round 7:** movies in Movies, own recharges in Bills / My recharge. Expense side finished.
- **Notes cleaned (night 2026-12-28):** 189 notes; rule for new entries: Food = food + person, similar things one note with the detail in the description, don't know = Balance fix.
- **Income done (night 2026-12-28):** see the income section below. Nothing open on categories., 44 Festivals & Social food entries, 9 entertainment/travel entries, 1 Bike entry, the 226 subcategory-only additions, the Type column.
Older version: [[99-Archive/10-Me/money-categories-2026-12-28-v2|v2 before applying]].

## Rules for every new entry (2026-12-28)
From Parth's own decisions (owner-confirmed), except the lines marked *suggestion*.
1. **Category = what the money was for. Subcategory = always pick one.** Nothing fits: the subcategory with the category's own name (Food / Food).
2. **Food:** I paid for friends = Friends trit; only my part = Friends soljari; home people = With family; otherwise Nasto, Ice cream or Food. *Suggestion:* when a person is there, the person decides, not the food.
3. **Food note = food + person** ("Manchurian with Parth"). One spelling per person and per food.
4. **Home things:** ingredients = Grocery; for Mom = Mom things; money given = give to Home; parcel and the rest = Home things.
5. **Bills:** Mom recharge, My recharge. A friend's recharge goes in Social.
6. **Social:** money given to a friend = Jota hata; gifts and functions = વ્યવહાર.
7. **Entertainment:** Movies, Concert, Fun with friend (box cricket, trips for fun).
8. **Bike:** Petrol, Service, Accesories.
9. **Similar things share one note**, the detail goes in the description (Wedding things).
10. **Don't know = note "Balance fix", category Modified Balance.** Never rename that category (the app uses the name).
11. *Suggestion:* cash taken from the ATM is a Transfer from bank to Cash, not an expense.
12. *Suggestion:* no new category or subcategory until the same thing has come about 5 times; a 2-minute look every Sunday at empty notes, Balance fix and Other.

## Income categories (final 2026-12-28, owner-confirmed; applied and checked)
8 categories: **Salary** (Diorin, Mehul bhai) · **Earning** (Video editing, Freelance) · **From home** (Mom, Papa) · **Friends na baki hoy** (friends paying me back) · **Borrowed** (I must return it) · **Investment** · **Modified Balance** (Balance fix, starting balance) · **Other**.
- Really earned = Salary + Earning only. The rest is not earned money.
- The two big Trivara payments (June and July 2026) are Earning / Freelance, note "Trivara freelance". His words were about "20,000"; that both are the same kind is my reading.
- **Every income entry has a description in plain words** (who, for what). The old note is kept there as "(Before: …)". New entries: always write who paid and why.
- Removed: Papa ae aapela, Friend na baki hoy te, Bonus. Renamed: Home pocket money is now From home; expense names Accessories, Premium, Jewellery (spelling).
Older version: [[99-Archive/10-Me/money-categories-2026-12-28-v3|v3 with the income plan]].

