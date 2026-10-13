---
title: "Diorin — All-Category Static Ads: Competitor Research"
type: brief
brand: Diorin
updated: 2026-08-26
supersedes: earring-static-ad-ideas.md
---

# Diorin — All-Category Static Ads: Competitor Research

**Goal:** scale diorin.com statics to a **3.0 ROAS** account level, post-Rakhi, across **every** product category — not one.
**Companion:** [[future-campaign/static-ad-brief-20-all-categories|the 20 ad-set production brief]] (3–4 concepts per category).

_Sources: two live Meta Ad Library scrapes via Apify `apify/facebook-ads-scraper` — **149 active India ads**, image media type._
- _Run `xbvpJqnhTLrdQYyca` · dataset `h5vZnzTQLGUYTpKRX` — 80 ads · `earrings`, `earrings for women`, `silver earrings`, `anti tarnish jewellery`_
- _Run `ytXdnT0BHc57YizC9` · dataset `GFOVd5bDGGAGAvhv9` — 69 ads · `pendant necklace`, `bracelet for women`, `rings for women`, `anklet`, `mangalsutra`_
- _Both scraped 2026-08-26._

---

## Diorin's real category structure (from the site, not from memory)

Taken from the 2026-07-22 first-party crawl in `Diorin-Second-Brain` — **427 pages, 294 products, 46 collections.** These are the actual live collections:

| Category | Collection | Notes |
|---|---|---|
| **Necklace / pendant** | `/collections/necklace`, `double-layer-necklace` | Largest catalogue. products.md: necklaces ₹800–1,500 **drive most orders** |
| **Earrings** | `/collections/earrings` | |
| **Bracelet / bangle** | `/collections/bracelet` | Very deep in the crawl — bangles, cuffs, charm chains, panther chains |
| **Ring** | `/collections/ring` | |
| **Anklet** | `/collections/anklets` | |
| **Mangalsutra** | `/collections/mangalsutra` | A real live collection — was missing from products.md |
| **Hand chain** | `/collections/hand-chain-bracelet` | Small; folded into bracelet for ad purposes |

**Bundle collections that already exist on the site** — this matters enormously:

- `/collections/buy-1-get-1`
- `/collections/buy-2-gold-plated-jewelry-1699` — **2 for ₹1,699**
- `/collections/buy-3-gold-plated-jewelry-2499` — **3 for ₹2,499**
- `/collections/flat-999-gold-plated-jewelry`
- Price tiers: `under-999`, `under-1999`, `under-2999`

**The bundle machinery is already built.** No new offer needs creating — it needs *advertising*. See the money math below.

Occasion collections also live: `office-wear`, `party-wear`, `wedding-wear`, `daily-wear`, `night-wear`, `festival-collection`, `gift-store`, `birthday-picks`. Theme collections: `evil-eye`, `butterfly`, `pearl`, `snake`, `heart`, `infinity`, `solitaire`, `resin-art`.

---

## Read first — what this data can and cannot tell you

Meta **hides impressions, spend and reach for commercial ads**. Every one of those fields came back `null` across all 149 ads. There is **no "top by impressions" ranking here** and there cannot be.

Honest signals only:
1. **Angle frequency** — independent brands converging on one message means the category tested it and kept it.
2. **Brand size** (page likes) — Amazon India at 10.5M or Candere at 448K committing to an angle outweighs a 47-like page.
3. **Days running** — ads live since Feb–May have survived 3–6 months. Genuine signal.

**Directional, not proven.** Per `verification-before-shipping`.

---

## The finding that governs everything: the category doesn't make ads

**Roughly 140 of 149 ads are DPA / DCO** — dynamic product feed, image pulled live from the catalog, no designed creative, no on-image hook. Only ~9 are true designed `IMAGE` statics, and most of those come from tiny pages.

GIVA, CaratLane, Kushals, Candere, Rubans, Belleza, Ornate, Palmonas, Amazon, Eternz, Angara — **all** pushing product-feed images with the message buried in the caption.

Consequences:

- **On-image copy is nearly uncontested in every single category.** A designed static with a real hook competes against a wall of bare product photos.
- Diorin's own data agrees: statics are the account's best format — `CC IMGES` held 2.3–2.9 ROAS at 3.9% CTR (3–4× catalog retargeting), Rakhi Static-2 hit 3.83.
- **Priority #1 is not a cleverer angle. It is shipping designed statics at all**, across all six categories.

---

## Cross-category angle frequency (all 149 ads)

| # | Angle | Ads | Who | Take it? |
|---|---|---|---|---|
| 1 | **Anti-tarnish / waterproof / skin-safe** | ~19 | Belleza (×7), Totapari, Janki, Zaniaah, Terrana, Cygni, Coffee Jewel, Style.u.luxe, Celestora, Cariove, Menmai, misobysonia | **Conditional** — see the claim note below. Diorin's own site already makes this claim. |
| 2 | **BOGO / multi-buy / stacking** | ~13 | Belleza "B1G1" (×7), Viharna "1 Mangalsutra = 3, from ₹799", Dissara "Buy 2 Get 1", Zaniaah "Buy 2 Get 2", Herzvr "2 for ₹899", Sasitrends (3/5/10 ladder), Koss "30% off every second piece" | **YES — the single most important mechanic.** Diorin already has the collections built. |
| 3 | **Trust-badge stack** | ~13 | GIVA (925 · 6-mo warranty · BIS · lifetime plating), Kushals (14+ QC · 15-day returns · instant refunds · COD · 120+ stores · 4.9★ · 20 lakh+), Ornate, Angara, Zarkan, Kymee, Esma | **YES** — only badges Diorin can honour |
| 4 | **First-order / app discount code** | ~12 | GIVA `NEW15` (×5), Zavya `APP15`, Amama `CART10`, Jumkey `JUMKEY10`, Style.u.luxe `LUXE5` | **NO** — positioning.md forbids discount-first. Use free shipping + bundles |
| 5 | **Cart-abandon "still thinking?"** | ~10 | GIVA, TEEJH, Ornate, Janki, Amama, Nidhika "You left something behind", Cariove, FWD, Sri Anu "Take another look at the pieces that caught your eye" | **YES** — proven BOF pattern; Diorin's BOF is nearly empty |
| 6 | **Everyday / daily-wear, not occasion** | ~11 | Celestora, Belleza, Cariove, Menmai, GIVA, Glow by Kirtilals, **Miscaro "Why wait for a special day?"**, White Haathi ("Monday morning and Saturday night") | **YES** — matches Segment B |
| 7 | **Social-proof numbers** | ~9 | Belleza "50,000+ Women" *(in the ad title)*, Kushals "20 lakh+ · 4.9★", **Suneraa "200,000+ Sets Sold"**, Janki "1 Lakh+", Koss "125,000+", CrystalHeal "4.8/5 · 50,000+", Totapari "12,000+" | **YES — if verified** |
| 8 | **Material proof (925 / 18K / vermeil / BIS)** | ~9 | GIVA, Kymee ("India's First 18K Gold Vermeil"), Sterluv, Ornate, Rasa, Angara, White Haathi | Conditional on verified material |
| 9 | **Entry price anchor** | ~9 | **Amazon India "under ₹499"** (10.5M likes — the floor), Sparkll ₹99, Style.u.luxe ₹299, Trendz ₹499, Kushals "under ₹1800", Candere "pocket-friendly", Esma ₹1,999 | **YES** — ₹799/₹999 sits deliberately above the ₹499 floor |
| 10 | **"Goes with literally everything"** | ~7 | GIVA (×3 verbatim), Palmonas "One pair. Every occasion.", Kushals, Style.u.luxe | **YES** — safe, proven, zero claim risk |
| 11 | **Gifting framing** | ~7 | Zarkan ("perfect gift for Girlfriend or Wife"), Thecoverlounge, Cygni, Trendz (free gift), Sri Anu, Dissara ("gift him the attitude") | **YES** — and Diorin has a live `gift-store` collection |
| 12 | **Lifetime buyback / exchange** | ~4 | **Angara "Lifetime Exchange & Buyback"**, Handa "50% Lifetime Buyback Guarantee" (787K likes), Esma "50% Lifetime Exchange", Kymee "Lifetime Warranty" | **YES — and this is Diorin's sleeping asset.** See below |
| 13 | **Emotional / narrative** | ~6 | Celestora, Aurus ("outlasts the wedding, the photographs, everything"), Angara ("worn, loved and treasured for a lifetime"), DiA, Moi, Crown of Sadie | Sparingly — rare, all premium |
| 14 | **Personalization / engraving** | ~2 | Thecoverlounge (photo-engraved pendant, IMAGE format), Kidoora | Only if Diorin can actually engrave |
| 15 | **Spiritual / astrological** | ~2 | **Astro-Logic "Love & Money Anklet"** (Hinglish, IMAGE, astrologer-recommended), Navra (devotional pendants) | **YES for anklets + evil-eye** — Diorin has a live `evil-eye-collection` |
| 16 | **Men's** | ~3 | Dissara (men's cuban bracelet, "Buy2 Get1"), Orionz, misobysonia | Underserved, but needs a men's SKU |

---

## Diorin's sleeping asset: the Lifetime Buy-Back Policy

diorin.com has a live page — `/pages/lifetime-buy-back-policy`, H1 *"Lifetime Buy-Back Policy"*, 2,171 words — and **no Diorin ad has ever mentioned it.**

Meanwhile Angara runs "Lifetime Exchange & Buyback" as a headline trust bullet, and **Handa Bangles (787,738 page likes) runs "50% Lifetime Buyback Guarantee" as a primary hook.**

At the ₹799–999 price point, buy-back reframes the entire plated-vs-demi-fine objection: the buyer isn't risking money on jewellery that might not last, because the brand will take it back. **This is the strongest unused trust asset in the vault** and it applies to every category.

Before using it: confirm with Mehul that the policy is currently honoured and what the actual buy-back percentage is.

---

## The anti-tarnish claim — status changed

Earlier note said this was flatly blocked. The site crawl changes the picture, so here it is accurately:

- **diorin.com already makes the claim publicly.** `/pages/gold-plated-jewelry-questions` carries the meta description *"Anti tarnish jewelry FAQs — shipping, returns & care guide."* The site sells on anti-tarnish today.
- **[[context/positioning|positioning.md]] contradicts that**: Diorin is 18K gold-plated, "lasts 6 months to 1+ year with care", and it forbids longevity overclaims to the 28–38 daily-wear segment until an anti-tarnish line exists.
- **[[sister-gift-jewellery-statics|Sister-gift statics]]** ship an `ANTI-TARNISH` badge; **[[rakhi-statics-campaign-plan|the Rakhi plan]]** lists anti-tarnish as built-in trust.

So the *site* and the *strategy doc* disagree — and the site is already live to customers. This is a live inconsistency, not a hypothetical one.

**Action:** one question to Piyush/sourcing — *do the current SKUs carry an anti-tarnish coating, yes or no?* Then either correct positioning.md or correct the site. Until answered, concepts marked ⚠️ in the brief stay parked. Every other concept is written to work without the claim.

---

## The whitespaces (all categories)

1. **Designed statics at all** — ~94% of the category is bare DPA.
2. **Proving durability instead of claiming it.** 19 brands claim anti-tarnish/waterproof. **Zero** show before/after, a water test, or a day-1-vs-day-90 frame.
3. **Hinglish on-image.** Across 149 ads, on-image text is English almost without exception. Belleza's *"Ab har din thoda aur khaas"*, Handa's, and Astro-Logic's Hinglish all live in captions only.
4. **Buy-back / lifetime guarantee as a hook** — used by 4 brands, and Diorin has the policy and never says it.
5. **Comparison framing** — zero brands run a side-by-side against a cheaper or costlier pair.
6. **Real-customer UGC in a static** — zero across 149 ads.
7. **Packaging / unboxing** — zero, and positioning.md names packaging as the actual moat.
8. **Stacking / mix-and-match** — only Koss Design. Wide open for bracelets, rings and anklets.

---

## Per-category read

### Necklace / pendant — most competitive, highest revenue
GIVA owns "goes with everything". Angara owns lifetime/heirloom. Zarkan owns the gifting angle (*"A little pendant. A big smile"* + authenticity certificate + 30-day returns). Suneraa leads with "200,000+ Sets Sold". Thecoverlounge runs the only personalization static.
→ **Diorin's play:** products.md says necklaces drive most orders, so this gets the most concepts. Fight on **gifting + everyday versatility**, not on material specs where GIVA's 925/BIS beats plated.

### Earrings — crowded on claims, empty on comfort
18 brands claim anti-tarnish. Kymee, Menmai and Handa mention *lightweight* in caption only. **Nobody puts weight or comfort on-image** — and for earrings that is the #1 reason a pair stops being worn.
→ **Diorin's play:** own **comfort and weight**. Nobody is there.

### Bracelet / bangle — the stacking category
Amazon India sets the ₹499 floor. Koss Design runs the only stacking angle ("Mix & Match — create your own unique stack", 125,000+ women, 30% off every second piece). Dissara runs "Buy 2 Get 1 Free" as literal on-image title text.
→ **Diorin's play:** **stacking is a natural multi-unit AOV mechanic** and Diorin's catalogue is bangle-heavy. This is the best AOV fit of any category.

### Ring — the thinnest category in the scrape
Almost entirely Eternz (a marketplace, 7 near-identical DPA ads) plus Kushals. **Very few brands advertise rings specifically.**
→ **Diorin's play:** low competition = cheap CPMs. Worth a real test even though rings aren't the hero category.

### Anklet — smallest and strangest
Sri Anu, Pehr, CrystalHeal, KickyandPerky, White Haathi. Plus **Astro-Logic's "Love & Money Anklet"** — Hinglish, astrologer-recommended, crystal-energy framing, and one of the few designed IMAGE ads in the whole dataset.
→ **Diorin's play:** the **spiritual / evil-eye** angle, which Diorin already has a live collection for. Low competition.

### Mangalsutra — the everyday-vs-occasion fight
Candere by Kalyan (448K likes) sells "premium designs in pocket-friendly range". Miscaro runs *"Why wait for a special day?"* — pushing mangalsutra as everyday wear. **Viharna runs "1 Mangalsutra = 3! Buy 1, Get 2 FREE — starting at just ₹799"** — Diorin's exact price point. Belleza includes mangalsutra in its B1G1.
→ **Diorin's play:** **everyday/office mangalsutra at ₹799–999**, against heavy-gold occasion pieces. The bundle mechanic is already proven here by two brands.

---

## The money math — what 3.0 ROAS demands

From [[context/economics|economics.md]]: 50% gross margin → breakeven ROAS **2.0**; true contribution breakeven realistically **2.3–2.5** once shipping/RTO/fees land. **RTO % and contribution margin are still not tracked**, so 3.0 is a gross-margin target, not proven profit.

| Order | Ad cost at 3.0 ROAS | Gross profit @50% | Contribution before ship/RTO |
|---|---|---|---|
| ₹799 single | ₹266 | ₹400 | **₹134** |
| ₹999 single | ₹333 | ₹500 | **₹167** |
| **2 for ₹1,699** *(live collection)* | ₹566 | ₹850 | **₹283** |
| **3 for ₹2,499** *(live collection)* | ₹833 | ₹1,250 | **₹417** |

**A single ₹799 order at 3.0 ROAS leaves ~₹134 before shipping and RTO — near nothing in Indian COD.**

The `buy-2-1699` and `buy-3-2499` collections **already exist on the site** and roughly double and triple contribution against a similar CAC. 13 competitors run this mechanic; two of them at Diorin's exact price point.

**Conclusion: bundling is not one angle among twenty. It is the mechanism by which 3.0 ROAS becomes actual profit.** Every category block in the brief carries at least one bundle concept, and free shipping above ₹1,499 (positioning-approved) is preferred over any % discount (positioning-forbidden).

---

## The two lanes

| | **Lane A — premium / cold** | **Lane B — conversion / warm** |
|---|---|---|
| Use for | TOF cold prospecting | MOF + BOF, retarget, offers |
| On-image text | ≤4 words, or none | Hook <6 words, top third |
| Layout | Product fills frame, worn context | Offer + badge + trust strip |
| Copy lives | In the caption | On the image |
| Language | English | Hinglish |
| Refs | Palmonas, Angara, DiA, Aurus | Belleza, Kushals, Dissara, Koss |

Worn context beats white background by ~41% (`benchmarks.md`). Both lanes.

---

## Swipe — permanent Ad Library links

fbcdn image URLs expire in days; these permalinks are permanent.

| Brand | Category | What to steal | Link |
|---|---|---|---|
| **Palmonas** | Earrings | *"One pair. Every occasion. Endless compliments."* — the named enemy | https://www.facebook.com/ads/library/?id=1349406600013952 |
| **GIVA** | Necklace | *"Goes with literally everything"* + 4-badge trust stack | https://www.facebook.com/ads/library/?id=1649245869653969 |
| **GIVA (cart)** | All | Best cart line in 149 ads: *"That piece you loved? Still waiting for you. And honestly, it won't wait forever."* | https://www.facebook.com/ads/library/?id=2307483596657600 |
| **Angara** | Necklace | *"Crafted to be worn, loved and treasured for a lifetime"* + **Lifetime Exchange & Buyback** | https://www.facebook.com/ads/library/?id=1039883778754860 |
| **Zarkan** | Pendant | Gifting done right: *"A little pendant. A big smile."* + authenticity certificate | https://www.facebook.com/ads/library/?id=1532615471132705 |
| **Viharna** | Mangalsutra | *"1 Mangalsutra = 3! Buy 1, Get 2 FREE — starting at just ₹799"* — Diorin's exact price | https://www.facebook.com/ads/library/?id=1012836795023829 |
| **Miscaro** | Mangalsutra | *"Why wait for a special day?"* — everyday reframe | https://www.facebook.com/ads/library/?id=1719907432356010 |
| **Koss Design** | Bracelet | The stacking angle: *"Mix & Match — create your own unique stack"*, 125,000+ women | https://www.facebook.com/ads/library/?id=1050365354404651 |
| **Dissara** | Bracelet | On-image offer as the title: *"Buy2 Get1 Free — Upgrade Your Wrist. Upgrade Your Aura."* | https://www.facebook.com/ads/library/?id=1493855862151129 |
| **Astro-Logic** | Anklet | Hinglish spiritual static: *"Love & Money Anklet"*, astrologer-recommended | https://www.facebook.com/ads/library/?id=1710463183540303 |
| **White Haathi** | Anklet | *"the you that shows up on Monday morning, and the one that glows on Saturday night"* | https://www.facebook.com/ads/library/?id=1211978007328652 |
| **Kushals** | Ring | Maximal trust stack + "all under ₹1800" | https://www.facebook.com/ads/library/?id=1062945996219770 |
| **Belleza** | All | Social proof in the *ad title* + B1G1 across mangalsutra/bangles/earrings | https://www.facebook.com/ads/library/?id=1384001393833968 |
| **Suneraa** | Necklace | *"200,000+ Sets Sold"* | https://www.facebook.com/ads/library/?id=1711747510032971 |
| **Amazon India** | Bracelet | The price floor: *"under ₹499"*, 10.5M likes | https://www.facebook.com/ads/library/?id=1033400982665700 |
| **Thecoverlounge** | Pendant | Only personalization static in the set | https://www.facebook.com/ads/library/?id=3151249468599224 |
| **Sasitrends** | Earrings | Multi-buy ladder: 3→12%, 5→15%, 10→20% | https://www.facebook.com/ads/library/?id=1282249440385488 |
| **Handa Bangles** | Bangle | *"50% Lifetime Buyback Guarantee"* — 787K likes | https://www.facebook.com/ads/library/?id=1418846393344857 |

---

## Design spec (governs both files)

- **1080×1350** (feed) + **1080×1920** (story) per concept
- Lane A: ≤4 words on image; product fills frame; caption carries the message
- Lane B: hook <6 words top third; offer + badge; trust strip bottom; on-image text <20% of area
- Worn/lifestyle context, never white-background-only
- Diorin logo present but smaller than the product; one clear CTA
- `[category]_[concept#]_[angle]_feed.jpg` / `_story.jpg` + editable source
- Export every clean product cell square too — those feed the DPA catalog, so one shoot produces ads *and* catalog assets

---

<!-- nav -->
**Brief:** [[future-campaign/static-ad-brief-20-all-categories|20 Ad Sets — Production Brief]] · **Related:** [[sister-gift-jewellery-statics|Sister-Gift Statics]] · [[context/economics|economics.md]] · [[context/positioning|positioning.md]] · [[context/products|products.md]] · [[../../system/ad-rules|ad-rules.md]]
