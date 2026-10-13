---
title: Mangalsutra 25-video creative test — INR account
type: campaign-plan
status: draft — owner approval needed
updated: 2026-10-12
---

# Mangalsutra 25-video creative test (INR account)

This note plans how the 25 HyperFrames mangalsutra edits go into the INR account. It is a plan only. Nothing is built in Meta yet.
Up: [00-README](00-README.md) · Live mangalsutra campaign and caps: [02 Campaign 0](02-campaigns-adsets-ads.md) · Edit tracker (not in git): `~/Downloads/Mangasutra Edit/EDIT-INDEX.md` · Copy: `~/Downloads/Diorin Creative/_edits/MS-25-hooks.md` (v4) · Brief: [25-video batch](../../creative/briefs/2026-10-12-mangalsutra-25-video-batch.md)

Account `25809647898640333` · pixel 2.0 `1470380767995225` · Page `877808652087680` · landing `https://diorin.com/collections/mangalsutra` (same as Campaign 0).

## Do not add these to Campaign 0

Campaign 0 starts 13 Oct 00:00 IST and has a 72-hour no-edit rule. Its ₹14,000 cap only covers its 4 creator videos. Adding 25 ads there would reset learning and spend that cap. The test therefore gets its own campaign. It is built PAUSED and activated only after the Campaign 0 Day-4 read (16 Oct).

## Launch gate (owner rule: Campaign 0 is read first)

| Day-4 read of Campaign 0 (16 Oct) | Then |
|---|---|
| >10 purchases on ≥₹5,600 spent (passes) | Activate the test 17 Oct 00:00 IST. Its winners feed the week-2 `MS · Winner` ad set. |
| Fails, and hook rate or link CTR is weak | It is a creative problem, which is what these 25 are for. Activate the test. |
| Fails while CTR is fine and carts are made but few purchases follow | It is a site or basket problem, and new ads will not fix it. Hold the test and go to the basket fix in file 02. |

## Calendar sorts the 25 (checked in the project HTML, 2026-10-12)

| Group | Clips | On-screen wording | Last day live |
|---|---|---|---|
| Karwa Chauth | V05 · V15 · V18 · V24 | "Karwa Chauth" | **28 Oct** (Karwa Chauth is 29 Oct per file 02) |
| Diwali | V02 · V06 · V07 · V11 · V12 · V20 · V21 · V23 · V25 | "Diwali" | **31 Oct** (owner rule) |
| Evergreen | V01 · V03 · V04 · V08 · V09 · V10 · V13 · V14 · V16 · V17 · V19 · V22 | no date words | runs on after 31 Oct |

The brief table marks V04 and V14 as "Diwali" but their HTML has no Diwali text left (the copy was cut), so they count as evergreen. V02 ("Diwali price." on its CTA) and V11 ("Diwali offer · COD") carry Diwali wording that the brief table missed.

## Structure

Campaign `DIO · MS · Creative Test · Oct26` · Sales, Purchase, highest volume · **ABO** (so Meta cannot starve whole concepts) · campaign spend cap **₹14,000** for week 1 · scheduled start 00:00 IST.
Every ad set uses: India · women 25–45 · Advantage+ audience OFF (gender held hard, same as Campaign 0) · exclude 2.0 purchasers 180d `120247517292870068` · Feed, Stories, Reels, Explore (no Audience Network, no Threads).
One concept per ad set, at most 6 ads each.

| Ad set | Concept | Ads (cell) | ₹/day | End |
|---|---|---|---|---|
| `MST · Karwa Chauth` | occasion / gift | V05 (A) · V15 · V18 · V24 | 500 | 28 Oct 23:59, set as the ad set end time |
| `MST · Diwali price` | price-first motion graphics | V11 · V12 · V20 · V21 · V23 · V25 | 400 | 31 Oct 23:59, set as the ad set end time |
| `MST · Price after offer` | cell A, offer beat then price | V01 · V02 · V03 · V04 · V06 · V07 | 400 | pause V02/V06/V07 on 31 Oct; the rest carry on |
| `MST · Everyday style` | versatility / daily wear | V13 · V14 · V16 · V17 · V19 · V22 | 400 | none |
| `MST · Hinglish voice` | creator-caption tone | V08 · V09 · V10 | 300 | none |
| **Total** | | **25** | **2,000** | |

With Campaign 0, total mangalsutra spend becomes ₹4,000/day from 17 Oct. This needs the owner's OK and ≥₹28,000 of account spending-limit headroom for the week.

**Ad name:** `MST · V15 · KC moon ring · B` (clip · signature move from EDIT-INDEX · price cell).
**Per-ad copy:** primary text = v4 block of the same number (the on-screen hook and the text match) · headline `Any 2 for ₹699` on every ad, so the only thing that differs between ads is the video · CTA Shop now · no emoji.

## How the 25 are judged

Account history says ₹600–900 CPA in week 1. At that rate ₹14,000 buys about 15–23 purchases across 25 ads, so most ads will never have enough purchases to judge. The test is decided in two stages:

1. **Stage 1, first 72 h (attention):** ranked by 3-second plays ÷ impressions, link CTR and cost per landing-page view. An ad Meta has given <₹100 by 72 h is Meta's own verdict; leave it, do not force it.
2. **Stage 2, purchases (the rules from file 02):** an ad with ₹1,500 spent and 0 purchases is turned off · an ad with ≥3 purchases at ≤₹450 CPA is kept · breakeven CPA ₹350, target ₹280.
3. **Day 7 (24 Oct):** the top 2–3 ads by CPA go into Campaign 0's `MS · Winner` ad set as post IDs (so engagement carries over). The KC winner only goes there if it has ≥3 days of runway left.
4. **Price-timing read (cell A vs B):** compare 3-s rate, CTR and CPA summed across all A ads against all B ads. Treat it as directional only, because concept differs between ads too.

## Landing-page test: collection vs product page (owner ask 2026-10-12)

**Question:** for cold mangalsutra traffic, does landing on one product page sell more cheaply than the 42-design collection grid?
**Why it is open:** the Sept USD campaign landed on the grid and lost 47% of clicks before the page loaded (click→LPV 53.4%, 1,184 LPV, 0 carts). That campaign was Traffic objective, so it does not settle the question. File 02 chose the grid because Zeraki uses it.

**Rule: change one thing.** Only the URL differs between the two cells. Creative, audience, budget, copy and dates stay the same. So the test runs separately from the 25-video test, which stays 100% on the collection page.

| | Cell A: Collection | Cell B: Product page |
|---|---|---|
| URL | `https://diorin.com/collections/mangalsutra?utm_source=meta&utm_campaign=ms_lp_test&utm_content=lp_collection` | the PDP of the exact design shown in the video, plus `&utm_content=lp_pdp` |
| Ads | the best 2 Campaign 0 creator videos from the Day-4 read (proven, already approved) | the same 2 videos (same media, new creatives) |
| Ad set | women 25–45 hard, exclude purchasers 180d, Feed/Stories/Reels/Explore | identical |
| Budget | ₹750/day | ₹750/day |

**Setup in Meta:**
1. New campaign `DIO · MS · LP Test · Oct26` (Sales, Purchase, ABO) with 2 ad sets, `LP · Collection` and `LP · PDP`, built PAUSED. Start 17 Oct 00:00 IST, end 30 Oct 23:59 (before the Diwali wording cut-off).
2. Wrap the 2 ad sets in a **Meta A/B test** (`ads_experiment_abtest_create_test`, run an eligibility check first). Meta then splits the audience so no person sees both cells and the cells do not bid against each other. Two plain ad sets would overlap.
3. Videos that name one design go to that design's PDP. The team names the SKU per video from the frame (compare with the PDP photo), and the PDP must be in stock (≥10 units).
4. Campaign spend cap ₹21,000 (2 × ₹750 × 14 days). No edits once live.

**What decides it (the cells are compared, not the ads):**

| Metric | Source | Role |
|---|---|---|
| Cost per purchase | Meta, 7-day click | **decider** |
| LPV ÷ link clicks | Meta | page-load drop-off: the PDP should load faster than a 42-card grid |
| ATC ÷ LPV | Meta + Shopify by `utm_content` | intent |
| Units per order, revenue per order | Shopify orders by `utm_content` | the any-2 offer can lose its second unit on a PDP |
| Meta A/B test confidence | the experiment result | ≥80% before calling a winner |

**Honest size:** about ₹10,500 per cell over 14 days at ₹600–900 CPA is about 12–17 purchases per cell. That is enough to detect a large gap (≥30% CPA) but not a small one.
**Decision:**
- PDP wins on CPA at ≥80% confidence and revenue per order is not lower → move the winners to PDP links.
- Otherwise, including "no clear difference" → keep the collection page, which is simpler and keeps the any-2 basket.
- Funnel metrics read at Day 7 explain why. They do not decide.

**Total spend if everything runs from 17 Oct:** Campaign 0 ₹2,000 + 25-video test ₹2,000 + LP test ₹1,500 = **₹5,500/day**. This needs owner approval and spending-limit headroom of at least ₹38,500 for the week.
**If that is too much:** run the LP test from Day 7 (24 Oct) instead, using the top 2 of the 25. That costs the same, but only 7 days remain before the Diwali cut-off.

## Before the build (team)

- [ ] **Re-render V01, V03, V04, V05, V06, V07.** Their projects were edited after their renders (for example V01 `index.html` 17:26 against a 17:21 render). V02 and V08–V25 were rendered after their last edit (22:43–22:54, RENDER-LOG OK).
- [ ] LP test: team names the SKU for each of the 2 Campaign 0 winners (after 16 Oct) and checks stock ≥10.
- [ ] Upload all 25 to the INR account Media Library under their file names, then hand over the video IDs. Local upload through the MCP was not enabled on the USD account and is untested on INR.
- [ ] Preview one price-first clip (V11 or V21) in the **Feed 4:5** placement. Meta crops 9:16 video in Feed. If the price chip is cut off, give the 4:5 crop its own asset or drop Feed for that ad set.
- [x] **End card: run as is** with the Sanskruti by Diorin card (owner 2026-10-12).

## Unknown

- No delivery data yet. Campaign 0 has not spent, and none of the 25 has run.
- Whether pixel 2.0 attributes purchases cleanly on this account at volume. That is checked at the Campaign 0 launch watch.
- The budget, start date and landing-page test are proposals until the owner approves them.
