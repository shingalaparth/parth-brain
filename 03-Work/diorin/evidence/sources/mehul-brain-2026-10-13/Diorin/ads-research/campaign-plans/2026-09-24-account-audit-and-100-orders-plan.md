---
title: Diorin Account + Pixel Audit and the Path to 100 Orders/Day
type: paid-performance
updated: 2026-09-24
source: Live pulls 2026-09-24 — Meta Ads MCP (accounts 1296971795644150 USD, 25809647898640333 INR; datasets 1470380767995225, 1101141849025942; catalog 999720785713906) + Shopify MCP (diorin.com, ShopifyQL, last 120d)
status: plan — one external change made: Diorin 3.0 connected to catalog 999720785713906 (2026-09-24)
---

# Diorin — account audit and the path to 100 orders/day

> ROAS = Meta-attributed gross revenue. RTO % and contribution margin are still untracked.
> USD→INR at ~₹88 (indicative). Shopify orders are the source of truth for order counts.

## 1. What actually happened (Shopify orders vs Meta spend)

| Period | Account | Meta spend/week | Shopify orders/week | CPA | ROAS |
|---|---|---|---|---|---|
| Mar–May 2026 | Diorin INR `25809647898640333` | ~₹30–40k | ~30 | ₹1,000–1,280 | 1.04–1.36 |
| 8 Jun–19 Jul | DN4899C-Diorin `1296971795644150` | $1,480–2,710 | **156–245** | $9–12 | 1.04–1.35 |
| 27 Jul–6 Sep | DN | $11–256 | 1–38 | — | — |
| 7–20 Sep | DN (traffic/ATC objectives, new pixel) | $280–698 | 12–24 | $46–280 | 0.04–0.27 |
| 23–24 Sep | DN (mangalsutra only) | ~$5/day | **0** | — | — |

**Orders track Meta spend almost 1:1.** Week of 15 Jun: Meta 235 purchases, Shopify 245 orders. There is no organic base yet. Order referrer data in Shopify is blank (1,464 of 1,465 orders), so UTMs are not being captured.

The June–July volume (≈35 orders/day peak) was **bought at a loss**: ROAS 1.0–1.35 against gross-margin breakeven 2.0. Orders collapsed in August because spend was cut, not because the ads broke.

## 2. Pixel audit — the real reason the account restarted from zero

| Dataset | ID | Owner business | Status | History |
|---|---|---|---|---|
| **Diorin 2.0** | `1470380767995225` | Diorin.official `1381383726829507` | **Dead since 6 Sep 2026** | Every June–July winner optimised on it. Purchaser LAL 1%, ATC-90, WV30, purchase30 audiences are all built on it. |
| **Diorin 3.0** | `1101141849025942` | Kelly La Maison `105797182172173` | Live, created 8 Sep | ~40 real orders of history |
| KELLY DIORIN | `1621010105779167` | — | **Connected to the main catalog** | Neither live pixel |
| DIROIN / NEW DIORIN | `3417721508403034` / `1583465856050882` | — | Dead since Apr 2026 | Retire |

### Problems found

1. **Every winning campaign ran on Diorin 2.0.** S june-Cat-ADV, CC IMGES, S-7june-sales, AT TH Au Ads all had `promoted_object.pixel_id = 1470380767995225`. On 6 Sep the site stopped sending to 2.0 and started sending to 3.0. Every campaign since then optimised on a pixel with ~0 purchase history, and every old audience stopped refreshing.
2. **Each order sends Purchase 3 times to Diorin 3.0 (1 browser + 2 server). Ad reporting is NOT inflated.** Raw 28-day receipts: 118 Purchase (39 browser + 79 server) for 41 Shopify orders (10–22 Sep). Ads Manager credited 16 purchases in the same window and never more than Shopify on any day, with a per-purchase value of ~₹1,200. So Meta is deduplicating on `event_id` and reported ROAS is real. *(Corrected 2026-09-24: an earlier draft of this note wrongly said ROAS was inflated 3×.)* Remaining hygiene: two separate server senders exist. They are most likely the Shiprocket Fastrr checkout CAPI (`snippets/sr-checkout.liquid`, and host `fastrr-boost-ui.pickrr.com` appears on Purchase) and the Shopify Facebook & Instagram channel. GoKwik KwikPass residue (`kp_*` events) also still fires even though the theme's GoKwik snippets are commented out. Confirm the Purchase deduplication rate in Events Manager and remove any sender that isn't needed.
3. **The catalog was on the wrong pixel (FIXED 2026-09-24).** Catalog `999720785713906` was connected only to KELLY DIORIN `1621010105779167`; Diorin 3.0 is now connected too. Advantage+ catalog and retargeting ads, the structure behind every Diorin winner, cannot match products to 3.0 events.
4. **The checkout funnel leaks.** On 3.0 (28d): ATC 6,960 → InitiateCheckout 1,549 → ~40 real orders, so only ~2.6% of checkouts become orders. The ADD TO CART campaign inflated the ATC count, but IC→order is still far below a healthy Shopify/GoKwik rate. Test COD and prepaid on mobile end-to-end.
5. **The mangalsutra offer overcharges.** The checkout page charges ₹1,398 for 2 (verified 2026-09-24 09:25 IST). The ads promise 2 for ₹699. No discount rule exists.

### Pixel decision — recommendation: **stay on Diorin 3.0 and fix it. Do not switch the site back to 2.0.**

Reasons:
- 3.0 is live, Shopify-connected, has good match quality on checkout events (AddPaymentInfo EMQ 9.3), and sits in the same business as the catalog. 2.0 depends on Diorin.official sharing it with an agency-owned account (the Meetsocial/China reseller business `684085081667854`), and that access has already broken once.
- Most of 2.0's value is its **purchaser list**, not the pixel itself. Recover that list without the pixel: export all Shopify customers (~1,700+ buyers across Mar–Sep) → upload as a Customer List audience in the DN account → build a 1% LAL and use the list as a buyer exclusion. This costs about an hour instead of days of re-sharing and re-learning in the festive window.
- If a Diorin.official admin can re-share 2.0 to the DN ad account, use it **read-only**: old audiences for exclusions and retargeting. Keep 3.0 as the only pixel receiving events. Two pixels receiving events on one site adds more duplicate counting.
- Do not flip pixels again after this. Each flip restarts learning.

### Split-brain found (live page check, 2026-09-24)
Shopify's **Facebook & Instagram channel sends to KELLY DIORIN `1621010105779167`**, not Diorin 3.0. The channel's events carry the catalog-matching IDs (product group + variant IDs). In 28 days KELLY DIORIN received 66k ViewContent and 3.5k ATC but only 2 Purchase. Diorin 3.0 receives only a hard-coded PageView snippet in the live theme body plus the Shiprocket/GoKwik checkout events, including every Purchase. The result: browsing signals go to one pixel, purchases to another, and 3.0's catalog match rate is 0%.

**Fix, in this order:**
1. ✅ DONE 2026-09-24 (verified live): Shopify admin → Sales channels → Facebook & Instagram → Settings → Data sharing → switch the dataset to **Diorin 3.0**, data sharing level Maximum.
2. Remove the hard-coded Meta pixel block from the live theme: `layout/theme.liquid`, in `<head>`, from `<!-- Meta Pixel Code -->` to `<!-- End Meta Pixel Code -->`. It must be done manually because the API blocks writes to the live theme. Otherwise PageView counts double.
3. Check again 48h later: 3.0 match rate ≥ 80%, and Ads Manager purchases ≤ Shopify orders.

### Pixel fix checklist (before any scale spend)
- [ ] Events Manager → Diorin 3.0 → Purchase: confirm deduplication is working, and name the 2 server senders. Remove the GoKwik pixel/CAPI if KwikPass isn't used.
- [x] Connect catalog `999720785713906` to Diorin 3.0 — **done via API 2026-09-24** (`already_connected: false` → now lists Diorin 3.0 + KELLY DIORIN). Match rate starts at 0 because matching only counts after connection; recheck on 26 Sep, target ≥ 80%.
- [ ] Upload Shopify buyer list → LAL 1% + "All buyers" exclusion
- [ ] Add UTMs to every ad URL (`utm_source=meta&utm_campaign={{campaign.name}}&utm_content={{ad.name}}`)
- [ ] Retire DIROIN `3417721508403034` and NEW DIORIN `1583465856050882`

## 3. What sells — the category evidence (Shopify, last 120 days)

| Category | Orders | Net sales |
|---|---|---|
| Necklace | 729 | ₹6.58L |
| Bracelet | 468 | ₹5.40L |
| Earring | 200 | ₹1.82L |
| Ring | 140 | ₹1.21L |
| Mangalsutra | not in top 25 SKUs | new, no proof yet |

| Hero SKU | Orders 120d | Stock now | Role |
|---|---|---|---|
| The Empress Panther Duo-Chain Bracelet | **267** | 356 | Hero #1 — one SKU = 17% of all orders |
| Teddy Bear Necklace | 88 | 302 | Hero, gifting |
| Classic Solitaire Drop Necklace | 75 | **16** | Reorder before scaling |
| Carved Classic Hoops Earring | 59 | 34 | Reorder soon |
| Twin Charm Heart Necklace | 58 | 38 | |
| Pineapple Spark Necklace | 56 | **9** | Reorder or exclude from ads |
| H Charm Necklace | 50 | 32 | Initial/personal gift angle |
| Sun-Kissed Bird Statement Ring | 47 | 369 | Deep stock |
| Flower & Bird Earrings | 43 | 291 | Deep stock, "complete the look" |

**Mangalsutra is a new-category bet with zero sales proof. Necklaces and bracelets are proven.** Budget should follow the proof: mangalsutra ≤ 15% of spend until it shows real orders.

Best historical structures, all on Diorin 2.0: CC IMGES (static images, $6.21 CPA, 2.04 ROAS), S june-Cat-ADV (catalog Advantage+, $7.27, 1.56), AT TH Au Ads Cata (catalog, $7.22, 1.76), SI-Hoop ($7.11, 1.67). **Catalog and static images win. Traffic, ATC and Engagement objectives never produced a profitable week** (New Traffic Campaign: $389 → 1 purchase; ADD TO CART: $221 → 1; Engagement: $574 → 0).

## 4. The honest math on 100 orders/day

| | At historical CPA $10 | At breakeven CPA ₹550 (~$6.25) |
|---|---|---|
| Daily ad spend for 100 orders | $1,000 (₹88k) | $625 (₹55k) |
| Monthly ad spend | ₹26L | ₹16.5L |
| Monthly revenue (AOV ₹1,100) | ₹33L | ₹33L |
| Gross profit (50%) − ads | **−₹10L/month** | ~₹0 |

- Buying 100/day at the June CPA loses about ₹10L/month. That breaks the bootstrap rule in `context/kill-criteria.md`: ad losses must stay ≤ 50% of gross profit.
- **100/day needs both of these:** CPA ≤ ~$6.25 (only the catalog/static winners hit this), **and** AOV raised toward ₹1,400+. At ₹1,400 AOV, breakeven CPA rises to ₹700 (~$8), which the June account nearly achieved at scale.
- The stated budget of ₹4–8L/month buys about 40–50 orders/day at breakeven CPA. Going past that only makes sense once breakeven is proven, because the spend then funds itself.

**Realistic targets:** 15–20/day by mid-Oct → 40–60/day through Diwali/Bhai Dooj → 80–100/day in the Dec wedding + Christmas/New Year window, **only if** the gates below pass. 50/day × ₹1,100 ≈ ₹16.5L/month, which already clears the Jan 2027 checkpoint (≥ ₹12L/month).

## 5. Campaign plan — DN4899C-Diorin `1296971795644150`, pixel Diorin 3.0 (after fixes)

| # | Campaign | Products | Format | Share of budget |
|---|---|---|---|---|
| C1 | **Advantage+ Sales – Catalog Bestsellers** | Product set: top ~25 in-stock sellers (necklaces + bracelets + hoops/rings), exclude stock < 20 | Catalog (rebuild of S june-Cat-ADV) | 40% |
| C2 | **Hero Statics – Bracelet + Necklace** | Empress Panther, Teddy Bear, Twin Heart, H Charm, Solitaire | Static images + 1–2 UGC reels (rebuild of CC IMGES) | 25% |
| C3 | **Festive Gifting – "Gift for her"** | Gift-ready necklace + earring sets, gift wrap | Statics/reels, landing on a gifting collection | 15% (rises in Diwali/Bhai Dooj/Christmas weeks) |
| C4 | **Mangalsutra 2@699** (already live) | 19 mangalsutra SKUs | Video | ≤ 15%; **pause until checkout charges ₹699** |
| C5 | Retargeting – catalog DPA | VC/ATC 14d, exclude buyers | Catalog | 5–10% (needs catalog on 3.0) |

Rules:
- Purchase objective only. **No Traffic, ATC or Engagement campaigns.** All available evidence is against them.
- Women-only is optional. Winners used both broad Advantage+ audience (CC IMGES) and F24-44. Let C1/C2 run broad; keep placements to FB/IG feed, reels and stories. Exclude Audience Network: a CPC below ₹1 means junk inventory.
- Cross-check Meta purchases against **Shopify orders by UTM** weekly.
- Kill: an ad set with CPA > 2× target after spend of 2× target CPA → pause.
- Scale: CPA ≤ target for 3 straight days → +20% budget every 3 days.

### Phased budget

| Phase | Dates | Spend/day | Gate to move on |
|---|---|---|---|
| 0 — Fix | 25–30 Sep | ≤ $40 (C2 + C4 only after the offer fix) | Dedup verified, catalog on 3.0, buyer list uploaded, checkout test passes |
| 1 — Relaunch | 1–14 Oct | $100–150 | Real CPA ≤ $9 over 7 days |
| 2 — Festive | 15 Oct–10 Nov (Karva Chauth 29 Oct, Diwali 6–8 Nov, Bhai Dooj 10 Nov) | $300–450 | Real CPA ≤ $8 **and** AOV ≥ ₹1,200 |
| 3 — Year-end | 11 Nov–31 Dec (weddings, Christmas, New Year) | $600–1,000 | Blended CPA ≤ breakeven for AOV; reorder hero stock first |

## 6. Non-ad levers (required for 100/day, not optional)

1. **AOV:** "Complete the look" bundle (necklace + earrings), a free-gift-wrap threshold at ₹1,299, and pairing the Empress Panther bracelet with a necklace. Every ₹100 of AOV lowers breakeven ROAS.
2. **Checkout recovery:** 1,549 IC → ~40 orders means abandoned checkouts are the cheapest orders available. Turn on GoKwik/WhatsApp abandoned-checkout flows before scaling.
3. **Past buyers:** ~1,700+ customers from Mar–Sep. Send a WhatsApp/email Diwali and Bhai Dooj broadcast. Repeat rate today is 5–7%.
4. **Stock:** Reorder Classic Solitaire Drop (16), Pineapple Spark (9), Carved Hoops (34), Twin Heart (38) before Phase 2.
5. **Returns:** June returns were ₹64.8k on ₹8.19L gross (7.9%). Start tracking RTO before Phase 3.

## 7. Funnel-stage objectives — what each one actually bought (added 2026-09-24)

Question raised from the Chase course (TOF/MOF/BOF): should the account fund Awareness,
Traffic, Engagement, ATC, Messaging and Payment-type campaigns separately?

**The account has already run four of them.** Last 90 days, DN4899C-Diorin
`1296971795644150`, live pull 2026-09-24 (Meta-attributed):

| Objective / optimisation | Spend | Landing page views | ATC | Purchases | ROAS | CPA |
|---|---|---|---|---|---|---|
| **Sales → Purchase** (20 campaigns) | $7,168 | 58,020 | 5,417 | **725** | 1.25 | $9.89 |
| Sales → **Add to cart** (`ADD TO CART`) | $221 | 10,199 | 2,144 | **1** | 0.04 | $220.68 |
| **Traffic** (3 campaigns incl. LPV) | $570 | 37,283 | 80 | **1** | 0.02 | $570.40 |
| **Engagement** (`Chintan -M-1st June -Eng`) | $574 | 3,519 | 3 | **0** | 0.00 | — |

Non-purchase objectives: **$1,365 spent → 2 purchases.**

The decisive number is the same landing page reached by different optimisation:

- Purchase campaigns: 58,020 LPV → 5,417 ATC = **9.34%**
- Traffic campaigns: 37,283 LPV → 80 ATC = **0.21%**

Same site, same products, **44× worse intent**. Cheap CPM buys cheap people. The
Engagement campaign is the extreme case: 29.6M impressions and 14.2M reach at
$0.02 CPM produced 3 adds-to-cart. The `ADD TO CART` campaign is the mirror image —
asking Meta for carts got 2,144 carts and 1 order (0.05% ATC→purchase, against
13.4% on purchase campaigns). Meta delivers exactly the event requested, and no
downstream event follows for free.

This matches the kit's own rule in
[23-objectives-awareness-and-funnels](../../../00-Shared/Marketing-Expert-Kit/23-objectives-awareness-and-funnels.md):
TOF/MOF/BOF are journey labels, not mandatory campaigns, and at low budget you do
not fund every stage separately.

### Budget answer for 100 orders

| | Blended purchase-campaign CPA $9.89 | Winner cohort (ROAS ≥ 1.4) CPA $7.45 |
|---|---|---|
| Spend for 100 orders | $989 (₹87k) | $745 (₹65.5k) |
| Revenue at AOV $12.36 (₹1,088) | $1,236 | $1,162 |
| Gross profit at 50% margin | $618 | $581 |
| **Net vs ad spend** | **−$371 (−₹33k)** | **−$164 (−₹14k)** |

All of it goes to Sales/Purchase. ₹0 to Awareness, Traffic, Engagement, ATC,
Messaging, Conversation. Read as orders **per day**, the same table becomes
₹26L/month and −₹10L/month — see §4.

Breakeven CPA at AOV ₹1,088 and 50% gross margin is **$6.18 (₹544)**. Only
`CC IMGES` ($6.21, 2.04 ROAS) has ever reached it. **That gap — $7.45 vs $6.18 —
is what blocks scale, not the absence of a funnel.** Adding upper-funnel campaigns
does not close it; it spends against it.

### Verdict per ad type

| Type | Verdict | Why |
|---|---|---|
| Sales / Purchase | **Fund 100%** | Only objective that has produced orders |
| Advantage+ Catalog (DPA) | **Inside the sales budget** | 3 of 4 best CPAs were catalog; Meta's own recommendation |
| Retargeting (VC/ATC 14d, catalog) | **5–10%, after catalog is on 3.0** | 4,692 abandoned carts in 90d are real intent — this is the only journey stage the data supports funding |
| Traffic / LPV | **₹0** | $570 → 1 purchase |
| Engagement / Awareness / Reach | **₹0** | $574 → 0 purchases |
| ATC-optimised | **₹0** | $221 → 1 purchase |
| Messaging / Conversation | **₹0** | No staffed response capacity and no traceable chat sales process (kit §23 precondition) |
| Payment-type / Video views / Leads | **₹0** | Never run; no budget to buy a second unproven objective while CPA is above breakeven |

Chase's funnel architecture assumes an account already at or past breakeven with
budget to segment. Diorin is below breakeven at $7.45 vs $6.18. The sequence is:
fix CPA and AOV first (§4, §6), then segment.

### Meta's own account recommendations (Opportunity Score 48/100, 2026-09-24)

- **Maximize value of conversions** instead of maximize conversions — Meta estimates
  "7% higher ROAS". Applies account-wide and to 6 existing ad sets.
  [Apply](https://adsmanager.facebook.com/adsmanager/manage/accounts?act=1296971795644150&breakdown_regrouping=1&recommendation_hash_string=4c40c0fe41228edcf816702e47949286&recommendation_type=value_optimization_goal&is_mfr_model_shown_by_default=1&referral_source=marketing_api&nav_source=ads_mcp)
  Both are cheap and point the same way as §5 C1.
- **Advantage+ catalog ads** — "lower cost per action".
  [Apply](https://adsmanager.facebook.com/adsmanager/manage/accounts?act=1296971795644150&breakdown_regrouping=1&recommendation_hash_string=4cef892a8a876c45bfde78c533246aa6&recommendation_type=advantage_plus_catalog_ads_v2&is_mfr_model_shown_by_default=1&referral_source=marketing_api&nav_source=ads_mcp)

### Caveats on these numbers

- Meta-attributed revenue; blended MER in `context/economics.md` was 1.09 for Q2.
- The big June/July winners optimised on **dead pixel Diorin 2.0** (§2) — their
  attribution is not reproducible on 3.0 today.
- USD→INR ≈ 88 (indicative). Implied AOV $12.36 → ₹1,088 sits inside the
  ₹800–1,100 band in `context/economics.md`, and ATC→purchase 13.4% cross-checks
  against the Q2 baseline 713/5,608 = 12.7%.
- RTO % and contribution margin still untracked, so true breakeven CPA is **worse**
  than $6.18.

## 8. "The previous teams never retargeted" — tested against the account (added 2026-09-24)

Owner hypothesis: two marketing-team changes left the account with no funnel and no
retargeting, and that is the root cause. Live pull 2026-09-24, same account, last 90d.

**Retargeting was run, and it was the single biggest thing in the account.**

| Ad set | Campaign | Spend | Purchases | ROAS | CPA | Frequency |
|---|---|---|---|---|---|---|
| **RT** | S june-Cat-ADV | $1,664.59 | **229** | 1.56 | $7.27 | 3.24 |
| **RT** | Chintan 9 june-Cat-ADV | $1,256.97 | **157** | 1.44 | $8.01 | 2.97 |
| all | S -7june-sales | $2,344.53 | 198 | 1.16 | $11.84 | 2.82 |

**386 of 725 purchases (53%) came from the two ad sets named RT**, at the account's
second- and third-best CPAs. Retargeting was not missing — it was the volume engine.

**31 custom audiences already exist**, built April–September 2026 across both teams:
`ATC-90Purc`, `180 add to cart`, `last 10 day add to cart`, `purchase30`,
`180PURCHASE`, `WV30`, `VI 40`, `AWV90-P30`, `VV-180`, `All website visitors`
(28.9k–34.1k), engagement-180 (443k), plus 11 lookalikes seeded on
InitiateCheckout, AddToCart, Purchase and video views.

### So the hypothesis is wrong on the headline and right underneath it

Retargeting at its best in this account returned **ROAS 1.44–1.56 against a
gross-margin breakeven of 2.0**. It lost money more slowly than everything else.
Rebuilding the funnel cannot close a gap that the funnel's best layer never closed.

What the team changes **did** break, and this is real:

1. **Every one of those 31 audiences is seeded on Diorin 2.0**, dead since 6 Sep (§2).
   They stopped refreshing. The retargeting pools are frozen at their 6 Sep state and
   decaying by their own lookback windows. The `All website visitors` audience created
   15 Sep on 3.0 is the only fresh one.
2. **Pool size caps the budget.** 180-day ATC is ~3,600–4,200 people; most other
   audiences report at the 1,000 floor. RT ad sets were already running at
   **frequency 2.97–3.24**. That pool cannot absorb a large retargeting budget —
   it was being over-served at the spend it already had.
3. **No UTMs on ad URLs**, so 1,464 of 1,465 Shopify orders have a blank referrer (§1).
   Neither team left behind a way to reconcile Meta's claims against Shopify.
4. **No handover of the purchaser list.** ~1,700 Shopify buyers exist as a CSV export
   and were never uploaded as a Customer List audience, so the buyer exclusion and a
   pixel-independent 1% LAL were both lost when 2.0 died.

**Verdict: the handover failure was continuity of signal (pixel, audiences, UTMs,
buyer list), not absence of funnel strategy.** Fixing continuity is cheap and worth
doing now. Expecting it to produce breakeven is not supported by the account's own
retargeting results.

### Plan if we rebuild the funnel properly

Sequenced. Phase R0 is the handover repair; R1 is the funnel layer, sized to the pool.

| Step | Action | Cost | Why |
|---|---|---|---|
| R0.1 | Upload ~1,700 Shopify buyers as a Customer List audience | ₹0 | Pixel-independent. Restores the buyer exclusion and a 1% LAL that 2.0's death removed |
| R0.2 | Rebuild on Diorin 3.0: ATC-14d, ATC-30d, VC-30d, IC-14d, Visitors-30d, Purchasers-180 (exclusion) | ₹0 | 3.0 has ~40 orders of history; these pools need 2–3 weeks to fill before they can carry budget |
| R0.3 | UTMs on every ad URL (`utm_source=meta&utm_campaign={{campaign.name}}&utm_content={{ad.name}}`) | ₹0 | Without this we cannot audit any future team either |
| R0.4 | Retire the 2.0-seeded audiences once 3.0 equivalents fill | ₹0 | Stops spend against frozen pools |
| R1 | **C5 Retargeting — catalog DPA**, audience ATC-14d + VC-30d, exclude Purchasers-180 | **5–10% of budget, hard cap** | Pool is ~4k people. More budget buys frequency, not orders. Prior RT already ran at 3.2 |
| R2 | Everything else stays **Purchase objective** (§7) | — | No change |

**Budget discipline on R1:** cap frequency at ~2.5/week and stop raising budget when
frequency rises without CPA falling. The honest ceiling on this layer is roughly
`pool × conversion rate`, not a percentage of total spend.

**Expectation to set now:** best case, retargeting returns to ROAS ~1.5 on 5–10% of
spend. That improves blended ROAS by a few points. It does **not** reach breakeven 2.0.

The two levers that actually move breakeven stay unchanged from §4 and §6: **AOV
₹1,088 → ₹1,400+** (drops breakeven CPA from $6.18 to ~$8) and the **checkout leak**
(4,692 abandoned carts in 90d; 1,549 IC → ~40 orders on 3.0). Recovering carts is
cheaper than any ad, and the mangalsutra checkout still charges ₹1,398 for 2.

Order of work: R0 this week (free, and it protects against the next team change),
AOV + checkout fixes before Phase 2 spend, R1 only once 3.0 pools have filled.

## 9. Stage-by-stage: the funnel is real, separate campaigns per stage are not (added 2026-09-24)

Owner question: awareness → traffic → landing page → ATC → sales → retargeting.
Do we need to work on every stage?

**Yes on every stage. No on a campaign per stage.** One purchase campaign already
runs all six stages on one budget. Last 90d, purchase-optimised campaigns only:

| Stage | Volume | Step rate | Who fixes it | Leak? |
|---|---|---|---|---|
| Awareness (impressions) | 4,844,755 | — | Ads budget | No — 4.8M already delivered |
| Traffic (link clicks) | 74,180 | CTR 1.53% | Creative | No |
| Landing page (LPV) | 58,020 | **78%** of clicks | **Site speed** | ~16,000 lost before the page loads |
| Add to cart | 5,417 | **9.34%** of LPV | Product page, price, offer | Acceptable |
| **Purchase** | **725** | **13.4%** of ATC | **Checkout** | **4,692 lost — the hole** |

Every stage already happens inside the sales campaign. Meta bought 4.8M impressions
of awareness and 74k clicks of traffic **without an awareness or traffic campaign**,
because the purchase objective has to traverse the funnel to find buyers.

### Why a separate campaign per stage makes each stage worse

Paying Meta to optimise a middle metric makes it find people who do that one thing
and stop. Proven in this account (§7): traffic campaigns produced 37,283 LPV → 80 ATC
(0.21%) while purchase campaigns produced 58,020 LPV → 5,417 ATC (9.34%). Same site,
same products, **44× worse**. The `ADD TO CART` campaign is the same lesson one stage
down: 2,144 carts → 1 order.

### The arithmetic: fix the bottom before widening the top

Every rupee entering at the top inherits the bottom's conversion rate.

- Today: 100 LPV → 9.34 ATC → **1.25 orders** (ATC→purchase 13.4%)
- At a healthy 25% ATC→purchase: 100 LPV → 9.34 ATC → **2.34 orders**

**1.86× the orders on identical traffic and identical ad spend.** That multiplier
also applies to every rupee already being spent, which awareness spend does not.
Widening the top first means paying full CPM to push more people into the same leak.

### Stage work list — none of it is a new campaign

| Stage | Work | Owner | When |
|---|---|---|---|
| Landing page | Page speed: ~22% of clicks never reach LPV | Site | Before Phase 2 |
| Product page | Offer clarity — mangalsutra has 3 clashing mechanics live | Site | Now |
| Cart | BOGO badge is display-only Liquid; no discount exists | Site | Now |
| **Checkout** | **₹1,398 charged for a 2@₹699 ad. Test COD + prepaid on mobile end-to-end** | **Site** | **Now — blocks everything** |
| Abandoned cart | 4,692 carts in 90d with no recovery flow | WhatsApp/email | This week |
| AOV | ₹1,088 → ₹1,400+ via bundles, gift-wrap threshold | Merch | Before Phase 2 |
| Retargeting | §8 R0/R1 | Ads | R0 now, R1 after pools fill |
| Awareness / traffic | **No campaign.** Already delivered inside the sales campaign | — | — |

### When a standalone awareness campaign becomes worth funding

All three must hold, none do today:

1. Blended ROAS ≥ 2.0 sustained, so added reach compounds profit instead of loss.
2. Purchase campaigns saturated — frequency climbing while CPA rises at flat budget.
   Not the case: frequency 2.8–3.2 with budget cut, not capped.
3. A funded measurement plan — holdout or lift test — because awareness cannot be
   judged on attributed ROAS. Per kit
   [§23](../../../00-Shared/Marketing-Expert-Kit/23-objectives-awareness-and-funnels.md),
   an upper-funnel pilot needs a stated audience, spend ceiling, duration and
   closure rule before it starts. "Warm the pixel" is not a reason.

Until then the funnel gets worked on at the **site**, and the ads stay on Purchase.

## Open items
- Pair COGS for mangalsutra 2@699 (margin gate) — unverified.
- Who admins Diorin.official and whether 2.0 can be re-shared read-only.
- True contribution margin per order (shipping, COD fee, RTO).

Related: [[2026-09-16-account-fix-to-3-roas]] · [[context/economics|Unit Economics]] · [[context/kill-criteria|Kill Criteria]] · [[META-ADS-ACCOUNT-ROUTING]]
