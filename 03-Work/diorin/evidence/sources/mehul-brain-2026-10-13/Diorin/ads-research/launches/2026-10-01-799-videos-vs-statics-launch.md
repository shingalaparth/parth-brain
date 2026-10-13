---
title: Launch Note — 799 Hook Videos vs Statics (2026-10-01)
type: launch
brand: Diorin
status: BUILT, ALL PAUSED, awaiting owner approval
updated: 2026-10-01
---

# Launch Note — DIO | Sales | 799 Hook Videos vs Statics | Purchase | Oct26

Plan: [[2026-10-01-new-statics-campaign-plan]]. Account `1296971795644150` (USD, Asia/Kolkata). Built 2026-10-01 by Claude on Mehul's instruction ("set up full the campaign in schedule mode for today"). **Nothing is ACTIVE.** Activation needs Mehul's explicit yes.

## IDs

| Object | ID |
|---|---|
| Campaign (ABO, OUTCOME_SALES, spend cap $105, start 2026-10-02 00:00 IST) | `120249413101780576` |
| Ad set A: Videos 9x16 ($7.50/day, Adv+ placements) | `120249413105010576` |
| Ad set B: Statics Feed ($7.50/day, FB Feed + IG Feed/Profile feed) | `120249413106000576` |
| Ads A | Bracelet `120249413126120576` · Earrings `120249413126830576` · Mix `120249413128200576` · Necklace `120249413129280576` · Rings `120249413129670576` |
| Ads B | C6 `120249413130490576` · C7 `120249413131010576` · C8 `120249413131840576` |
| Creatives | 4601235396865128, 2038357030207009, 1801229977679177, 1401913951490004, 1534316828463164, 1753096852628142, 2393128087888716, 1804534650897610 |

## Gate table

| Gate | Result | Evidence |
|---|---|---|
| A Account | PASS, spending limit NOT VERIFIED | ACTIVE, Asia/Kolkata; 2 ACTIVE `New Sales Campaign`s ($10/day each) overlap, owner decision pending; total exposure $35/day |
| B Pixel | PASS | only `1101141849025942` on site; events fresh; raw Purchase ~3x orders (known triple-fire); Meta purchases <= store orders daily |
| D Site | PASS | 5 collection URLs 200; `sort_by=price-ascending` shows ₹799 first; no promo mechanics; stock >> 2x |
| E Economics | PASS | breakeven CPA ~$4.54 at ₹799; cap $105; worst day $13.13 per ad set, $26.25 campaign; worst week $105 |
| F Structure | PASS | read-back below |
| G Identity | PASS with caveat | `ads_get_ig_accounts` = []; IG renders via Page identity (previews OK: IG Reels, IG Feed); same as Mangalsutra campaign precedent. Not an explicit IG account. |
| G Claims | NOT VERIFIED. Owner has not accepted the risk yet. Site shows 1Y Warranty, anti-tarnish, waterproof, 18K plated; terms not seen |
| G AI disclosure | OPEN | not set; owner decides |
| H Pacing | PASS | standard pacing, start 00:00 IST, spend cap set; ad-set budgets $7.50 each (small: burst risk) |

## Read-back (plan vs live)

| Field | Plan | Live |
|---|---|---|
| Campaign status / objective / spend cap / start | PAUSED / SALES / $105 / 10-02 00:00 IST | PAUSED / OUTCOME_SALES / $105 / 2026-10-02T00:00+0530 |
| Ad sets: budget / start / pacing / bid | $7.50 / 00:00 IST / standard / lowest cost | $7.50 / 2026-10-02T00:00+0530 / standard / Highest volume |
| Pixel / event / attribution | 3.0 / Purchase / 7c+1v | `1101141849025942` / PURCHASE / 7d click + 1d view |
| Targeting | India, women, 21-44, Adv+ | India, **genders=[2] (female) set as a constraint**; ages 21-44 are suggestions (live age 18-65 with Advantage+ on) |
| Placements A | Adv+ | Adv+ (**includes Audience Network, WhatsApp, Threads**; no exclusion per plan) |
| Placements B | FB Feed, IG Feed, Explore, Profile feed | FB feed; IG stream + profile_feed (`explore` not in effective list) |
| Links | collections + `?sort_by=price-ascending` + UTMs | as built |
| Ads | 8 | 8, all PAUSED, effective_status IN_PROCESS (review) |

## Deviations from the plan

- Gender is a hard female lock, not a suggestion (matches the Mangalsutra build; incident 8 protection).
- Statics use the 4:5 file only (`C6`, `C7`, `C8`); the 1:1 and 1.91:1 files were not attached (creative tool has no image placement customization).
- Video thumbnails are Meta's auto frames (160px); fine for delivery, not for cover use.

## To activate (needs Mehul)

1. Pause both `New Sales Campaign`s? (recommended)
2. Confirm account spending limit set in Billing.
3. Accept the claims risk; answer the AI-disclosure question.
4. "Activate as shown, starting 2026-10-02 00:00 IST?"

Pause triggers (agreed on activation): T+60 spend > 15% of ad-set daily ($1.13) tell Mehul; > 25% ($1.88) pause; pace ratio > 2.0 pause; spend >= $4.54 with 0 LPV pause; <50% clicks reaching LPV pause. Reviews: Day 3 (read only), Day 4 00:00 stop test (spend >= $52 and <= 1 purchase), Day 7 / cap.

## Update 2026-10-01 (later): statics shelved, video ads rebuilt as v2

- Owner shelved the statics (will revise and repost). The 3 static ads were **ARCHIVED**. Static ad set `120249413106000576` left PAUSED and empty as a reusable shell. Nothing deleted.
- Video ads rebuilt with a proper description and specific UTMs (creatives are immutable). The 5 v1 video ads were **ARCHIVED**.

| Ad (all PAUSED, in review) | Ad ID | Creative ID | Landing | utm_content |
|---|---|---|---|---|
| v_bracelet \| 799 \| v2 | `120249414308080576` | 1627920628848975 | /collections/bracelet | v_bracelet |
| v_earrings \| 799 \| v2 | `120249414310660576` | 1078863451646153 | /collections/earrings | v_earrings |
| v_mix \| 799 \| v2 | `120249414311810576` | 1704795834406846 | /collections/best-seller | v_mix |
| v_necklace \| 799 \| v2 | `120249414312850576` | 969902092123817 | /collections/evil-eye-collection | v_necklace |
| v_rings \| 799 \| v2 | `120249414314410576` | 1811688119856949 | /collections/ring | v_rings |

URL pattern: `?sort_by=price-ascending&utm_source=facebook&utm_medium=paid_social&utm_campaign=dio_799_oct26&utm_id=120249413101780576&utm_term=videos_9x16&utm_content=<ad key>`. The API read-back returns copy and description but **not the link**, so the URL was not verified through the API.
Copy: primary text per category; headline "<Category> from ₹799"; description "18K gold plated · 1-year warranty". Claims are the ones printed on the site product cards; owner has not yet accepted the claims risk in chat.
Open: video ad set budget is $7.50/day (was half of $15 with statics).

## Update 2026-10-01 (evening): $15/day, static ad set archived

- Video ad set `120249413105010576` daily budget raised to **$15** (owner decision). Read back: $15, start 2026-10-02T00:00+0530, pacing standard, PAUSED.
- Static ad set `120249413106000576` **ARCHIVED** (read back).
- Campaign `120249413101780576` still PAUSED, spend cap $105 (= 7 days x $15), start 2026-10-02 00:00 IST.
- Worst day now $26.25 (175% of $15); worst week $105. Campaign name still says "Videos vs Statics" (not renamed).
- Still open before activation: pause the two live `New Sales Campaign`s?, claims acceptance, AI-content disclosure, Billing spending limit, explicit "Activate as shown" yes.

## ACTIVATED (scheduled) 2026-10-01 evening IST

- **Owner approval (chat, 2026-10-01):** "Let's Schuled for Today", then form answers: start = "Tonight 00:00 IST, Oct 2"; keep both `New Sales Campaign`s running (total exposure $35/day); **accepts claims "18K gold plated" and "1-year warranty"**; videos are **all real footage** (no AI-content declaration set; field left unset because opt-out would need a rebuild and adds nothing).
- Activated: campaign `120249413101780576` ACTIVE, ad set `120249413105010576` ACTIVE ($15/day, delivery "scheduled"), 5 v2 video ads ACTIVE (2 delivering-ready, 3 IN_PROCESS review). Campaign delivery: pending, `has_ad_set_scheduled`. Nothing spends before 2026-10-02 00:00 IST.
- **Risk accepted by proceeding, not confirmed by owner:** account spending limit in Meta Billing (not readable via API).
- Pause triggers (ad set $15/day): T+60 spend > 15% ($2.25) tell owner, > 25% ($3.75) pause; pace ratio > 2.0 pause; $4.54 spend with 0 LPV pause; <50% clicks reaching LPV pause. Checks: T+15m, T+60m, T+3h, end of day (from 00:00 IST). No budget edit or pause/resume for 72h unless a trigger fires. Day 3 read-only (read gender split: if men > 20% of spend, move to original audience), Day 4 stop if spend >= $52 and <= 1 purchase, Day 7/cap.
