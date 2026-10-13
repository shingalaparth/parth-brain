---
title: "Zeraki Jewels — Full Teardown + Diorin Entry Plan"
type: competitor-intel
brand: Diorin
competitor: Zeraki Jewels (zerakijewels.com)
updated: 2026-09-21
method: Apify facebook-ads-scraper (2 runs, 5 page IDs, active-only, IN) + Meta Ad Library API + zerakijewels.com Shopify products.json + www.diorin.com products.json
supersedes_claims_in: Diorin/creative/briefs/mangalsutra-static-ad-plan-20.md §1
---

# Zeraki Jewels — Teardown (pulled 2026-09-21)

> Every number below is from a live pull today. Inferences are labelled **[INFERRED]** and are not facts.
> Two claims in the 2026-09-11 brief are **falsified** by this pull — see §8.

---

## §0 One-paragraph answer

Zeraki is not a jewellery brand. It is a **volume-arbitrage discount house running a permanent BOGO on a two-price-point catalogue**, fed by ~648 cheap videos across 5 Facebook pages, all pointing at 4 collection pages on one Shopify store. Their agenda is not mangalsutra — mangalsutra is only 24% of their ad surface. Their agenda is **₹399 and ₹699, forever, on everything, in as many impressions as money can buy.** They win on throughput and price, not craft. Diorin cannot beat either, and — critically — **Diorin should not try to match their price, because Diorin's blocker is CPA, not price.**

---

## §1 Ad structure — the real numbers

### Active ad count, per page (2026-09-21, India, active only)

| Page | Page ID | Active ads |
|---|---|---|
| **Zeraki** | `615812778279785` | **483** |
| Zerakionyou | `566357693237866` | 73 |
| Zeraki Jewels | `573432945856516` | 43 |
| Zerakiofficial | `548382541699297` | 25 |
| Zerakijewels.com | `640035555849811` | 24 |
| **TOTAL** | | **648** |

**Growth: 551 → 648 active ads in 10 days** (2026-09-11 → 2026-09-21). Net **+9.7 ads/day**.

`Zerakiofficial` (`548382541699297`) is a **fifth page that did not exist in the 2026-09-11 pull.** They are still adding pages.

All 5 pages are the same business — every About block reads `25 Lakh + Happy Customers`, and every single ad in the sample lands on `zerakijewels.com`. One store, five ad surfaces.

### Ad format — this is the headline finding

Sample of 245 active ads pulled in full:

| Format | Count | Share |
|---|---|---|
| **VIDEO** | **210** | **85.7%** |
| DPA (catalog) | 24 | 9.8% |
| IMAGE (static) | 10 | 4.1% |
| CAROUSEL | 1 | 0.4% |

**Zeraki is a video shop.** Statics are 4% of their live inventory. The 2026-09-11 brief described their creative as "emoji-stacked offer slabs" — that is what the *headline field* looks like. The *ad* is a reel.

### CTA — total uniformity

**245 of 245 ads use `Shop now`.** Not one "Learn more", not one "Order now", not one WhatsApp CTA. Zero CTA experimentation.

### Landing destination — they never send to a product page

| Destination | Ads | Share |
|---|---|---|
| `/collections/bangles` | 67 | 27.3% |
| `/collections/gold-chains` | 61 | 24.9% |
| `/collections/mangalsutra` | 58 | 23.7% |
| `/collections/rings` | 48 | 19.6% |
| Homepage | 10 | 4.1% |
| Other | 1 | 0.4% |

**Zero product-page landings in the entire sample.** Every paid click goes to a collection grid, ~40% of them with `?sort_by=best-selling` appended. The catalogue does the selling, not the ad. This is an AOV mechanic — a grid of 114 mangalsutras at ₹699 with BOGO invites basket-building in a way a single PDP does not.

**Mangalsutra is 23.7% of their ad surface, not their focus.** Bangles and chains together are 52%.

### Placements

| Platform bundle | Ads |
|---|---|
| FACEBOOK + INSTAGRAM + MESSENGER + THREADS | 102 |
| FACEBOOK + INSTAGRAM + WHATSAPP + THREADS | 74 |
| FACEBOOK + INSTAGRAM + MESSENGER + WHATSAPP + THREADS | 33 |
| FACEBOOK + INSTAGRAM + THREADS | 3 |

**Audience Network appears in zero ads in the sample.** Every Zeraki ad runs on owned Meta surfaces only. Compare with Diorin's own two accounts, where every campaign is under $0.60 CPM — the signature of Audience Network junk inventory (`2026-09-16-diorin-account-newpixel-delivery.md`, `2026-09-16-rakhi-account-navratri-delivery.md`).

**This is the single most actionable structural difference in the whole teardown.**

### Creative launch velocity

Start dates of the 245 sampled active ads:

| Month started | Ads still live |
|---|---|
| 2026-06 | 2 |
| 2026-07 | 14 |
| 2026-08 | 51 |
| **2026-09** | **178** |

Biggest single launch days: **59 ads on 2026-09-14**, 35 on 2026-09-07, 24 on 2026-09-17, 22 on 2026-08-24, 21 on 2026-09-15.

They launch in **batches of 20–60 ads on a single day**, then let Meta kill the losers. Oldest still-running ad: 2026-06-22 (3 months). That is their evergreen tail.

---

## §2 Their creative — what the ads actually say

### The hook set (first line of body copy, by frequency)

| n | Hook |
|---|---|
| 24 | `✨ Rings starting at just ₹399... and that's not even the best part!` |
| 20 | `The perfect Mangalsutra for every saree, suit, and special occasion. ✨` |
| 19 | `💛 Your Jewellery Collection Deserves an Upgrade.` |
| 15 | `The perfect bangles to complete every festive and everyday look. ✨` |
| 9 | `₹399 for a gold chain? Sounds unbelievable. 😍` |
| 8 | `✨ One Ring Isn't Enough… So We're Giving You TWO! 💖` |
| 7 | `⚠️ This deal won't last forever.` |
| 6 | `A Mangalsutra is more than jewellery—it's a symbol of love. ❤️` |
| 5 | `399 me 2 gold chain???🙄` |

**415 unique body texts across the account.** They are not reusing copy — they are generating it.

### They ARE running Hinglish — the 2026-09-11 brief was wrong

Live Hinglish hooks found today:

- `Jo biwi se kare pyar vo zeraki se kese kare inkar✨❤️`
- `399 me 2 gold chain???🙄`
- `699 main 2 Mangalsutra ✨`

The earlier brief's "Every Zeraki hook is English" came from reading the Ad Library API's `ad_creative_link_title` field, which is the **headline** — and the headlines genuinely are all English. The **body copy** is not. See §8 for the methodology fix.

### 22% of their ads are creator/UGC-style

| Signal | Ads (of 245) |
|---|---|
| Body contains `@zerakijewels` / `@zerakionyou` handle | **55 (22.4%)** |
| Body contains hashtags (`#reels`, `#explore`, `#reelitfeelit`…) | **70 (28.6%)** |
| Body is comment-bait (`Comment for the link`, `Type "Link" in comment`) | **13 (5.3%)** |

Examples:
- `@zerakijewels 🫶🏻your everyday jewellery destination ✨`
- `My Favourite Designer Bangles from @zerakijewels ❤️`
- `My Ring Collection @zerakionyou`
- `Type "Link" In Comment to get Links in your 👉 DM.`
- `Best mangalsutra @zerakijewels #reels #explore #reelitfeelit #instagram #viralreel`

These are **organic creator reels being run as paid ads** — the copy still carries the creator's voice, the handle mention and the organic-growth mechanics (comment-for-DM). They are buying or whitelisting creator content at scale and pushing spend behind it unedited.

### They ship AI output without reading it

Ad `1634553981718208` (page: Zerakiofficial, live since 2026-09-11, landing `/collections/bangles?sort_by=best-selling`) **opens with the ChatGPT preamble still in the caption**:

> `Here's a catchy festive + sales-focused caption for your Zeraki bangles reel:`

The same ad then credits `@zeraki_jewellery` — **a handle that is not one of their five pages.** They copy-pasted a creator's caption, ran it through an LLM, and shipped the raw output live.

**Read: their creative process is unsupervised volume.** That is the gap Diorin can exploit — not on price, on the fact that any single Diorin ad can be better than any single Zeraki ad.

---

## §3 Their catalogue and pricing

### Two price points carry 78% of the store

Full store: **614 products.**

| Price | SKUs | Share |
|---|---|---|
| **₹399** | **280** | 45.6% |
| **₹699** | **196** | 31.9% |
| ₹799 | 38 | 6.2% |
| ₹499 | 26 | 4.2% |
| ₹599 | 25 | 4.1% |
| ₹899 | 11 | 1.8% |
| everything else | 38 | 6.2% |

### Price by category — rigidly enforced

| Collection | SKUs | Min | Median | Max |
|---|---|---|---|---|
| Rings | 185 | ₹399 | **₹399** | ₹399 |
| Gold chains | 72 | ₹399 | **₹399** | ₹449 |
| Mangalsutra | 114 | ₹699 | **₹699** | ₹1,099 |
| Bangles | 83 | ₹699 | **₹699** | ₹1,199 |

**185 of 185 rings are ₹399. No exceptions.** Compare-at price is consistently ~2–2.5× (₹399 shows against ₹999; ₹699 against ₹1,199–1,399).

### Effective price after BOGO — this is the real number

Announcement bar: `🚚 FREE Shipping | 💳 Get Extra ₹50 OFF on Prepaid Orders || COD Available`
Homepage banners: BOGO live simultaneously on Gold Chains, Mangalsutra, Bangles **and** Rings.

| Item | List | After BOGO | Per piece |
|---|---|---|---|
| Ring | ₹399 | 2 rings ₹399 | **₹199.50** |
| Gold chain | ₹399 | 2 chains ₹399 | **₹199.50** |
| Mangalsutra | ₹699 | 2 mangalsutra ₹699 | **₹349.50** |
| Bangle (sold as Set of 2) | ₹699 | 4 bangles ₹699 | **₹174.75** |

**BOGO mechanic confirmed:** they publish a placeholder SKU literally named **`Free Ring - 1`** (₹399, published 2026-09-19). That is a cart-rule free-gift product, not a manual bundle. Their BOGO is automated at the cart.

### SKU velocity — 4 new products per day

| Month published | New SKUs |
|---|---|
| 2026-05 | 41 |
| 2026-06 | 23 |
| **2026-07** | **114** |
| **2026-08** | **115** |
| **2026-09** (to the 21st) | **135** |

**364 new SKUs in the last 83 days.** Newest batch (2026-09-19) was 12 rings + 2 chains in one day; 2026-09-21 added `Saroj Bangle (Set of 4)` at ₹699.

They are running a **test-and-dump catalogue**: list fast, advertise the collection page, let click-through pick the winners.

### They are already in the mangalsutra-bracelet trend

Only 2 SKUs, both ₹699:
- `Evil Eye Mangalsutra Bracelet` — published 2026-07-17
- `Kavya Mangalsutra Bracelet` — published 2026-09-17

The trend cluster the 2026-09-11 brief flagged as "Diorin has no plan for it" is **also barely defended by Zeraki**. Two SKUs. Still open.

### Social proof — still self-contradicting

| Where | Claim |
|---|---|
| Live ad headline (4 ads) | `✅Trusted by 10 Lakh+ Customers Across India` |
| All 5 page About blocks | `25 Lakh + Happy Customers 🌈` |
| Homepage | `25 Lakh+ Happy Customer` |

Celebrity wall on site now lists: Ananya Panday, Surbhi Chandna, Sunny Leone, Nidhhi Agerwal, Mouni Roy, Divyanka Tripathi, Natasa Stankovic, Neha Dhupia, Ankita Lokhande.

Page identity: `Founded by 2 School Friends♥️` on the three older pages; dropped on the two newest (`Zerakiofficial`, `Zerakionyou`).

---

## §4 Their agenda, stated plainly

1. **Own the ₹199–₹350-per-piece tier and make it un-enterable by anyone with real product cost.** Two price points, BOGO permanently on, free shipping, COD. There is no "sale" — the discount is the price.
2. **Maximise delivery surface, minimise account risk.** Five pages, one store. If a page or ad account dies, 80% of throughput survives.
3. **Buy attention at video scale and let the collection page convert.** 86% video, zero PDP landings, 100% `Shop now`.
4. **Let Meta pick the winner.** Launch 20–60 ads a day, kill silently, keep a 3-month evergreen tail.
5. **Defend RTO with ₹50 prepaid off**, not with better logistics.
6. **Convert creator organic into paid** — 22% of ads carry creator handles and organic-growth copy.

**Their weakness, precisely:** nothing they ship is good. No CTA testing, no PDP landing, no static discipline, unread AI captions, contradictory proof numbers. They are beatable on quality by a single ad — but never on price and never on volume.

---

## §5 Should Diorin enter — and at what price

### The blocker is CPA, not price

From `context/economics.md` and the 2026-09-16 delivery reports:

| Metric | Diorin today |
|---|---|
| AOV | ₹800–1,100 (₹950 working) |
| Gross margin | ~50% |
| Gross-margin breakeven ROAS | 2.0 |
| Operating target ROAS | 2.5 |
| **Best CPA ever achieved, Diorin account** | **₹605** |
| Best CPA achieved, Rakhi account (`Nav sales`) | ~₹574 @ 1.79 ROAS |
| Current new-pixel-window CPA | ₹6,785 |

**The arithmetic that decides everything:**

| Target ROAS | AOV required at CPA ₹605 |
|---|---|
| 2.0 | **₹1,210** |
| 2.5 | **₹1,513** |
| 3.0 | ₹1,815 |

Diorin's AOV is ₹950. **At its own best-ever CPA, Diorin is ₹260 of AOV short of gross-margin breakeven and ₹563 short of the 2.5 operating target.**

### Therefore: the "2 mangalsutra for ₹799" offer is wrong and should be dropped

The offer in `creative/briefs/mangalsutra-static-ad-plan-20.md` sets AOV at **₹799 — below the current ₹950.** It moves Diorin *further* from breakeven while still being 2.3× Zeraki's per-piece price (₹399.50 vs ₹349.50). It loses the price fight *and* damages the economics. **Do not run it.**

### Recommended price architecture

Diorin's live mangalsutra line (19 SKUs, all published 2026-09-12) is **₹799 single, compare-at ₹1,099**. Keep the ₹799 list price. Change the *basket*, not the *price*.

| Offer | Mechanic | AOV | ROAS at CPA ₹605 | Verdict |
|---|---|---|---|---|
| 1 mangalsutra ₹799 | as listed today | ₹799 | 1.32 | Loses money |
| 2 for ₹799 (brief's plan) | BOGO clone | ₹799 | 1.32 | **Loses money + loses price war** |
| **2 for ₹1,299** | Buy 2 & save ₹299 | **₹1,299** | **2.15** | **Clears gross breakeven** |
| **Mangalsutra + matching earrings ₹1,199** | Complete-the-look | ₹1,199 | 1.98 | At breakeven; best story |
| **₹1,499 free-shipping / free-gift threshold** | Cart rule | ₹1,499+ | 2.48 | **Hits the operating target** |

**Recommendation:** list price stays ₹799. Add a **₹1,499 free-shipping + free-gift threshold** as the primary AOV lever and a **2-for-₹1,299** bundle as the secondary. Per-piece that is ₹649.50 — still 1.86× Zeraki. That gap is only defensible if the creative shows why, which is exactly the §7 creative direction.

**[INFERRED — not verified]** Zeraki's own margin: plated brass from Surat at ₹399 list with BOGO implies COGS in the ₹40–80/piece band and gross margin well above Diorin's 50%. That is *why* they can live at ₹199/piece and Diorin cannot. **Diorin's 50% gross margin is the actual constraint** — `economics.md` lever #5 (sourcing review with Piyush) matters more to this fight than any creative decision.

### Honest limit on this recommendation

At 50% GM, AOV ₹1,299 and CPA ₹605: gross profit ₹650, minus shipping ~₹70, leaves ~₹−25 after CAC. **Bundling gets Diorin to gross-margin breakeven, not to profit.** True profit needs **CPA under ~₹450** or **gross margin above ~58%**. Both are open items. RTO % and contribution margin remain untracked (`economics.md`), so every number above is Meta-attributed gross.

---

## §6 Campaign structure for the new pixel

### The traffic → awareness → traffic → sales ladder has already been run, and it failed

You asked whether to warm the new pixel with traffic first. **Both Diorin accounts already tried it in the 10–16 Sep window. Here is what it produced:**

| Account | Objective | Spend | LPV | ATC | ATC/LPV | Purchases |
|---|---|---|---|---|---|---|
| Diorin | Traffic | $180.83 | 10,418 | 37 | **0.36%** | 1 |
| Rakhi | Traffic | $184.40 | 25,961 | 107 | **0.41%** | — |
| Rakhi | Traffic (copy) | $141.40 | 44,732 | 47 | **0.11%** | — |
| Rakhi | Traffic | $43.93 | 4,382 | 22 | **0.50%** | — |
| **Rakhi** | **Sales (`Nav sales`)** | **$84.92** | **586** | **206** | **35.2%** | **13 @ 1.79 ROAS** |

Site benchmark is **5.3% ATC/LPV** (`economics.md`). Traffic delivered **0.11%–0.50%** — 10× to 48× below baseline. **53.5% of the Rakhi account's spend went to Traffic + Awareness and returned approximately one purchase.**

**The cause was never a cold pixel.** It was inventory: traffic campaigns ran at **$0.08–$0.29 CPM** while the one campaign that converted ran at **$5.32 CPM** — a 66× gap. At ₹7 per thousand impressions you are buying Audience Network and off-platform inventory, not Indian jewellery buyers. **Zeraki, by contrast, runs zero Audience Network ads.**

There is also a mechanical reason the ladder cannot work: a Traffic campaign seeds `PageView`. Purchase optimisation does not learn from `PageView`. The warm-up warms nothing.

**And the one-step-back version failed too:** the Diorin `ADD TO CART` campaign spent $126.89, produced **1,239 add-to-carts and 0 purchases**. Optimising one step early finds a population that adds to cart and does not buy.

**Conclusion: do not run Traffic or Awareness. Do not optimise for Add to Cart. Go straight to Purchase — but only after the placement fix, because the placement fix is what the whole traffic experiment was actually missing.**

### Phase 0 — before any new spend (blocking)

1. **Exclude Audience Network and all off-platform placements, account-wide.** Manual placements: Facebook Feed, Instagram Feed, Instagram Reels, Instagram Stories, Facebook Reels. Nothing else.
2. **Adopt the CPM diagnostic:** any campaign delivering under **₹50 CPM** is on junk inventory. Kill or fix it. Working benchmark is ~₹470 ($5.32).
3. **Verify the new pixel end-to-end.** Events Manager → Test Events → one real purchase. Confirm `Purchase` fires with correct value and currency and deduplicates against CAPI. Purchase is firing; **value accuracy is unproven and every ROAS number depends on it.**
4. **Audit the conversion event on every active campaign.** Set all to Purchase. Pause the `ADD TO CART` campaign (`120249046741070576`) until the event is corrected.
5. **Consolidate.** Four campaigns on ₹40,700/week splits the signal four ways; none can learn.
6. **Fix the AOV lever first** (§5) — media changes alone cannot reach 2.0 at ₹950 AOV.

### Phase 1 — weeks 1–3: one campaign, one ad set, Purchase

```
DIO | Sales | Mangalsutra Prospecting | Sep26
├─ Objective:        Sales
├─ Conversion event: Purchase          ← not ATC, not IC
├─ Budget:           CBO ₹3,000/day
├─ Ad set:           ONE. Broad (Advantage+ audience or broad 18–45 F, India)
├─ Placements:       Manual — FB Feed, IG Feed, IG Reels, IG Stories, FB Reels
├─ Attribution:      7-day click / 1-day view
└─ Ads:              4–6 creatives, VIDEO-LED (see §7)
```

**Why one ad set:** learning phase needs ~50 purchases per ad set per week. At CPA ₹605 that is ₹30,250/week ≈ **₹4,320/day**. At ₹3,000/day you will reach roughly 35 purchases/week — partial learning, but the best available. **Every additional ad set divides that and guarantees permanent learning limbo.** This is why the current 4-campaign split cannot work at any budget Diorin has.

**Why broad, not interests:** the audience is not the problem — frequency was healthy (1.16–1.47) across every traffic campaign, meaning no saturation. Placement quality was the problem.

**Judge it on, in this order:** CPM (must be ₹150+), ATC/LPV (must clear 3%, target 5.3%), ATC→Purchase (Diorin's healthy band is 6–7%), then CPA. **Do not judge on ROAS before day 14.**

**Kill rule:** if CPM is still under ₹50 after 48h, placements did not save. If ATC/LPV is under 3% after 7 days at correct CPM, the creative is wrong, not the targeting.

### Phase 2 — after 50 purchases OR day 14, whichever first

Add **one** retargeting campaign, 15–20% of budget:

```
DIO | Retargeting | 7-30d | Sep26
├─ Objective:        Sales / Purchase
├─ Budget:           ₹600–800/day
└─ Audiences (one ad set, stacked):
   ├─ ATC + Initiate Checkout, 7 days
   ├─ Video viewers 75%, 30 days
   ├─ IG + FB engagers, 30 days
   └─ Exclude: purchasers 30 days
```

Cart abandonment is `economics.md` lever #1 — 5,608 ATCs produced 713 purchases in Q2. In the current window, 1,354 ATCs produced 6. **The retargeting pool is the single largest untapped asset in the account and it is currently unworked.**

### Phase 3 — only after ROAS ≥ 2.0 holds 7 straight days

- Scale **+20% every 3–4 days** on the winning ad set. Never double.
- **Frequency guard:** at 2.5+, stop raising budget. Duplicate the ad set against a fresh pool instead. (`New Sales Campaign ...079942490576` is already at **2.90** — do not raise its budget.)
- Only then open a second category ad set.

### What NOT to do

| Don't | Because |
|---|---|
| Run Traffic or Awareness campaigns | 0.11–0.50% ATC/LPV, ~1 purchase from 53.5% of an account's spend |
| Optimise for Add to Cart | 1,239 ATC → 0 purchases, proven in this account |
| Run 4 campaigns | Splits 50-conversion learning four ways |
| Build 20 ad sets for 20 creatives | 20 concepts ≠ 20 ad sets |
| Copy Zeraki's 5-page structure | Needs their throughput; Diorin has 2 accounts already misconfigured |
| Chase 3.0 ROAS | Needs CPA ₹317 at ₹950 AOV; best ever is ₹605. **Target 2.0.** |

---

## §7 What to copy from Zeraki, and what not to

### Copy

1. **Go video-first.** 86% of their live ads are video. The current Diorin plan is *20 static concepts*. That is bringing stills to a reels fight. Statics can stay as the DPA/retargeting layer; prospecting must be video.
2. **Land on the collection page, not the PDP.** Zero of their 245 ads land on a product page. A collection grid builds baskets — and basket size is exactly Diorin's blocker (§5). Use `?sort_by=best-selling`.
3. **Run creator content as ads.** 22% of their ads are whitelisted creator reels with the handle still in the copy. Cheapest route to video volume Diorin does not have to shoot.
4. **Two clean price points.** Removes decision friction at the grid. Diorin's 13 price points across 334 SKUs do the opposite.
5. **Prepaid discount as RTO defence.** `Get Extra ₹50 OFF on Prepaid Orders`. Diorin does not appear to run one — **verify and add.** RTO is untracked, so this is cheap insurance.
6. **Automated free-gift cart rule** (their `Free Ring - 1` SKU). Diorin needs the same app to run any threshold offer from §5.

### Do not copy

| Don't | Why |
|---|---|
| **BOGO** | Halves AOV. Diorin's problem is AOV. And you still lose the price war by 1.86×. |
| **Five pages** | Their velocity, not yours. Two misconfigured accounts is already the problem. |
| **`25 Lakh+` / `10 Lakh+`** | They contradict themselves in public. Diorin's honest small number is the better long-run asset. Vault rule: facts ship only after `verification-before-shipping`. |
| **Unreviewed AI captions** | Ad `1634553981718208` is live with `Here's a catchy festive + sales-focused caption for your Zeraki bangles reel:` still in the copy. |
| **Anti-tarnish / waterproof language** | Banned for Diorin (`§0` of the creative brief) and a red ocean regardless. |

### The gaps still open on 2026-09-21

1. **Mangalsutra bracelet** — Zeraki has exactly 2 SKUs (₹699, Jul + Sep). 122 active India ads in the category as of 2026-09-11. **Still unclaimed at Diorin's quality tier.**
2. **Hinglish is no longer an open gap** — they are running it now (`Jo biwi se kare pyar…`). Treat it as table stakes, not an edge.
3. **The locker idea** — zero of 2,034 mangalsutra ads named it on 2026-09-11 and nothing in today's 245-ad Zeraki pull names it either. **Still the strongest unclaimed positioning.**
4. **PDP-landing craft ads** — nobody in the sample sends paid traffic to a well-built product page. Contrarian, and worth one test ad set once Phase 1 is stable.

---

## §8 Methodology corrections

Two claims in `creative/briefs/mangalsutra-static-ad-plan-20.md` §1 are falsified by today's pull. Per vault hard rule #1, the fix goes to the method, not the output.

| Claim (2026-09-11) | Today's evidence | Root cause |
|---|---|---|
| "Every Zeraki hook is English" | 3 live Hinglish body hooks | The Ad Library **search API** returns `ad_creative_link_title` (headline) only. Headlines *are* all English. Bodies are not. |
| Creative implied static ("emoji-stacked offer slabs") | **210 of 245 = 86% VIDEO** | Same cause — the API's headline field looks like a static offer slab. The API does not return `displayFormat`. |

**Method fix, adopt going forward:** `ads_library_search` is a **discovery** tool — use it to find page IDs and estimate counts, never to characterise creative. Any claim about format, body copy, landing page, platform or CTA must come from a **`apify/facebook-ads-scraper` page-level pull** with `snapshot.displayFormat`, `snapshot.body.text`, `snapshot.linkUrl` and `publisherPlatform` projected. Pair it with an `onlyTotal: true` run for true active-ad counts — a normal run caps at `resultsLimit` per URL and undercounts badly (this pull returned 80 for a page that actually has 483).

---

## §9 Do this week, in order

1. **Exclude Audience Network account-wide** on both ad accounts. One setting; it is the highest-leverage change available.
2. **Audit and set every conversion event to Purchase.** Pause `ADD TO CART` `120249046741070576`.
3. **Test-fire the new pixel's Purchase event with one real order.** Confirm value + currency + CAPI dedup.
4. **Consolidate to one Sales campaign, one ad set, ₹3,000/day.**
5. **Install a free-gift / threshold cart rule** and set the **₹1,499 free-shipping threshold**. Kill the "2 for ₹799" plan.
6. **Commission 4–6 video creatives** (or whitelist creator reels) against the locker idea and the mangalsutra-bracelet gap.
7. **Do not raise budget on `New Sales Campaign ...079942490576`** — frequency is already 2.90.

---

## Sources

- **Meta Ad Library via `apify/facebook-ads-scraper`**, India, active-only, pulled **2026-09-21**. Run `ksaiaqMmEMPuaHkIR` (245 ads, full creative projection, 5 page IDs). Run `H2wkqaL9vD8F3nfxd` (`onlyTotal`, true active counts per page).
- **Meta Ad Library API** `ads_library_search`, search term `Zeraki`, IN, ACTIVE — 569 estimated results; used only to discover page ID `548382541699297` (`Zerakiofficial`).
- **zerakijewels.com** Shopify `products.json` — 614 products across 3 pages, plus 4 collection endpoints (mangalsutra 114, bangles 83, gold-chains 72, rings 185). Homepage fetched for offer/announcement/policy text.
- **www.diorin.com** Shopify `products.json` — 334 products, 19 mangalsutra SKUs at ₹799.
- Vault: `context/economics.md` · `ads-research/analysis/2026-09-16-diorin-account-newpixel-delivery.md` · `ads-research/analysis/2026-09-16-rakhi-account-navratri-delivery.md` · `creative/briefs/mangalsutra-static-ad-plan-20.md`

**Refresh before reuse.** Zeraki added 97 active ads and a whole new page in the 10 days between the last pull and this one. Anything here is stale within two weeks.

## Related

- [[2026-09-16-diorin-account-newpixel-delivery|Diorin New-Pixel Window Delivery]]
- [[2026-09-16-rakhi-account-navratri-delivery|Rakhi Navratri Delivery]]
- [[../context/economics|Unit Economics and Cash]]
- [[../creative/briefs/mangalsutra-static-ad-plan-20|Mangalsutra Creative Plan]] — §1 superseded by §1 above
