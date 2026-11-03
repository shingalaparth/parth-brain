---
title: Diorin Brand Audit
type: analysis
brand: Diorin (diorin.com) — main brand, NOT Sanskruti
date: 2026-10-02
status: advisory — read-only audit, nothing was changed in Meta or Shopify
method: ecom-brand-audit skill (Ecom Brand Breakdown Vault, Store Audit Checklist)
meta_account: "1296971795644150 (DN4899C-Diorin, USD)"
store: "diorin-design.myshopify.com (diorin.com, INR)"
tags: [audit, diorin, brand-audit, unit-economics]
---

# Diorin brand audit — 2026-10-02

**Verdict in one line:** the ads buy a first order at about what the order is worth, so every ad rupee loses roughly half its value at 50% gross margin. This is a repair problem (economics, spend routing, checkout, proof), not a scaling problem. Do **not** run "spend more" before the Phase 4 gate in §5.

---

## 1 · Header

| Item | Value |
|---|---|
| Brand / account | Diorin main brand. Meta `1296971795644150` (`DN4899C-Diorin`, **USD**). Routing: `01-Diorin/META-ADS-ACCOUNT-ROUTING.md` (2026-09-21) |
| Store | `diorin-design.myshopify.com` = diorin.com, **INR**, plan Basic, IST. Confirmed with `get-shop-info` on 2026-10-02 after the owner reconnected it. It had been bound to the Sanskruti store earlier in the session; no Sanskruti number is in this file |
| Pixel / dataset | Diorin 3.0 `1101141849025942` (canonical per `ads-skills-context/diorin.md`) |
| FX | **₹88 / $1** (`ads-skills-context/diorin.md`, 2026-09-24). The 2026-10-01 daily check used ₹83. Headline INR conversions below show ₹88; where it matters the ₹83 figure is in brackets. Not re-verified live |
| Windows | Meta: lifetime (May–1 Oct), monthly May–Oct, `last_90d` (≈4 Jul–1 Oct), `last_30d` (≈2 Sep–1 Oct). Shopify: monthly Apr–Oct, 30d, 90d, 120d (≈4 Jun–2 Oct), 21 days of daily orders, latest 50 orders (15 Sep–2 Oct). Pixel: 7 days to 1 Oct. Site: mobile checks 2 Oct |
| Meta attribution | **Meta-attributed** purchases and ROAS, account-default attribution window (**not verified** which). Three different things, never one row: Meta-attributed ROAS · store-truth MER (store total sales ÷ ad spend) · GA4 Paid Social ROAS (**no data**) |
| Gross margin | ~50% (`context/economics.md`, founder interview July 2026, file dated 2026-08-03). Breakeven ROAS 2.0, operating target 2.5 (owner decision). True contribution breakeven is **unknown**: shipping, RTO, fees, SKU cost are not tracked |

**Files read, with dates.** `META-ADS-ACCOUNT-ROUTING.md` (2026-09-21) · `ads-skills-context/diorin.md` (2026-09-24), `incident-log.md` (rows to 2026-10-01), `experiment-log.md` (rows to 2026-10-01) · `Diorin/context/economics.md` (2026-08-03), `priorities.md` (2026-09-11), `audience.md` (2026-09-11) · `daily-checks/daily-check-2026-10-01.md` · `creative/2026-10-02-creative-lanes-roadmap.md` (2026-10-02, **not approved**) · `system/ad-rules.md` · `00-Shared/Ads-ROAS-Brain/01-Diagnosis.md` (2026-08-03, a dated reference draft; head only) · Marketing-Expert-Kit `00-start-here.md` (2026-09-22; start page only, scenario files 27/30 not opened) · Vault (all 2026-10-01): Store Audit Checklist, Funnel Break Points Diagnostic, Benchmarks and Numbers, Decision Trees, Landing Page Audit, Creative Audit, Niche – Accessories and Jewelry, Diorin Application Playbook (status `draft-assumptions`).

**`not verified` (and the score each blocks):**

| Not verified | Blocks |
|---|---|
| GA4 / GSC data (no connector this session) | G (attribution sanity); the Meta-vs-GA4 ROAS gap noted on 2026-08-03 cannot be re-checked |
| SKU cost, RTO %, shipping and fee cost | A8, E, the true-contribution line everywhere (only a 50%-GM proxy is shown) |
| Creative visuals (hook, proof, pacing) | The 12-item Creative Audit stack score (§Creative Audit Step 3). Only the 12-row diagnosis table was scored |
| Page speed (LCP/INP) | D load-speed item. Only HTML weight and TTFB were measured |
| Fastrr checkout pages, post-purchase flow | D checkout-bump and post-purchase-upsell items |
| Klaviyo / WhatsApp / SMS flows, popup behaviour | F items 1–3, 5, 7 |
| Marketplace sales (≈20% of revenue per `economics.md`, July 2026) | A10 depth, G1/G4 depth. Marketplaces are not in Shopify |
| Legacy Meta accounts `25809647898640333` (INR, "Diorin") and `1624386192156248` (read-only) | April–May store orders (₹2.18 L and ₹2.77 L) cannot be tied to ads |
| Shopify referrer source (blank on all 68 orders in 30d) | Any organic/direct split from the store side |

---

## 2 · Score table — **47 / 100** on verified items (floor 35 if every unverified item were 0)

Each item scored 0 missing / 1 partial / 2 strong. A section's score = earned ÷ max of the *verified* items × weight. `Cov.` = items verified. Items that do not apply are excluded, not zeroed.

| Section | Score / weight | Cov. | The number or observation that set it |
|---|---:|---:|---|
| **A** Market & product | **3.8 / 10** | 8/10 | 90d Meta cost per purchase **$12.46 = AOV $12.46**; breakeven CPA at 50% GM is ~$6.23 (A8 = 0). Returning-customer rate 7–7.4% in ad months (A4 = 0). 1-year plating warranty in writing + 5-day exchange (A7 = 2). Anti-tarnish claim has no proof and conflicts with `positioning.md` (A5 = 0) |
| **B** Research & strategy | **4.4 / 10** | 9/10 | No collected customer-voice corpus (roadmap §0; B1 = 0). Competitor teardown exists (Zeraki, 2026-09-21; B2 = 2). 5 angles, 4 avatars graded CTX/GAP (B3, B4 = 1). No quiz, no post-purchase survey (B8, B9 = 0). Vault + skills + experiment log (B10 = 2) |
| **C** Creative → sub-audit | **11.0 / 20** | 10/12 rows | Creative Audit diagnosis table 11 / 20 points. Hit rate **4.5%** (3 of 66 spending ads, ≥$50 at ROAS ≥2.0), all three from one static batch; winner not iterated (fatigue row = 0); learnings logged with stop rules (2); volume 40+ new creatives in ~10 days |
| **D** Funnel & landing → sub-audit | **10.0 / 20** | 33 of 66 pts | Landing Page Audit, mobile home + PDP, 2 Oct. Strong: price/offer in view, trust chips, free delivery + COD, gift option. Weak: 1 review on the PDP, no UGC strip, no FAQ, no comparison, no bundle builder. Advertorial section **excluded** (see §Translate) |
| **E** Offer & pricing | **5.7 / 10** | 7/10 (2 n/a) | Offers tried: 2@₹699, ₹799 hook, Flat ₹999, B1G1 (E4 = 2). Written warranty (E10 = 2). No price test on record (E9 = 0). AOV ₹1,022 (30d) vs ₹800–1,100 band (E7 = 1) |
| **F** Retention & email | **3.3 / 10** | 3/10 — **low confidence** | Returning customers 6.7–7.4% (Jun, Jul, Sep) vs vault "20–30% = good". LTV:CAC ≈ 1 at CPA ≈ AOV (F10 = 0). No quiz (0). 334 SKUs across 7 types (F9 = 2). Email/SMS flows not read |
| **G** Channels & measurement | **2.9 / 10** | 7/10 | No MER tracked until this audit; daily check says "no independent store number" (G6 = 0). Daily check ran 2026-10-01 after a gap since 2026-08-09 (G7 = 1). Pixel is healthy (see §Pixel) but no CRO tracker, no post-purchase attribution survey, order referrer blank (G9, G10 = 0) |
| **H** Team & process | **5.8 / 10** | 6/10 | Owner-run at 4 h/day; SOPs, checklists and skills exist (H8 = 2); experiments logged with review dates (H9 = 1); 53-day daily-check gap |
| **Total** | **46.9 → 47 / 100** | | Floor 35.4 if every unverified item were 0 |

**Band.** The checklist's bands are <40 *fix product-market fit, offer and a congruent funnel before spending more*; 40–60 *build research → hypothesis → tracker loop; one advertorial per angle; tiered offers*. The score straddles both (35–47). I am **not averaging** them. Reading: for *spend*, apply the <40 action (CPA is 2× breakeven, so no scaling); for *process*, apply the 40–60 action (research → hypothesis → tracker). The vault's "advertorial per angle" and "tiered offers" parts do not transfer as written (§Translate).

### Meta-attributed vs store truth — kept in separate rows

| Month | Meta spend (USD) | Meta purchases | Meta ROAS | Store orders | Store total sales (INR) | MER @₹88 (@₹83) | Meta ÷ store orders |
|---|---:|---:|---:|---:|---:|---:|---:|
| May | 652 | 11 | 0.23 | 156 | 2,77,290 | n/m (orders mostly legacy accounts) | 7% |
| Jun | 7,265 | 702 | 1.17 | 733 | 7,87,052 | **1.23** (1.31) | 96% |
| Jul | 5,922 | 552 | 1.16 | 612 | 7,01,483 | **1.35** (1.43) | 90% |
| Aug | 493 | 43 | 1.11 | 63 | 57,302 | **1.32** (1.40) | 68% |
| Sep | 1,257 | 32 | **0.30** | 62 | 57,067 | **0.52** (0.55) | 52% |

Lifetime May–1 Oct: ~$15,599 spend, ~$16,423 attributed value, **ROAS 1.05**. No month ever exceeded **1.17**. Meta spend by month sums to the lifetime figure within $6.

---

## 3 · Top 5 break points — ranked by money at stake

Routed through the Funnel Break Points Diagnostic's triage: traffic quality (CTR/CPM) is **fine and cheap** (CTR 1.3–3.5%, CPM $0.2–3); the leak is intent, on-site conversion and unit economics. Vault evidence is labelled **(a)** what a brand demonstrably does, **(b)** the author's estimate, **(c)** my inference.

### BP1 · Unit economics: cost per order ≈ order value → loses ~half of every ad rupee
- **Symptom.** 90d (4 Jul–1 Oct): $7,015 → 563 purchases, ROAS **1.00**, CPA **$12.46** = AOV **$12.46** (₹1,096). 30d ROAS **0.29**. Store-truth blended CPA (spend ÷ *all* store orders): Jun ₹872, Jul ₹852, Aug ₹689, Sep **₹1,784** vs breakeven CPA (50% of AOV) ₹557, ₹574, ₹553, ₹524 → **1.6×, 1.5×, 1.2×, 3.4×** over breakeven.
- **Money at stake (proxy, 50% GM, before shipping/RTO/fees).** Jun+Jul: net sales ₹14.28 L × 50% = ₹7.14 L vs ad spend ₹11.6 L → about **−₹4.5 L (−₹3.8 L at ₹83)**. Aug+Sep: ₹1.09 L × 50% = ₹0.54 L vs ₹1.54 L → about **−₹1.0 L (−₹0.9 L)**.
- **Likely cause.** One low-ticket item per order (AOV ₹1,022–1,137; mangalsutra AOV ₹625, 13 orders in 120d) bought on cold traffic. Mix matters: bracelet AOV **₹1,229** vs necklace **₹979** (120d). The only bucket above 2.0 was the CC IMGES static set ($304 → 49 purchases, CPA **$6.21**, ROAS 2.04).
- **Fix.** (1) Get SKU cost and RTO into `economics.md` first — a bundle at 50% GM does **not** raise contribution per order (2 units at ₹1,499 leaves the same ₹499 margin as 1 unit at ₹999; it only lifts ROAS). (2) Shift mix toward higher-AOV, proven demand (bracelets, the top seller). (3) Judge on store-truth CPA ≤ ~₹550 and MER ≥ 2.0, not on Meta ROAS alone.
- **Vault.** Diagnostic **#5** *CVR ok, AOV low / CAC > AOV* (and **#4** low CVR on cold traffic). Pattern [[Offer & Pricing Architecture]]. Brands [[Wild Deodorant]], [[Burga]], [[True Classic]]. **(a)** those brands use tiers/bundles; **(c)** at Diorin's margin the benefit is ROAS optics unless the second unit's cost is lower.

### BP2 · Spend routed to non-buying objectives and non-buying audiences
- **Symptom.** 30d (2 Sep–1 Oct): Traffic ($389 `New Traffic`, $67 mangalsutra LPV) + Add-to-cart (`ADD TO CART`, $221, **2,144 ATC → 1 purchase**) = **$678 = 54%** of spend → **2 purchases**. The remaining purchase-objective campaigns: $589, 30 purchases, ROAS **0.60**, CPA $19.6. 90d by gender: men **$1,813 (25.8% of spend)** → 58 purchases, ROAS **0.40**, CPA $31.3; women $5,196 → 502 purchases, ROAS **1.21**, CPA $10.4 (women 35–44 best at 1.44). Audience Network $172 → 2 purchases.
- **Money at stake.** ₹60 K (30d, Traffic/ATC) + ₹1.60 L spent on men for ₹0.64 L attributed value (90d).
- **Likely cause.** Objectives and audience settings that optimise for clicks/carts, and no gender exclusion. Placement is **not** the lever: ROAS is flat across IG Reels $3,253 (1.03), IG Feed (1.05), IG Stories (1.12), FB Reels (0.87), FB Feed (0.97).
- **Fix.** Purchase objective only; no Traffic/ATC/Engagement (already settled in `incident-log` #8). Test women-only (row T3). Consolidate the duplicate `New Sales Campaign` pair (daily check 2026-10-01 action 2).
- **Vault.** Diagnostic triage step 1 (traffic quality) + **#2** hit rate <5%. No vault row covers objective mis-routing; method is Kit 23/30 (**not opened** this session). Pattern [[Creative Testing & Learning Loop]]. Brands [[Pet Lab Co]], [[Olivita]]. **(c)**.

### BP3 · Checkout completion and COD leakage
- **Symptom.** Meta funnel 90d: LPV→ATC 6.0%, ATC→initiate-checkout 25%, **checkout→purchase 35.8%**. By month checkout→purchase: Jun 46%, Jul 44%, Aug 30%, **Sep 10%** (≈36% in Sep once Traffic/ATC campaigns are excluded). Store, latest 50 orders (15 Sep–2 Oct): **COD 62%**, prepaid 38%; **5 of 50 cancelled (10%), all COD = 16% of COD**; Fastrr RTO-prediction flags **9 of 31 COD orders high/very-high (29%)**. Sales reversals: 6.1% of gross (90d), 7.1% (120d), 9.6% (30d).
- **Money at stake.** Reversals ₹46.9 K (90d) already visible; **RTO % is not tracked**, so the true leak is unknown.
- **Likely cause.** COD friction and no RTO feedback loop; the 5% `PrepaidDiscount` exists (10 of the 19 prepaid orders used it) but is not shown on the PDP.
- **Fix.** Show the prepaid incentive above Add to Cart; start tracking RTO % and delivered COD value monthly; keep the confirmation-call tags (`confirmed_by_getgabs`) as the RTO data source.
- **Vault.** Diagnostic **#12** *ATC high, checkout drop*. Pattern [[CRO Tactics]]. Brands [[Cupshe]], [[Burga]]. **(a)** progress bar / trust / payment options; **(c)** prepaid nudge is my translation for India COD.

### BP4 · Demand is concentrated and the proven sellers are priced out or never advertised
- **Symptom.** 120d: The Empress Panther Duo-Chain Bracelet **269 orders, ₹3.02 L gross = 18.4%** of ₹16.40 L gross; top 20 products = **67.8%**. By type: necklace 42.8%, bracelet 35.4%, earring 10.7%, ring 8.0%, mangalsutra **0.8%**. The roadmap (2026-10-02, 90d) found the top seller in **zero** named creatives. Meanwhile **24 active products have ≤5 units**, 23 of them priced ₹1,499–4,499, including former top-20 sellers (Carved Classic Hoops 59 orders, now ₹3,499 / 2 units; Pineapple Spark 55 → ₹4,499 / 2; H Charm 50 → ₹2,999 / 2; Twin Glow Charm 38 → ₹2,499 / 1; Sparkling V-Line 40 → ₹2,999 / 3; Solitaire Pendant 40 → ₹1,499, Silver 5 / Gold 0). 12 of the 27 anklet SKUs are in that ≤5-unit list (11 at ₹3,999, 1 at ₹2,999); anklets sold 15 orders in 120d.
- **Likely cause.** Known pattern (`incident-log` #10, #13): high prices on low stock throttle sales instead of restocking, and ad sets are built from sales rank without stock checks. The home page hero is the mangalsutra pair offer, a type that sold 13 orders in 120d.
- **Fix.** Restock or retire the priced-out best sellers; advertise the top seller (roadmap lane L0); keep ≤5-unit variants out of product sets; decide who owns "what is in stock at ₹799–999".
- **Vault.** Diagnostic **#19** *winner dies / no iteration pipeline* and **#1** go horizontal, **(c)** as an inference from the table. Pattern [[Scaling Playbook]]. Brands [[Atoia Waterproof Jewelry]], [[Burga]] (collection drops). **(a)** both rotate collections/drops.

### BP5 · Social proof is thin, and some claims cannot be traced to data
- **Symptom.** The top seller has **~6–7 reviews against 269 orders in 120d (≈2.6%)**; the Twin Charm Heart PDP shows **1 review**. The same page says "Rated 4.58★ by 400+ verified buyers · 50,000+ orders delivered" and the cart page says "50,000+ happy customers". Store data: 1,441 orders in 120d, 1,794 Apr–Oct. The PDP shows the necklace at **₹799 struck from ₹2,999 ("SAVE 74%") under "Limited Time Offer"** on the 2 Oct mobile visit (one observation, not a repeat-visit test), and the home page title says **"Anti Tarnish Jewelry"** while `positioning.md` allows **no** anti-tarnish/longevity claim until the plating decision. One AI-upsell popup recommended the same necklace the shopper had just added, with **Silver at ₹1,999 vs Gold ₹799** (seen in the popup; not confirmed on the variant picker).
- **Money at stake.** Not measurable here. Policy exposure (misleading price/rating claims) is **flagged, not quantified**.
- **Likely cause.** Judge.me is installed (reviews widget and star ratings render) but review requests are not producing volume. **This contradicts the 2026-10-02 roadmap §0 ("no review app detected")**: that check read one product (`moonlight-halo-necklace-gold`, zero reviews); the app exists, the volume does not.
- **Fix.** Post-delivery review request with a photo prompt; replace numeric claims with figures that trace to Shopify/Judge.me; confirm the MRP and "limited time" wording with the owner before more ads send traffic to those pages.
- **Vault.** Diagnostic **#13** *PDP bounce* and **#8** skepticism. Pattern [[Social Proof & Trust]]. Brands [[Atoia Waterproof Jewelry]], [[Cupshe]]. **(a)** both lean on reviews and warranty; **(c)** the claim mismatch is from this audit's own page and store reads.

### Ethics / policy flags (flagged, not designed in)
1. Perpetual "limited time" and a ₹2,999 reference price on a ₹799 item.
2. "400+ verified buyers", "50,000+ orders", "4.58★" not traceable to the store or the PDP review count.
3. "Tarnish-resistant" / "Anti Tarnish" vs the owner decision still pending with Piyush.
4. The vault's Diorin playbook suggests "waterproof / tarnish-proof / hallmark" proof demos. Do **not** apply them until claims are verifiable (its own §6 says so).

---

## 4 · 30-day test backlog

**Gate: hit rate is 4.5% (3/66), so no volume.** Cap at **6 new ads in 30 days** until ≥10% of ≥20 spending ads clear ≥$50 at ROAS ≥2.0. Every row is hypothesis-led from evidence above. Not re-proposed (already live or settled): the 799 hook videos-vs-statics test (read days 4 and 7–8 only), mangalsutra ₹699 offer checks, GoKwik/KwikPass, buyer-list upload, Traffic/ATC objectives, carousel in Reels (incident 15).

**Test economics (restated for Diorin, not the vault's USD rules).** Breakeven CPA ≈ **₹500 ($5.7)** at ~₹1,000 order and 50% GM; operating-target CPA at ROAS 2.5 ≈ **₹400 ($4.5)**. "Meaningful spend per ad" = ~10× breakeven CPA ≈ **$50 (₹4.4 K)**, not the vault's $100–200. Store volume is ~2 orders/day (68 in 30d), so on-site A/B tests cannot reach the vault's ≥250 orders/variant; Decision Tree 7 for <$100 k/month says **big swings only**. Rows below are read on Meta purchases or store-level before/after, labelled directional.

| # | Hypothesis | Avatar | Angle | Concept | Hook | Page | Metric | Threshold (keep) | Kill threshold | Loss cap |
|---|---|---|---|---|---|---|---|---|---|---|
| T1 | Leading paid with the top-selling, higher-AOV bracelet beats the account's 1.0 ROAS (roadmap L0) | A1 trend self-decorator [CTX] | G1 breadth / statement | 1 static + 1 carousel, Purchase objective | price-led: "Duo-chain bracelet ₹999" (no numeric social-proof claim) | PDP (product-aware) | Meta CPA and ROAS; store orders for the SKU | ≥8 purchases at ≥$50 and CPA ≤$5.7; scale gate ROAS ≥2.5 | ≥$50 spent with ≤1 purchase | **$60 (₹5.3 K)** |
| T2 | The CC IMGES static result is reproducible, not a one-batch fluke | A4 symbol buyer [ADS] | G2 symbol / meaning | 3 new symbol statics (evil eye, hamsa, heart) in the winning "off" price-card format | price card + symbol | PDP | ROAS per ad | ≥2 of 3 reach ROAS ≥2.0 at ≥$50 each | each ad: ≥$50 spent with ROAS <1.0 | **$150 (₹13.2 K)** |
| T3 | Dropping men (spend 25.8%, ROAS 0.40, CPA $31) lifts blended ROAS with ≤20% volume loss | women 25–44 | — (audience test) | existing winning ad(s), women-only cell vs all-gender cell, equal budgets | existing | existing | 7-day CPA and ROAS per cell | women-only ROAS ≥1.3× the all-gender cell | women cell: ≥$50 spent with ≤1 purchase | **$70 (₹6.2 K)** (7 days × $10) |
| T4 | A stock-clean Advantage+ catalog (no ≤5-unit variants, no ghost items) still delivers the account's volume at ≤ historic catalog CPA ($7.43) | A1 | G1 breadth | catalog set, Purchase objective; no carousel in Reels | n/a | PDP | Meta CPA; Shopify orders | CPA ≤$6.5 over ≥$60 | ≥$60 spent with <3 purchases | **$120 (₹10.6 K)** |
| T5 | Showing the existing 5% prepaid incentive above Add to Cart lifts prepaid share and cuts COD cancellations | all | — | PDP badge + COD-fee line | n/a | PDP | prepaid share of orders; COD cancel rate (Shopify) | prepaid share 38% → ≥50% over 30d with orders/session not down >10% | orders/session down >25% for 7 days | **₹0 ad spend** (incentive already live) |
| T6 | Post-delivery review request with a photo prompt moves reviews-per-order from ≈2–3% to ≥8% | all | — | Judge.me request flow | n/a | PDP | reviews ÷ delivered orders (30d) | ≥8% | <3% after 14 days → revisit incentive | **₹3,000** incentive |

Total ad loss cap **$400 (₹35 K)** over 30 days. The live run-rate is about **$35/day ≈ ₹92 K/month**, which is **below `ad-rules.md`'s ₹4–8 L/month band and its ₹3 L escalation floor**. That is an owner decision on record (small learning tests), flagged here so it is a choice, not an oversight.

---

## 5 · 90-day roadmap — each item owns one break point

| When | Owns | Item | Done when |
|---|---|---|---|
| Days 0–7 | **BP2** | No new spend. Finish the 799 test reads (day 4, days 7–8). Fold the duplicate `New Sales Campaign` pair. Zero Traffic/ATC/Engagement | ≤3 live campaigns; $0 on non-purchase objectives |
| Days 0–21 | **BP1** (data layer) | Put SKU cost, RTO %, shipping and fee cost into `economics.md` (the "not tracked" list). Add store-truth MER and store-truth CPA to the daily check | contribution per order exists for the top 20 SKUs |
| Days 0–30 | **BP4** | Restock or retire the 8 priced-out ex-best-sellers; build a stock-clean product set; run T1 and T4 | stock-checked set live; T1/T4 read against thresholds |
| Days 7–42 | **BP5** | Review-request flow (T6); remove or substantiate the numeric claims and the perpetual-offer wording | claims trace to data; review rate measured |
| Days 21–56 | **BP3** | T5 prepaid nudge; monthly RTO % and cancel rate | RTO % in `economics.md` for 2 consecutive months |
| Days 35–70 | **BP1** (mix and price) | Lead with higher-AOV types; run T2, T3; judge on store-truth CPA and MER | store-truth CPA ≤ ~₹550 on ≥$300 spend |
| Days 70–90 | **Gate** | If MER ≥2.0 and store-truth CPA ≤ breakeven for ≥14 days: run `ecom-profit-engine` **before** any spend increase. If not: stay in repair; revisit retention (F) and a second channel | decision recorded in the experiment log |

Hand-off: `d2c-ads-plan` takes one break point at a time (start with T1 or T4); `d2c-ads-launch` builds from that plan; this skill changed nothing in Meta or Shopify.

---

## 6 · What this audit could not see (and what would close each gap)

| Gap | Closes with |
|---|---|
| True contribution margin (SKU cost, RTO %, shipping, fees) | SKU cost sheet + Shiprocket/Fastrr RTO export (BP1 data layer) |
| GA4 Paid Social ROAS vs Meta (2026-08-03 diagnosis saw a ~25% gap) | GA4 connector or export |
| Creative stack quality (hook, proof, pacing) | Ad previews per top ad; ad-comment export (roadmap §2) |
| Page speed | PageSpeed / CrUX run on home and 2 PDPs |
| Fastrr checkout, post-purchase flow, cart drawer / free-shipping bar | Walk through checkout with a test order (not done: it would create a live order) |
| Email / WhatsApp / SMS flows and popup | Klaviyo (a script is present; flows not read) and a popup test session |
| Marketplace share and Nykaa / Trustpilot presence | Marketplace sales export |
| April–May orders and the two legacy Meta accounts | Account-level pull, kept separate from this account |
| Meta attribution window and view-through share | Ads Manager column settings |
| Judge.me review counts per SKU | Judge.me export |
| Vault and brand figures | All vault brand revenue/ad-count figures are directional snapshots (author's estimates from SimilarWeb / ad libraries); none was used as a pass/fail |

---

## Translate before you prescribe (vault vs Diorin)

- Vault ~$60 minimum AOV (US) vs Diorin ₹1,022–1,137 ≈ $12–13. The vault's whole bundle/AOV logic assumes 4–5× the order value. Diorin ad math follows `economics.md` (2.0 / 2.5), **never** the vault's numbers.
- Vault $100–200 minimum test spend and $100–200/day CBO per product → restated to ≈$50 per ad and ≤$50/day total live (§4). Vault "hundreds of ads a month" does not apply at 4.5% hit rate.
- **Advertorial section of the Landing Page Audit excluded.** Decision Tree 1 sends a visual/impulse product to Collections/PDP + offer, so "advertorial per angle" would be a wrong prescription here. Decision Tree 4 still holds: no unaware statics straight to a PDP (all current Diorin ads are bottom-funnel, so the rule is met).
- Vault "mystery popup + SMS", "tarnish-proof proof demo", "B2G1" come from Atoia (a US jewelry brand). **(a)** Atoia does these; **(c)** at 50% GM a B2G1 only helps if the free unit's cost is covered. The proof-demo idea is blocked by the claims decision.
- Disagreements shown, not averaged: (1) `context/economics.md` "monthly revenue ~₹7 L" (July) vs store truth **₹57 K in each of Aug and Sep** (₹7.0–7.9 L in Jun–Jul); revenue fell with spend (Meta spend −92% Jul→Aug). Its "Q2 purchases 713 / $7,917 / 1.09" equals this account's May+Jun exactly. (2) Roadmap "no review app" vs Judge.me present (BP5). (3) FX ₹83 vs ₹88. (4) The 2026-10-01 daily check said blended ROAS was unknown; it is now **0.52 (Sep, MER)**. (5) `products.md` "lead with necklaces" vs bracelet top seller (the roadmap already flags this).

---

## Pixel and measurement (G, supporting evidence)

- Pixel 3.0, 7 days to 1 Oct: Purchase events server **36** + browser **17**; pattern 2 server + 1 browser per order (deduplicates, per memory note). ~17 orders against **19** Shopify orders for 25 Sep–2 Oct IST (2–3 of those are cancelled COD) → reconciles.
- Event match quality: Purchase / cod_purchase / prepaid_purchase **9.3**, AddPaymentInfo 9.2, InitiateCheckout 7.7, ViewContent 6.4, PageView 6.3, **AddToCart 6.1** (no email or phone). Meta's top recommendation: send the Login ID on Purchase (+5 points); opportunity score **89**.
- Shopify `conversion_rate` and `sessions_that_completed_checkout` read ~0 because Fastrr/GoKwik checkout bypasses native events. Not quoted. Orders ÷ sessions (derived): Jun 1.04%, Jul 1.12%, Aug 0.32%, Sep **0.13%**; 97.7% of 30d sessions are mobile.

---

## Reconciliation (verification-before-shipping)

| Check | Result |
|---|---|
| Meta monthly spend May–Oct vs lifetime | $15,599 vs ~$15,593 (daily check) — within $6 |
| Campaign list spend (90d) vs account | $6,926 of $7,015 (98.7%); ~$89 in older campaigns not listed |
| Placement spend sum (90d) | $7,015.26 = account |
| Age/gender purchases (90d) | 502 women + 58 men + 3 unknown = 563 = account |
| 30d: Traffic/ATC + Purchase-objective spend | $677.58 + $589.42 = $1,267 = account 30d |
| Shopify monthly orders Jun–Oct vs 120d | 1,476 vs 1,441 (window starts ~4 Jun, 35 earlier-June orders) |
| Pixel vs store orders | ~17 vs 19 (see above) |

Order counts as Shopify reports them (cancellations show in sales reversals). No credentials, tokens or customer personal data are in this note; order references were not copied.
