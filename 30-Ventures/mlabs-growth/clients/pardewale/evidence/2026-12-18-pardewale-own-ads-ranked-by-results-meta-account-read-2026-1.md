---
id: 1f1e6e44-68e1-4bc9-bc15-472889baadd4
title: "Pardewale own ads ranked by results, Meta account read 2026-12-18"
type: evidence
summary: "Hardik's Meta account has 130 ads (2021 to 2026) but results are readable only since 2023-11-18: 8 ads have data, 4 of them sold (all catalog carousels); corrected 2026-12-18"
area: pardewale
up: "[[Pardewale evidence|Pardewale evidence]]"
status: active
created: "2026-12-18"
updated: "2026-12-18"
visibility: private
---
Up: [[Pardewale evidence|Pardewale evidence]]

# Pardewale own ads ranked by results, Meta account read 2026-12-18

**Measured**, read-only, ad account "Pardewale Manual" (`act_489915458806587`) through Pipeboard on 2026-12-18, lifetime ("maximum"). Earlier numbers came from Mehul's audit of 2026-12-09 ([[2026-12-15-pardewale-ad-account-history-reported-from-mehul|reported]]); these were read again directly and match it.

## CORRECTION (2026-12-18, later the same day)
The first version of this note said these were all the ads the account ever had. **That was wrong.** The account has **130 ads** (about 61 from 2021 to 2022, 61 from 2023, 4 from 2024 and 4 from 2026). Meta only returns results from **2023-11-18** onward (error 3018: not beyond 37 months), so the table below is only the ads with readable results. Ads from 2021 to October 2023 ran too, including boosted Instagram posts, catalog sales ads per product type (Emboss, Floral, Tissue, Swiss Orchid-Leaflet, Blackouts, Traditional, Leaves & Branches, Sheer Net), 'Customer Feedback', '5% Discount', 'Carousel 10 Images', Reels 1 to 5 and 'Video Ads'. **Video and reels did run in 2022 and 2023**; their results cannot be read through the API.

## The 8 ads that have readable results (since 2023-11-18)
| # | Ad | Spend | Purchases | Value | ROAS | What it is |
|---|---|---|---|---|---|---|
| 1 | RC_All_Products | ₹2,84,148 | 393 | ₹9,45,631 | 3.33 | Catalog carousel, prospecting. Copy: "Instantly upgrade your room with Pardewale", semi-blackout curtains for privacy and light control, **5% off the first order, 10% on 10+ products, 20% on 20+**, a static card plus catalog cards, Shop now. |
| 2 | RC_Website Visitors 30D | ₹1,64,081 | 226 | ₹5,88,090 | 3.58 | Catalog carousel, retargeting. Copy: "Still thinking it over? Your perfect curtains are waiting", 6 text versions, price and product name on each card, Shop now. |
| 3 | RC_HRLS | ₹40,550 | 32 | ₹81,774 | 2.02 | Catalog carousel of best sellers: "The curtains everyone's bringing home". |
| 4 | RC_Bestseller dynamic 60D | ₹11,208 | 8 | ₹20,190 | 1.80 | Catalog carousel, best sellers 60 days (creative text not read). |
| 5 | New Awareness ad | ₹8,038 | 0 | 0 | 0 | 2023-era awareness ad, 5.1 million impressions. |
| 6 | New Traffic ad | ₹7,728 | 0 | 0 | 0 | 2023-era traffic ad. |
| 7 | New Traffic Ad with recommended settings | ₹1,406 | 0 | 0 | 0 | 2023-era traffic ad. |
| 8 | Advantage+ shopping campaign 14/09 | ₹371 | 0 | 0 | 0 | Tiny test. |
Total ₹5,17,531 spend, 659 purchases, ₹16,35,685 value. Ads 1 and 2 were created 2026-04-28; all four sales ads were paused on 2026-10-05.

## What this says (measured) and does not say
- **Only 4 ads with readable results produced a sale, and all 4 are catalog carousels** (the Apr to Oct 2026 run). In that run there was no video and no single-image ad. Older ads (2021 to Oct 2023, including reels) are not readable, so nothing is known about their results.
- Ads 1 and 2 gave 94% of purchases (619 of 659).
- ROAS above breakeven cannot be judged: margin is unknown (breakeven ROAS = 1 ÷ margin).
- Not read: per-ad ROAS over time (the account fell from 4.83 in May to 2.50 in September, reported), the creative of ad 4, and the images themselves.

## Re-read 2026-12-19: "top 6 statics that work" (measured, Pipeboard, same account)
- Ad-level results since 2023-11-20 again return **8 ads**, the same 4 with sales. **No single-image static ad has readable results**; asking Meta for results per image (breakdown image_asset) on RC_All_Products returned empty. So there are **4 proven ads, not 6**, and all 4 are catalog carousels with one static intro card plus catalog product cards.
- Static intro cards seen (only 64 px thumbnails, headline read): RC_All_Products card "CHOOSE THE PERFECT CURTAINS" (card title "Upgrade Your Space with Pardewale", line "Clean falls, modern eyelets & perfect light control."); RC_Bestseller dynamic 60D card "Bestselling Curtains" (image `intro_image.jpg`, hash 8db95128edf5101e447a7961afde5728, 1024x1024). The other two ads use only catalog cards with "price | product name" and Shop now.
- Copy facts (read): RC_Website Visitors 30D: "Still thinking it over? Your perfect curtains are waiting", "Customize the perfect fit", 6 text versions. RC_All_Products: 5% first order, 10% on 10+, 20% on 20+. RC_HRLS: "The curtains everyone's bringing home", "From soft cotton to airy linen sheers".
- Download test: one ad video (2023, 13.9 s, 360x450 low quality, via Page-token fallback) and one library image (1086x1448) downloaded fine; per-ad coverage not tested.

## Linked from
<!-- links.py: notes that link here, kept by `python 90-System/tools/links.py fix`; do not edit by hand -->
- [[2026-12-29-pardewale-best-ads-of-the-whole-account-and-the-top-5-static|Pardewale best ads of the whole account and the top 5 statics: what can and cannot be read (2026-12-29)]]
- [[2026-12-23-pardewale-first-english-ads-results-read-2026-12-23|Pardewale first English ads results read 2026-12-23]]
- [[2026-12-19-pardewale-statics-are-modelled-on-the-four-ads-that-sold|Pardewale statics are modelled on the four ads that sold]]
- [[2026-12-18-pardewale-make-video-creatives-for-a2-and-a3-because-video-h|Pardewale: make video creatives for A2 and A3, because video has not run yet]]
<!-- /links.py -->
