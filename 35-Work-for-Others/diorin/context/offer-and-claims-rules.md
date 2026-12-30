---
id: 0bda2376-8f3f-5384-a12d-f0536f808074
title: Diorin offer & claims rules for ads
type: context
summary: "What a Diorin ad may and may not say (offers, prices, claims)."
status: active
created: 2026-10-13
updated: 2026-10-13
visibility: private
---
Up: [[35-Work-for-Others/diorin/context/Diorin context|Diorin — Context]]

# Offer & claims rules

What any Diorin ad may say. From the 02 relaunch build sheet + owner answers (2026-10-12/13).


## Allowed on-screen text
`18K gold plated` (gold pieces only) · `daily wear` · `Free delivery` · `COD` · `5-day exchange` · `Trusted by 2 Lakh+ customers` · the **live PDP price** · strike price = **PDP compare-at** · `% OFF` computed from that compare-at · the live site offer line.

## Banned
warranty · anti-tarnish · waterproof · "lasts" / "never take off" / durability lines · any lakh number other than 2 Lakh+ · competitor or luxury-brand names · "best / #1 / most-ordered / sabse zyada bikte" unless Shopify proves it · "Gift wrap" (not offered) · any price a creator or host says out loud unless it equals the PDP.
- Note: the diorin.com banner itself says "Anti-tarnish · Waterproof" — the ads still must not (02 rule).

## Offer method (owner, 2026-10-13: "don't add your way, check the website")
- Read `https://diorin.com/products/<handle>.js` on render day → `price`, `compare_at_price`, variant `available`.
- % OFF = (compare − price) / compare, **rounded down** — same as the site badges (₹699 vs ₹2,999 = 76% OFF).
- Collection ads: "Diwali Sale is live · <Category> from ₹<lowest available price in that collection>".
- Never use an offer number that isn't on the site (e.g. the owner's early "50% off" idea did not match real strikes, so it was not used).

## Live offer snapshot (2026-10-13)
- Homepage: "Diwali Sale is live — jewellery starting at just ₹399"; "Cash on Delivery available"; "Trusted by 2 Lakh+ happy customers".
- Mangalsutras: "Add any 2 mangalsutras — the lower-priced one is free" (badge "ANY 2 FOR ₹699").
- Collection minimums: ring ₹399 · earrings ₹399 · necklace ₹399 · bracelet ₹399 · best-seller ₹529.

## Clip risks to always cut
Film/pop songs (replace music) · third-party logos (Audi, Gucci, Marshall, Canon, Starbucks, marketplaces) · AI watermark · burned-in prices or "30% off" · Sanskruti end cards/URLs (Track 9) · meme/film clips inside vox pops.

## Linked from
<!-- links.py: notes that link here, kept by `python 90-System/tools/links.py fix`; do not edit by hand -->
- [[2026-11-25-courtroom-drama-ai-video-cast-timeline-image-prompts|Courtroom Drama AI video - cast, timeline, image prompts]]
- [[diorin-avatar-map|Diorin avatar map]]
- [[2026-12-09-diorin-box-offers-shopify-9-dec|Diorin box offers (Shopify, 9 Dec)]]
- [[diorin-funnel-card|Diorin funnel card]]
- [[mangalsutra-statics-4-plans-with-15-pinterest-designs|Mangalsutra statics 4 plans with 15 Pinterest designs]]
- [[static-ad-prompt-mangalsutra-burned-once|Static ad prompt - mangalsutra - burned once]]
- [[static-ad-prompt-mangalsutra-married-woman|Static ad prompt - mangalsutra - married woman]]
- [[static-ad-prompt-mangalsutra-box-5-vs-2-comparison|Static ad prompt - mangalsutra box 5 vs 2 comparison]]
- [[static-ad-prompt-mangalsutra-box-any-3-for-999|Static ad prompt - mangalsutra box any 3 for 999]]
- [[status-girl-and-outfit-change-creative-plan|Status girl and outfit change creative plan]]
<!-- /links.py -->
