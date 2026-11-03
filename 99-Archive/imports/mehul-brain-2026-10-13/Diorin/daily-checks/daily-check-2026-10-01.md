---
title: Daily Check 2026-10-01 (Diorin)
type: daily-check
updated: 2026-10-01
---

# Daily Check — 2026-10-01 (covers Wed 2026-09-30)

**Account** DN4899C-Diorin `1296971795644150` (USD, Asia/Kolkata) · **Store** diorin.com · **FX** ₹83/$1 (vault convention, not re-verified) · **Target** Meta ROAS 2.5 operating, 2.0 gross-margin breakeven (`context/economics.md`) · **Sources** Meta Ads MCP (ads_* tools, now reaches this account), activity log, opportunity score. **No store source this session** — Shopify MCP is bound to the Sanskruti store (`rakhibydiorin.com`), Windsor/GA4 not available. Last prior note was 2026-08-09, so nothing to reconcile or restate.

Only day D (Sep 30) is closed and diagnosed. Oct 1 is intraday — activity-log events are listed, no Oct 1 performance numbers are used.

## 🎯 Are we hitting target? — No.

| Metric (Sep 30) | Value | vs 2.5 target |
|---|---|---|
| Meta ROAS (gross) | **0.58** ($7.40 / $12.70) | 🔴 |
| Blended gross ROAS | n/a — no store source | ⚪ |
| Orders (Meta-attributed) | 1 | 🔴 |
| Spend | $12.70 (budget $10) | — |
| Cost / order | $12.70 | 🔴 (breakeven CPA at this AOV = $3.70) |
| AOV | $7.40 ≈ ₹614 | 🔴 (economics band ₹800–1,100) |

**Read:** below breakeven, and the account is now tiny: $10–13/day. 3-day trend (Sep 28–30): $29.90 spend, 2 orders, ROAS 0.50. The 3 days before (Sep 25–27): $88.22, 9 orders, ROAS 1.15. 6-day (Sep 25–30): $118.12 spend, 11 orders, $116.59 value → **ROAS 0.99, CPA $10.74, AOV $10.60.** Breakeven CPA at that AOV is $5.30 — cost per order is 2× too high.

## ✅ GOOD
- Spend under control: one live campaign, $12.70 on a $10 budget, no runaway.
- Cheap traffic: CPM $1.42, CTR 2.07%, cost per LPV $0.18 (same as Sep 25–26: $0.155–0.181).
- The one ad left running (`New Sales Ad`) is the one that carried the only purchase — but it is **n=1 on $1.14**, so a note, not a signal.

## ❌ BAD
1. **Orders fell because spend was cut, not because the site broke.** Avg spend Sep 25–27 $29.41/day → Sep 28–30 $9.97/day (−66%). Avg LPVs 179 → 72 (−60%). They moved together; CPM fell (2.66 / 3.49 / 1.48 → 1.58 / 1.17 / 1.42). That is a delivery drop (rung 1–2), not auction or creative decay.
2. **Cost per order is far above breakeven everywhere it was measured.** Sep 25–27: Catalog Top40 CPA $11.23 (ROAS 1.45), Mangalsutra 2@699 CPA $8.66 (ROAS 0.85). Sep 28–30: New Sales Campaign CPA $13.44 (ROAS 0.55).
3. **Click → LPV broke on Sep 30: 38%** (71 / 185) vs 71% across Sep 25–27 (538 / 753); Sep 29 55%, Sep 28 65%. Cause is in the `New Sales Ad - Copy` ads: 36% click→LPV (73 LPV / 201 clicks, $12.30 spent, 0 purchases) vs 61% for `New Sales Ad` (14 / 23). Those ads were paused Oct 1 3:00 PM.
4. **Funnel thinner, sample too small to call.** LPV→ATC 16.5% (Sep 25–27) → 10.6% (Sep 28–30); LPV→purchase 1.67% → 0.92% (2 purchases). Treat as one-observation-window, not a checkout leak.
5. **Two live campaigns now, same recipe.** `New Sales Campaign - Copy` (`120249411846660576`, $10/day) was created Oct 1 4:19 PM beside `New Sales Campaign` (`120249377106550576`, $10/day). Both: India, 18–65+, Value goal, auto bid. Each will learn on ~1 purchase/day.
6. Delivery warning on `New Sales Campaign`: `common_campaign_marketing_message_default_phone_number_removed`. It still delivered ($12.70), so low priority.

## ▶️ DO TODAY

| # | Campaign | Action | Why / expected |
|---|---|---|---|
| 1 | `New Sales Campaign` `120249377106550576` | **No change** — keep $10/day. | Created Sep 29 9:34 PM; 1 purchase; still in learning. Fails the 3-day rule. Re-judge after Oct 2 closes: kill if ROAS < 2.0 for 3 full days at ≥ ~$30 total spend. |
| 2 | `New Sales Campaign - Copy` `120249411846660576` | In Ads Manager confirm its live ad and audience. **If it runs the same `New Sales Ad` to the same audience, pause it (or fold into one $20/day campaign).** | Same ad + same audience = the two campaigns compete in one auction and split ~$20 of signal across two learning campaigns. If the 23 images added Oct 1 4:53 PM are for new Copy ads, leave it. |
| 3 | Account (free lever) | Send **phone number** as a match key on the **Add to Cart** event — [Events Manager link](https://adsmanager.facebook.com/events_manager2/list/dataset/1101141849025942/overview/AddToCart/event_matching?act=1296971795644150&business_id=105797182172173&referral_source=marketing_api&nav_source=ads_mcp). Opportunity score 88, +5 points (largest). | Meta: similar advertisers saw a "5.51% median increase" in additional conversions reported. That is reporting coverage, not extra sales. |
| 4 | `New Sales Campaign` | Open the campaign warning (phone number removed) and clear it. | Removes a delivery warning; no budget effect. |

## 📊 If you do it
- **Do nothing:** ~$20/day across two overlapping campaigns once the Copy campaign delivers. At the 6-day CPA ($10.74) and AOV ($10.60) that is ~2 orders/day and ROAS ~1.0. Range 0.5–1.2; the sample is too small for tighter.
- **Actions 1–2:** ~$10/day, ~0–1 order/day, one clean read by Oct 3. Reaching 2.0 at AOV $10.60 needs CPA ≤ $5.30 — about half today's. That is a creative/offer problem, not a budget one.

## 🚫 DON'T TOUCH
- **`New Sales Ad` (6.49 ROAS on $1.14):** 1 purchase. Don't scale, don't read it as a winner.
- **Paused `DIO | Sales | Catalog Best Seller Top40 | Purchase | Sep26`** (`120249281898610576`, budget now $25/day; ROAS 1.45, 4 orders, $44.93, Sep 25–27) and **`DIO | Sales | Mangalsutra 2@699 | Purchase | Sep26`** (`120249272537940576`, ROAS 0.74 over Sep 25–29: $59.75 spent, 6 orders). Both below 2.0. Mangalsutra was paused Sep 29 5:52 PM (log actor "Kelly La Maison"); Catalog Top40 had $0 spend on Sep 28 and its pause time is before the log window. Neither has data to justify a restart.
- Other paused legacy campaigns.

## Standing risks
- **P1 (open since 2026-08-06 baseline) — ROAS is gross, not profit.** COGS / RTO / shipping / fees unknown, so true breakeven is unknown.
- **P1 (new) — Lifetime Meta ROAS 1.05** ($16,422.36 value / $15,592.98 spend, 1,340 purchases, `date_preset=maximum`, gross). Below the 2.0 gross-margin breakeven.
- **P1 (new) — No independent store number.** Meta purchases are unreconciled; blended ROAS unknown.
- **P2 — Spending-limit headroom not visible** through this connector. At $10–13/day it is only a risk if the cap sits within ~$40 of lifetime spend ($15,592.98). 9 Aug plan was to raise it to ~$16k; unverified.
- **P2 — Skill config stale:** the daily-ads-check skill and the index say the Meta Ads MCP has no access to Diorin. It does now (`ads_get_ad_accounts` lists `1296971795644150`, queryable, MCP enabled).

## Reconciliation (§3)
Sep 25–27 campaign spend 44.93 + 43.29 = $88.22 = account 21.96 + 47.50 + 18.76 ✓. Purchases 4 + 5 = 9 = 5 + 3 + 1 ✓. Sep 28–30 spend 16.46 + 13.44 = $29.90 = 8.07 + 9.13 + 12.70 ✓. Purchases 1 + 1 = 2 = 0 + 1 + 1 ✓. Sep 29–30 ad spend 11.01 + 1.29 + 1.14 = $13.44 = `New Sales Campaign` 3-day-window figure ✓.

---

<!-- nav -->
**Prev:** [[daily-checks/daily-check-2026-08-09|Daily Check 2026-08-09]] · **Index:** [[daily-checks/_index|Daily Checks Index]] · **Skill:** [[00-Shared/daily-ads-check/SKILL|Daily Ads Check skill]] · **Economics:** [[context/economics|Unit Economics & Cash]]
