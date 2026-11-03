---
title: Catalog + Brand-Video Ads — Plan from ROAS 2 (breakeven) to ROAS 3
type: paid-performance
updated: 2026-09-24
source: Shopify (diorin.com, 120d AOV), Meta account 1296971795644150 history, catalog 999720785713906 audit 2026-09-24
status: plan — nothing built yet
---

# Catalog + brand-video ads: ROAS 2 → 3

> ROAS = Meta-attributed. Gross-margin breakeven ROAS is 2.0 (`context/economics.md`); true contribution breakeven is still unknown. USD at ~₹88.

## 1. The CPA targets

Shopify AOV over the last 120 days is ₹1,050–1,210. Use **₹1,100**.

| ROAS | Max CPA at AOV ₹1,100 | In USD | Max CPA at AOV ₹1,400 (bundles) | In USD |
|---|---|---|---|---|
| **2.0 (breakeven)** | ₹550 | **$6.25** | ₹700 | $7.95 |
| 2.5 | ₹440 | $5.00 | ₹560 | $6.36 |
| **3.0 (goal)** | ₹367 | **$4.17** | ₹467 | **$5.30** |

Account history (all on the old pixel): the best cost per purchase was $6.21 (CC IMGES, ROAS 2.04), with catalog campaigns at $7.22–7.27. **ROAS 3 at the current AOV needs a cost per purchase about 33% below the best the account has ever done.** It will not come from media buying alone. It needs three levers together:
1. **Creative:** product video in catalog ads (this plan).
2. **Mix:** retargeting (catalog to viewers and add-to-carts) at ROAS 4+ pulls the blended number up.
3. **AOV:** combo sets already exist (₹1,999–2,599). Push AOV to about ₹1,400, which moves the ROAS-3 CPA from $4.17 to $5.30, inside the range the account has reached before.

## 2. Video: yes, and here is how to combine it with the catalog

Two different jobs, two different videos:

| Type | What | Where it runs |
|---|---|---|
| **Brand film** (like the 31 Aug reel) | 15s and 30s mood cuts, story plus several products | Its own ads inside the Advantage+ campaign, and as the opening card of a Collection-format ad with catalog products below it |
| **Product video per SKU** | 6–10s, one product each, taken from the same shoot | Attached to each catalog item. Advantage+ catalog ads with dynamic media then play the video for that product and fall back to the photo when an item has no video |

### Do not burn the price into the video
Use Meta's **catalog info overlay**, which shows price plus strikethrough, taken live from the catalog. Reasons:
- Prices change. Two were fixed today, and about 50 low-stock variants have unusual prices. A price baked into the video goes stale, and an ad showing a price that differs from the site risks rejection and complaints.
- The overlay updates automatically when Shopify changes.

A fixed price in the video is fine only for the brand-film festival edits ("Everything from ₹799"), and only if that statement stays true.

### Product video spec (per SKU)
- 9:16 master (1080×1920), also exported 1:1 or 4:5 for feed. 6–10 seconds. The product must be clearly visible in the first second.
- Shot order: on-skin wide (neck or wrist) in 0–2s → macro detail or sparkle in 2–5s → styled movement in 5–8s → logo end frame.
- Keep the mood of the reel but light the product brighter. Dark, moody frames lose the scroll in feed.
- No text in the bottom 20% (the overlay sits there). No burned-in price.
- **Shoot list:** the 25 SKUs in the Bestsellers set × 3 shots (wide, macro, movement), about 75 clips. One shoot day.
- **Edits:** 25 product videos, 2 brand films (15s and 30s), and 3 festival cuts (Karva Chauth, Diwali, Bhai Dooj gift).

### Attaching videos to catalog items
Commerce Manager → Catalog → Items → the item → Media → add the video, 25 items in all. Alternatively use a supplementary feed with `id` and `video[0].url`. The Shopify sync does not send video, so manually added video should survive syncs. Check one item after the next sync before doing all 25.

## 3. Campaign structure (Diorin account, Diorin 3.0 pixel, purchase optimisation)

| # | Campaign | Audience | Creative | Start budget | Target |
|---|---|---|---|---|---|
| **A** | **Advantage+ Sales: Catalog Bestsellers** | Broad India, Advantage+ | Catalog ad with dynamic media (video where attached, else image) plus price overlay, and 2 brand-film ads | $60/day | ROAS ≥2.0 in weeks 1–2, then 2.5, then 3.0 |
| **B** | **Catalog retargeting** | Viewed or added to cart in last 14d, excluding purchasers in last 30d | Catalog carousel with price overlay | $15/day | ROAS ≥4.0 |
| C | Mangalsutra (already live) | unchanged | unchanged | unchanged | own review |

**Bestsellers product set:** about 25 SKUs with stock ≥20 and normal prices (₹799–2,599). Includes Empress Panther, Teddy Bear, Starlight, Twin Charm Heart, H Charm, Sun-Kissed Bird ring, Flower & Bird earrings (gold), Crystal Panther, Luxe Serpentine cuff, Crystal Cross Tag, Crystal Oval Toggle, plus the 3 combo sets. Excludes items with stock ≤5 and the ₹2,499–4,499 low-stock variants.

## 4. Bid ladder from 2 to 3

| Phase | Dates | Bid setting (campaign A) | Move on when |
|---|---|---|---|
| 1 Learn | 1–10 Oct | Highest volume, no cap. Photos plus brand film, since product videos are not ready yet | ≥25 purchases and ROAS ≥2.0, checked against Shopify orders |
| 2 Hold breakeven | 11–25 Oct | Product videos go live. **Cost per result goal $6.25** (ROAS 2) | 7-day ROAS ≥2.3 |
| 3 Push to 2.5 | 26 Oct–5 Nov (Karva Chauth 29 Oct) | Tighten goal to **$5.00**, or switch to min ROAS 2.5 | 7-day ROAS ≥2.7 and ≥50 purchases/week |
| 4 Hit 3.0 | 6 Nov onward (Diwali, Bhai Dooj, weddings) | **Min ROAS 3.0** | Budget increases go through the Kit 12 / Kit 21 gate: every increase needs a cap, a review window, a stop/rollback rule and an owner, and is sized to contribution, cash and stock. No fixed % or 72h rule (Kit 25). Use the `meta-scaling-optimizer` skill |

Rules:
- Kill any ad that spends 2× the target CPA (about $12.50) with 0 purchases. Cut any campaign with 7-day ROAS <1.5.
- Judge on Shopify orders. Meta numbers are directional only.
- If tightening the goal chokes delivery (spend under 50% of budget for 2 days), step back one rung. Do not force it.

## 5. Timeline
- **By 30 Sep:** product set built, campaigns A and B built paused.
- **1 Oct:** A and B live with photos plus the existing brand reel.
- **By 5 Oct:** shoot day (25 SKUs). **By 10 Oct:** edits done. **By 12 Oct:** videos attached to catalog items.
- **15 Oct onward:** festival cuts live ahead of Karva Chauth, Diwali and Bhai Dooj.

Related: [[2026-09-24-account-audit-and-100-orders-plan]] · [[context/economics|Unit Economics]]
