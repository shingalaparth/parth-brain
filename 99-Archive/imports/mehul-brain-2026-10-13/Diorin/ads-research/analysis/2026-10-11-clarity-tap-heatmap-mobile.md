---
title: Clarity Tap Heat Map — Mobile (Home + Mangalsutra Collection)
type: analysis
status: active
updated: 2026-10-11
brand: Diorin (diorin.com), main brand
source: 3 Microsoft Clarity Tap exports (Mobile), 2026-09-01 → 2026-10-11, plus the live theme at ~/Diorin/Diorin_Main_Website (HEAD a0fc9dd)
---

# Clarity Tap Heat Map — Mobile

Purpose: find where mobile taps leak on diorin.com and map each leak to the theme file that causes it. Advisory only; no theme, Shopify or Meta change made.

Up: [analysis index](_index.md)

**Read this first (observed):**
- The PDP export (`/products/teddy-bear-necklace-gold`) has **0 clicks and a blank page-view count** for 41 days. **No PDP data in this report.** So the PDP questions (gallery, variant swatch, ATC vs sticky ATC, price block) are answered `no data`.
- In the 3 days Clarity's API can see (09–11 Oct), **495 of the top-10-source mobile sessions came from `facebook`** (rest of top 10: diorin.com 72, Direct 42, google 18 and smaller). 13 of the top 15 mobile URLs are **mangalsutra PDPs** (satrangi-leher 91 sessions, suryakanti 50, anant-preet 44…). Home had 45 sessions and /collections/mangalsutra had 17. **Paid traffic lands on PDPs, so these two heat maps cover a minority of ad traffic.** The leak that matters most is on pages this export did not cover.

---

## 0. SCHEMA

| File | URL regex | Page views | Total clicks (header) | Rows exported | Taps in exported rows |
|---|---|---|---|---|---|
| `…16 43.csv` | `^https://diorin\.com/(\?.*)?$` (home) | 38,609 | 5,449 | 396 | 4,190 (76.9%) |
| `…16 44.csv` | `^https://diorin\.com/collections/mangalsutra(\?.*)?$` | 5,688 | 1,032 | 180 | 883 (85.6%) |
| `…16 55.csv` | `^https://diorin\.com/products/teddy-bear-necklace-gold(\?.*)?$` | blank | 0 | 0 | 0 |

- Header row: `"Rank","Button","Taps"," % of taps"`. Window `09/01/2026 00:00 – 10/11/2026 23:59`. Metric `Tap`. Device = Mobile (from the file name).
- **One row = one CSS selector path** (the deepest element tapped). It is not an x,y cell. One visual button can show up as several rows (svg, span, path), so this report adds sibling rows together.
- Columns present: selector (`Button`), tap count, tap % (**denominator = total clicks in the header, not the sum of exported rows**). **Not present:** element type, text label, rage/dead/quick-back flags, page URL per row, session count. Element type below is worked out from the selector and the theme code.
- Sample size: page views are well over 500 on both exports. Clarity does not export sessions per URL for the 41-day window, and its API only returns the last 3 days. **Confidence: medium for home and collection** (big sample, but see the layout caveat below). **PDP: no data.**
- Top element: home rank 1 = 722 taps (13.25%); collection rank 1 = 67 taps (6.49%).
- **Layout caveat (observed in git):** `templates/index.json` was edited 13 times in the window. The order of sections did not change (category grid → festive-deals → Bestsellers → Flat 999 → Necklaces → slider → why-us), apart from one same-day reorder on 10-02 (`bb7e021`, reverted in `bbabd69`). But **festive-deals (home SECTION 1) showed collection `limited-time-offer` / "Limited Time Offer" until 09-21**, then mangalsutra with "Buy 1 Get 1 Free" (09-21), "2 for ₹699" (09-23) and "Any 2 for ₹699" (09-23 →). So SECTION 1 taps mix two offers.

Sample rows (home, shortened):

| Rank | Button (selector, shortened) | Taps | % |
|---|---|---|---|
| 1 | `SECTION:2 … rakhi-card-track__item:1 … card__media > A.only_link` | 722 | 13.25% |
| 2 | `#Details-menu-drawer-container > SUMMARY.header__icon--menu … svg.icon-hamburger` | 318 | 5.84% |
| 3 | `SECTION:1 … rakhi-card-track__item:1 … A.only_link` | 132 | 2.42% |
| 4 | `#Details-menu-drawer-container > SUMMARY … SPAN` | 106 | 1.95% |
| 5 | `#diorin-cat-close` | 69 | 1.27% |

---

## 1. SELECTOR → THEME MAP

Theme root: `~/Diorin/Diorin_Main_Website`. Home section index mapping (`<section>` tags only, from `templates/index.json`): SECTION:1 = `rakhi-festive-deals` (offer row), SECTION:2 = `rakhi-product-showcase` Bestsellers (`best-seller`), SECTION:3 = Flat at 999 (`under-999`), SECTION:4 = Necklaces, SECTION:6 = `rakhi-why-us`. DIV:1 = `category-grid-showcase`, DIV:2 = `image-with-text`.

### Home — top 25

| # | Element | Taps | % | Clickable? | Theme file:line |
|---|---|---|---|---|---|
| 1 | Bestsellers card #1 image link | 722 | 13.25 | yes (`a.only_link`) | `snippets/card-product.liquid:75` via `snippets/rakhi-card-track.liquid:20`, `sections/rakhi-product-showcase.liquid:69` |
| 2 | Hamburger svg | 318 | 5.84 | yes | `snippets/header-drawer.liquid:9`; tap is intercepted on mobile → `sections/mobile-category-drawer.liquid:363-390` |
| 3 | Offer row card #1 image | 132 | 2.42 | yes | `card-product.liquid:75` via `sections/rakhi-festive-deals.liquid:60` |
| 4 | Hamburger span | 106 | 1.95 | yes | as #2 |
| 5 | Category overlay close `#diorin-cat-close` | 69 | 1.27 | yes | `sections/mobile-category-drawer.liquid:236` |
| 6 | Bestsellers card #1 title | 65 | 1.19 | yes | `card-product.liquid:309-317` |
| 7 | Overlay close svg | 65 | 1.19 | yes | as #5 |
| 8 | Offer row inner container | 62 | 1.14 | **no** (div) | `rakhi-festive-deals.liquid:45` |
| 9 | Mobile search input | 59 | 1.08 | yes (input) | `snippets/mobile-bottom-nav.liquid:415` |
| 10 | Bottom-nav search svg | 56 | 1.03 | yes | `mobile-bottom-nav.liquid:211` |
| 11 | Hamburger path | 53 | 0.97 | yes | as #2 |
| 12 | Offer header wrapper `.page-width` | 49 | 0.90 | **no** | `rakhi-festive-deals.liquid:47` |
| 13 | Offer row card #2 image | 46 | 0.84 | yes | `card-product.liquid:75` |
| 14 | Overlay item 1 label (Mangalsutra) | 44 | 0.81 | yes (inside `<a>`) | `mobile-category-drawer.liquid:258` |
| 15 | Necklaces card #1 image | 44 | 0.81 | yes | `card-product.liquid:75` |
| 16 | Bottom-nav Category svg | 43 | 0.79 | yes | `mobile-bottom-nav.liquid:190` |
| 17 | Overlay item 1 image | 43 | 0.79 | yes | `mobile-category-drawer.liquid:258` |
| 18 | Offer subtitle `<p>` ("Add any 2 mangalsutras… the lower-priced one is free…") | 42 | 0.77 | **no** | `rakhi-festive-deals.liquid:55`; copy at `templates/index.json:192` |
| 19 | Bottom-nav bar background | 42 | 0.77 | **no** (gap between items) | `mobile-bottom-nav.liquid:166` |
| 20 | Flat 999 card #1 image | 41 | 0.75 | yes | `card-product.liquid:75` |
| 21 | Cart drawer Shiprocket checkout | 38 | 0.70 | yes | app-injected `.shiprocket-headless` (styles `snippets/sr-checkout.liquid:6`) |
| 22 | Flat 999 card #2 image | 37 | 0.68 | yes | `card-product.liquid:75` |
| 23 | Bottom-nav search bubble | 37 | 0.68 | yes | `mobile-bottom-nav.liquid:211` |
| 24 | Offer title H2 "Any 2 for ₹699" | 36 | 0.66 | **no** | `rakhi-festive-deals.liquid:52`; copy `templates/index.json:190` |
| 25 | `#svgkp` | 34 | 0.62 | yes (app icon) | **not in theme** |

### Collection /mangalsutra — top 25 (grouped)

| Element | Rows | Taps | % | Clickable? | Theme file:line |
|---|---|---|---|---|---|
| Hamburger (svg/span/path) | 1,13,18 | 99 | 9.59 | yes | `snippets/header-drawer.liquid:9` → overlay |
| Grid card image links (items 1–19) | 2–10,14–16,20–23,25 | 351 in top 25 (399 all rows) | 34.0 (38.66) | yes | `snippets/card-product.liquid:75` in `sections/main-collection-product-grid.liquid:147` |
| Top banner image + its section container | 11,12 (+76) | 42 | 4.07 | **no**: block link is empty | `sections/only-image-slider.liquid:29-31`; `templates/collection.json:20` `"link": ""` |
| Product-grid section wrapper | 17 | 13 | 1.26 | no | `main-collection-product-grid.liquid` |
| Overlay items (Mangalsutra, Necklace) | 19,24 | 22 | 2.13 | yes | `mobile-category-drawer.liquid:258` |

### Unmappable / third-party

| Selector | Taps (home / coll.) | Best guess |
|---|---|---|
| `#svgkp`, `#svgkp-path` | 60 / – | App embed icon; same app family as `#kwikpass-drawer-desktop` (13 taps). Listed for mapping only (GoKwik is settled). |
| `#sr-swiper-shoppable-video-reels`, `#sr-modal-…` | 116 / 36 | Theme section `sections/shoppable-video-reels.liquid`, rendered at `layout/theme.liquid:446` |
| `.wishlisthero-floating` heart | ~13 / ~13 | Wishlist Hero app, `snippets/wishlisthero-collection-product.liquid:11` |
| `.sr-headless-checkout` | 38 / 4 | Shiprocket app button injected into the cart drawer |

---

## 2. TAP HIERARCHY (mobile)

### Home (denominator 5,449)

| Rank | Element group | Taps | % | Clickable | File | Page area |
|---|---|---|---|---|---|---|
| 1 | Product-card image links (all carousels) | 1,348 | 24.74 | yes | card-product.liquid:75 | collection carousels |
| 2 | Hamburger | 484 | 8.88 | yes | header-drawer.liquid:9 | header |
| 3 | Category overlay items + body | 421 | 7.73 | mostly yes (23 on its header) | mobile-category-drawer.liquid:258 | popup |
| 4 | Search (bubble + input + overlay) | 227 | 4.17 | yes | mobile-bottom-nav.liquid:211,415 | bottom nav / popup |
| 5 | **Offer-row header text + container** | 222 | **4.07** | **no** | rakhi-festive-deals.liquid:45-56 | hero (first offer row) |
| 6 | Card titles | 153 | 2.81 | yes | card-product.liquid:309 | carousels |
| 7 | Overlay close | 150 | 2.75 | yes | mobile-category-drawer.liquid:236 | popup |
| 8 | Video reels | 116 | 2.13 | yes | shoppable-video-reels.liquid | mid-page |
| 9 | Bottom-nav Category | 112 | 2.06 | yes | mobile-bottom-nav.liquid:190 | bottom nav |
| 10 | Cart icon (header + bottom nav) | 76 | 1.39 | yes | header.liquid:352; mobile-bottom-nav.liquid:230 | header / bottom nav |
| 11 | **Card Add to Cart** | 74 | **1.36** | yes | card-product.liquid:372 | carousels |
| 12 | Cart drawer (empty state) | 69 | 1.27 | partly | cart-drawer.liquid:631-660 | cart drawer |
| 13 | View all buttons | 66 | 1.21 | yes | rakhi-card-track.liquid:28 | carousels |
| 14 | **Card Buy Now** | 43 | **0.79** | yes | card-product.liquid:390; handler assets/custom.js:654 | carousels |
| 15 | Drawer Shiprocket checkout | 38 | 0.70 | yes | app | cart drawer |
| – | Logo | 15 | 0.28 | yes | header | header |
| – | Footer links | <20 | <0.4 | yes | footer | footer |

**Primary CTA (card ATC + Buy Now) = 117 taps = 2.15%.** Compared with it: card images 1,348 (11.5×), hamburger 484 (4.1×), search 227 (1.9×), offer copy 222 (1.9×), cart icon 76 (0.65×). No hero image row exists (home has no hero banner section enabled); the `category-grid-showcase` circles got ~44 taps (0.81%).

**Verdict: on home the CTA loses to navigation by about 4:1 (hamburger) and to "open the product" by 11.5:1.** On a hub page that is expected; the problem is not that the CTA loses. The problems are (a) the **non-tappable offer copy outdraws both card CTAs together** (222 vs 117), and (b) **~18% of taps go to finding things** (hamburger 8.88 + overlay close 2.75 + search 4.17 + bottom-nav category 2.06).

Section totals (home, exported rows): Bestsellers 1,046 taps (19.2%), of which card #1 alone = 833 (722 image + 65 title + 29 Buy Now + 17 ATC = **15.29% of all home taps**). Offer row 602 (11.0%), of which 222 on non-clickable text. Flat 999: 238. Necklaces: 95.

### Collection /mangalsutra (denominator 1,032)

| Element group | Taps | % |
|---|---|---|
| Card image links | 399 | 38.66 |
| Hamburger | 107 | 10.37 |
| Category overlay items | 101 | 9.79 |
| Card **Add to Cart** | 44 | **4.26** |
| Dead top banner (image + container) | 42 | 4.07 |
| Video reels | 36 | 3.49 |
| Card titles | 24 | 2.33 |
| Search | 12 | 1.16 |
| Card **Buy Now** | 5 | **0.48** |
| Drawer Shiprocket checkout | 4 | 0.39 |

**CTA (ATC + Buy Now) = 49 = 4.75%. It loses to the hamburger by 2.2× and to card images by 8.1×.** The dead banner (42) gets about the same taps as card ATC (44).

---

## 3. NON-CLICKABLE TAPS (intent leaks)

Elements with ≥1% of taps, or close to it, that do nothing when tapped:

| Element | Taps / % | What the user expected (inferred) | One-line fix | File |
|---|---|---|---|---|
| Home offer-row header (eyebrow, H2 "Any 2 for ₹699", subtitle, container) | 222 / 4.07% (rows 8,12,18,24,44,62) | To open the offer, or get the rule explained | Wrap the header in a link to the offer collection, and rewrite the subtitle to one rule | `sections/rakhi-festive-deals.liquid:47-56`; `templates/index.json:189-192` |
| Collection top banner | 42 / 4.07% (rows 11,12,76) | To open what the banner advertises | Give the block a link | `templates/collection.json:20`; `sections/only-image-slider.liquid:29` |
| Home bottom-nav bar background | 42 / 0.77% (row 19) | Near-miss on a nav icon | Enlarge hit area of `.mobile-bottom-nav__item` to fill the bar | `assets/custom.css:96-101` / `mobile-bottom-nav.liquid` styles |
| Home why-us icons/text (SECTION 6) | 43 / 0.79% | To learn more (COD, returns, etc.) | Low priority; leave | `sections/rakhi-why-us.liquid` |
| Home announcement bar | 53 / 0.97% (rows 32,98,126,137,188,189) | To open the "Diwali Sale ₹399" offer | Make each `.flip-item` a link | `sections/flip-announcement.liquid:5` |
| Home image-with-text image | 29 / 0.53% | – | below 1%, leave | `sections/image-with-text.liquid:33` |

Specific checks asked for:
- **Product images (zoom/swipe):** card images are links and get the most taps; that is the intended path. PDP gallery: `no data`.
- **Price text / compare-at / "XX% OFF" pill on cards** (`card-product.liquid:344-353`): **0 taps in the exported rows** on both pages. The unexported tail is 1,259 home / 149 collection taps, so price taps are small or zero.
- **"925 silver" / Gold / Silver labels, variant swatches:** no rows on home or collection. PDP `no data`.
- **Trust badges / COD / delivery text:** only why-us (43) and the announcement bar (53), both under 1%.
- **Review stars on cards** (`diorin-card-rating`, `card-product.liquid:323`): 0 taps in exported rows.

---

## 4. FRICTION

- **Rage / dead / quick-back columns:** not in the CSV → `no data` for the 41-day window.
- **Clarity dashboard, last 3 days only (09–11 Oct, mobile):** 585 sessions, 16 dead clicks, **0 rage clicks**, 79 quick-backs. By page: home 2 dead, /collections/mangalsutra 2 dead. Quick-backs: home 11, /collections/mangalsutra 9, /search 8, /collections/bracelet 8, /collections/ring 6. **No sign of a broken JS handler** on the elements above.
- **Handler check (code, observed):**
  - Hamburger: the native `<details>` toggle is blocked in capture phase and the custom overlay opens instead (`mobile-category-drawer.liquid:363-390`). The handler is bound on `DOMContentLoaded`. Taps before that open the native drawer, so there is a small race (inferred, unverified).
  - Overlay close: `#diorin-cat-close` has a click listener (`:348-349`). Not dead.
  - Buy Now: delegated handler (`assets/custom.js:654`). On the India path it adds to cart and then polls up to 3 s for the Shiprocket button, falling back to `/checkout` (`custom.js:627-650`). A 3 s wait on slow 4G could look like a dead tap (inferred; check in recordings).
  - Bottom-nav cart: `openMobileCart()` opens `cart-drawer` (`mobile-bottom-nav.liquid:564`). Works.
- **Overlay abandonment (inferred):** open taps ≈ 484 hamburger + 112 bottom-nav category = 596; close taps = 150 → **~25% of opens end in a close tap**. On the collection page, **20 taps went to "Mangalsutra" in the overlay while already on /collections/mangalsutra**, the same count as "Necklace" (20) and "Ring" (19).
- **Search (inferred):** home search input focus 59 taps, but taps on `#diorin-msearch-results` = 4, and on Cancel/close = 15. Users may press Enter (which sends no tap), so this is not proof that search fails. /search had 8 quick-backs in 3 days. Check in recordings.
- **Variant Gold/Silver swatch vs ATC:** no swatch on cards; PDP `no data`. Code note: card ATC posts `selected_or_first_available_variant` (`card-product.liquid:364`). On any product with both Gold and Silver variants, a card ATC silently adds the first one. Whether such products exist was not checked (see §8).
- **Empty cart drawer:** 69 taps on the empty-state area vs 2 on "Continue shopping". `settings.cart_drawer_collection` is blank (`config/settings_data.json:133`), so the empty drawer shows no products (`cart-drawer.liquid:657`).

---

## 5. OFFER / PRICE BLOCK

| Element | Home taps | Coll. taps | Snippet |
|---|---|---|---|
| Card sale price / compare-at / "XX% OFF" pill | 0 in export | 0 in export | `snippets/card-product.liquid:344-353` |
| Offer-row eyebrow "MANGALSUTRA · ANY 2 FOR ₹699" | 18 | – | `rakhi-festive-deals.liquid:49`, copy `index.json:189` |
| Offer-row H2 "Any 2 for ₹699" (+ `<strong>`) | 51 | – | `rakhi-festive-deals.liquid:52`, `index.json:190` |
| Offer-row subtitle | 42 | – | `rakhi-festive-deals.liquid:55`, `index.json:192` |
| Offer-row wrappers | 111 | – | `rakhi-festive-deals.liquid:45,47` |
| Announcement bar (flip items) | 53 | – | `sections/flip-announcement.liquid:5` |
| Cart drawer (filled) checkout | 38 | 4 | Shiprocket app |
| Cart drawer (empty state) | 69 | ~4 | `snippets/cart-drawer.liquid:631-660` |

**Do taps cluster on offer copy? Yes, on home.** Offer copy and its wrappers = 222 taps, compared with 28 taps on the CTAs inside the same offer row (22 ATC + 6 Buy Now) and 0 on any card price. **Inferred:** users are reading the offer and looking for the rule, not tapping the product.

**Clashing messages live on home today (observed in config):**
1. Announcement: "Diwali Sale is live — jewellery starting at just ₹399" (`sections/header-group.json`).
2. Offer row title: "Any 2 for ₹699" (fixed bundle price).
3. The same row's subtitle: "the lower-priced one is free" (a BOGO rule). That equals ₹699 only when both pieces cost ₹699.
4. Card pills: "XX% OFF" from compare-at (`card-product.liquid:353`).
5. Section title: "Flat at 999" (`index.json`, `product_showcase_under999`).

This is the copy side of the clash already logged in `diorin-mangalsutra-offer-site-conflict`. The discount mechanics themselves work (settled 2026-09-25); **the fix here is copy only.** Part of the 222 taps came before 09-21, when this row said "Limited Time Offer" (see §0 caveat).

---

## 6. DIAGNOSIS

**Biggest reason (within what this export covers):** home and the mangalsutra collection make the shopper work out the offer and find the product, instead of moving them to a product page with one clear rule. On home, the **non-tappable offer copy took 222 taps (4.07%), almost 2× the 117 taps (2.15%) on every card Add to Cart and Buy Now together**, and the offer row's own CTAs got only 28. At the same time **~18% of home taps went to navigation and search** (hamburger 484, overlay close 150, search 227, bottom-nav category 112). On the collection, **the hamburger (107, 10.37%) beats card ATC (44, 4.26%)** and a linkless banner soaks up 42 taps. This fits the known **ATC→Purchase 0.65%** and the 0-ATC mangalsutra test only as a *consistent signal* (confused offer, browse-not-buy), **not as the explanation**. Those Meta visitors landed on PDPs, and **PDP tap data is missing** (export 3 = 0 clicks). **[INFERENCE]**

Secondary (each with evidence):
- **Dead collection banner**: rows 11, 12, 76 = 42 taps (4.07%); `templates/collection.json:20` link is empty. This template is shared by every collection, so the same dead banner shows on all of them (inferred from the template).
- **Overlay re-navigation**: 20 taps on "Mangalsutra" in the overlay while on that collection (collection rows 19, 42 + item-1 rows). About 25% of home overlay opens end in a close tap (150 / 596).
- **Empty cart drawer is a dead end**: 69 taps on the empty state, 2 on "Continue shopping"; no collection set (`settings_data.json:133`).
- **Demand is concentrated**: Bestsellers card #1 = 833 taps (15.29% of home), more than the whole offer row (602). The product in that slot was not resolved, because the collection's sort could have changed during the window.
- **Buy Now is weak on the collection**: 5 taps vs ATC 44 (8.8:1). On home 43 vs 74. No bug found; a 3 s Shiprocket poll is the only code path that could feel slow (`custom.js:627`).

---

## 7. FIX LIST (max 10)

Proposed diffs only. **Nothing edited.**

| P | Fix | Evidence | Theme file:line | Metric | Effort | Ship / A/B |
|---|---|---|---|---|---|---|
| 1 | Give the collection banner a link (dead-tap bug) | coll. rows 11,12,76: 42 taps, 4.07% | `templates/collection.json:20` | Collection→PDP (LPV→ATC proxy) | S | Ship |
| 2 | One offer rule in the offer-row copy (remove "lower-priced one is free") | home 222 taps (4.07%) on offer text vs 117 on all card CTAs | `templates/index.json:192` | LPV→ATC | S | Ship (owner confirms rule text) |
| 3 | Make the offer header tappable → offer collection | same 222 taps; row CTAs only 28 | `sections/rakhi-festive-deals.liquid:47-58` | LPV→ATC | S | Ship |
| 4 | Fill the empty cart drawer with Best Sellers | 69 empty-state taps vs 2 "Continue shopping" | `config/settings_data.json:133` (`cart_drawer_collection`) | Return to PDP → ATC | S | Ship |
| 5 | Mark the current collection in the category overlay | 20 overlay taps on "Mangalsutra" while on it (1.94%) | `sections/mobile-category-drawer.liquid:256-260` | Collection→PDP | S | Ship |
| 6 | Sibling-category chip row under the collection title | hamburger 10.37% > ATC 4.26% on collection | `sections/main-collection-banner.liquid:15` (after H1) | Collection→PDP, fewer overlay opens | M | A/B |
| 7 | Make announcement items tappable | 53 taps, 0.97% | `sections/flip-announcement.liquid:5` + schema `link` | LPV→ATC (minor) | S | Ship |
| 8 | Widen bottom-nav tap targets to fill the bar | row 19: 42 taps (0.77%) on bar background | `snippets/mobile-bottom-nav.liquid` styles / `assets/custom.css:96-101` | Navigation success | S | Ship |
| 9 | Test Bestsellers row above the offer row on home | Bestsellers 1,046 taps vs offer row 602; card #1 = 15.29% | `templates/index.json` `order` | LPV→ATC | S | A/B |

Code for each (1–3 lines):

**1.** `templates/collection.json:20` (or theme editor → Collection template → Image slider block → Link). Use the collection the banner image advertises (owner to confirm which):
```json
"link": "shopify://collections/best-seller"
```

**2.** `templates/index.json:192`, only if the Shiprocket rule really is "2 pieces = ₹699 total":
```json
"subtitle": "Pick any 2 mangalsutras — pay ₹699 for both. Price drops in your bag, no code needed."
```

**3.** `sections/rakhi-festive-deals.liquid:47`. Wrap the header:
```liquid
<a href="{{ section.settings.collection.url }}" class="rakhi-showcase__header page-width full-unstyled-link">
  {%- comment -%} existing eyebrow / h2 / subtitle unchanged {%- endcomment -%}
</a>
```
(Change the opening `<div class="rakhi-showcase__header page-width">` to this `<a>`, and its closing `</div>` at line 57 to `</a>`.)

**4.** Theme editor → Theme settings → Cart → "Cart drawer collection" = Best Seller, or `config/settings_data.json:133`:
```json
"cart_drawer_collection": "best-seller"
```

**5.** `sections/mobile-category-drawer.liquid:257`, inside the `<a class="diorin-cat-overlay__item">` tag:
```liquid
{% if item_url == request.path %}aria-current="page" style="outline:2px solid #bc8a97;border-radius:12px"{% endif %}
```

**6.** `sections/main-collection-banner.liquid` after the H1 at line 15 (menu handle to confirm):
```liquid
<nav class="diorin-coll-chips" style="display:flex;gap:8px;overflow-x:auto;padding:8px 0">{% for l in linklists['main-menu'].links %}<a href="{{ l.url }}" class="button button--secondary"{% if l.active %} aria-current="page"{% endif %}>{{ l.title }}</a>{% endfor %}</nav>
```

**7.** `sections/flip-announcement.liquid:5`, plus add `{"type":"url","id":"link","label":"Link"}` to the block schema:
```liquid
<a class="flip-item" href="{{ block.settings.link | default: '#' }}" {{ block.shopify_attributes }}>{{ block.settings.text }}</a>
```

**8.** CSS (append to `assets/custom.css`):
```css
.mobile-bottom-nav__item{flex:1 1 0;align-self:stretch;min-height:56px}
```

**9.** `templates/index.json` → `order`: move `product_showcase_bestsellers` above `festive_deals_limited`. Run as a 2-week before/after test, because the theme has no A/B tool.

Skipped on purpose: PDP fixes (sticky ATC, gallery, swatch) because there is no PDP tap data; Buy Now changes, because no bug was found.

---

## 8. VERIFY NEXT

### Recordings first (Clarity → Recordings)

| Fix / question | Filter | Look for |
|---|---|---|
| Search: does it fail? | URL contains `diorin.com/` · Device Mobile · Smart event = Search **or** visited URL contains `/search` · Quick back = true · last 30 days | Typed query → "No results" → exit, or results shown but not tapped |
| Overlay re-navigation (fix 5, 6) | Visited URL `/collections/mangalsutra` · Mobile · Clicked text "Mangalsutra" · last 30 days | Whether the overlay opens on top of the same collection, and what they do next (reload, close, leave) |
| Buy Now 3 s Shiprocket wait | Mobile · Clicked text "Buy Now" · Dead click = true **or** Rage click = true · last 30 days | Spinner time before Shiprocket opens; any fall-through to `/checkout`; second taps |
| Card ATC on two-variant products | Mobile · Clicked text "Add to Cart" · visited URL `/collections/` · last 30 days | Cart contents after a card ATC: wrong metal? Then the cart opened and the item removed? |

### Exports to pull next
1. **Tap map on the real landing PDPs**, same window, Mobile: `^https://diorin\.com/products/(satrangi-leher|suryakanti-sunburst|anant-preet-drop|vriksha-kiran)-mangalsutra(\?.*)?$`. Also re-check why `teddy-bear-necklace-gold` returned 0: the handle may not exist, or the URL may differ (unverified).
2. **Scroll map** for the same three URLs (home, /collections/mangalsutra, the PDPs), same segment, so the fold can be matched to the tap map. For example: is the offer row and its card ATC above the fold on a 360–390 px phone?
3. Same tap export with **Segment = UTM source facebook**. Today's exports are all mobile traffic, not Meta-only.

### Before / after metrics (ATC rate is readable; purchases are not)
The store does ~20 purchases a month, so purchases cannot read any single fix.

| Fix | Metric | Read window |
|---|---|---|
| 1 Banner link | Collection page → PDP click-through (Clarity: share of collection sessions that visit a `/products/` URL) | 14 days before vs 14 after |
| 2+3 Offer copy + link | Home taps on offer header (should move to links), and home-session ATC rate (Shopify `added_to_cart` ÷ sessions landing on `/`) | 14 vs 14 days; home has ~15 mobile sessions/day in the 3-day sample, so expect a noisy read |
| 4 Empty drawer | Taps on drawer collection tile; sessions that open the cart empty and then reach a PDP | 14 vs 14 |
| 5+6 Overlay / chips | Hamburger share of collection taps (10.37% baseline); collection→PDP rate | 14 vs 14 (chips: A/B or alternate weeks) |
| 9 Section order | Home ATC rate; share of taps on Bestsellers vs offer row | 2 weeks each order |

---

## Sources and verification

- CSV numbers: recomputed by script from the 3 exports (rows summed by element group; % uses the header's total clicks).
- Theme mapping: grep of `~/Diorin/Diorin_Main_Website` at HEAD `a0fc9dd` (2026-10-11). Section order history from `git log -- templates/index.json`.
- Clarity dashboard: API only covers the last 3 days (2026-10-09 → 10-11). Those numbers are labelled as such and are **not** the 41-day window.
- Funnel figures (ATC→Purchase 0.65%, mangalsutra 1,184 LPV → 0 ATC) come from the brief and vault memory; not re-pulled.
- **Unknown:** sessions per URL for the 41-day window; Meta-only segment; PDP taps; which product sat in Bestsellers slot #1; whether any product has both Gold and Silver variants; what the collection banner image advertises.
