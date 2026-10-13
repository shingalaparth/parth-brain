---
title: Diorin Diwali Statics Campaign — Plan (2026-10-05)
type: campaign-plan
brand: Diorin
status: v2 — owner decisions applied; waits on Panther restamp + SKU names (§0, §7)
updated: 2026-10-05
---

# Diorin — Diwali Statics Campaign Plan (2026-10-05)

## 0 · Owner decisions, 2026-10-05 (v2, supersedes the matching parts below)

| Topic | Decision (Mehul, in chat) | Effect on this plan |
|---|---|---|
| ₹399 hook | **Keep.** ₹399 is the price before GST; the site shows ₹419 incl. GST (399 × 1.05 = 418.95). No SKU repricing | P0-1 closed for the six non-Panther concepts. Landing B stays `limited-time-offer` price-ascending. One note: checkout and PDP show **₹419**, the image shows ₹399, so buyers see ₹20 more than the ad. Optional fix on the images or text: "₹399 + GST". Mehul's call |
| Waterproof / anti-tarnish | **Owner confirms the claims hold.** Kept on the images | P0-2 closed as an owner-confirmed claim. Evidence is not in the vault (`positioning.md` still says 6–12 months with care); proof not seen by me. Log it as owner-asserted |
| Panther | **Not ₹399.** Mehul updates the Panther ads (restamp ₹829) and the SKUs | DC-1, DC-2 wait for corrected files. Pricing stays ₹829 |
| SKU names | Mehul will send them | DC-6, 7, 9 (and confirm DC-3, 5, 8) pending. Not blocking the build: ad copy below does not name SKUs |
| Margin | Later | §4 keeps ~50% as an unverified planning assumption |
| Diwali offer | Already tested by Mehul | Not re-tested. Bundle names may go in copy |
| `New Sales Campaign` | Mehul OKs pausing it | Done **at launch** (not now), so delivery is not lost before the new campaign starts. Needs his final "activate" at build time |
| Checkout leak | Fixed per Mehul | P1-7 closed on owner word; not re-verified by me |
| Instagram | Use the existing identity | P2-8 closed; the launch skill still reads the identity from the API and passes it to every ad |

## 0b · v3 — new creative folder `~/Downloads/Diorin-creatives` (reviewed 2026-10-05 evening)

**What is in it:** 6 statics × 3 sizes (DC-1 butterfly cuff, DC-2 flower ring, DC-3 linked ring, DC-4 teardrop hoops, DC-5 butterfly hoop earrings, DC-7 hamsa/evil-eye layered necklace) and **5 videos**, 9:16, 1080×1920, 12.5–16.8 s, H.264 + AAC. **No Panther file.** DC-6/8/9 and the old folder's numbering are gone. Statics now carry four badges (Waterproof, Anti Tarnish, Daily Wear, 18K Gold Plated). File naming trap: DC-1/2/3/4/7 are `-1` = 4:5, `-2` = 1:1, `-3` = 1.91:1, but **DC-5 is `-1` = 1:1, `-2` = 4:5**.

**₹399 is now real at category level.** Re-pulled the storefront the same evening: one ₹399 hook SKU per category, all in stock.

| Category | ₹399 hook SKU (handle) | Units |
|---|---|---|
| Bracelet | Triple Stardust Chain Bracelet (`triple-star-lattice-bangle-silver`) | 72 (31 Silver / 41 Gold) |
| Necklace | Delicate Crystal Knot Chain Necklace (`delicate-crystal-knot-chain-necklace-gold`) | 75 (34 / 41) |
| Ring | Flower Shaped Resin Ring (`flower-shaped-ring-gold`) | 67 (41 / 26) |
| Earring | Pearl & Bar Earrings (`pearl-bar-earrings-gold`) | 40 (**Gold 4**, Silver 36) |

Same four products also exist as **duplicate listings at other prices**: `flower-shaped-resin-ring` ₹529, `pearl-bar-earrings-silver` ₹459 (2 units), `delicate-crystal-knot-chain-necklace-silver` ₹419. Mehul to sync or unpublish so no ad path lands on the higher-priced twin. 254 hook units total vs ~39 expected purchases: stock is enough.

**Videos (each ends with an "Available on Amazon / Flipkart / Myntra / Eternz / Ajio" card, last ~2 s; audio present but not heard by me):**

| Video | Length | Shows | Verdict |
|---|---|---|---|
| `Diorin offer ad 1` | 15.9 s | bow bracelet, necklace, hoop earring. Text "Starting from ₹399", "Special Offer Everyday Wear Jewellery" | **go.** Category-neutral, price wording valid |
| `Diorin offer ad 2` | 16.8 s | key/snake/heart necklaces, earrings. "Starting at just 399/-", "Anti-Tarnish · 18Kt · Everyday Wear" | **go** (claims owner-confirmed) |
| `vDiorin offer ad 3` (filename typo) | 12.5 s | hamsa layered necklace (₹699), evil-eye pendant. "**In just 399rs**" | **hold.** "In just" on a ₹699 piece = price on the SKU shown is wrong (incident 19). Edit to "Starting at 399rs" |
| `Diorin offer ad 4` | 14.1 s | snake bangles and baguette bangle (₹979–1,649 range). Only frame 1 says "Starting from"; the rest say bare "399rs" | **hold.** The ₹399 bracelet (Triple Stardust) is never shown. Edit every frame to "Starting from", or show the Triple Stardust |
| `Diorin offer ad 5` | 14.1 s | hoops, eye studs, butterfly hoops (₹949). Bare "399rs" after frame 1 | **hold.** Same fix |

End card: sends viewers to marketplaces where checkout, attribution and price are not yours; the Myntra logo is blurred in video 1 and clear in the others. Recommend cutting it from the ad versions. Mehul's call, not blocking.

**Structure v3 (replaces ad set A/B above, same $25/day, same $350 cap):**

| Ad set | Budget | Ads | Placements | Landing |
|---|---|---|---|---|
| **1 Statics** | $14/day | DC-1, 2, 3, 4, 5, 7 (6 ads) | FB Feed, IG Feed, Explore, profile feed | By category, price-ascending: cuff → `/collections/bracelet`, rings → `/collections/ring`, hoops → `/collections/earrings`, necklace → `/collections/necklace`, each `?sort_by=price-ascending`. The ₹399 SKU then shows first |
| **2 Videos** | $11/day | Videos 1 and 2 at launch; 3, 4, 5 added once re-edited (new ads in a live ad set, no budget edit) | Advantage+ placements (9:16 is native in Reels/Stories, incident 15 satisfied) | `/collections/limited-time-offer?sort_by=price-ascending` (mixed categories) |
| Panther | none | no creative yet | | Add as ad set 3 only with Mehul's files **and a new cap** |

This also finally answers the video-vs-static question the 799 test could not (it held only videos).

**Landing check (storefront, 2026-10-05 evening):** every category collection's cheapest available item is the ₹399 hook SKU: bracelet (63 items), ring (29), earrings (35), necklace (142). `limited-time-offer` (153 items) has min ₹399 but holds only 3 of the 4 hook SKUs (**no Pearl & Bar Earrings**), so the mixed-category video landing shows no ₹399 earring. The launch skill re-runs this at build (gate D).

**Still open before activation (v3):** (1) video re-edits for 3, 4, 5 are not blocking; launch with 1 + 2. (2) Pearl & Bar Gold has 4 units: if the earring ad wins, stock drains fast. (3) Duplicate-listing price sync. (4) SKU names for the pictured items (DC-1…DC-7) if Mehul wants them in copy. (5) Panther creative only if he wants ad set 3.

## 0c · v4 — owner decisions on placements, sizes and videos (2026-10-05, late)

| Topic | Decision (Mehul) | Effect |
|---|---|---|
| Placements | **Broad for now: all placements (Advantage+ placements), both ad sets.** Narrow later, from data | Supersedes "feeds only" in 0b, §5 and the Launch Spec. Audience Network and Threads stay in (no Diorin evidence for excluding them) |
| Static sizes | Every static has resized versions. **Pick the file by placement** | Mapping below |
| Videos | **Use videos 1 and 2 now.** Mehul updates videos 3, 4, 5 later | Ad set 2 launches with 2 videos; 3–5 are added as new ads after re-edit |

### Static size by placement

| Placement group | File used | Notes |
|---|---|---|
| FB Feed, IG Feed, IG Profile feed, IG Explore, FB Marketplace | **4:5** (1122×1402) | Primary. 1:1 supplied as the second feed option |
| FB Right column, FB Search results | **1.91:1** (≈1734×907) | |
| Audience Network, Messenger inbox, Threads | **1:1** (1254²) | |
| FB/IG Stories, FB/IG Reels, Messenger Stories | **No 9:16 static exists.** Meta fits the 4:5 into the vertical frame | **Known risk (incident 15):** the price stamp and badges sit low in the image and the Reels/Stories UI covers the bottom third. Read the placement split before keeping them |

Filename map (do not trust the suffix): DC-1, 2, 3, 4, 7 = `-1` 4:5, `-2` 1:1, `-3` 1.91:1. **DC-5 = `-1` 1:1, `-2` 4:5, `-3` 1.91:1.**
Build method: one ad per static with **placement-based media** (asset customization: 4:5 + 1:1 for feeds, 1.91:1 for right column/search, 4:5 for vertical). Whether the Meta connector supports per-placement media is **not verified**; the launch skill checks the tool at build. If it does not, each ad runs the 4:5 file alone and Meta crops it for other placements, and I tell Mehul before activating.

### Videos in broad placements

9:16 1080×1920 is native in Reels, Stories and Explore-video. In feeds Meta shows a 4:5 centre crop (about 15% off the top and bottom): the "Starting from ₹399" lines sit at 17–25% from the top, so they survive; video 1's first line ("Special Offer") sits near 14% and may clip in feed. In Reels the bottom third is covered by the UI, which covers the "diorin.com" line. Neither blocks launch.

### Ad build sheet v4 (what `d2c-ads-launch` builds; replaces the earlier sheet)

Campaign `DIO | Sales | Diwali 399 Statics | Purchase | Oct26`, ABO, Advantage+ placements on both ad sets, Instagram identity = the existing one, UTMs `utm_source=facebook&utm_medium=paid&utm_campaign=dio_diwali_oct26&utm_content=<ad>`. CTA Shop Now. Copy is a draft for Mehul. No "2 Lakh+", no "4.58★".

| Ad set | Ad | Media | Landing (all `?sort_by=price-ascending`) | Headline | Primary text |
|---|---|---|---|---|---|
| **1 Statics** `$14/day` | S1 DC-1 butterfly cuff | by placement (table above) | `/collections/bracelet` | Bracelets From ₹399 | Your wrist deserves better. Diwali Sale: bracelets from ₹399. Anti tarnish, waterproof, 18K gold plated. Cash on Delivery. |
| | S2 DC-2 flower ring | same | `/collections/ring` | Rings From ₹399 | A little flower, a lot of pretty. Diwali Sale: rings from ₹399. Anti tarnish, waterproof. Cash on Delivery. |
| | S3 DC-3 linked ring | same | `/collections/ring` | Diwali Sale: Rings From ₹399 | The detail is in the design. Rings from ₹399. Anti tarnish, waterproof, daily wear. |
| | S4 DC-4 teardrop hoops | same | `/collections/earrings` | Earrings From ₹399 | Meet your new everyday obsession. Diwali Sale: earrings from ₹399. Anti tarnish, waterproof. |
| | S5 DC-5 butterfly hoops | same (`-1` is 1:1) | `/collections/earrings` | The Earrings Everyone Asks About | Butterfly hoops that get noticed. Diwali Sale from ₹399. Cash on Delivery, free delivery. |
| | S6 DC-7 hamsa necklace | same | `/collections/necklace` | Necklaces From ₹399 | Two layers, one symbol. Diwali Sale: necklaces from ₹399. Anti tarnish, waterproof, 18K gold plated. |
| **2 Videos** `$11/day` | V1 `Diorin offer ad 1.mp4` | 9:16 as is | `/collections/limited-time-offer` | Diwali Sale: Jewellery From ₹399 | Everyday wear jewellery, special Diwali offer from ₹399. Visit diorin.com, Cash on Delivery. |
| | V2 `Diorin offer ad 2.mp4` | 9:16 as is | `/collections/limited-time-offer` | Starting At Just ₹399 | Anti-tarnish, 18Kt, everyday wear. Diwali Sale from ₹399. Free delivery, Cash on Delivery. |
| later | V3, V4, V5 | after Mehul's re-edit ("Starting from" on every frame) | `limited-time-offer` | | added as new ads in ad set 2; no budget edit |

### Read rules for the broad placement test

- **Day 2 (Thu 8 Oct): read only.** Placement breakdown (platform and position) for both ad sets, plus gender and age. No edits (72-hour rule, incident 18).
- **Day 4 (Sun 11 Oct 00:00): the one change window.** Any placement with at least $3 spend and 0 add-to-carts, **in the statics ad set only**, is a candidate to exclude (Stories/Reels expected). Exclude only on that evidence. Videos keep all placements.
- If men exceed 20% of spend, rebuild with women only at the same Day-4 window.
- Spend cap, Day-4 stop rule and Day-7 gate are unchanged.

## 0d · Learning-phase check (asked 2026-10-05 night) — proposal, needs Mehul's OK

**Question:** at this budget, will any ad set leave Learning?
**Answer: no.** Not in the 2-ad-set structure, and not in any single ad set at $25/day.

Rule used: Meta's learning phase ends after about **50 optimisation events (purchases) in 7 days** with no significant edit. Source: archived Kit sources (`sources/…/Creative-Testing`, `Campaign-Structure-ABO-vs-CBO`) and Meta's own guidance; **Kit 33 does not verify it, and canonical Kit 31 rule 8 says 50 conversions is not a universal gate.** Use it as a delivery-stability yardstick, not a pass/fail test. Not verified: that adding a new ad counts as a significant edit (my recollection of Meta's list).

| Setup | 7-day spend | Purchases at best CPA $6.21 | at assumed $9 | at today's $15.86 | vs 50 |
|---|---|---|---|---|---|
| Statics ad set, $14/day | $98 | 15.8 | 10.9 | 6.2 | 12–32% |
| Videos ad set, $11/day | $77 | 12.4 | 8.6 | 4.9 | 10–25% |
| **One ad set, $25/day** | $175 | 28.2 | **19.4** | 11.0 | 22–56% |
| Spend needed per ad set for 50 | | $310 ($44/day) | **$450 ($64/day)** | $793 ($113/day) | |

Live evidence: `New Sales Ad Set` `120249377106570576` has spent $74.11 over about 6 days, counts **5 conversions**, status **LEARNING** (read 2026-10-05). Whole-store volume is about 19 orders a week from every source, so 50 per week per ad set is above what the whole store sells today.

**Consequences**
- Splitting $25/day across two ad sets makes it worse (10–16 purchases each per week). Kit 24's own default for a low-volume store is **one coherent sales campaign, small creative batch**. The static-vs-video split was never a randomised test (Kit 31 rule 9), so little is lost by merging.
- **Proposed v5: one ad set, $25/day, all 8 ads (6 statics + videos 1 and 2), Advantage+ placements.** Same $350 cap. Meta allocates between statics and videos; read results per ad, directionally. Landing pages stay per ad (category pages for statics, `limited-time-offer` for videos).
- Expect **Learning Limited** for the whole run. That is acceptable for a 14-day, $350-capped, directional test; it means less stable delivery and a higher CPA, not no sales. Kit 24: do not raise the budget just to satisfy a formula.
- To really exit learning: about **$64/day on one ad set** (about $450/week, about $1,200 to 26 Oct). Expected gross-margin loss at $9 CPA and ₹800 AOV is about **−$220 per week**, above this plan's loss cap, while store-truth MER is 0.5–0.9. Not recommended now; Mehul can fund it with a new cap.
- **One edit window only.** Adding videos 3–5 and any placement exclusion each risk resetting learning: do them together at the **Day-4 (Sun 11 Oct 00:00)** review, not one by one.

## 0e · v5 — budget decision (Mehul, 2026-10-05 night): $50/day, two ad sets

| Item | Decision |
|---|---|
| Daily budget | **$50/day total.** Ad set 1 **Statics $30/day**, ad set 2 **Videos $20/day**, ABO. 0d's "merge into one ad set" is **declined**; two ad sets stay |
| Placements, ads, landing pages | unchanged (0c build sheet v4). Only the budgets change ($14 → $30, $11 → $20) |
| Spend cap | **Stays $350 for week 1.** At $50/day it is reached on Day 7 (13 Oct), not Day 14. Worst day (175%) = **$87.50**; worst week (7×) = $350 = the cap |
| Week 2 | **Not authorised by this plan.** Continue only through the Day-7 gate (§7) with a new cap, owner and review date |
| Spend ceiling | $50/day ≈ ₹4,400/day ≈ ₹1.3L/month, inside the ₹4–8L/month ceiling (`system/ad-rules.md`) |
| `New Sales Campaign` | Pause at launch as agreed, so the account runs only this campaign ($50/day, up from about $20–35) |

**Learning-phase math at the new budget** (50 purchases in 7 days per ad set; same caveats as 0d):

| Ad set | 7-day spend | Purchases at $6.21 | at $9 | at $15.86 | CPA needed to reach 50 |
|---|---|---|---|---|---|
| Statics $30/day | $210 | 34 | 23 | 13 | **≤ $4.20** |
| Videos $20/day | $140 | 23 | 16 | 9 | **≤ $2.80** |
| Campaign $50/day | $350 | 56 | 39 | 22 | |

Reading: the statics ad set can leave Learning only if CPA is at or under about $4.20, which is below breakeven ($4.55) and below anything this account has achieved. So it is exiting only if the test is already winning. The videos ad set will not exit. Plan for Learning Limited on both; judge by purchases and store orders, not by the status label.

**Expected result at $350 (unchanged cap, now spent in 7 days):** about 39 purchases at $9 CPA; gross-margin loss about **−$173** at ₹800 AOV, **−$106** at ₹1,100 AOV, **−$270** at today's $15.86 CPA. Margin is still the ~50% assumption until Mehul updates it. The risk that comes with doubling spend: the store-truth MER has been 0.5–0.9 and the 10-02 audit says "repair, not scale"; this is a bounded, owner-chosen bet, not a scale decision.

**Rescaled rules for $50/day:** Day 4 (Sun 11 Oct 00:00): **stop if spend ≥ $175 and ≤ 2 Meta purchases.** First-hour spend trigger: > 25% of daily budget per ad set ($7.50 statics, $5 videos). One edit window at Day 4 (placements, videos 3–5): unchanged from 0d.

*(v2 text below kept for the decisions it records; where it conflicts with 0b, 0c, 0d or 0e, the later section wins.)*

**Still open before activation (v2):** corrected Panther files (DC-1, DC-2, with the DC-2 headline "Our most-ordered bracelet"), SKU names for DC-6/7/9.
**If the Panther files are late:** launch ad set B alone at $17/day on 7 Oct 00:00 IST and add ad set A ($8/day) later with its own 00:00 IST start. Do not hold the whole campaign for two ads.

Plan only. Nothing was created or changed in Meta or Shopify. Build and go-live belong to `d2c-ads-launch`.
Brand: **Diorin main** (Panther bracelet and diorin.com make that unambiguous). Account `1296971795644150` (USD). Sanskruti numbers are not in this file.
FX ₹88 / $1 (`ads-skills-context/diorin.md`). Up: [ads-research index](../README.md)

## 1 · Recommendation

1. **No separate awareness campaign.** One **Sales / Purchase** campaign, ABO, **2 ad sets, $25/day, spend cap $350 (14 days)**. The Diwali offer is the awareness: it is printed on every static, and cold people see it inside a Purchase campaign (Kit 23: awareness needs a funded reach plan and a lift read; $25/day cannot fund one).
2. **Ad set A = Panther (2 statics) → Panther PDP. Ad set B = Diwali sale (6 statics) → `limited-time-offer` collection.** Not one ad set per collection: six collections × a workable budget is $60+/day, which the account cannot afford at ROAS 0.47.
3. **Do not launch the 24 files as they are.** Two things on every image fail the vault's own price and claim rules (§3): **"STARTING FROM ₹399" has no SKU behind it (cheapest live price is ₹419)** and **"WATERPROOF / ANTI TARNISH" contradicts `positioning.md`**. Fix = 1 Shopify price change + a re-export. Earliest go-live **Wed 7 Oct 00:00 IST**.
4. **Odds, plainly:** at a ~₹800 order, breakeven CPA is **~$4.55**. Best CPA in 90 days is $6.21; last 7 days $15.86. Expected result is a **loss of roughly $100–300 to learn**, not a profit. The only lever that changes that is **order value** (bundle), so the landing and copy must pull toward 2+ items.
5. **Pause `New Sales Campaign` ($20/day, ROAS 0.47) at launch**, so total account spend stays about $25–35/day. Owner decision (§7).

## 2 · Evidence read

| Source | Window | Finding |
|---|---|---|
| Vault | read 2026-10-05 | `ads-skills-context/diorin.md`, `incident-log.md` (rows 1–20), `experiment-log.md`, `META-ADS-ACCOUNT-ROUTING.md`, `context/economics.md` (**dated 2026-08-03, stale**), `positioning.md`, Kit 00, 21, 23, 24, 25, 31 (21/25/31 read as already summarised in the 10-01 plan + 10-05 audit), weekly audit 2026-10-05, 10-01 statics plan |
| Meta `1296971795644150` | 7d to 2026-10-05 | $158.65 spend, 10 purchases, ROAS **0.47**, CPM $1.75, CTR 1.41%. 28d CPA best campaign: Catalog Top40 $13.41 |
| Meta, ACTIVE now | 2026-10-05 | Only `New Sales Campaign` `120249377106550576`, $20/day, 7d ROAS 0.59, CPA $12.35. The 799 Hook campaign was paused 2026-10-05 (audit) |
| Shopify `diorin-design.myshopify.com` (confirmed by `get-shop-info`) | monthly | Jun 733 orders, Jul 612, **Aug 63, Sep 62**, Oct 1–5: 21. Sep AOV ₹1,048 |
| Shopify, last 30d | to 2026-10-05 | Top: Teddy Bear Necklace 32 orders, Solitaire Pendant 8, mangalsutras 2–6 each, **Panther 3** |
| Shopify, last 91d | | **Panther 135 orders / ₹1.36L net, #1 (Teddy Bear 57)**. Weekly: 35–38 orders/wk in July, 11–12 in early Aug, **0–2/wk since mid-Aug**. July was also the month of $5.9K Meta spend. So Panther's volume tracked paid spend (inference; no ad-level attribution), not proven unaided demand |
| Pixel `1101141849025942` 7d | 09-28 → 10-05 | All funnel events firing. Raw Purchase = 54 vs 19 store orders (≈3×, the known triple-fire); Meta counted 10 deduped. **Not reconciled order by order** |
| Live site, public storefront | 2026-10-05 | Banner "Diwali Sale is live — jewellery starting at just ₹399". **0 of 358 available variants ≤ ₹399; cheapest ₹419** (6 necklaces/earrings). Only 12 variants ≤ ₹499, no ring/bracelet. Cheapest ring ₹529, bracelet ~₹639, earring ₹459. Compare-at ₹2,999 shown as "SAVE 73%" on Panther |
| Shopify active discounts | 2026-10-05 | One automatic discount: app `WeUpsell Popup Discounts`. Bundle collections `BUY 2 FOR ₹1699` (143 items), `BUY 3 FOR ₹2499` (171), `Offer auto-applied at checkout` (123). **How each is applied at checkout: not verified** |
| Panther stock | 2026-10-05 | Two listings: gold-handle (`the-empress-panther-duo-chain-gold-bracelet`) Gold 40 / Silver 107; silver-handle (`crystal-panther-chain-silver-bracelet`) 101 / 104. Both ₹829, `available: true` |
| Creative folder `~/Downloads/Diorin new creative 399` | opened 2026-10-05 | 24 PNGs = 8 concepts (DC-1,2,3,5,6,7,8,9; no DC-4) × 3 sizes (1254², 1122×1402 = 4:5, 1734×907 = 1.91:1). **No 9:16.** Viewed the 1:1 of each concept |
| Not verified | | account timezone; Instagram identity; **margin at the revised prices** (vault still says ~50%); contribution margin, RTO; exact Diwali offer mechanics; whether the 399 is reachable through any cart discount |

## 3 · Creative audit (the files in the folder)

Every file carries the same three things: **"STARTING FROM ₹399"**, **"WATERPROOF · ANTI TARNISH · DAILY WEAR"**, and a Diorin pink/serif system. Design quality is consistent and on-brand. The copy on the images is the problem.

### Two failures that hit all 24 files

| Issue | Evidence | Rule | Fix |
|---|---|---|---|
| **"Starting from ₹399" is not a real price.** Cheapest live variant ₹419. Pictured SKUs are higher (Panther ₹829, butterfly hoops ₹949, evil-eye double layer ₹699) | Storefront `products.json`, 358 available variants | Incident 7 and 19: burned-in price must match the live price of the SKU shown; a "from ₹X" is valid only if the collection really starts at ₹X | (a) Reprice the six ₹419 SKUs to ₹399 (₹20 each; also makes the site banner true), **and** (b) land the six non-Panther concepts on `limited-time-offer` sorted price-ascending, **and** (c) restamp the two Panther concepts with the real price (₹829). Alternative: restamp every file per SKU |
| **"WATERPROOF" and "ANTI TARNISH" are unsupported.** `positioning.md`: Diorin is 18K gold-plated, "lasts 6 months to 1+ year with care", not anti-tarnish; B-segment marketing "must not overclaim longevity". PDP says only "Tarnish-Resistant" | `context/positioning.md` lines 21–23; brief rule 2 in `static-ad-brief-20-all-categories.md`; open item #2 of the 10-01 plan, still unresolved | `verification-before-shipping`; Kit 26 | Mehul provides a supplier/lab proof for each word, **or** the designer swaps the two badges for "Daily wear · Skin safe · Free delivery · COD" (all on the PDP today). "Skin safe" also lacks a test report: use only if Mehul has it |

### Per concept

| File | Concept / headline | Pictured product (match to live) | Verdict |
|---|---|---|---|
| **DC-1** | Panther on wrist, "One bracelet. One wrist." | Empress Panther Duo-Chain, Gold, **₹829** | go after restamp ₹399 → ₹829 |
| **DC-2** | Panther flat, "The bracelet that outsold everything else we make." | Panther, **₹829** | **reword**: true over 91d (135 vs 57 orders), **false over 30d** (3 vs Teddy Bear 32). Use "Our most-ordered bracelet" (true in both windows). Restamp ₹829 |
| **DC-3** | Layered evil-eye/hamsa necklace, "Two layers. One symbol." | Likely Hamsa Evil Eye Double Layer Necklace **₹699** (confirm) | go after price fix |
| **DC-5** | Butterfly hoop earrings, "The earrings everyone will ask about." | Likely Butterfly Dangle Hoop Earrings **₹949** (confirm) | go after price fix. Highest-priced earring in the set |
| **DC-6** | Chunky gold teardrop hoops, "Meet your new everyday obsession." | **Not identified** in the catalog search | Mehul names the SKU and price |
| **DC-7** | Linked CZ ring, "The detail is in the design." | **Not identified** | Mehul names the SKU and price |
| **DC-8** | Multicolour flower ring | Possibly Rainbow Flower Ring **₹599** (confirm) | go after price fix |
| **DC-9** | Butterfly mother-of-pearl cuff, "Your wrist deserves better." | **Not identified** (White Opal Flower Cuff ₹769 is a flower, not a butterfly) | Mehul names the SKU and price |

Other notes: copy lines are fine, no medical or "real gold" claims (check "Looks like real gold" stays off the ads). 24 files give ratios 1:1 / 4:5 / 1.91:1, so **feeds only**; Stories/Reels need a 9:16 cut, which does not exist (incident 15 logic: do not drop feed-shaped statics into vertical placements).

## 4 · Economics

| Item | Working | Result |
|---|---|---|
| Planning AOV (one order) | Sep ₹1,048 gross; 7d net ₹603 after discounts/cancels; Oct 1–4 ₹750–850. Take ₹800 | ₹800 ≈ $9.09 |
| **Breakeven CPA** | ₹800 × 50% (**margin unverified at new prices**) = ₹400 | **≈ $4.55** |
| **Target CPA, ROAS 2.5** | ₹800 / 2.5 = ₹320 | **≈ $3.64** |
| If the hook is a real ₹399–419 single item | ₹410 × 50% = ₹205 | BE CPA **≈ $2.33**: not reachable. The ad only works if buyers add items |
| BE CPA at ₹1,300 basket | ₹1,300 × 50% = ₹650 | ≈ $7.39: above the best 90d CPA ($6.21). **Basket size is the lever** |
| Assumed CPA | between best-90d $6.21 and 7d $15.86 | **$9** (range 6–16) |
| **Loss cap (proposal)** | $25/day × 14 days | **$350 ≈ ₹30,800** |
| Expected purchases | $350 / $9 | **~39** (22–56). Expectation, not a sample (Kit 24) |
| Expected result at $9, ₹800 AOV | 39 × ₹800 = ₹31.2K ≈ $354; gross profit ≈ $177 | **≈ −$173** |
| At ₹1,100 AOV | revenue ≈ $488; gross profit ≈ $244 | ≈ −$106 |
| At current CPA $15.86 | 22 purchases × ₹800 | ≈ −$270 |

Unknown, never presented as profit: contribution margin, RTO % (62% of recent orders COD, 10% cancelled, per the 10-02 audit), repeat rate, shipping, gateway fees. Gross-margin breakeven is not profit. Spend is ₹30.8K against the ₹4–8L/month ceiling in `system/ad-rules.md`: within.

## 5 · Design

| Decision | Choice | Why |
|---|---|---|
| Outcome | Learn which Diwali static sells first orders at CPA ≤ $4.55, 7 Oct → 20 Oct, with the real delivery cutoff 29 Oct | Kit 25, 31 |
| Awareness | **None as a campaign.** Offer sits on the creative; Sales campaign reaches cold people. A reach test needs a lift design and budget the account does not have. Brand search or direct lift cannot be attributed to ads (Kit 23) | Kit 23; history: Traffic / ATC / engagement never produced a profitable week (incident 8; 10-02 audit) |
| Objective | OUTCOME_SALES, Purchase, pixel 3.0 | Kit 23 |
| Structure | **ABO**, 1 campaign, 2 ad sets. **A "Panther" $8/day**: DC-1, DC-2. **B "Diwali sale" $17/day**: DC-3, DC-5, DC-6, DC-7, DC-8, DC-9 (6 ads, within 3–6 per set). Controls allocation between a proven-product hook and the offer hook; ads compete inside the set | Kit 24 |
| Per-collection ad sets | **Rejected.** 6 collections × ≥$8/day = $48+/day on ROAS 0.47. Collections are covered by the creative mix (necklace, earrings, bracelet, ring) | budget |
| Existing campaign | `New Sales Campaign` (broad India, same audience): recommend **pause at launch**, so spend does not double (Kit 24 migration). Owner decision | overlap |
| Audience | India hard. Advantage+ audience ON; suggestion women 21–44. **Read gender and age from the API on day 2**; if men > 20% of spend, rebuild with women only | incident 8 |
| Placements | **v4: all placements (Advantage+), broad first, narrow on Day-4 evidence** (see 0c). Was: feeds only. Audience Network: no Diorin evidence, no exclusion | owner decision; incident 15 risk noted; Kit 07 |
| Landing A | `https://diorin.com/products/the-empress-panther-duo-chain-gold-bracelet` (Gold 40 units; Silver 107 on same listing). Watch Gold stock: at ~12 expected purchases for ad set A it holds | stock check |
| Landing B | `https://diorin.com/collections/limited-time-offer?sort_by=price-ascending` (153 items, ₹419–799, all categories). After the reprice the cheapest item is ₹399 | price truth |
| Offer / copy | Primary text: "Diwali Sale. Prices from ₹399 on necklaces, bangles and more" **only after the reprice**. Name the bundle (2 for ₹1,699 / 3 for ₹2,499) **only once Mehul confirms the rule and I test it on the real checkout** (incident 7). Never "waterproof", "anti-tarnish", "real gold", "2 Lakh+ customers", "4.58★" until each is proven (PDP shows 4.8 on **6** reviews; the 10-02 audit already flagged the 50,000+/400+ buyer claims as untraceable) | Kit 27; verification rule |
| Measurement | Store first: Shopify orders and gross vs the 1–5 orders/day baseline (21 orders 1–5 Oct). Meta Purchase second, 7d click + 1d view. UTMs per ad. Order-source field is empty on all orders, so paid vs organic cannot be split in Shopify | Kit 22 |
| Budget / pacing | $25/day; worst day $43.75 (175%); worst week $175 (7×); spend cap $350 (Meta Help 190490051321426, verified 2026-09-24, within 90 days) | Kit 24 |
| Stop / scale | §6. No scale below 20 purchases | Kit 12/21/25 |
| Seasonal timing | Karwa Chauth 29 Oct, Dhanteras 6 Nov, Diwali 8 Nov. Delivery cutoffs 29 Oct (Dhanteras) / 31 Oct (Diwali) per `sanskrutibydiorin/festival-research/01-festival-calendar-and-tiers.md`; site promises delivery in 3–7 days, so the last safe order day is ~22–26 Oct | Kit 25 |

## 6 · Launch Spec

| Field | Value |
|---|---|
| Brand / account / currency / timezone | Diorin / `1296971795644150` / USD / **read via API at build** (earlier campaigns used 00:00+05:30) |
| Pixel / event | Diorin 3.0 `1101141849025942` / Purchase |
| Catalog | none (statics, no DPA) |
| Campaign / objective / structure / bid | `DIO \| Sales \| Diwali 399 Statics \| Purchase \| Oct26` / OUTCOME_SALES / ABO, 2 ad sets (`A Panther`, `B Diwali Sale`) / lowest cost |
| Daily / **spend cap** / worst day | **v5: $50 total ($30 statics + $20 videos)** / **$350 (week 1)** / **$87.50** |
| Start / end | **Wed 2026-10-07 00:00 IST at the earliest, only after §7 P0 closes**; end at the cap or 2026-10-20 |
| Geography / age / gender / Advantage+ | India / 21–44 suggestion / female suggestion / ON |
| Placements | **Advantage+ placements (all), both ad sets** (v4, 0c). Statics: media chosen per placement |
| Identity | Page Diorin `877808652087680`; Instagram: read `ads_get_ig_accounts` at build, reconnect if missing (incident 9). Never drop IG silently |
| Creative | Ad set A: DC-1, DC-2 (corrected files, 4:5 primary, 1:1 and 1.91:1 as variants). Ad set B: DC-3, DC-5, DC-6, DC-7, DC-8, DC-9 (corrected). CTA Shop Now |
| Landing + UTMs | A: Panther PDP. B: `limited-time-offer?sort_by=price-ascending`. `utm_source=facebook&utm_medium=paid&utm_campaign=dio_diwali_oct26&utm_content=dc1…dc9` |
| Launch-watch pause triggers | First-hour spend > 25% of daily budget ($6.25); any ad Not Approved; LPV with zero ATC after $15. Pace watch T+15m, T+60m, T+3h (mandatory if started mid-day; incidents 17, 18) |
| Review dates / stop / scale | See §7 experiment record |
| Approval owner | Mehul |

## 7 · Experiment record and open items

| Field | Content |
|---|---|
| Hypothesis | A Diwali-priced static (Panther hero or ₹399-from collection offer) buys first orders at CPA ≤ $4.55 where the recent mix paid $12–16 |
| Control / variation | None. Concept exploration across 8 statics; cannot say which feature caused a result (Kit 25) |
| Unit | Ad set (A vs B). Ads inside a set are directional only |
| Metric / guardrails | Shopify orders and gross vs baseline; Meta CPA; ≤ $43.75/day, ≤ $350 total; men ≤ 20% of spend |
| Rules | **No budget edit, pause or resume for 72h** (incident 18) except a disapproval or a broken checkout. Day 2: read demographics. **Day 4, 00:00 (11 Oct): spend ≥ $175 and ≤ 2 Meta purchases → stop (v5, rescaled for $50/day; was $88 and ≤ 1).** Day 7 (14 Oct) or cap: ROAS < 1.0 → end. ROAS 1.0–2.0 → one iteration only if CPA is falling, same cap. **ROAS ≥ 2.0 on ≥ 10 purchases → one more week, new cap.** No scale decision below 20 purchases; every increase needs owner, cap, review window, rollback |
| Window | 7 days + 1 day lag; read 15 Oct morning |
| Follow-through | Log to `Ads-Log/` and `experiment-log.md`; owner Mehul |

### Ad build sheet (what `d2c-ads-launch` builds)

Campaign `DIO | Sales | Diwali 399 Statics | Purchase | Oct26`. Every ad: CTA Shop Now, Instagram identity = the existing one, UTMs `utm_source=facebook&utm_medium=paid&utm_campaign=dio_diwali_oct26&utm_content=<dc#>`. Sizes: 4:5 primary, 1:1 and 1.91:1 as variants. Drafts below are Mehul's to edit; no "2 Lakh+" and no "4.58★" until proven.

| Ad set | Ad name | File | Landing | Headline (draft) | Primary text (draft) |
|---|---|---|---|---|---|
| **A Panther** `$8/day` | `A1 DC-1 Panther Wrist` | DC-1 (restamped ₹829) | Panther PDP | Panther Bracelet, Diwali Price ₹829 | The Empress Panther bracelet. Our most-ordered bracelet. Diwali price ₹829. Free delivery, Cash on Delivery. |
| | `A2 DC-2 Panther Flat` | DC-2 (reworded + restamped) | Panther PDP | Our Most-Ordered Bracelet | Panther Duo-Chain, Gold or Silver. Diwali price ₹829. Free delivery, Cash on Delivery. |
| **B Diwali Sale** `$17/day` | `B1 DC-3 Evil Eye Layers` | DC-3 | `limited-time-offer?sort_by=price-ascending` | Diwali Sale: Jewellery From ₹399 | Two layers, one symbol. Diwali Sale is live, jewellery from ₹399. Anti tarnish, waterproof, daily wear. Cash on Delivery. |
| | `B2 DC-5 Butterfly Hoops` | DC-5 | same | The Earrings Everyone Asks About | Butterfly hoops that get noticed. Diwali Sale from ₹399. Cash on Delivery, free delivery. |
| | `B3 DC-6 Teardrop Hoops` | DC-6 | same | Your New Everyday Obsession | Chunky gold hoops for every day. Diwali Sale from ₹399. Anti tarnish, waterproof. |
| | `B4 DC-7 Linked Ring` | DC-7 | same | The Detail Is In The Design | Diwali Sale from ₹399. Anti tarnish, waterproof, daily wear. Cash on Delivery. |
| | `B5 DC-8 Flower Ring` | DC-8 | same | A Little Flower, A Lot Of Pretty | Diwali Sale from ₹399. Gold-plated, anti tarnish, waterproof. Cash on Delivery. |
| | `B6 DC-9 Butterfly Cuff` | DC-9 | same | Your Wrist Deserves Better | Diwali Sale from ₹399. Anti tarnish, waterproof, daily wear. Free delivery. |

Timeline: **Tue 6 Oct** corrected Panther files and SKU names in → I build everything PAUSED, read it back field by field, pause `New Sales Campaign` and activate on Mehul's "yes" · **Wed 7 Oct 00:00 IST** start · Thu 8 Oct read demographics (day 2) · **Sun 11 Oct 00:00** Day-4 stop check · **Wed 14 Oct** Day-7 decision · read 15 Oct · delivery cutoff 29 Oct.

### Open items that block launch (v1 list, see §0 for what closed)

| # | Item | Owner |
|---|---|---|
| **P0-1** | **₹399:** reprice the six ₹419 SKUs to ₹399 (or tell me which real SKU is ₹399), **or** the designer restamps each image with its real SKU price. Panther concepts: restamp ₹829 either way | Mehul / designer |
| **P0-2** | **WATERPROOF / ANTI TARNISH:** supply proof, or swap the badges (§3). Also drop "Looks like real gold" and any "2 Lakh+ / 4.58★" line from ad text | Mehul |
| P0-3 | Name the SKU in DC-6, DC-7, DC-9; confirm DC-3, DC-5, DC-8. Reword DC-2 headline ("Our most-ordered bracelet") | Mehul / designer |
| P0-4 | Margin at the revised prices. `economics.md` still says ~50% from 2026-08-03; if margin changed, BE CPA in §4 changes | Mehul |
| P1-5 | Confirm the exact Diwali offer and bundle rule; I test it on the real checkout, not the cart drawer (`d2c-ads-launch` gate D) | Mehul, then launch skill |
| P1-6 | Pause `New Sales Campaign` at launch: yes or no | Mehul |
| P1-7 | Checkout leak flagged 2026-10-05 audit (25 ATC, 0 purchases on 2 Oct; expired checkouts ₹2,118.60) is not fixed or re-verified. Ads will push traffic into it | Mehul |
| P2-8 | Instagram identity and account timezone via API; a 9:16 cut for Stories/Reels (optional) | launch skill |

Not blocking: DC-4 does not exist; skipped. Panther sold-out text in the PDP HTML is theme template text (`available: true` in `.js`, 40 Gold units).

---
Plan ready. Run `d2c-ads-launch` with this plan when you want to build it.

Up: [ads-research index](../README.md)
