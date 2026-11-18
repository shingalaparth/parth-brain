---
id: c8dee966-3d53-5db1-b359-2369674a96c5
title: diorin.com data notes (handles, endpoints, quirks)
type: context
summary: "How to read live diorin.com Shopify data, handles, endpoints and quirks."
status: active
created: 2026-10-13
updated: 2026-10-13
visibility: private
---
Up: [[35-Work-for-Others/diorin/context/Diorin context|Diorin — Context]]

# diorin.com data notes

How to read live data from the Shopify store and the quirks found. Checked 2026-10-12/13.


## Endpoints (public, read-only)
- Product: `https://diorin.com/products/<handle>.js` → title, variants (Gold/Silver), `price`/`compare_at_price` in paise, `available`, images.
- Collection: `https://diorin.com/collections/<handle>/products.json?limit=250`.
- Search: `https://diorin.com/search/suggest.json?q=<text>&resources[type]=product`.

## Collection handles that work
`ring` (29) · `earrings` (35) · `necklace` (142) · `bracelet` (63) · `best-seller` (40) · `under-999` · `evil-eye-collection` (14).
- Do **not** use `/collections/evil-eye` (404), `rings`, `necklaces`, `bracelets`, `best-sellers`, `sets` (no products / don't exist).

## Quirks
- Each product exists twice (gold handle + silver handle); both carry both variants. Some handles are misleading (e.g. `silver-luxe-triple-row-open-ring-gold` is the gold listing).
- Price can differ between the two handles of "the same" product (e.g. Triple Stardust Bracelet gold ₹599 vs silver handle ₹399) — always read the handle you link to.
- **Typos in titles:** "Round Snack With Ring Bangle Bracelet", "Green Eye Two Snack Bracelet" (should be Snake). Ads display "Snake".
- `₹1,999` items with `compare_at 0` (DN0xx codes) are a separate range with no discount.
- Product photos: several per product; the white-background studio shots (often image #2) cut out cleanly with background removal.
