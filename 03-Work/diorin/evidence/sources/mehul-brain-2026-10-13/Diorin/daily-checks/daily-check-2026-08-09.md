---
title: "Daily Ad Check — 2026-08-09  (Aug 8: ROAS 0.73 — worst day in the window; launch the Rakhi statics today)"
type: daily-check
updated: 2026-08-09
---

# Daily Ad Check — 2026-08-09  (Diorin · Aug 8 performance + today's action plan)

**Account:** DN4899C-Diorin (`act_1296971795644150`) · USD · timezone `Asia/Kolkata`
**Store:** diorin.com — GA4 property `513237781`
**Source:** Live pull via **Windsor MCP** — `facebook` account/campaign/adset daily, 60-day series, `spend_cap`/lifetime; `googleanalytics4` daily.
**Compared against:** [[daily-checks/daily-check-2026-08-08|daily-check-2026-08-08]] (Aug 7).
**FX:** ₹83 / $1 (not re-verified). Blended ROAS needs no FX (both figures already USD).
**Breakeven ROAS 2.0 · operating target 2.5 · Raksha Bandhan = Aug 28 (T−19).**

> ⛔ Windsor-only account — no activity log / Opportunity Score / delivery errors.

---

## 🎯 Are we hitting target?

| Metric | Aug 7 | **Aug 8** | vs 2.0 breakeven |
| --- | ---: | ---: | --- |
| **Meta ROAS** | 1.80 | **0.73** | 🔴🔴 far below |
| **Blended gross ROAS** | 1.81 | **0.74** | 🔴🔴 far below |
| Orders (GA4 = truth) | 8 | **4** | 🔴 halved |
| Ad spend | $53.08 | **$50.65 (₹4,204)** | — |
| Cost / order (Meta) | $6.64 | **$12.66** | 🔴 nearly doubled |
| AOV (GA4) | $12.02 | **$9.34 (₹775)** | 🔴 below the ₹800–1,100 band |

**Read: Aug 8 is the worst day since the restart — ROAS 0.73, four orders, and for every ₹1 spent we got back ₹0.74.** Two straight days now below breakeven (1.80 → 0.73). Blended = Meta (Meta attributed 99.4% of store revenue) → **still zero organic cushion.** 3-day trend is a clean downtrend: **2.36 → 1.80 → 0.73.**

**One honest caveat:** 4 purchases is a tiny sample. At ~$50/day this account produces single-digit daily orders, and the skill is explicit that a one-day campaign ROAS is noise. So *part* of Aug 8 is variance. But two consecutive sub-breakeven days on tired June/July creatives, on a fully paid-dependent account that was deliberately throttled from ~$250/day to ~$50/day, is a real signal — **the old creatives are running out of road.** The fix is fresh creative into the Rakhi window, which we already have (see below).

---

## Why the day moved — the ladder

**Rung 1 — delivery / headroom.** No outage: spend −4.6%, impressions +1.7%, reach +6.7%, CPM −6.4%. The account was *not* throttled.

Headroom check (this gates any scale-up):

| | Amount |
| --- | ---: |
| Spending limit (`spend_cap`) | **$14,600.01** *(raised +$200 since the 08-07 note — P0 partly actioned)* |
| Lifetime spend | $14,064.41 |
| **Headroom** | **$535.60** |
| Runway at $50.65/day | **10.6 days** |
| Runway once a ₹1,500/day (~$18) Rakhi campaign is added | **~7.9 days** |

**This is the blocker for the Rakhi push.** 7.9 days of runway does **not** reach Raksha Bandhan (T−19). The limit must be raised before/at launch — see action #1. (`account_balance` moved to $6,154.35 — a payment posted; it is a running owed-balance counter, not the limit.)

**Rung 2 — traffic recovered; not the problem.** LPV 464 → **517** (+11%), clicks 570 → 656 (+15%), CTR 1.70% → 1.92%, CPC $0.093 → $0.077 (cheaper). More people arrived, for less.

**Rung 3 — conversion is where Aug 8 broke.**

| Rate | Aug 7 | **Aug 8** |
| --- | ---: | ---: |
| LPV → ATC | 13.15% | 10.83% |
| ATC → Initiated checkout | 34.4% | 33.9% |
| IC → Purchase | 38.1% | **21.1%** 🔴 |
| **LPV → Purchase** | 1.72% | **0.77%** 🔴 halved |

19 checkouts initiated, **only 4 completed.** The break is at the final step. That is either genuine checkout/COD friction on the day or small-n noise — with 4 orders we can't separate them from one day. **Watch checkout completion; do not rebuild the funnel off one day.** ATC and IC were normal, so nothing upstream broke.

**Rung 4 — campaigns.** Reconciles exactly: spend $29.06 + $21.59 = **$50.65** ✅; purchases 3 + 1 = **4** ✅; revenue $25.45 + $11.69 = **$37.14** ✅.

| Campaign | Spend | Purch | Revenue | ROAS Aug7→Aug8 | 3-day ROAS (Aug6–8) | Streak <2.0 |
| --- | ---: | ---: | ---: | :---: | :---: | --- |
| **CC IMGES** (static images) | $21.59 | 1 | $11.69 | **2.87 → 0.54** | **2.04** | 1 day (first) |
| **S  june-Cat-ADV** (RT / catalog) | $29.06 | 3 | $25.45 | **0.84 → 0.88** | **1.33** | **2 days** |
| **Account** | **$50.65** | **4** | **$37.14** | 1.80 → **0.73** | — | — |

- **CC IMGES** dropped to 0.54 on **1 purchase** — but it ran 2.31 / 2.49 / 2.87 the three days before. This is a classic one-day, low-n dip on the account's best campaign. **Do not act — needs 3-day confirmation.** Its 3-day ROAS is still 2.04.
- **`S  june-Cat-ADV`** is the genuine problem: 0.84 → 0.88, now **two consecutive days below 2.0**, 3-day ROAS 1.33. One more sub-2.0 day and it is a valid kill. (Adset `RT`, learning `SUCCESS` — so this is not a learning excuse; it's a tired retargeting audience on the June catalog.)

**Rung 5 — creative.** Frequency 1.25 (falling), CPM down, CTR up — no classic fatigue. The real creative issue is strategic, not mechanical: **both live campaigns run June/July catalog + generic image assets, and the account has been sliding for weeks** (60-day series: ~$250/day and 20–40 orders/day in June → deliberate wind-down through July → $0 Aug 1–4 → small $50/day restart). The account needs a fresh, occasion-specific creative angle. We have exactly that ready.

**Rung 6 — free levers.** Unavailable on this account.

---

## ▶️ DO TODAY (Fri Aug 9)

| # | Action | Campaign / where | Why / expected |
| --- | --- | --- | --- |
| **1** | **Raise the account spending limit** to **~$16,000** (Business Settings → Payment Settings → Account Spending Limit). | Account | **Hard blocker.** $535 headroom = 7.9 days once a new campaign spends. Raksha Bandhan is 19 days out. Nothing below scales without this. |
| **2** | **Launch the new Rakhi sister-gift static campaign** — Advantage+ Sales, **₹1,500/day** (~$18), 5 statics ready (see plan). | **NEW: `Rakhi_SisterGift_Statics`** | Fresh creative + occasion intent. Net-new — needs no kill. First growth lever in weeks. |
| **3** | **Hold `S  june-Cat-ADV` one more day.** | S  june-Cat-ADV | Two sub-2.0 days, not yet three. Re-read Aug 9 tomorrow — if it prints <2.0 again, **kill it and move its ₹1,500/day into the Rakhi campaign.** |
| **4** | **Do NOT touch `CC IMGES`.** | CC IMGES | One-day 0.54 on 1 order; 3-day ROAS 2.04; best format on the account. Confirm tomorrow. |
| **5** | **Confirm a Raksha Bandhan landing page/collection exists** on diorin.com (sister-gift edit: pendant, earrings, bracelet, connection ring, key pendant). | Store | The statics must land on a themed page, not the homepage, or the checkout gap widens. |
| **6** | Add **UTMs** to every ad in the new campaign. | New campaign | Only way to make GA4 channel data usable and prove Rakhi incrementality. |
| **7** | Get **COGS / COD % / RTO % / fees** from Piyush. | — | ROAS here is gross. At 0.73 we may be losing real cash and can't yet prove it either way. |

**Video campaigns — nothing to close.** You asked whether to shut video down. There is **no video campaign currently spending** — the only two live spenders are the catalog-RT and the static-image campaign. The reel/influencer campaign (`SI - Influlancer Reel Ad`) has never spent; it's a dormant shell. So no video budget is bleeding. And since static images (CC IMGES) are the account's best format, **static is the right call for Rakhi — skip video for now.** Optionally archive the 4 never-spent shells (5-min hygiene, no performance impact).

---

## 📊 If you do it

- **Do nothing:** account holds ~$50/day on tired creatives at a falling ROAS (0.7–1.8 blended), ~4–8 orders/day, likely stays below breakeven and keeps bleeding through the highest-intent gifting window of the quarter.
- **Do #1 + #2 (raise limit, launch Rakhi statics ₹1,500/day):** adds ~$18/day of fresh-creative spend into the occasion. If the Rakhi statics land anywhere near the account's *proven* static-image ROAS (CC IMGES held 2.3–2.9 for three days), that's roughly **+$40–50 revenue/day** and pulls the blended back toward/above 2.0. Occasion tailwind is real — ~67% of category sales are occasion-driven ([[context/market|market.md]]). **Expect a learning-phase dip for the first 2–3 days and do not react to it.** First honest read: 48–72h. Range, not a promise.

---

## 🚫 DON'T TOUCH

- **`CC IMGES`** — one-day 0.54 on a single order; 3-day 2.04; best CTR and best format on the account.
- **The checkout / landing page** — Aug 8's IC→purchase gap is one day of 4 orders. Watch it; don't rebuild it.
- **`S  june-Cat-ADV`** — weak, but not yet a 3-consecutive-day kill. Tomorrow decides.

---

## Standing risks (P0/P1)

- **P0 — spending-limit headroom $535.60 (7.9 days once the new campaign spends).** Blocks the entire Rakhi push. Raise today. *(Opened 2026-08-06; limit was raised +$200 since, still far short for a scale-up.)*
- **P1 — unit economics unproven (since 2026-08-06).** ROAS is **gross**. COGS/COD %/**RTO %**/fees untracked. At 0.73 gross, contribution could be deeply negative — get the numbers from Piyush.
- **P1 — zero organic cushion (since 2026-08-07).** Meta = 99.4% of GA4 gross. Every performance drop hits revenue 1:1.
- **P1 — GA4 backfills downward.** Aug 8's $37.35 is <48h old — provisional, though Meta agrees, so limited upside.
- **P2 — hygiene:** 4 never-spent shell campaigns; unconfirmed daily budgets; `CC IMGES` learning `FAIL`.

---

## Carry into next check (2026-08-10, covers Aug 9)

1. **Did the Rakhi static campaign go live, and at what ROAS on day 1?** (Ignore the number — it's learning; note delivery only.)
2. **`S  june-Cat-ADV` — 3rd consecutive sub-2.0 day?** If yes → kill, reallocate to Rakhi.
3. **`CC IMGES` — did 0.54 rebound?** (It should, on volume.)
4. **Spending limit raised?** (P0.)
5. **Aug 8 checkout gap — one-day noise or a real IC→purchase leak?** Check if IC→purchase recovers on Aug 9.
6. **Raksha Bandhan landing page confirmed live?**

---

<!-- nav -->
**Prev:** [[daily-checks/daily-check-2026-08-08|Daily Check 2026-08-08]] · **Index:** [[daily-checks/_index|Daily Checks Index]] · **Skill:** [[00-Shared/daily-ads-check/SKILL|Daily Ads Check skill]] · **Campaign plan:** [[rakhi-statics-campaign-plan|Rakhi SisterGift Statics — Campaign Plan]] · **Economics:** [[context/economics|Unit Economics & Cash]]
