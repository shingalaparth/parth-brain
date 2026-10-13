---
title: Launch note — Mangalsutra IG-only + Top40 rebuild
type: paid-performance
updated: 2026-09-25
status: Mangalsutra BUILT PAUSED, awaiting approval · Top40 BLOCKED at gate C
account: 1296971795644150 (DN4899C-Diorin, USD, Asia/Kolkata)
source: Meta Ads MCP + diorin.com storefront reads, 2026-09-25
skill: d2c-ads-launch
spec: 2026-09-25-top40-mangalsutra-handoff.md §6
---

# Launch note — 2026-09-25

FX ~₹88/$1. Account timezone verified live: **Asia/Kolkata** (so 00:00 account
time = 00:00 IST). Breakeven ROAS 2.0, operating target 2.5 (`context/economics.md`).

---

## 1. Gate table

| Gate | Result | Evidence |
|---|---|---|
| **A** account & money | PASS | Account `1296971795644150` ACTIVE, USD, `is_queryable: true`, payment method present. Timezone `Asia/Kolkata` read from API. Only **one** ACTIVE campaign in the account at start (Mangalsutra, $17.98 spent); all 33 others PAUSED. No competing daily exposure. **Account-level spending limit not readable via API — Mehul to confirm in Billing.** |
| **B** pixel / dataset | PASS | Both ad sets' `promoted_object.pixel_id` = **1101141849025942** (Diorin 3.0, canonical) with `custom_event_type: PURCHASE`. Dataset stats show continuous events to 24 Sep 23:00, incl. Purchase/cod_purchase/prepaid_purchase. No legacy pixel in use. |
| **C** catalog & products | **Mangalsutra: N/A** (video ad, no catalog). **Top40: NOT VERIFIED — blocks build.** See §4. | Storefront side verified: Best Seller collection `475583480165` = exactly 40 products, **40/40 with stock**, ₹799–3,999. Meta side: catalog `999720785713906` confirmed = Shopify (diorin-design), business Kelly la Maison, 519 products; Top40 set **not** in `product_sets_with_items_blocked_in_ads`. Four catalog tools unavailable — see §4. |
| **D** site / offer / checkout | PASS | `diorin.com` 200. Mangalsutra collection: **19 products live, 19/19 in stock, all ₹699**. Checkout-level 2@₹699 offer **verified working by Mehul 2026-09-25** (handoff §7 — closed, not re-opened here). |
| **E** economics & loss cap | PASS | Mangalsutra AOV ₹655 → 50% GM → gross profit ₹327 → **max CPA $3.71**. Actual 24 Sep CPA $8.99 = 2.4× over. Worst case at $12/day: **$21 worst day, $84 worst week** (175%/day, 7×/week). Campaign cap $125 with $17.98 spent → $107 headroom. |
| **F** structure / objective / targeting | PASS | `OUTCOME_SALES` + `OFFSITE_CONVERSIONS`/PURCHASE. Geo IN, F only (`genders:[2]`), 25–54, `advantage_audience: 0` → age/gender are **hard caps**, not suggestions (incident #8 check). Audience Network absent. Attribution 7d click / 1d view. |
| **G** creative & identity | PASS | Ad claim "19 designs" — **true today** (19 live). Creative `1086964230492544` has `effective_instagram_media_id: 18115646497864017` → IG identity resolves (incident #9 check). IG Reels preview rendered correctly, Diorin-branded. |
| **H** pacing protection | PASS (activation pending) | `pacing_type: ["standard"]` read back. No mid-day activation — activation held for **00:00 IST 26 Sep**. Budget $12/day is above the ~$5 burst floor. Campaign spend cap now set. Triggers in §3. |
| **I** incident-log checks | PASS for Mangalsutra | #1 front-load → 00:00 start held. #2/#3 pixel → canonical 3.0. #7 promo → closed by owner test. #8 objective/demographics → read back from API, not name. #9 IG identity → resolves. #13/#14 stock-out → 19/19 in stock. |

---

## 2. Read-back (Launch Spec vs live API)

### Campaign `120249272537940576` — DIO | Sales | Mangalsutra 2@699 | Purchase | Sep26

| Field | Spec (§6) | Live value read back | Match |
|---|---|---|---|
| status | PAUSED for build | `PAUSED` | ✓ |
| objective | OUTCOME_SALES | `OUTCOME_SALES` | ✓ |
| spend_cap | add $100 | **$125** — Meta rejected $100: *"can't be less than $124.84 right now because some charges may be pending"* | ✓ (lowest Meta allows) |
| amount_spent | — | $17.98 | — |
| budget level | ABO (ad-set budgets) | no campaign budget | ✓ |

### Ad set `120249272539890576` — DIO | MS Video 1 | F25-54 IN | Purchase | $12

| Field | Spec (§6) | Live value read back | Match |
|---|---|---|---|
| status | PAUSED | `PAUSED` (`effective_status: IN_PROCESS`, edit propagating) | ✓ |
| placements | **IG only** (Reels, Feed, Stories) | `publisher_platforms: ["instagram"]`; `instagram_positions: ["stream","story","reels"]`; **no `facebook_positions`** | ✓ |
| age / gender | unchanged F 25–54 | `genders:[2]`, `age_min:25`, `age_max:54` | ✓ |
| Advantage+ Audience | off (hard cap) | `targeting_automation.advantage_audience: 0` | ✓ |
| daily budget | unchanged $12 | `$12` | ✓ |
| pacing | standard | `["standard"]` | ✓ |
| pixel / event | 3.0 / Purchase | `1101141849025942` / `PURCHASE` | ✓ |
| attribution | 7d click / 1d view | `CLICK_THROUGH 7`, `VIEW_THROUGH 1` | ✓ |
| geo / device | IN / mobile | `IN`, `["mobile"]` | ✓ |

### Ad set `120249272541150576` — MS Video 2 — **untouched, stays PAUSED**
Read back `status: PAUSED`. CTR 0.91% vs Video 1's 2.43%. No action taken. ✓

---

## 3. Pause triggers (agreed before activation)

$12/day → even pace **$0.50/hour**.

| Check | Trigger | Action |
|---|---|---|
| T+60 min | spend > **$1.80** (15%) | tell Mehul; pause if still over at next check |
| T+60 min | spend > **$3.00** (25%) | pause now, resume 00:00 next day |
| any later | pace ratio > 1.5 | alert (front-loading) |
| any later | pace ratio > 2.0, or full $12 before 16:00 IST | pause, resume 00:00, log incident |
| any | spend ≥ $3.71 (1× max CPA) with 0 LPV | pause — broken path |
| any | CPM far off band, or <50% of link clicks reach LP | pause, inspect placements |
| any | spend in another account/currency | pause immediately |

No budget or bid edits for 72h unless a trigger fires.

**Stop rule (unchanged):** $50 total with 0 purchases → stop. Review 26 Sep.

---

## 4. Top40 — NOT BUILT, blocked at gate C

Spec §6 called for: rebuild ad set `120249282605660576` (start 24 Sep 12:25 has
passed and Meta blocks `start_time` edits — incident #11), drop Reels, turn
Advantage+ Audience off, campaign budget $30 → $25, split IG Stories into its
own ad set.

**Blocker:** four Meta catalog tools return
`"Tool definitions have changed since your session started"` and cannot be
called this session:
`ads_catalog_list_products`, `ads_catalog_list_product_sets`,
`ads_catalog_get_diagnostics`, `ads_catalog_event_source_get`.
(`ads_catalog_list_catalogs` still works, which is how the catalog itself was
confirmed — so this is a partial tool outage, not an auth failure.)

**What that leaves unverified for a catalog ad:**
1. Catalog price vs live site price per item (incident #10).
2. Published ghost items with `retailer_id` containing `#product` (incident #6, "recurring, hide on sight").
3. Per-item `dynamic_ads_eligibility` and `image_fetch_status` (incident #12).
4. Catalog event source = canonical pixel 3.0 (incident #4).

**What IS already verified on the Top40 side:**
- Storefront: 40/40 Best Seller products in stock, ₹799–3,999; ad copy "from ₹799" is **true**.
- Meta: Top40 set `1587543433121583` is **not** among the catalog's
  `product_sets_with_items_blocked_in_ads` (those are `26470513569276517` and `1488870216272855`).
- Ad set's `promoted_object` pairs canonical pixel `1101141849025942` **with** product set `1587543433121583`.
- Creative `1423979517460742` has `effective_instagram_media_id` → IG identity resolves.

**One correction to the spec:** §6 says "Advantage+ Placements ON → turn OFF".
The API shows placements are **already manual** (`publisher_platforms` and both
position arrays are explicitly set). The real change is just removing
`facebook_reels` and instagram `reels`, not disabling Advantage+ placements.

**One flaw in the spec:** §6 says split IG Stories into its own ad set because
it is "starving inside the pooled budget". Under **CBO** a separate ad set does
**not** reserve budget — the pool still decides. To actually protect Stories
spend, the rebuild needs either a per-ad-set `daily_min_spend_target` under CBO,
or ABO. Recommendation: keep the campaign (it carries the $180 cap with $48.97
already consumed) at CBO $25/day and give the Stories ad set a
`daily_min_spend_target` of ~$8.

---

## 5. Not done / owner items

- Account-level spending limit: confirm in Billing (not API-readable).
- `self_ai_disclosure`: not set — Mehul's call, never set on his behalf.
- Mangalsutra AOV ₹655 → max CPA $3.71 vs actual $8.99. **Placement tuning
  cannot close a 59% gap.** Raising the offer to ~₹1,199 lifts max CPA to ~$6.80.
  Owner decision, not an ad task (handoff §6).

---

## 6. ACTIVATION — both campaigns LIVE 2026-09-25 13:34 IST

Owner approval, verbatim: *"Yes, I want to start both the campaigns right now.
For top 40, you can increase to 125, that's okay. And please start the campaign
with all the settings what you have just suggested in the last call. Just start
both the campaigns."*

### Final state (read back from API after activation)

| Object | ID | status | effective_status |
|---|---|---|---|
| Mangalsutra campaign | `120249272537940576` | ACTIVE | ACTIVE |
| MS Video 1 ad set | `120249272539890576` | ACTIVE | ACTIVE |
| MS Video 1 ad | `120249272567530576` | ACTIVE | **ACTIVE — delivering** |
| MS Video 2 ad set | `120249272541150576` | PAUSED | PAUSED (correct) |
| MS Video 2 ad | `120249272568070576` | ACTIVE | ADSET_PAUSED (correct) |
| Top40 campaign | `120249281898610576` | ACTIVE | ACTIVE |
| Top40 ad set | `120249282605660576` | ACTIVE | IN_PROCESS → ACTIVE |
| Top40 ad | `120249282615620576` | ACTIVE | IN_PROCESS → ACTIVE |

### Top40 final read-back

| Field | Before | Now |
|---|---|---|
| Campaign daily budget | $30 | **$25** |
| Campaign spend cap | $180 | $180 (unchanged; $48.97 spent → $131 left) |
| Advantage+ Audience | `advantage_audience: 1` | **`0`** (hard age/gender cap) |
| facebook_positions | feed, marketplace, story, facebook_reels | **feed** |
| instagram_positions | stream, story, explore, reels, explore_home | **stream, story, explore, explore_home** |
| Reels | FB + IG Reels ON | **removed from both** |
| pacing_type | (unset) | `["standard"]` |
| Age | 18–65 | 18–65 (unchanged, per correction (b)) |

---

## 7. WAIVED RISKS — owner instruction, recorded word for word

Mehul's instruction was **"start both the campaigns right now"**. That overrides
two things this skill would otherwise have blocked on. Both are recorded here as
waived, not resolved.

**Waiver 1 — gate H, mid-day activation (incident #1).**
Both campaigns were activated at 2026-09-25 13:34 IST, not at 00:00 IST.
Meta prorates the remaining hours of the day, so the learning burst is
compressed into the afternoon/evening — this is exactly the front-loading
pattern Mehul has reported repeatedly. Mitigations in place: pacing `standard`
on both ad sets, campaign spend caps on both ($125 / $180), and the §3 pause
triggers. Pace watch is now the only protection standing between this and
incident #1 repeating.

**Waiver 2 — gate C, Top40 catalog NOT VERIFIED.**
Activated with four catalog checks unverified because the Meta catalog tools
were unavailable this session:
catalog-vs-site price truth (#10), published ghost `#product` items (#6),
per-item `dynamic_ads_eligibility` + `image_fetch_status` (#12), and catalog
event source = canonical pixel 3.0 (#4).
Partial cover: 40/40 Best Sellers in stock ₹799–3,999; Top40 set is **not** in
the catalog's `product_sets_with_items_blocked_in_ads`; ad set pairs canonical
pixel 3.0 with product set `1587543433121583`.

---

## 8. Deferred — NOT done

**IG Stories split.** Spec §6 asked for IG Stories in its own ad set ($4.35 →
$32.52, ROAS 7.48). Not built. Under **CBO a separate ad set does not reserve
budget** — the pool still decides, so the split as specified would not have
achieved its purpose. Doing it properly needs either a
`daily_min_spend_target` (~$8) on a new Stories ad set, or a move to ABO.
Stories is still running inside the pooled Top40 ad set, so no reach was lost —
only the budget protection. Build at a 00:00 boundary.

**"Increase to 125" for Top40 — not applied.** Top40's cap was already $180
($131 remaining); $125 would have been a *reduction*, and the spec's
$131 ÷ 5 days = $25/day arithmetic depends on $180. Read as approval of the
Mangalsutra $125 cap, which is what was actually in question. Say the word if
Top40 should genuinely be capped at $125.

---

## 9. PAUSED 13:49 IST — front-load trigger fired at T+15

Gate H trigger fired **15 minutes** after the 13:34 activation, at more than 2×
the "pause now" threshold. Owner instruction: *"pause both now and start them at
00:00 IST"*. Both campaigns paused 13:49 IST, confirmed `CAMPAIGN_PAUSED`.

| | Spent in 15 min | Daily budget | % of day | Trigger |
|---|---|---|---|---|
| Top40 | **$14.28** | $25 | **57%** | >25% → pause now |
| Mangalsutra | **$7.14** | $12 | **59%** | >25% → pause now |

Total burned: **$21.42** for afternoon-only traffic.
Delivery itself was healthy — Top40 CPM $2.28, 6,250 impressions, 120 LPV;
Mangalsutra 1,930 impressions, 21 LPV. This was pure pacing compression from the
mid-day start, not a broken ad. It confirms incident #1's mechanism precisely:
**a mid-day start makes Meta compress the whole daily budget into the hours that
remain.** Waiver 1 in §7 is now a demonstrated cost, not a theoretical one.

### Scheduled 00:00 start — blocked, worked around

`start_time` edit to `2026-09-26T00:00:00+0530` was **rejected on both ad sets**:
> Start Time Can't Be Edited: The `start_time` cannot be edited if the Ad Set has already started.

This is incident #11 reproduced exactly. A genuine scheduled start would require
rebuilding both ad sets. Instead a one-time scheduled task
`diorin-0000-ist-reactivate` fires at **2026-09-26 00:00 IST** and activates, in
order: Top40 campaign → Top40 ad set → Mangalsutra campaign → MS Video 1 ad set.
MS Video 2 stays paused. No budget or targeting changes. The task carries its own
T+15 / T+60 pace watch with the same pause thresholds.

**Caveat:** scheduled tasks only fire while the desktop app is open. If it is
closed at midnight the task runs at next launch — which would be another mid-day
start. The task's built-in pace watch is the backstop if that happens.

### Standing fix for the next launch
Neither ad set can ever take a scheduled start again. Any future 00:00 launch of
these two needs an **ad-set rebuild**, which is what handoff §6 originally called
for. Worth doing alongside the deferred IG Stories split (§8).

Up: [ads-research index](../README.md)
