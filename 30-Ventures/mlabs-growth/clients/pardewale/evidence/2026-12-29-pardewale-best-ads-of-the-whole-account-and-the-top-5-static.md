---
id: 639c64c9-035d-4850-a3d2-3f33d8e12e15
title: "Pardewale best ads of the whole account and the top 5 statics: what can and cannot be read (2026-12-29)"
type: evidence
summary: "Whole-account ad ranking read 2026-12-29: best ads are catalog carousels (since 2023-11-29); results of the 2021 to Nov 2023 ads and single static ads are not readable through the API."
area: pardewale
up: "[[Pardewale evidence|Pardewale evidence]]"
status: active
created: "2026-12-29"
updated: "2026-12-29"
visibility: private
---
Up: [[Pardewale evidence|Pardewale evidence]]

# Pardewale best ads of the whole account and the top 5 statics: what can and cannot be read (2026-12-29)

Claims: label each one owner-confirmed · measured · reported · interpretation · hypothesis.

Part of [[Pardewale hot]]. Earlier reading: [[2026-12-18-pardewale-own-ads-ranked-by-results-meta-account-read-2026-1|ads ranked 2026-12-18]]. Parth asked 2026-12-29: which ad is the best of the whole business, and the top 5 static ads, then recreate them same to same.

## What was seen (Claude, 2026-12-29)
- **Meta (Pipeboard, ad account "Pardewale Manual" `act_489915458806587`), measured:** lifetime spend on the account is about ₹12.10 lakh (account field). Results can be read only from **2023-11-29** (Meta keeps 37 months; error 3018 confirmed again on an old 2021 ad). The readable part is about ₹5.38 lakh, so **about ₹6.7 lakh (55%) of the spend, the 2021 to Nov 2023 ads, cannot be read through the API.**
- The account has **149 ads** (listed with names and dates): 2021: 29, 2022: 33, 2023: 61, 2024: 4, 2026: 22 (our 18 new English and Hindi ads, 4 catalog ads). Old names: catalog sales per type (Emboss, Floral, Tissue, Swiss Orchid-Leaflet, Blackouts, Traditional, Leaves & Branches, Mix Product), "Ad - Tree Emboss", "Ad - Leaves", "Ad - Floral Patch", "Ad - Long Crush", "Carousel 10 Images", "Adv+ Creative" Swiss, Leaves, Traditional, Armani, many boosted Instagram posts, Reels 1 to 5, "Video Ads". Which of them are single static images was **not seen**.
- **Official Meta Ads MCP: not enabled** for this account. **Parth's own Chrome / Ads Manager: not tried further**; it opened a different ad account (`1722321253232721`) and has no access to Pardewale's.

## Best ads of the whole account (readable part, measured, since 2023-11-29)
| Ad | Spend | Purchases | Value | ROAS | Type |
|---|---|---|---|---|---|
| RC_All_Products | ₹2,84,130 | 393 | ₹9,45,631 | 3.33 | Catalog carousel, 1 static intro card + product cards |
| RC_Website Visitors 30D | ₹1,64,079 | 226 | ₹5,88,090 | 3.58 | Catalog carousel (retargeting), product cards only |
| RC_RC_HRLS | ₹40,550 | 32 | ₹81,774 | 2.02 | Catalog carousel, best sellers |
| RC_Bestseller dynamic 60D | ₹11,208 | 8 | ₹20,190 | 1.80 | Catalog carousel, intro card "Pardewale's Bestselling Curtains" |
RC_All_Products is the best by volume, RC_Website Visitors 30D by ROAS. **No single static image ad has readable results**, so a "top 5 static ads" ranked by results does not exist in the readable data.
- Static intro cards seen: RC_All_Products card "Upgrade Your Space with Pardewale" (copy: "Clean falls, modern eyelets & perfect light control."); Bestseller card image hash `8db95128edf5101e447a7961afde5728`. Their copies are already on D: in `Pardewale\Data\Working static creatives\` (PW-WORKING-1-choose-perfect.jpg, PW-WORKING-2-bestselling.jpg).
- Ad links carry UTM tags (`utm_content` = ad name). Shopify's `campaign_sales` report returned **no rows**, so Shopify cannot say which ad made an order (not seen).

## Per product on Meta
Meta does give results **per catalog product** for the catalog ads (`breakdown=product_id`, returned 200 rows per page; first page read had 0 purchases, spend only ₹5,440, so many more pages exist). Product ids are Meta ids and need mapping to product names. **Not finished.**

## Options for Parth (asked 2026-12-29)
1. Mehul exports the ad-level lifetime report from Ads Manager (CSV, all ads): then the 2021 to 2023 statics can be ranked.
2. Finish the per-product read for the 4 sold catalog ads (which curtains were shown, clicked and sold).
3. Recreate same to same from the 2 known static cards and the best-selling products (Shopify top 7: [[2026-12-29-pardewale-best-selling-products-from-shopify-orders-and-page|note]]).

## Plan for the next 5 statics (Claude's proposal 2026-12-29, interpretation; waiting for Parth's OK)
Built on what sold and what failed:
1. **Colour choice, fixed**: our own best static so far (3 orders, ROAS 1.5, read 2026-12-28) but it showed Tree Emboss colours that are DRAFT. Rebuild with live best sellers. **CORRECTION 2026-12-29:** wrong. The English static that ran shows live curtains (634, 789, 629 INR); only the first version of 19 Dec had the DRAFT colours. The real fault: its pink flower photo looks embroidered and the curtain is a print ([[pardewale-middle-of-funnel-creative-research-and-plan|mid-funnel research]]).
2. **Best-seller product card with price**: copies the catalog product cards that made 619 of 659 readable sales ("price | product name", Shop now). Pink Blossom Branch Sheer, from the real price.
3. **Offer card**: the offer lines of RC_All_Products. **Mistake found 2026-12-29 (Shopify discounts, measured):** the old ad said "20% on 20+" but the store gives **15%** on 20+ (5% first order, min ₹500; 10% on 10+ items). Use the real numbers only.
4. **"Still thinking it over? Your perfect curtains are waiting"**: retargeting copy of RC_Website Visitors 30D (best ROAS 3.58), for the Retention campaign.
5. **"Confused by measurements?"**: size help (competitor evidence: Yellow Dwelling, 111 days, 5 copies); our funnel loses people at checkout (checkout to order 8%).
Dropped (read 2026-12-28): tiny workshop static (₹5,346, 2 orders, ROAS 0.62) and the A3 statics (0 orders).
Prices read 2026-12-29: sheers from ₹634 up to ₹3,999 by size; Dusty Floral Bikaneri ₹789 to ₹4,999; Triangle Geometric ₹629 to ₹4,999. Always say "from ... per curtain, 4ft x 5ft".
