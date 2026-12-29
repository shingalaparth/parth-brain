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
- Nothing has been applied. First: Parth reviews the 221 entries and answers the open questions (Type column, the 476).
