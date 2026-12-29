---
id: 8b24e3f6-a42f-4c80-9702-b18f77ae6f4c
title: "Money categories: use idea 4 (money moves first); Treat is I paid all, Split is my share; only Category and Subcategory change"
type: decision
summary: "Parth 2026-12-28: fix the Money Manager export with idea 4; review file first; only the Category and Subcategory columns change."
area: me
reason: ""
sources: []
approved_by: Parth Shingala
effective: "2026-12-28"
up: "[[Decisions|Decisions]]"
status: active
created: "2026-12-28"
updated: "2026-12-28"
visibility: private
---
Up: [[Decisions|Decisions]]

# Money categories: use idea 4 (money moves first); Treat is I paid all, Split is my share; only Category and Subcategory change

# Money categories: idea 4, Treat vs Split, only category columns change

## Decision
**Said (owner-confirmed, Parth 2026-12-28):**
- Fix the Money Manager export with **idea 4** (money moves first) from [[money-categories]]. I built it together with the "what only" idea 1 for the spending categories (my reading; not confirmed).
- **Treat** (Trit) = I paid the whole bill. **Split** (Soljari) = I paid only my part. They are different and stay separate.
- In the new file only **Category and Subcategory** change. Amount, date, time, account, note, description and everything else stay exactly as exported.
- First a **review list of all entries**; he reviews; then he tells me what to do. No final file and nothing in the app until then.

## Why
Same-meaning spending sat in many places (for example friends' food in 5), and loans and payments back look like expense and income ([[money-categories]]).

## Check later
After the review: which of the "check" entries he decides, whether the Type (Expense/Income/Transfer) of loan entries should change too (not changed now), and whether the 476 expenses with no subcategory should be filled.

Review file (private, outside the brain): `D:\App data\Money\Category cleanup\categories-review-2026-12-28.xlsx`.

## Update 2026-12-28 (later): Parth's corrections to the structure (owner-confirmed)
- **All food spending in one place: Food.** Food with family, with friends (Trit and Soljari) and snacks all go in Food. No separate Friends category. My reading: Trit (I paid all) and Soljari (my share) stay as two subcategories inside Food.
- **Nasto** stays the name for snacks.
- **Bike is its own category** (Petrol, Service, accessories). Petrol does not go to Transport; Transport keeps bus, train and rickshaw.
- **Social and Festival are different:** Social is linked to friends and people (not food); Festival is festival things. Only 1 entry looks like a festival today.
- **Balance fix** is good. Money moves (idea 4) stay.
- Wants a chart: before category and subcategory, after category and subcategory, which entries change and the total. Chart v2: `D:\App data\Money\Category cleanup\categories-chart-v2-2026-12-28.xlsx`.
- Also done: keep his own names wherever nothing was confused (less to change in the app).
Older version: [[99-Archive/40-Action/decisions/2026-12-28-money-categories-use-idea-4-money-moves-first-treat-is-i-pai-2026-12-28-v1|2026-12-28 v1]] (had a Friends category and renamed many categories).

## Final verdict v3 (2026-12-28, owner-confirmed, replaces the structure above where it differs)
- **Food** holds all food: Nasto, Proper jamvanu, With family (just family, never Trit or Soljari), Friends trit (I paid all), With Friends (Soljari) (my share). Soljari with friends moves into Food.
- **Lend and borrow are not changed** (Jota hata, Friend ne apya hoy, Friends na baki hoy, Borrowed): they stay in Festivals & Social and income as they are. No new Social, Festival, Friends or Lent-to-friend categories; no Festival category.
- **Bike** (Petrol, Service, Accessories) and **Transport** stay; petrol entries move to Bike. Home things / Mom things, Home and Entertainment stay as they are.
- Entertainment or travel paid from Festivals & Social: decide from the description, entry by entry.
- Open: ice cream (his words unclear: put in Nasto, or keep Ice cream as its own subcategory?), 44 Festivals & Social food entries (Trit, Soljari or alone), 9 entertainment/travel entries.
- Modified Balance / Modified Bal. are left alone: the app's own Modify balance feature saves under that category name (README).
- **Ready to apply: 74 clear entries** (27 Soljari to Food, 32 Trit to Food / Friends trit, 12 petrol to Bike / Petrol, 2 entertainment, 1 With family). All target categories already exist. List: `D:\App data\Money\Category cleanup\actions-v3-2026-12-28.json`; undo copy of the live data: `live-snapshot-2026-12-28.json` (same folder).
- ~~Not applied yet~~ (see the next section).

## Applied 2026-12-28 (evening): 74 entries changed (measured)
- **What was done:** Parth said "use my browser" and then, because the browser way was slow, "you have DB access, change everything in one shot". Two test entries were changed through his logged-in Chrome; the other 72 were changed by one database transaction (all or nothing) that first checked every entry against the undo copy. Only the category of each entry was changed; the entry's change-counter and time stamp were bumped the way the app's own save does, so every device pulls the change on its next sync.
- **Checked afterwards (read-only, against the undo copy taken before):** 74 of 74 entries are on the planned category and subcategory; amount, date, time, account, note, description and Type of all 894 entries are identical to before; no entry outside the list changed. After "Sync now" the app screen shows the new categories (seen 2026-12-28, Transactions, Dec 2026).
- **Counts:** 27 Soljari to Food / With Friends ( Soljari ), 32 Trit to Food / Friends trit, 12 petrol to Bike / Petrol, 2 entertainment, 1 With family.
- **Undo:** `D:\App data\Money\Category cleanup\live-snapshot-2026-12-28.json` holds every entry's old category; the same 74 entries can be put back from it.
- **Still open (not touched, waiting for Parth):** ice cream (own subcategory or into Nasto?), the 44 Festivals & Social food entries (Trit, Soljari or alone), the 9 entertainment/travel entries (by description), 1 non-petrol Bike entry (Accessories, 13 Dec 2026), the 226 subcategory-only additions, and whether the Type column ever changes.
- **Lesson:** a one-by-one browser route takes too long for dozens of entries; a checked single transaction with an undo copy was faster and verifiable. Note: the edit-by-page script run was interrupted by Parth; it had saved 2 extra entries, both inside the planned list.

## Unused categories removed 2026-12-28 (owner-confirmed: "remove other unwanted category"; measured)
- **Account checked:** all changes are in Parth's own account (Parth Shingala, member), not the admin account.
- **Removed 62 empty categories** (135 live became 73; top-level 45 became 33): the never-used defaults (Bills, Education, Family, Finance, Travel and their subcategories, 6 unused income ones) and the ones my cleanup emptied (Soljari with friends, Food / Trit, Festivals & Social / Trit, Festivals, Donations, Functions). A category was removed only if no entry (trash included), budget or setting used it. Modified Bal., Modified Balance and Other were kept on purpose.
- **How:** one all-or-nothing database change, marked deleted the way the app's own delete does (so all devices follow). Entries untouched (checked again: same 894 entries, only the 74 category changes). The app's Categories screen shows the clean list after a sync.
- **Undo:** the removed categories are listed in `D:\App data\Money\Category cleanup\categories-removed-2026-12-28.json`; they can be un-deleted from it.

## Round 2, 2026-12-28 (night): Parth's category-by-category fixes (owner-confirmed; measured)
**Said (pasted voice text):** Food good; remove Groceries (grocery goes in Home); Transport, Shopping, Health, Entertainment good; "why do I need Personal care? I don't know"; no festival, Social is good; Work, Other, Bike good; fix the odd Gujarati category into the balance fix (also two balance categories exist); Business goes into Work; "Friend ne apya hoy, what is this? fix this"; organize everything as planned.
**Done (79 entries, all-or-nothing database change, then verified: 153 entries changed in total since the start, nothing but the category differs):**
- Groceries (2) → Home things / Grocery (his existing subcategory); Groceries removed.
- Business (3) → Work.
- Friend ne apya hoy (4) → Social / Jota hata (lent to friends); category removed.
- Balance fix: the Gujarati category (7) and Modified Bal. (7) → **Modified Balance**. The name stays "Modified Balance" because the app's own Modify balance button looks for that exact name.
- Duplicate 🏍️ Bike (1) → Bike / Accesories; duplicate removed.
- **Festivals & Social renamed Social.** Food-type entries in it (53) moved to Food by item name (my reading of each note, not asked per entry): 8 into Nasto, 2 into Friends trit (explicit "treat" or the egg pattern), the rest plain Food. Lend, gifts, cards and parties stay in Social. 1 farm trip and 1 box cricket went to Entertainment.
- 11 emptied categories removed. Live categories now 62 (started at 137).
**Not changed, on purpose (open for Parth):** Personal care (9 entries, mostly haircuts; he does not know why he needs it: keep or move?), ice cream (his words unclear), Trit vs Soljari for the food that went in plain, the income lend categories (Friend na baki hoy te, Friends na baki hoy, Borrowed).
**Undo:** original copy `live-snapshot-2026-12-28.json`; this round's 79 moves with old category: `round2-changes-2026-12-28.json`; removed categories: `categories-removed-2026-12-28.json` (all in `D:\App data\Money\Category cleanup\`). Mistake caught: I ran the apply script twice by accident; the second stopped by itself but overwrote the before-copy of this round, which is why the old category of each move comes from the changes file.

## Round 3, 2026-12-28 (late): full re-read, confusions, my mistakes fixed (owner-confirmed request; measured)
**Said:** "see all the categories and all the entries, tell me what confusion you had (Home things and Home are the same); Trit vs Soljari: the 53 food entries that went to plain Food, don't do anything in that; whatever mistake you make, fix that; tell me the final call in detail."
**Not touched:** the plain Food entries (all 216, incl. the 53 moved by item name). Trit vs Soljari stays open.
**My mistakes, fixed (18 entries, one checked transaction; 171 entries changed in total, nothing but the category differs):** petrol sitting in Home (3) and in Bike with no subcategory (2) → Bike / Petrol; Bike repair (1) → Service; Box cricket in Other (3) and in Entertainment / Movies (1) → Entertainment; "Khabar nai / Pata nahi" notes in Other (3 expense, 5 income) → Modified Balance (same meaning as the Gujarati category I had merged). Also corrected: I said 137 categories became 62; the live count was 135.
**Found, not decided (need Parth's answer):** Home vs Home things (same thing, 28 + 48 entries, same kinds of entries); food and sweets inside Home things / Home (about 25 entries); recharges in 5 categories; lend money in 6 places while the app also has its own Lend & borrow ledger (8 records); Social holds lend money; Personal care; Needed Things; Investment / share-market money in 3 places; Entertainment holds purchases; trips have no home since Travel was removed; income Friends na baki hoy mixes loan repayments with trip and movie shares; two near-identical income names; Food sub-names that do not match their entries; Health sub-names; Shopping / Jwellery oddities; ice cream in 5 places.
**Undo files** (in `D:\App data\Money\Category cleanup\`): `round3-fixes-undo-2026-12-28.json`, `round2-undo-rebuilt-2026-12-28.json` (rebuilt: the first copy was overwritten when I ran a script twice by mistake), `live-snapshot-2026-12-28.json` (original).

## Round 4, 2026-12-28 (late): Parth's answers on the confusions (owner-confirmed; measured)
**Said:** petrol and Bike repair fixes are right; Box cricket goes in Entertainment, not Movies, in a new subcategory "Fun with friend"; Khabar nai / Pata nahi fixes are right. Treat = I paid the full bill, Soljari = only my part. Home vs Home things are one: home or Mom expenses go in Home things; food bought for the house (ingredients) goes in Home things; ready food (sandwich, jalebi, khaman) goes in Food / With family; ice cream is food; Mom recharge stays in Home things; the Jio recharge in Health is wrong and belongs in Bills. Social stays as it is (all lend entries in Social); income lend is good; Other stays as it is; Wallet stays; Investment is good. "Other things I have to explain more."
**Done (63 entries, one checked transaction; 228 entries changed in total, nothing but the category differs; app Categories screen checked after sync):**
- **Home and Home things merged into Home things** (subcategories Grocery, Mom things, give to Home). Home and Household help removed.
- Ingredients (milk, mayonnaise, bread, dahi, cheese, paneer, Grocery notes) → Home things / Grocery (10). Mom recharge, Mom mahendi and other Mom entries → Mom things (6). Other Home items (parcel, extension board, recharge) → Home things (8).
- Ready food at home (sandwich, jalebi, khaman, jalpuri, nasto) → Food / With family (11); chocolate for friends and a friends' sandwich → plain Food (2).
- Ice cream and candy from Home things, Home, Mom things and Food / Dinner → Food / Ice cream (13), his existing subcategory (my reading: "separate category for ice cream" and "ice cream is food"). Candy under Home things / Nasto → Food / Nasto (1). Food / Dinner removed (empty). Plain Food ice cream untouched.
- **Entertainment / Fun with friend created** with 11 entries: box cricket (10), Melo, farm house trip.
- **Bills restored** (with Mobile recharge); the Jio recharge from Health → Bills / Mobile recharge (1).
**Not changed:** all plain Food (Trit vs Soljari), Social, income, Other, Wallet, Investment. **Still open ("I have to explain more"):** Needed Things, Personal care, Entertainment purchases (guitar, speaker), trips, Health / Shopping sub-names, remaining recharges (Needed Things, Mom things).
**Undo:** `D:\App data\Money\Category cleanup\round4-undo-2026-12-28.json` (old category of every move, restored and removed categories).

## Open confusions after round 4 (2026-12-28, Parth asked for every one; nothing changed; waiting for his explanation)
Food: what (Nasto, Ice cream, Proper jamvanu) and with whom (With family, Friends trit, Soljari) are mixed as subcategories, so the same item can sit in 2 to 3 places; Friends trit and Soljari hold non-food or odd entries; two box cricket entries sit in Soljari. Home things: what "Parcel" means (6 places), recharges, money given to Mom vs Mom things, Khabar nai notes left in other categories. Social and Other: lend money in Other (about 10,300 rupees) vs "Other stays" rule; the app's Lend & borrow ledger (8 records) vs entries. Needed Things, Personal care, Entertainment purchases, Shopping oddities, Health and Bike sub-names, other people's petrol, trips, "Diorin office" food and costs, ATM cashout entries, typo names. Full list was given to Parth in chat.

## Round 5, 2026-12-28 (evening): Parth went through every expense category (owner-confirmed; measured)
**Said:** Food without a subcategory, Friends trit, Nasto, With family, Ice cream, Social, Investment, Home things, Entertainment, Bike, Health, Learning & Education, Transport, Modified Balance, Work, Personal care: okay. Ignore Other. Soljari name: up to me. Divide Proper jamvanu and remove it. Needed Things is not needed. Mom's and his recharges go in Bills. Cashout is a balance fix. Every category gets one common subcategory (like Entertainment inside Entertainment). Income is on hold, next.
**Done (34 entries, one checked transaction; nothing but the category differs):**
- "With Friends ( Soljari )" renamed **Friends soljari**.
- **Proper jamvanu removed**; its 10 entries: 2 Friends trit, 5 With family, 2 Nasto, 1 Friends soljari.
- **Needed Things removed**; its 9 entries: Work 2, Learning & Education, Entertainment, Modified Balance, Bike / Service, Shopping / Clothes, Bills, Home things 1 each.
- **Shopping:** all 9 entries without a subcategory placed (Clothes, Footwear, Accessories; the card charge in Bills).
- **Bills:** Mom recharge created (5); two recharges whose owner is not known are in Mobile recharge.
- **Common subcategory** with the category's own name created in 11 categories (Health already had one). Not in Investment, Other and Modified Balance, which have no subcategories.
**My readings:** Dosa 29 Aug went to With family (he named the dosa group, not this entry by number); the bhindi masala dinner "food for home" went to With family.
**Open:** move the 332 older entries without a subcategory into the common subcategory or leave them; whose the two Mobile recharge entries are; whether the Jio entry in Bills is his or a friend's; income categories (next).
**Undo:** full copy before this round: `D:\App data\Money\Category cleanup\round5-undo-full-2026-12-28.json`.

## Round 6, 2026-12-28 (evening): all 727 expense entries organized (owner-confirmed; measured)
**Said:** "we have 727 entries, that thing you have to change also"; double-check in the database.
**Done:** the 332 entries that had only a main category moved into the common subcategory of the same category (Food 218, Social 50, Transport 20, Home things 15, Entertainment 11, Learning & Education 10, Health 3, Work 3, Personal care 2). The other 33 are in Other, Investment and Modified Balance, which have no subcategories.
**Checked in the database against the original copy:** 894 of 894 rows present, 727 expense entries, 527 of them have a different category than at the start of the day, 7 income entries (balance fix), no other field different, no entry on a missing category. Total expense unchanged.
**Undo:** `D:\App data\Money\Category cleanup\round6-undo-full-2026-12-28.json`.

## Round 7, 2026-12-28 (evening): last open points closed (owner-confirmed; measured)
**Said:** an entry whose note or description says movie goes in Movies; a recharge with no name in the note or description is his own; the Jio entry of 58 rupees is Social.
**Done:** 8 movie entries moved to Entertainment / Movies (now 12); the Jio entry moved to Social / Social; Bills / Mobile recharge renamed **My recharge** (2 entries, his). Checked in the database: only categories differ. Undo: `round7-undo-full-2026-12-28.json` in the same private folder.
**Next:** the income categories.

**Confirmed by Parth (2026-12-28, after round 7):** "i think all are done right about category". The expense categories are final; the income categories are not started.

## Notes cleaned, 2026-12-28 (night): Parth reviewed the list and said "Go, change all" (owner-confirmed; measured)
**His rules for the Note field:**
- **Food = food + person** ("Manchurian with Parth"). Notes with only a name stay as they are.
- **Similar things get one note**, the detail goes in the description (example: Wedding things).
- Nicknames of one person become one name; one group of friends has one name. The exact names are in the private plan file.
- "Khabar nai", "Pata nahi", "Difference" = **Balance fix**, in Modified Balance; the old word stays in the description.
- A gift is noted "Gift" and sits in Social / વ્યવહાર.
**Done (189 entries, one checked transaction):** 189 notes, 20 descriptions and 3 categories changed; amounts, dates, accounts and types identical. 3 of the 189 are income entries (a name only). A second, separate check found 189 of 189 right.
**Private files:** list `notes-plan-2026-12-28.json`, undo `round8-notes-undo-full-2026-12-28.json`, both in `D:\App data\Money\Category cleanup\`.
**Later the same night:** Parth confirmed that the three similar nicknames are one person; the notes now use one name. Undo: `round9-notes-undo-full-2026-12-28.json`.
**Open:** the income categories.

## Income, 2026-12-28 (night): 8 categories, every entry with a description (owner-confirmed; measured)
**Said:** the 20,000 is from Mehul bhai, note it as Trivara freelance; add information in the description so he knows what it was; improve all.
**Done (144 income entries, one checked transaction):** 74 got a new category or subcategory, 103 a cleaner note, 142 a clear description; amounts, dates and accounts identical. Structure and rules: [[money-categories]].
**Undo and exact list (private):** `round10-income-undo-full-2026-12-28.json`, `income-final-2026-12-28.json` in `D:\App data\Money\Category cleanup\`.
