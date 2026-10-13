---
title: Meta Audit (daily mode) — Diorin — 2026-10-06
type: audit
status: active
updated: 2026-10-06
---

Read-only audit of Diorin's Meta account about 10 hours after the Diwali 399 campaigns started. Nothing was changed in Meta or Shopify.
Up: [Ads-Log README](../README.md) · Launch: [2026-10-05-diwali-399-launch](../../ads-research/launches/2026-10-05-diwali-399-launch.md)

**Account** DN4899C-Diorin `1296971795644150` · USD · timezone Asia/Kolkata · attribution 7d click + 1d view (Awareness reads 1d click) · **Store** diorin-design.myshopify.com (INR) · **FX** ₹88 / $1 · **Pulled** 2026-10-06 ~10:00 IST · **Windows** `today` (00:00 → ~10:00 IST), `last_7d`, `last_28d`.
**Method:** `_meta-ads-kit` thresholds, math and structure read fresh. **Mode: daily.** The campaigns are 10 hours old, so no scale or kill verdicts are issued (Kit anti-pattern `04:249-259`: killing on day 1–3 is premature; minimum 7 days and spend ≥ average CPP).
**Criteria used:** breakeven ROAS 2.0 and target 2.5 (`context/economics.md`, 50% margin **unverified at the new prices**); account average CPP $14.45 (last 7 days to 2026-10-06, 12 purchases on $173.44); loss cap $350 for the Sales test.

## Bottom line

No policy errors, no spend anomaly, no front-loading. The Sales campaign is delivering, but results are too thin to judge (2 purchases). Three things to know: men take 72% of Sales spend, the first orders average ₹594, and the Awareness campaign is buying very cheap, very low-quality reach.

## Pacing (the owner's concern): PASS

| Check | Value |
|---|---|
| Sales spend today | $14.62 of $50 daily budget (29% by ~10:00) |
| Largest single hour | 00:00–00:59 at $2.66 = **5.3%** of the daily budget |
| Hourly series | 2.66, 2.33, 0.41, 0.24, 0.58, 0.71, 0.99, 1.56, 2.61, 2.53 |
| Verdict | No night burst. Spend ramps up through the morning. Under-pacing, not front-loading |
| Awareness | $1.03 of $6 (17%); largest hour $0.48 |

## Evidence today (Meta, attribution 7d click + 1d view)

| Ad set | Spend | Purchases | ROAS | CPA | CPM | Outbound CTR | LPV | Cost per ATC | Learning |
|---|---|---|---|---|---|---|---|---|---|
| Statics (`…267600576`) | $8.98 | 1 | 0.78 | $8.98 | $1.67 | 0.80% | 38 | $1.28 | no status |
| Videos (`…269160576`) | $5.64 | 1 | 1.23 | $5.64 | $1.38 | 1.00% | 32 | $0.81 | LEARNING (1) |
| Awareness (`…878570576`) | $1.03 | n/a | n/a | n/a | $0.02 | 0.02% | 7 | n/a | n/a |

Sales campaign total: $14.62, 2 purchases, ROAS about 0.95, CPA $7.31. Store: 2 orders today (₹1,188 gross, **AOV ₹594**), against ₹750–840 on 3–4 Oct. n = 2: directional only.

## Store truth (Shopify) and gates

| Metric | Value | vs gate |
|---|---|---|
| Orders 3 / 4 / 5 / 6 Oct (to ~10:00) | 3 / 4 / 5 / 2 | |
| Sessions 3 / 4 / 5 Oct | 237 / 229 / 306 | |
| Add-to-cart sessions | 16 / 15 / 22 | 6.6–7.2% (gate 5–8%) ✓ |
| Reached checkout (Shopify) | 0 / 0 / 3 | Shopify checkout metrics are unreliable with the Fastrr checkout (orders exist on days with 0). Orders are the truth |
| Store conversion rate | 0–0.33% | **FAIL**: gate is ≥1.5% before scaling (`11:224-228`) |
| MER today (approx) | ₹1,188 / (($14.62 + $1.03) × ₹88 = ₹1,377) = **0.86** | red (band: below 2× marketing cost too high) |

Account trailing: last 7d $173.44, 12 purchases, ROAS 0.59, CPA $14.45. Last 28d $1,408.72, 42 purchases, ROAS 0.33, CPA $33.54 (includes the weak Sep campaigns).

## Verdicts

Daily mode issues none. Spend gate for any kill: 0 purchases and spend above $14.45; no ad is near it. Everything is WAIT.

| Entity | Status | Reading |
|---|---|---|
| Sales campaign `120249476260830576` | WAIT | $14.62, 2 purchases, no errors |
| Statics ad set | WAIT | 1 purchase from IG Stories (male 18–24) |
| Videos ad set | WAIT | 1 purchase from IG Reels (male 25–34) |
| Awareness `120249476873800576` | WATCH | See below |
| `New Sales Campaign` | paused | no change |

## Findings

1. **Gender skew.** Men take **72%** of spend on both Sales ad sets (statics $6.50 of $8.98; videos $4.08 of $5.64). Both purchases came from men; women (28% of spend) have 0 purchases so far. Same pattern as incident 8. Owner chose to include men on 2026-10-05, so this is information, not a breach. Decision point: Sun 11 Oct, with more data.
2. **AOV dilution risk.** 2 orders at ₹594 average vs ₹750–840 recently. Breakeven CPA at ₹594 and 50% margin is about ₹297 ≈ $3.38; CPA today is $7.31. n = 2.
3. **Placements (Sales, today).** Instagram Reels carries the most spend (statics $3.42, videos $4.02 = 71% of the video ad set) and delivered 15 + 19 landing-page views and 1 purchase on videos. WhatsApp Status: statics $0.57 on 1,261 impressions at 0.24% outbound CTR; videos $0.22. Audience Network negligible ($0.01). No placement has the evidence to exclude yet (rule: ≥ $3 spent with 0 add-to-carts, at the Day-4 window).
4. **Awareness quality.** A2 (video 5): 48,895 impressions for $1.03 (CPM $0.02), 96% on Instagram Reels, outbound CTR 0.02%. Derived hook rate (plays ÷ impressions) 92%, but hold (25% watched ÷ plays) **2.7%**, against 9–13% on the same videos inside Sales (V3 12.8%, V1 8.9%, V5 9.6%). A1: hold 1.8%. Reach optimisation is buying the cheapest autoplay inventory. Cost is trivial (max about $42 for the week). The course sets no hook or hold thresholds: derived and uncalibrated.
5. **Creative concentration (statics).** S2 + S3 absorb 89% of the statics spend ($8.03 of $8.98). S4, S5, S6 got 56, 13 and 57 impressions. Meta allocation, not a failure (Kit 24); the Kit's pre-emptive rule says launch more concepts when 1–2 absorb 80%+. Day 1, so informational.
6. **Best early signal (not a verdict).** V3 necklace video: 1.56% CTR, 1.41% outbound CTR, $0.82 per add-to-cart, 1 purchase (ROAS 2.11) on $3.28.
7. **Health.** `ads_get_errors`: none. Activity log: nothing after 22:06 on 5 Oct; no edits since launch. All 11 ads ACTIVE.
8. **Fatigue.** Frequency 1.0–1.3 everywhere. No fatigue signal. 21-day rule: not applicable (day 1).
9. **Pipeline.** Monthly spend about $1,700 → about 1.7 new ads/week needed; 11 live ads cover it. Videos 3 and 5 still show "399rs" over products priced ₹699/₹949 (accepted waiver).
10. **Meta recommendations (opportunity score 89).** Add Facebook Login ID to Purchase events (+5 points, Events Manager), auto-add music to 6 static ads (+1), Advantage+ catalog (+1), Maximize value on old paused ad sets (+1 each). None acted on: the music option changes creative; the rest are low value for this test.

## What the owner needs to do

1. **Nothing in Meta today.** The 72-hour rule holds (incident 18) and a save in Ads Manager can pause a campaign.
2. **Confirm the Billing spending limit** (still unconfirmed).
3. **Decide on Awareness** (optional, low stakes): leave it, or ask for a rebuild with ThruPlay and no Reels.
4. **Check the cart for the bundle or upsell** (WeUpsell) so a ₹399 hook order has a reason to become 2 items.
5. **Check the checkout path**: add-to-carts are normal, completed checkouts are not showing in Shopify sessions.
6. **Sun 11 Oct 00:00:** gender, placement and the stop rule (spend ≥ $175 and ≤ 2 purchases) in one edit window.

## Unverified

Margin at the new prices; RTO and COD share; spending limit; Awareness attribution is 1d click only; hourly data after 10:00; the `performance_trend` tool returned no data for the new ad sets (too new).
