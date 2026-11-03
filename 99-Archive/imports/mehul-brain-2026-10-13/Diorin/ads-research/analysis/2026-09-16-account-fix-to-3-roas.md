---
title: Account-by-Account Fix Plan to Hold 3.0 ROAS
type: paid-performance
updated: 2026-09-16
source: Meta Ads MCP, pulled 2026-09-16 (lifetime, last_30d, yesterday=2026-09-15)
---

# Account-by-Account Fix Plan — Target 3.0 ROAS

> All ROAS figures are **Meta-attributed gross revenue**. RTO % and contribution margin are not tracked (`context/economics.md` → "Not currently tracked"). A 3.0 Meta ROAS is not 3.0 real profit. Do not treat these as contribution numbers.
> USD→INR converted at ~88 for readability. Indicative, not a verified rate.

## What 3.0 actually requires

From `context/economics.md`: AOV ₹800–1,100, gross margin ~50%, breakeven ROAS 2.0, true contribution breakeven ~2.3–2.5.

| | AOV | CPA needed for 3.0 | Current CPA (30d) | Gap |
|---|---|---|---|---|
| **Diorin** | ~₹950 | **≤ ₹317** | ₹5,726 | 18× off |
| **Rakhi (proven structure)** | ~₹610 | **≤ ₹203** | ₹82 | **already clears** |
| **Rakhi (current active set)** | ~₹610 | ≤ ₹203 | ₹7,776 | 38× off |

The Rakhi account has already produced sub-₹203 CPA at scale. Diorin never has — its best campaign ever ran ₹605 CPA. This is the core asymmetry and it drives everything below.

---

## Account 1 — DN4899C-Diorin (`1296971795644150`)

**Last 30 days: $520.54 spend · 8 purchases · $81.90 revenue · ROAS 0.16**

| Campaign | Status | Spend | Purch | ROAS |
|---|---|---|---|---|
| New Traffic Campaign | ACTIVE | $216.52 | 1 | 0.05 |
| New Sales Campaign | ACTIVE | $140.96 | 2 | 0.13 |
| ADD TO CART | ACTIVE | $119.39 | 0 | — |
| Rakhi_SisterGift_Statics | PAUSED | $43.67 | 5 | 1.20 |

### What is wrong

1. **65% of spend sits on non-purchase objectives.** Traffic + ADD TO CART = $335.91 of $520.54 → 1 purchase. The account is buying clicks and cart-adds, then being judged on sales.
2. **The click volume is not real demand.** New Traffic Campaign: 2.42M impressions, 20,260 link clicks, CPC $0.011. 1 purchase. That is junk-placement inventory, not buyers.
3. **Nothing currently active has ever converted.** Every live campaign is between 0.05 and 0.13. There is no winner to scale — the account's all-time best is 2.04 (CC IMGES) and 1.65 (S june-Cat-ADV), both paused.
4. **3.0 is not reachable from here on media changes alone.** Best-ever CPA in this account is ₹605. At ₹605 CPA you need **AOV ₹1,815** to hit 3.0. Current AOV is ₹800–1,100.

### Fix now

- **Pause all 3 active campaigns today.** 0.05–0.13 cannot be optimized into 3.0. This stops ~₹8,200/day of bleed at current run rate.
- **Relaunch one campaign only:** purchase objective, Advantage+ / catalogue format — the exact structure behind CC IMGES (2.04) and S june-Cat-ADV (1.65). `economics.md` lever #2 already says this.
- **Zero traffic, ATC, or awareness objectives.** Across ~₹18L of lifetime spend in this brand there is not one profitable instance. This is not a preference, it is 100% of the evidence.
- **AOV is the real lever, not the media buy.** Bundles/sets to lift AOV to ₹1,500–1,800 (`economics.md` lever #3). Without it, this account's honest ceiling is ~2.0, not 3.0.
- **Cart recovery** (`economics.md` lever #1): 5,608 ATCs → 713 purchases in Q2. This is the cheapest ROAS available and costs no ad spend.

### Honest target

**Do not set 3.0 on this account yet. Set 2.0.** Reaching 2.0 means the account stops losing money. 3.0 becomes reachable only after AOV moves.

---

## Account 2 — DN4899C-RakhiByDiorin (`1562516501912448`)

**Last 30 days: ~$1,488 spend · 753 purchases · ~$5,200 revenue**
**Yesterday: $214.77 · 13 purchases · $121.39 · ROAS 0.57**

### The single biggest problem: winners are paused, losers are live

| Group | Spend (30d) | Purch | ROAS | Status |
|---|---|---|---|---|
| **Proven structure** (Static 4, COMBO POST ADS, New Sales 30 days-Copy, braclet-rakhi Copy 2, sales, Static 3-Copy) | $692.72 | 744 | **7.44** | **all PAUSED** |
| **Current spenders** (New Sales `...286526650043`, 2× New Traffic, New Awareness, New Traffic-Copy) | $795.34 | 9 | **0.06** | mostly ACTIVE |

$795 went into 0.06 ROAS while a 7.44 ROAS structure sat switched off. Nothing else in either account matters as much as this.

### What is wrong

1. **Objective drift.** The account moved off purchase-objective sales campaigns onto traffic and awareness after Rakhi ended.
2. **New Awareness Campaign is broken, not just unprofitable.** $101.80 → 5,292,467 impressions → **9 link clicks**. A 0.00017% click rate is not an audience, it is an impression dump. Kill it and check the placement settings before ever relaunching awareness.
3. **Fake click quality at scale.** 98,284+ link clicks across traffic campaigns, 0–3 purchases. CPC $0.005. Audience Network / low-quality placements.
4. **Nav sales is starved.** Yesterday: $17.05 → 8 purchases → $94.51 → **5.54 ROAS**, on only 2,130 impressions. It is the one live thing clearing 3.0 and it is on a rounding-error budget.

### Fix now

- **Pause the 5 loss-makers** — `120250286526650043`, `120250454392490043`, `120250469417230043`, `120250497670480043`, `120250276346560043`. Frees ~$150/day.
- **Scale Nav sales** (`120250448587960043`) — it did 5.54 yesterday. +20%/day while it holds above 3.0.
- **Rebuild the proven structure around Navratri stock, not Rakhi creative.** Rakhi is over; the creatives are dead. What transfers is the *structure*: purchase objective · static image creative · combo/post ads · ₹82 CPA at ₹610 AOV. Static 4 (10.03) and COMBO POST ADS (8.14) are the templates.
- **Inventory ceiling — check before scaling.** Navratri is the Sanskruti capsule: 118 oxidised SKUs on rakhibydiorin.com at **10 units each**. Scaling Nav sales hard will stock out inside days. Confirm depth with Piyush before raising budget past ~₹5,000/day.

### Honest target

**3.0 is realistic here.** The account has held 7.4 on this structure. Getting back to 3.0+ is a switching-things-back-on problem, not a discovery problem.

---

## Account 3 — Diorin INR (`25809647898640333`)

Lifetime ₹5,32,670 · 402 purchases · ROAS 1.03. **Zero spend yesterday and in last 30d. Dormant.**

- ₹73,190 (13.7%) went to campaigns with zero purchases.
- Best structure was Hybrid Campaign 1 & 2 at 1.97 — still under breakeven.
- **Leave it off.** Do not restart until the USD Diorin account proves a structure above 2.0. Two accounts running the same losing pattern doubles the loss, not the learning.

## Account 4 — Rakhiby Diorin INR (`2818666445183859`)

₹3,324 lifetime, 0 purchases, 1.97M impressions. Dormant. **Leave off.**

## Account 5 — Rakhi by diorin (`967515386278947`)

CLOSED. Not queryable. No action.

---

## Rules to hold 3.0 once reached

Apply to every account, no exceptions:

1. **Purchase objective only.** No traffic, no ATC-optimized, no awareness campaigns. 100% of the historical evidence in both brands is against them.
2. **Kill rule.** Campaign below 1.5 ROAS after ₹5,000 spend → pause. No "give it more time".
3. **Scale rule.** Campaign above 3.0 after 50 purchases → +20% budget/day, hold if ROAS drops below 3.0.
4. **Placement hygiene.** Any campaign showing CPC below ₹1.00 is buying junk inventory. Exclude Audience Network and re-check.
5. **Weekly check.** CPA against the 3.0 threshold — ₹317 Diorin, ₹203 Rakhi. CPA is the leading indicator; ROAS is the lagging one.

## Open items before this plan is trustworthy

- `economics.md` is dated 2026-08-03 with July 2026 numbers. Refresh AOV and margin.
- RTO % and contribution margin still untracked. Until they are, every ROAS target here is a proxy.
- Navratri SKU depth unconfirmed (10 units × 118 SKUs).

## Related

- [[context/economics|Unit Economics and Cash]] · [[context/priorities|Priorities]]
