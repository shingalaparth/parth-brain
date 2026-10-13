---
title: Daily Check 2026-10-03 (Diorin)
type: daily-check
status: active
updated: 2026-10-03
---

# Daily Check — 2026-10-03 (covers Thu 2026-10-02, + Oct 3 intraday)

Up: [daily-checks index](_index.md)

**Account** DN4899C-Diorin `1296971795644150` (USD, Asia/Kolkata) · **Store** diorin.com (Shopify MCP **is** bound to diorin.com this session — `get-shop-info` confirmed, INR, IST) · **FX** ₹83/$1 (vault convention, not re-verified) · **Target** Meta ROAS 2.5 operating, 2.0 gross-margin breakeven (`context/economics.md`) · **Sources** Meta Ads MCP (`ads_get_ad_entities`, `ads_get_opportunity_score`, `ads_get_creatives`), Shopify MCP (`run-analytics-query`, `list-orders`). Pull time 2026-10-03 IST.

Day D = Oct 2 (closed). Oct 3 is intraday and labelled as such.

## 🎯 Are we hitting target? — No. Not on any definition.

| Metric (Oct 2, closed) | Value | vs 2.0 breakeven |
|---|---|---|
| Meta-attributed ROAS | **0.57** ($22.02 / $38.74) | 🔴 |
| Blended gross MER, store gross as reported | 1.58 (₹5,086 / ₹3,215) | 🔴 |
| Blended gross MER, **junk order removed** | **0.92** (₹2,967 / ₹3,215) | 🔴 |
| Cash actually collected / spend | 0.47 (₹1,498 PAID / ₹3,215) | 🔴 |
| Meta-attributed orders | 3 | — |
| Store orders (IST) | 5, of which **1 EXPIRED** and 2 COD-PENDING | — |
| Spend | $38.74 ≈ ₹3,215 | — |

7-day (Sep 27 – Oct 3, Meta): spend **$144.79**, 9 purchases, $94.48 value → **ROAS 0.65**, CPA **$16.09**, CTR 1.74%, CPM $1.85, frequency 1.44.
7-day (store): 19 orders, gross ₹20,453.61, net ₹11,458.51.

### The binding number: CPA is ~4× what the product can pay

7-day store net ₹11,458.51 / 19 orders = **₹603 net per order**. At the 50% gross margin in `context/economics.md` that is **₹302 of margin per order ≈ $3.64 — the maximum affordable CPA at gross-margin breakeven.** Actual 7-day Meta CPA is **$16.09 ≈ ₹1,335: 4.4× over.** Even crediting *every* store order (organic included) to ads, blended CPA is ₹632 — still 2.1× the margin per order.

This is not a learning-phase artifact. It is the same shape as [[2026-10-02-brand-audit]]: Meta ROAS has never exceeded 1.17 in any month.

## What is live (3 campaigns, ~$37–39/day)

| Campaign | ID | Status | Budget | Started | Oct 2 spend | Oct 2 ROAS | Oct 3 so far |
|---|---|---|---|---|---|---|---|
| `DIO \| Sales \| 799 Hook Videos vs Statics \| Purchase \| Oct26` | `120249413101780576` | ACTIVE | $15/day (ad-set) | 2026-10-02 00:00 IST | $13.45 | **0** (0 purchases, 25 ATC, 2 IC) | $14.36, 1 purchase, ROAS 0.58 |
| `New Sales Campaign - Copy` | `120249411846660576` | ACTIVE | $10/day | 2026-10-01 16:19 IST | $9.91 | 0.75 (1 purchase) | $8.10, 1 purchase, ROAS 0.91 |
| `New Sales Campaign` | `120249377106550576` | ACTIVE | $20/day | 2026-09-29 21:34 IST | $15.38 | 0.95 (2 purchases) | $14.81, **0 purchases** |

3-day ad-set view: `New Sales Ad Set` (`120249377106570576`) $34.91 → 3 purchases, ROAS 0.63 · `New Sales Ad Set` (`120249411846650576`, the Copy) $12.97 → 1 purchase, ROAS 0.57 · `Videos 9x16 \| 799 \| India \| Adv+` (`120249413105010576`) $13.45 → 0 purchases.

## 🔴 Finding 1 — the "Videos vs Statics" test is not running statics

The campaign is named `799 Hook Videos vs Statics`, but it contains **one ad set with five video ads** and no statics ad set. The statics creatives **were built** on 2026-10-01 and are sitting unused:

- `799 | S C8 Butterfly Ring` — `1804534650897610`, image `459e545296d3dbbcb9fccd4956be7f86`
- `799 | S C7 Huggie Hoops` — `2393128087888716`, image `5c6ff29c8745a7c5bb5f50e6b949a2e9`
- `799 | S C6 Dotted Flower` — `1753096852628142`, image `01adc644878947ce65c2389895401b6d`

A second v1 video creative set (`799 | V Rings/Necklace/Mix/Earrings/Bracelet`, built 2026-10-01) is also unused — the live ads use the `v2` set.

**Consequence:** whatever this campaign returns, it cannot answer the question in its own name. Either build the statics ad set or rename the campaign. Do not later report this as a video-vs-static result.

## Ad-level signal inside the 799 campaign (3 days — thin, directional only)

| Ad | ID | Spend | Impr | CTR | ATC | Cost/ATC |
|---|---|---|---|---|---|---|
| `v_mix \| 799 \| v2` | `120249414311810576` | $5.33 | 1,331 | **2.63%** | 14 | $0.38 |
| `v_earrings \| 799 \| v2` | `120249414310660576` | $1.93 | 1,217 | 1.40% | 2 | $0.97 |
| `v_rings \| 799 \| v2` | `120249414314410576` | $1.35 | 728 | 1.24% | 0 | — |
| `v_bracelet \| 799 \| v2` | `120249414308080576` | $1.69 | 1,667 | 1.08% | 6 | $0.28 |
| `v_necklace \| 799 \| v2` | `120249414312850576` | $3.15 | 3,230 | **0.46%** | 3 | $1.05 |

`v_mix` and `v_necklace` are 5.7× apart on CTR, and `v_necklace` has the most impressions of the five — so its low CTR is the best-evidenced number in the table. Zero purchases across all five: **inconclusive on purchase, per kit 25 decision rules — not "failed."**

## 🔴 Finding 2 — the two `New Sales Campaign`s are duplicates, not a test

Both run a boosted **page-post video** creative (`Ad from a Page post`, built 2026-09-29 and 2026-10-01) with Highest-volume bidding, one ad set, one ad, generic auto-names. The `- Copy` was duplicated on Oct 1 off the $20/day parent. There is no stated hypothesis separating them, and they compete in the same auction on the same account and creative pattern. 3-day: parent ROAS 0.63 on $34.91, Copy 0.57 on $12.97.

## 🔴 Finding 3 — store-side leaks, not ad-side

1. **Two EXPIRED checkouts at exactly ₹2,118.60**, one on Oct 2 (`#DR3135`) and one on Oct 3 (`#DR3138`), both with non-Indian customer names. Both land in `gross_sales` and resolve to **₹0 net**. They inflate every blended MER reading, and three products show gross with `net_sales` 0 in the 7-day product table (`Elegant Crystal Drop Necklace`, `Small Solitaire Layer Necklace`, `Resin Aura Necklace`, ₹3,036.20 of gross at ₹0 net). Unknown whether this is a gateway failure on a ~₹2.1K cart or junk/bot traffic. **Must be identified before any blended ROAS is quoted.**
2. **A refund landed Oct 3:** `total_sales` for the day is **−₹606.62** against `net_sales` ₹272.78, implying ≈₹3.2K returned. Source not yet identified.
3. **COD exposure:** of the last 8 store orders, 3 are `PENDING` (COD). RTO % is still not tracked (`context/economics.md` "Not currently tracked"), so no contribution number can be stated.
4. **Zero order attribution:** `order_referrer_source` and `order_referrer_name` are **empty for all 19 orders** in the last 7 days. Paid and organic cannot be separated from store data. UTMs are either absent or not landing.

## ✅ GOOD
- Spend is controlled: ~$37–39/day against $45 of set budgets, no runaway, no front-loading.
- Traffic is cheap and improving: CPM $1.60–2.19, CPC $0.11–0.17, account CTR 1.74% (7d). Frequency 1.44 — no fatigue.
- Mid-funnel is far better than the September mangalsutra run: 7-day **860 LPV → 127 ATC (14.8%) → 22 IC → 9 purchases**, ATC→purchase **7.1%** vs the 0.65% recorded in [[diorin-mangalsutra-offer-site-conflict]]. The ₹799 collection offer converts the cart; the problem is price-per-order against CPA, not a dead funnel.
- Meta Opportunity Score **89/100**.

## Meta's own recommendations (account `1296971795644150`)

Highest lift first; `lift_estimate` quoted verbatim. The score is account-level.

1. **CAPI match keys** (lift 6) — "Get additional conversions reported." Send Facebook Login ID on Purchase. Applies to `120249124083050576`, `120249272539890576`, `120249377106570576`, `120249282605660576`. Apply: https://adsmanager.facebook.com/events_manager2/list/dataset/1101141849025942/overview/Purchase/event_matching?act=1296971795644150&business_id=105797182172173&referral_source=marketing_api&nav_source=ads_mcp
2. **Advantage+ catalog ads** (lift 1) — "You could get a lower cost per action by using Advantage+ catalog." Apply: https://adsmanager.facebook.com/adsmanager/manage/accounts?act=1296971795644150&breakdown_regrouping=1&recommendation_hash_string=4cef892a8a876c45bfde78c533246aa6&recommendation_type=advantage_plus_catalog_ads_v2&is_mfr_model_shown_by_default=1&referral_source=marketing_api&nav_source=ads_mcp
3. **Maximize value of conversions** (lift 1, four separate recommendations) — "You could get 7% higher ROAS by using the Maximize value of conversions performance goal." Every object_id named sits in a **paused** campaign (`120245943355910576`, `120249272539890576`/`120249272541150576`, `120247723624600576`, `120248323101440576`), so none of these is actionable on live spend today.

`ads_insights_performance_trend` returned "No performance trend data available" at both AD and ADSET level — too little history on the live set to produce a trend.

## Actions

**Executed 2026-10-03 on Mehul's explicit approval ("yes, pause 1 and 2"):**

| Entity | ID | Change | Read-back | Spend before pause (Oct 3) |
|---|---|---|---|---|
| `New Sales Campaign - Copy` | `120249411846660576` | status ACTIVE → PAUSED | ✅ `PAUSED` confirmed | $8.12 |
| ad `v_necklace \| 799 \| v2` | `120249414312850576` | status ACTIVE → PAUSED | ⏳ `IN_PROCESS` at read-back (Meta transitional state); **re-verify it reads `PAUSED`** | $0.45 |

Daily budget exposure drops $45 → **$35/day**. `799 Hook` now runs 4 video ads. Rows 1 and 2 below are closed by these changes; rows 3–8 remain open and **nothing else in Meta or Shopify was changed.**

### Proposal table (rows 1–2 now DONE, 3–8 open)

| # | Action | Entity | Rationale | Decision rule |
|---|---|---|---|---|
| 1 | **Pause** | `New Sales Campaign - Copy` `120249411846660576` ($10/day) | Duplicate of its own parent on the same boosted-post creative pattern; no separate hypothesis; 3-day ROAS 0.57. Frees $10/day with zero learning lost. | Kit 25 — "poor outcome with adequate evidence: pause the tested unit" |
| 2 | **Pause** | ad `v_necklace \| 799 \| v2` `120249414312850576` | Most impressions of the five (3,230) and worst CTR by 2.5× (0.46%). Best-evidenced loser in the test. | Kit 25 — tested unit, adequate delivery |
| 3 | **Hold, do not touch** | `799 Hook` campaign `120249413101780576` at $15/day until **Sun 2026-10-05** | 2 days old, $27.81 spent, 0–1 purchases. Inconclusive, not failed. Loss cap $45 cumulative; review Oct 5 on cost-per-ATC and purchases. | Kit 25 — "some delivery, little evidence: retain inconclusive" |
| 4 | **Hold flat, do not scale** | `New Sales Campaign` `120249377106550576` at $20/day | CPA 4× affordable, but it is the only unit producing purchases. Holding is cheaper than relaunching; scaling it is prohibited by the 2.0 gate. | Hard rule 2 + kit 12 |
| 5 | **Fix the test** | build the statics ad set in `120249413101780576` from creatives `1804534650897610` / `2393128087888716` / `1753096852628142`, or rename the campaign | The campaign cannot answer its own question today. | Kit 25 prelaunch gate |
| 6 | **Investigate (store, not ads)** | `#DR3135`, `#DR3138` EXPIRED @ ₹2,118.60; Oct 3 refund of ≈₹3.2K | Both corrupt every blended number. Gateway failure vs junk traffic is unresolved. | Kit 00 decision order step 2 — operational failures before paid changes |
| 7 | **Fix attribution** | UTMs on all live ad destination URLs | `order_referrer_source` empty on 19/19 orders — paid vs organic is unmeasurable from the store. | Kit 02 |
| 8 | **Apply** | CAPI Purchase match keys, dataset `1101141849025942` | Highest-lift Meta recommendation (6 pts), and it improves the attribution in #7. | Opportunity Score |

**Not recommended:** raising any budget, launching a new campaign, or declaring a video/static winner.

## What is still unknown

- Contribution margin and RTO % — still untracked, so no true breakeven ROAS. 2.0 remains a gross-margin figure only.
- Which channel produced the 19 store orders (no referrer data).
- Cause of the two ₹2,118.60 EXPIRED checkouts and the Oct 3 refund.
- FX ₹83/$1 is the vault convention, not a verified Oct 2026 rate — every INR conversion here inherits that.

## Related

- [daily-checks index](_index.md) · [Daily Check 2026-10-01](daily-check-2026-10-01.md)
- [[context/economics|Unit Economics & Cash]] · [[2026-10-02-brand-audit]]
- Method: `00-Shared/Marketing-Expert-Kit/00-start-here.md` → `25-launch-and-learning.md`
