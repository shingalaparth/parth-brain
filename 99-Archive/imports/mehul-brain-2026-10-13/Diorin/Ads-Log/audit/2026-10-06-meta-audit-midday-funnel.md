---
title: Meta Audit (midday, funnel read) — Diorin — 2026-10-06
type: audit
status: active
updated: 2026-10-06
---

Read-only audit at ~12:10 IST, day 1 of the Diwali 399 campaigns, answering "spend is going but orders are not coming". Nothing was changed in Meta or Shopify.
Up: [Ads-Log README](../README.md) · Earlier today: [daily audit](2026-10-06-meta-audit-daily.md) · Launch: [2026-10-05-diwali-399-launch](../../ads-research/launches/2026-10-05-diwali-399-launch.md)

**Account** DN4899C-Diorin `1296971795644150` · USD · Asia/Kolkata · attribution 7d click + 1d view (Awareness 1d click) · **Store** diorin.com (`get-shop-info` confirmed, INR) · **FX** ₹88/$1 · **Windows** `today` (00:00 → ~12:10 IST) for the new campaigns, `last_7d` for older ones · Sources: Meta Ads MCP, Shopify MCP.
**Mode:** the campaigns are 12 hours old, so no scale or kill verdicts (anti-pattern `04:249-259`: minimum 7 days and spend ≥ average CPP). Weekly verdicts become possible Wed 14 Oct.
**Criteria:** breakeven ROAS 2.0, target 2.5 (`context/economics.md`, 50% margin unverified at the new prices); loss cap $350 on the Sales campaign; launch success gate CPA ≤ $6 and AOV ≥ ₹700.

## Answer to "why no orders"

Orders are coming: 2 today so far (#DR3149, #DR3150, ₹1,350 together, both created before 09:10 IST) and 4 real ones on 5 Oct. The problem is cost per order, not zero orders.

| Sales campaign, today | Value |
|---|---|
| Spend | $26.05 (ad sets: Statics $14.66, Videos $11.39), 52% of $50/day |
| Landing page views | 143 → $0.18 per view |
| Adds to cart | 20 (14% of views, cost $0.88 on videos, $2.09 on statics) |
| Checkouts initiated | 5 (25% of carts) |
| Purchases (Meta) / Shopify orders | 2 / 2 |
| Meta ROAS | about 0.54 (derived: $13.95 value ÷ $26.05) |
| Cost per order | about $13 (₹1,146) vs average order ₹675 |

Breakeven CPA at ₹675 and 50% margin is about ₹337 ≈ **$3.83**. At $0.18 per view that needs **4.8% of views to end in an order**; the launch gate (CPA ≤ $6) needs 3.0%. Today it is 1.4% (2/143). n = 2 orders, so this is direction, not a verdict.

**Where the leak is:** traffic is cheap and interested (cart rate 14%). Carts → checkout is the weak step (20 → 5), then checkout → order (5 → 2). Twenty carts at ₹650 or so is about ₹13K of intent that left today. Shopify's own checkout counters are unreliable with the Fastrr checkout (0–3 per day while orders exist), so the Meta `initiated_checkout` count is the only checkout signal. Same pattern on 2 Oct: 25 carts, 0 orders.

Store gate: Shopify reports 0–0.3% conversion because the checkout is not tracked. Orders ÷ sessions is 1.3–1.9% on 1–5 Oct (e.g. 4 real orders / 306 sessions on 5 Oct), which passes the 1.5% gate on most days but is mixed with organic. Pages are not slow: home, bracelet and ring collections return 200 in 0.7–0.9 s (HTML only, mobile UA).

## Verdicts (all WAIT)

Spend gate for any kill: 0 purchases and spend > $14.45 (account average CPP, 7d to 6 Oct). No ad is there.

| Entity | Verdict | Trigger | Spend | Exact action |
|---|---|---|---|---|
| Sales campaign `120249476260830576` | **WAIT** | 2 purchases, ROAS about 0.54, no errors | $26.05 today ($350 cap) | No change until Sun 11 Oct 00:00 |
| Statics ad set `…267600576` | WAIT | 1 purchase, $14.66, outbound CTR 0.87%, learning | $14.66 | No change |
| Videos ad set `…269160576` | WAIT | 1 purchase, $11.39, outbound CTR 1.12%, cost per cart $0.88 | $11.39 | No change |
| Awareness `120249476873800576` | WATCH | 81,747 impressions, CPM $0.02, outbound CTR 0.022%, 14 views | $1.74 | Optional pause (campaign pause = propose-only). Max exposure about $42 |
| `New Sales Campaign` and all older campaigns | Done / paused | last 7d: 8 purchases, ROAS 0.75 on $95.05; Hook campaign 1 purchase on $48.84 | — | Leave paused. No kill needed |

Ad level: V3 necklace video is the only ad with a real signal (CTR 1.60%, 7 carts, 1 purchase, $7.71). S2 flower ring 1 purchase on $8.37 but $2.09 per cart. S3 $5.10, 3 carts, 0 purchases (below gate). S1, S4, S5, S6 and V5 have under 400 impressions each: Meta is not spending on them, so there is no data to judge them. CTR ≥ 2% with low purchases is a landing/checkout problem, not a creative kill (rule `04:72`): applies to S1 (2.76% CTR, $0.95).

## Breakeven guard

Account 7d (derived from campaign rows): about $201 spend, about 14 purchases, ROAS about 0.58 vs breakeven 2.0. Spend should not go up. Headroom to the $350 cap is about $324. MER about 0.9 (store net sales are noisy: a ₹10,230 EXPIRED order and refunds distort the Shopify series). Direction: hold, do not scale, do not edit inside the 72-hour window (incident 18).

## Structure and health

- Errors: none on either active campaign. 11 ads active.
- Pacing: $26 of $50 by midday, no burst. PASS.
- Gender: men take **68%** of spend ($18.15 of $26.54), women 31%. Women: 78 views, 7 carts, 0 orders, outbound CTR 2.05%, $0.11 per view. Men: 65 views, 13 carts, 2 orders, outbound CTR 0.64%, $0.28 per view. Owner chose to include men on 5 Oct. Decision point stays 11 Oct.
- Placements: Instagram Reels $12.49 (47%, 66 views, 9 carts, 1 order); Instagram Stories $2.07 (1 order, outbound CTR 4.05%); WhatsApp Status $2.15 (16 views, 1 cart); Audience Network $0.01. Nothing qualifies for exclusion yet.
- Concentration: S2 + S3 take 92% of statics spend; V3 takes 68% of video spend. Pre-emptive rule says add concepts, but this is day 1 and the window is closed.
- Fatigue: frequency 1.0–1.2, no signal. 21-day rule: not applicable.
- Opportunity score 88. Only the Facebook Login ID on Purchase (+5, Events Manager) is material; the rest are +1 and none are acted on.
- COD: 7 of the last 13 real orders show `PENDING` (presumably COD, not verified). RTO is untracked.

## Actions

Executed: none. Awaiting approval: none required today (Awareness pause is optional).

## Owner to-do

1. Do not touch the Sales campaign before Sun 11 Oct 00:00.
2. Place one real order from your phone through the ad link (cart → checkout → COD and prepaid) and note every step where a customer could drop. The leak is between cart and checkout.
3. Confirm the Billing spending limit (still unconfirmed).
4. Optional: decide on Awareness.

## Unverified

Margin at the new prices; RTO and COD share; spending limit; what the checkout shows a customer between cart and payment; performance trend tool returned no data for the new ad sets.
