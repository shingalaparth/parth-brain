---
title: "Daily Ad Check — 2026-08-08  (Aug 7: Meta ROAS 1.80, blended 1.81 — back below breakeven; and Aug 6's 3.20 headline was wrong)"
type: daily-check
updated: 2026-08-09
---

# Daily Ad Check — 2026-08-08  (Diorin · Aug 7 performance)

> ⏱️ **Written retroactively on 2026-08-09** to fill the missed 08-08 check. Aug 7 figures are now ~2 days old and stable (seen twice), so they are firm. Read this together with [[daily-checks/daily-check-2026-08-09|the 08-09 check]], which covers Aug 8 and carries today's action plan.

**Account:** DN4899C-Diorin (`act_1296971795644150`) · USD · timezone `Asia/Kolkata`
**Store:** diorin.com — GA4 property `513237781`
**Source:** Live pull via **Windsor MCP** — `facebook` account + campaign + adset daily, 60-day series, `spend_cap`/lifetime; `googleanalytics4` daily.
**Compared against:** [[daily-checks/daily-check-2026-08-07|daily-check-2026-08-07]] (Aug 6).
**FX:** ₹83 / $1 (vault convention, not re-verified). Blended ROAS below needs no FX — GA4 `purchase_revenue` and Meta spend are both already in USD.
**Breakeven ROAS 2.0 · operating target 2.5.**

> ⛔ Windsor-only account. No activity log, no Opportunity Score, no delivery errors. Rung 6 stays blank.

---

## Bottom line

**Aug 7 slipped back under breakeven. Meta ROAS 1.80, blended 1.81, 8 orders on $53.08 — CPA $6.64.** Not a crash — one soft day driven by the *top* of the funnel (fewest clicks and LPVs in the window, most expensive clicks) plus a lower AOV. Per-visit conversion actually **improved**. But it ends the two-day run above 2.0 and, with Aug 8, becomes the first of two straight sub-breakeven days (see the 08-09 check).

**And a correction you must read: Aug 6's celebrated numbers were overstated.** GA4 backfilled Aug 6 revenue *down* from $174.89 to **$129.33** overnight — exactly the failure mode the skill warns about. Aug 6 blended ROAS was **2.37, not 3.20**, and there was **no organic cushion** — Meta attributed ~99.7% of store revenue, not 74%. Details below.

---

## ⚠️ Correction to the 08-07 note — GA4 restated Aug 6 downward

The 08-07 note headlined Aug 6 as **14 transactions / $174.89**, giving **blended gross ROAS 3.20**, incremental **2.99–3.07**, and "**26% of revenue not paid-attributed**." Today the same Aug 6 row reads **9 transactions / $129.33.**

| Aug 6 figure | Reported in 08-07 | Actual (seen twice) | Effect |
| --- | ---: | ---: | --- |
| GA4 transactions | 14 | **9** | −5 |
| GA4 revenue | $174.89 | **$129.33** | −$45.56 (−26%) |
| **Blended gross ROAS** | **3.20** | **2.37** | still > 2.0, but well short of the 2.5 target |
| Meta % of GA4 gross | 73.7% | **99.7%** | **no organic cushion — fully paid-dependent** |

Meta's own Aug 6 numbers held (revenue $128.97, 9 purchases; spend restated $54.61 → $54.66, +5¢ — Meta backfills *up*). **So Aug 6 still cleared the 2.0 breakeven on both Meta (2.36) and blended (2.37) — but it never cleared the 2.5 target, and the "26% organic" claim was an artifact of GA4's un-backfilled first read.** Do not carry the 3.20 forward.

**Standing process rule (confirmed again):** GA4 ecommerce on this property backfills *downward*; Meta backfills *upward*. Never headline a blended-ROAS number until the GA4 figure has been seen twice. Aug 5 ($117.05) and now Aug 6 ($129.33) are both stable on their second read.

---

## Aug 7 scorecard

| Metric | Aug 6 | **Aug 7** | Δ | Read |
| --- | ---: | ---: | ---: | --- |
| Ad spend | $54.66 | **$53.08 (₹4,406)** | −2.9% | |
| Meta-attributed revenue | $128.97 | **$95.69 (₹7,942)** | −25.8% | 🔴 |
| **Meta ROAS** | 2.36 | **1.80** | −0.56 | 🔴 below 2.0 |
| Purchases (Meta) | 9 | **8** | −1 | |
| **CPA** | $6.07 | **$6.64** | +9.4% | 🟡 |
| Impressions | 34,313 | 33,557 | −2.2% | |
| Reach | 25,444 | 25,618 | +0.7% | |
| Frequency | 1.35 | 1.31 | −3.0% | ✅ still low |
| CPM | $1.59 | $1.58 | −0.7% | flat |
| Clicks | 714 | **570** | **−20.2%** | 🔴 fewest in window |
| CTR | 2.08% | **1.70%** | −0.38pp | 🔴 softest in window |
| CPC | $0.077 | **$0.093** | +21% | 🔴 dearest clicks |
| Landing page views | 574 | **464** | **−19.2%** | 🔴 fewest in window |
| Add to cart | 45 | 61 | +35.6% | ✅ |
| Initiated checkout | 20 | 21 | +5.0% | ✅ |

**Store side (GA4, revenue in USD):**

| Metric | Aug 6 | **Aug 7** | Δ |
| --- | ---: | ---: | ---: |
| Transactions | 9 | **8** | −1 |
| Revenue | $129.33 | **$96.19 (₹7,984)** | −25.6% |
| AOV | $14.37 | **$12.02 (₹998)** | in the ₹800–1,100 band ✅ |
| Add to carts | 52 | 72 | +38.5% |
| Checkouts | 19 | 28 | +47.4% |

**True blended gross ROAS = $96.19 ÷ $53.08 = 1.81.** Meta attributed **99.5%** of store revenue → **no organic contribution.** The account is fully paid-dependent this week.

| Day | Aug 5 | Aug 6 | **Aug 7** |
| --- | ---: | ---: | ---: |
| Blended gross ROAS | 1.76 | 2.37 | **1.81** |
| Orders (GA4) | 9 | 9 | **8** |

---

## Why the day moved — the ladder

**Rung 1 — delivery.** No outage. Spend −2.9%, impressions −2.2%, reach flat, CPM flat. Headroom fine at this rate (see 08-09 for the full limit check). Not a delivery story.

**Rung 2 — traffic. This is where Aug 7 softened.** Clicks −20.2%, CTR −0.38pp (1.70%, the lowest in the window), CPC +21%, LPV −19.2%. **Fewer people arrived, and each click cost more.** Frequency and CPM were fine, so this is not fatigue or an auction squeeze — it's a weaker click day on the same creatives. LPV fell (−19%) almost exactly as much as revenue (−26%): the loss is upstream, at the click, not on the site.

**Rung 3 — conversion held.** Per-visit conversion actually improved:

| Rate | Aug 6 | **Aug 7** |
| --- | ---: | ---: |
| LPV → ATC | 7.84% | **13.15%** ✅ |
| ATC → Initiated checkout | 44.4% | 34.4% |
| IC → Purchase | 45.0% | 38.1% |
| **LPV → Purchase** | 1.57% | **1.72%** ✅ |

**LPV → Purchase rose to 1.72%.** The site and offer were fine; fewer visitors and a lower AOV ($12.02 vs $14.37) explain the revenue dip. Do not touch the landing page.

**Rung 4 — campaigns.** Reconciles exactly: spend $27.92 + $25.16 = **$53.08** ✅; purchases 2 + 6 = **8** ✅; revenue $23.40 + $72.29 = **$95.69** ✅.

| Campaign | Spend | Purch | Revenue | ROAS Aug6→Aug7 | CPA | CTR |
| --- | ---: | ---: | ---: | :---: | ---: | ---: |
| **CC IMGES** (static images) | $25.16 | 6 | $72.29 | **2.49 → 2.87** ✅ | $4.19 | 3.92% |
| **S  june-Cat-ADV** (RT / catalog) | $27.92 | 2 | $23.40 | **2.24 → 0.84** 🔴 | $13.96 | 1.06% |
| **Account** | **$53.08** | **8** | **$95.69** | 2.36 → **1.80** | $6.64 | 1.70% |

**CC IMGES carried the day** — third straight day above 2.0 and rising (2.31 → 2.49 → 2.87), best CTR on the account by 3–4×. **`S  june-Cat-ADV` is the drag**: 2.24 → 0.84, only 2 orders at a $13.96 CPA, CTR collapsed to 1.06%. That is the tired-retargeting campaign on the June catalog.

**Rung 5 — creative.** No fatigue signal (frequency 1.31, falling; CPM flat). The weakness is a low-click day plus one weak campaign, not burnout. But note the strategic read: static images (CC IMGES) are the account's strongest format, and the catalog-RT is fading.

**Rung 6 — free levers.** Unavailable on this account.

---

## ✅ GOOD

1. **CC IMGES third day above 2.0** (2.31 → 2.49 → 2.87), $4.19 CPA, 3.92% CTR — the account's engine and its best format.
2. **Per-visit conversion improved** — LPV→Purchase 1.72%, best-of-window; ATC and checkouts both up.
3. **Frequency 1.31 and falling**, CPM flat — no auction or fatigue pressure.

## ❌ BAD

1. **Meta ROAS 1.80 / blended 1.81 — below the 2.0 breakeven.** First sub-breakeven day since the Aug 5 restart.
2. **`S  june-Cat-ADV` fell to 0.84** on 2 orders / $13.96 CPA — the day's drag.
3. **Fewest clicks and LPVs in the window** (570 / 464), dearest clicks ($0.093) — a soft traffic day on old creatives.
4. **Zero organic cushion** — Meta attributed 99.5% of store revenue.

## 🚫 DON'T TOUCH

- **`S  june-Cat-ADV`** — do **not** kill on this one day. Aug 6 was 2.24; the sub-2.0 streak is one day here (it becomes two by Aug 8 — see the 08-09 check). Kill only on the 3rd consecutive day below 2.0.
- **The landing page** — LPV→Purchase rose. Nothing on-site broke.

---

## Standing risks

- **P1 — unit economics unproven (open since 2026-08-06).** 1.80 / 1.81 are **gross-sales** ROAS. COGS, COD %, **RTO %**, shipping and fees are still untracked in [[context/economics|economics.md]]. Every ROAS here is an upper bound; true contribution breakeven is unknown.
- **P1 — GA4 backfills downward (open since 2026-08-07).** Aug 6 lost 26% overnight. Any GA4 revenue under ~48h old is provisional.
- **P1 — no organic cushion (opened today).** Meta = 99.5% of GA4 gross on Aug 7 (and 99.7% on Aug 6). The brand is fully paid-dependent — every drop in ad performance hits the top line 1:1.
- **P1 — GA4 traffic/channel data unusable (open since 2026-08-06).** No site conversion rate or channel split is computable.
- **P2 — hygiene:** four never-spent shell campaigns still present; daily budgets still unconfirmed in Ads Manager; `CC IMGES` reads `learning_stage_info: FAIL`.

---

<!-- nav -->
**Prev:** [[daily-checks/daily-check-2026-08-07|Daily Check 2026-08-07]] · **Next:** [[daily-checks/daily-check-2026-08-09|Daily Check 2026-08-09]] · **Index:** [[daily-checks/_index|Daily Checks Index]] · **Skill:** [[00-Shared/daily-ads-check/SKILL|Daily Ads Check skill]] · **Economics:** [[context/economics|Unit Economics & Cash]]
