---
title: DIO | Traffic | Mangalsutra | LPV | Sep26 — Column-by-Column Report
type: performance-report
owner: Mehul Kalathiya
updated: 2026-09-22
campaign_id: "120249221813540576"
adset_id: "120249221816520576"
ad_account: "1296971795644150"
graded_against: "[[20-meta-columns-reference]]"
status: live-data-verified
---

# DIO | Traffic | Mangalsutra | LPV | Sep26 — every column, graded

Every column in the V1 preset from `00-Shared/Marketing-Expert-Kit/20-meta-columns-reference.md`,
pulled live from the Meta Ads API on 2026-09-22, with each column's ideal condition and this
campaign's verdict against it.

## Read-window rules applied

| Rule (source §) | How it was applied here |
|---|---|
| §7 — never diagnose an open day | **2026-09-21 is the only closed day.** It carries the verdict. 2026-09-22 is shown but is partial and directional only. |
| §9.10 — currency mismatch | Ad account bills **USD**; store sells **INR**. All ad figures below are USD as Meta reports them. No FX conversion is applied, so no INR ad figure is quoted. |
| §9.3 — segment before averaging | This is a single-objective campaign, so its averages are clean. Do not blend them with the account's Sales campaigns. |
| §5 — reconcile against the store | Not possible: this campaign produced zero purchases, so there is nothing to reconcile. |

**Verified facts:** campaign ID `120249221813540576`, ad set `120249221816520576`
(`DIO | TR | Mangalsutra | Broad F25-45 IN | Feed+Reels only`), launched
**2026-09-21 17:58 IST**, objective `OUTCOME_TRAFFIC`, optimising `LANDING_PAGE_VIEWS`,
CBO daily budget **$30.00**, `effective_status` ACTIVE, delivery `active`. Three video ads,
all ACTIVE. Destination `diorin.com/collections/mangalsutra?sort_by=best-selling`, CTA SHOP_NOW.

---

## The one-line verdict

**The campaign is buying traffic efficiently and that traffic is worth nothing.**
1,184 landing page views at $0.02 each produced **0 content views, 0 adds to cart, 0 checkouts,
0 purchases**. Not a tracking gap — the pixel is healthy and the same site recorded 831 ViewContent
and 162 AddToCart from other sources in the same two days. The stall is real.

---

## Group A — Delivery and the cost base

### Delivery / effective_status
- **Counts** What is actually happening, including inherited pauses (§2). Read `effective_status`, never `status`.
- **Ideal** ACTIVE with no substatus warnings.
- **This campaign** `effective_status` ACTIVE, `delivery.status` active, substatuses `["active"]`. No learning-limited or rejection flag.
- **Verdict** ✅ **Clean.** Delivery is not the problem.

### Impressions
- **Counts** Times the ad was on a screen. Nothing more (§2).
- **Ideal** No target — it is only the denominator for CTR and CPM.
- **This campaign** 54,311 (Sep 21) · 42,825 (Sep 22 partial) · **97,136 lifetime**.
- **Verdict** ➖ **Neutral by definition.** Flagged only because §2's LIVE case showed 76% of impressions sitting in Traffic campaigns worth 0.34% of purchases. This campaign is that exact shape.

### Reach
- **Counts** Unique accounts that saw the ad at least once.
- **Ideal** The honest audience-size number; feeds frequency.
- **This campaign** 53,872 (Sep 21) · **92,555 lifetime**.
- **Verdict** ✅ Pool is still opening up — reach grew almost 1:1 with impressions.

### Frequency
- **Counts** `impressions ÷ reach` — average times each account saw the ad.
- **Ideal** 1–2 healthy prospecting · 2–3 watch · 3–4 saturating · 4–6 spamming.
- **This campaign** **1.008** (Sep 21) → **1.049** lifetime.
- **Verdict** ✅ **Best column in the report.** Near-perfect 1.0. Almost every impression hit a new person. The audience pool is nowhere near exhausted. **Frequency is not the constraint and raising budget will not break it.**

### Amount spent
- **Counts** What was actually paid, in the ad account's currency.
- **Ideal** Should approach the budget cap if delivery is healthy.
- **This campaign** $14.37 (Sep 21) · $11.99 (Sep 22 partial) · **$26.36 lifetime**.
- **Verdict** ⚠️ **Underspending.** Sep 21 used **47.9%** of the $30 daily budget — though the campaign only went live at 17:58 IST, so that day was ~6 hours, not 24. Not yet a real signal; check again after one full calendar day.

### Budget
- **Counts** The cap you set. A number at campaign level = CBO; "using ad set budget" = ABO (§2).
- **Ideal** Structure should be deliberate, and a winner must not be starved on a low line.
- **This campaign** `daily_budget` **$30.00 at campaign level → this is CBO.** Single ad set, so CBO gives Meta no allocation choice between ad sets — only between the three ads.
- **Verdict** ➖ **Structurally fine but doing nothing.** CBO with one ad set is CBO in name only.

### CPM
- **Counts** Cost per 1,000 impressions. **Meta's opinion of your ad, expressed as a price** (§2).
- **Ideal** Never judged alone. §2's LIVE finding *inverts* the usual instinct: on Sanskruti the $0.02–$0.12 CPM band returned 0.00–0.32× ROAS, while the $4.50–$9.92 band returned 5.5–6.9×.
- **This campaign** **$0.26** (Sep 21) · $0.27 lifetime · CPP $0.28.
- **Verdict** 🔴 **Bad news disguised as good news.** $0.27 sits in the exact band that §2 recorded as the account's *worst-returning* inventory. This is not clever buying — it is the cheapest, lowest-intent impressions on the platform. §9.7 names this trap by name: *"Cheap CPM and cheap CPC are not wins."* The zero-conversion outcome below is the confirmation.

### CPP (cost per 1,000 people reached)
- **Counts** Like CPM, but the denominator is unique people.
- **Ideal** When CPP runs far above CPM you are paying for repeat exposure.
- **This campaign** CPP **$0.28** vs CPM **$0.27** — a 1.04 ratio.
- **Verdict** ✅ Essentially no repeat-exposure waste. Consistent with frequency 1.05.

---

## Group B — Engagement and traffic

### Clicks (all) and CTR (all)
- **Counts** *Any* click on the ad unit — photo expands, video opens, comments, reactions, carousel swipes, profile clicks (§3). The plainest read of "how good is your ad."
- **Ideal** PRIOR 6–9% strong, 2.5% poor. LIVE Diorin-family Sales campaigns ran 3.0–8.4%.
- **This campaign** 1,393 clicks / **2.56% CTR** (Sep 21) · 2,585 / **2.66%** lifetime.
- **Verdict** ⚠️ **Below par.** 2.56% sits at the PRIOR's "poor" line and under the 3.0–8.4% band the account's own Sales campaigns achieved. The creative stops some scrolls, not many.

### Link clicks and CTR (link)
- **Counts** Clicks on links leading to the advertiser's destination. *Did attention convert to intent?*
- **Ideal** PRIOR link CTR 2–3%.
- **This campaign** 1,098 / **2.02%** (Sep 21) · 2,040 / **2.10%** lifetime.
- **Verdict** ✅ **In band**, at the bottom of it.

### The gap between them — link CTR ÷ CTR (all)
- **Ideal** PRIOR ~50%. LIVE Static family reached 85–90%, called "the strongest single signal that those creatives were genuinely working."
- **This campaign** **78.8%** (Sep 21), 78.9% lifetime.
- **Verdict** ✅ **Strong — and the single most encouraging number here.** Of everyone who touched the ad, 79% went for the link rather than staying on Facebook to react or comment. The ad is *not* the "engagement without intent" failure pattern. Whatever is broken is downstream of the ad.

### Outbound clicks and outbound CTR
- **Counts** Clicks that leave Meta entirely — the truer traffic number for website e-commerce (§3).
- **Ideal** Should track link clicks closely; divergence means some "traffic" never left Meta.
- **This campaign** Outbound **2,040** = link clicks **2,040** at campaign level (1.000 ratio). *(The ad set row reports 2,052 outbound vs 2,040 link — a 12-click, 0.6% reporting artefact, immaterial.)*
- **Verdict** ✅ **Perfect.** Every link click left Meta. No Instant Experience or Shop leakage.

### Unique link clicks
- **Counts** Deduplicated by person.
- **Ideal** `link_click ÷ unique_link_click` above ~1.3 on prospecting is suspicious.
- **This campaign** 2,040 / 2,034 = **1.003**.
- **Verdict** ✅ **Excellent.** Essentially zero repeat-click inflation. The 2,040 clicks are 2,034 real distinct people.

### Cost per click / cost per link click
- **Counts** Spend ÷ clicks, spend ÷ link clicks.
- **Ideal** §3 is explicit: **read as a diagnostic, never as a goal.** LIVE, the cheapest-CPC campaigns were the worst performers.
- **This campaign** CPC **$0.0102** · cost per link click **$0.0129** · cost per outbound click $0.01.
- **Verdict** 🔴 **A red flag, not a win.** At ~1¢ a click this campaign would look like a triumph on any traffic-buying scorecard. §3's LIVE data says the $0.00–$0.01 CPC band on this account family returned **ROAS 0.02–0.32**, while the $0.06–$0.10 band returned 5.5–6.9×. Cheap clicks bought cheap people — and here they bought zero buyers.

### Social engagement columns
- **Counts** Social proof, not performance. High saves on a product ad = genuine buying intent.
- **Ideal** No threshold; read alongside link CTR.
- **This campaign** post_engagement **29,561** · reactions **179** · comments **17** · saves **22**.
- **Verdict** ⚠️ **Thin.** 22 saves and 17 comments from 97,136 impressions (0.023% save rate). For a festive jewellery offer this is almost no organic pull. Note §3's tip: run future ads off an **existing post ID** so proof compounds instead of resetting each launch.

### Shop clicks
- **This campaign** Zero (conversion location is website-only).
- **Verdict** ✅ Clean — matches the §17 spec requirement of Website-only.

---

## Group C — Video columns

> ⚠️ `video_continuous_2_sec_watched_actions` returned **null** for this campaign, so the guide's
> exact hook-rate formula (3-sec plays ÷ impressions) cannot be computed. `video_play_actions` is
> autoplay-inflated (84,482 plays against 97,136 impressions = 87%, which measures autoplay, not
> attention). **p25 ÷ impressions is used as the hook proxy below** and is stated as a proxy, not
> the guide's metric.

| Column | Sep 21 | Lifetime |
|---|---|---|
| Video plays | 48,050 | 84,482 |
| ThruPlays | 2,015 | 3,475 |
| Watched 25% | 6,629 | 11,802 |
| Watched 50% | 2,744 | 4,881 |
| Watched 75% | 1,559 | 2,743 |
| Watched 95% | 1,094 | 1,927 |
| Watched 100% | 930 | 1,645 |
| Avg watch time | 3 sec | 3 sec |
| Cost per ThruPlay | $0.01 | $0.01 |

### Hook rate (proxy: p25 ÷ impressions)
- **Ideal** PRIOR ≥25% acceptable, ≥35% strong.
- **This campaign** **12.2%** (Sep 21), 12.1% lifetime.
- **Verdict** 🔴 **Roughly half the acceptable floor.** 86% of people who started the video were gone before the 25% mark. Average watch time of **3 seconds** confirms it independently.

### Hold rate (ThruPlays ÷ p25)
- **Ideal** PRIOR ≥25%.
- **This campaign** **30.4%** (Sep 21), 29.4% lifetime.
- **Verdict** ✅ **Passes.** Once someone reaches 25%, the body of the video holds them.

### Retention curve
```
plays 84,482 → p25 14.0% → p50 41.4% → p75 56.2% → p95 70.3% → p100 85.4%
```
- **Verdict** 🔴 **One cliff, and it is at the very front.** The drop from play to 25% is catastrophic; every stage after that is healthy and improving. Per §4: *"If hook rate is fine and hold rate collapses, do not change the thumbnail."* Here it is the exact inverse — **the opening 2–3 seconds are the problem, the script is not.** Do not rewrite the videos. Re-cut the first 3 seconds and the thumbnail.

---

## Group D — The on-site funnel

### Landing page views
- **Counts** The person clicked **and the page finished loading** (§5).
- **Ideal** LIVE 83.5% of outbound clicks. §5 rule: *"There is no point analysing your product page until this gap is clean."*
- **This campaign** 586 LPV / 1,098 outbound = **53.4%** (Sep 21). Lifetime 1,184 / 2,040 = **58.0%**. Cost per LPV $0.02.
- **Verdict** 🔴 **Failing badly.** **46.6% of people who clicked never arrived.** Against the 83.5% LIVE benchmark this campaign is losing roughly 30 percentage points of paid traffic between the click and the page.
- **Cause narrowed:** page speed is **ruled out** as the primary cause — `diorin.com/collections/mangalsutra?sort_by=best-selling` returns HTTP 200 with **TTFB 96 ms, full response 0.55 s**. But the page ships **1.0 MB of HTML** with 48 product cards, which is heavy for an Indian mobile connection, and LPV only fires when the page *finishes* loading. Remaining suspects in order: accidental clicks from Reels/feed autoplay (consistent with the weak 12% hook — people tap to dismiss, not to visit), then mobile render weight.

### Content views
- **Counts** Fires on a **product page**. **Does not fire on a homepage or collection page** (§5).
- **Ideal** The denominator for add-to-cart rate.
- **This campaign** **0.**
- **Verdict** 🔴 **The finding of this report.** The ads land on a *collection* page, so zero-on-arrival is expected by design. But **1,184 people arrived on a grid of 48 mangalsutras and not one clicked into a product.** That is not a tracking artefact:
  - Account level over the same call returns `omni_view_content` **194,958** and `omni_add_to_cart` **12,202** — the field works.
  - Pixel **Diorin 3.0** (`1101141849025942`) is active, `first_party_cookie_enabled`, last browser fire 2026-09-21 21:11, last server fire 21:14.
  - EMQ: Purchase / cod_purchase / prepaid_purchase / AddPaymentInfo **9.3**, InitiateCheckout **7.2**, PageView / ViewContent / AddToCart **6.1**. ViewContent uploads **real_time**.
  - Site-wide on Sep 21–22 the pixel recorded **PageView 8,263 · ViewContent 831 · AddToCart 162 · InitiateCheckout 68 · Purchase 15** — from other sources.
  
  **The site converts. This campaign's traffic does not.**

### Adds to cart
- **Ideal** ≥10% of content views (§5, the most-used threshold in the method).
- **This campaign** **0.** Rate is undefined — there is no denominator.
- **Verdict** 🔴 **Zero.** Cannot be graded against the 10% threshold because stage 6 was never reached.

### Checkouts initiated
- **Ideal** Drop from ATC no worse than 50%. §5 warns this is an *intent* count with an external checkout.
- **This campaign** **0.**
- **Verdict** 🔴 Not reached.

### Purchases
- **Ideal** The verdict metric. LIVE CPA $1.74 (₹144).
- **This campaign** **0** purchases, `cost_per_omni_purchase` null.
- **Verdict** 🔴 **Zero on $26.36.**

### The optimisation trap (§5)
> *"Never optimise your campaign for add-to-cart or view-content as a shortcut to purchases. Meta delivers exactly what you ask for."*

This campaign asks for **LANDING_PAGE_VIEWS** — one rung below even the events §5 warns against. **Meta delivered exactly that: 1,184 landing page views, at a very good price, from people with no intent to buy.** The column set is not describing a broken campaign. It is describing a campaign that is succeeding perfectly at the wrong objective.

---

## Group E — Money columns

| Column | Ideal | This campaign | Verdict |
|---|---|---|---|
| Purchase conversion value | The client-reporting number | **null** | 🔴 Zero revenue |
| Purchase ROAS | Breakeven 2.0, floor 2.5 (`context/economics.md`) | **null / 0.00** | 🔴 Below breakeven by definition |
| AOV (`value ÷ purchases`) | Computed, no native column | **undefined** | ➖ No denominator |
| Results | Objective-defined | **1,184 Landing page views** | ✅ Delivered |
| Cost per result | Not comparable across objectives (§6) | **$0.02 / LPV** | ⚠️ Excellent number, meaningless outcome |

**§6's framing applies exactly:** *"ROAS is an output, not a diagnosis."* There is no ROAS to
diagnose here, so the read has to come from the stage rates above — which is what §12's ladder
is for.

---

## Group F — Attribution and tracking health

| Check | Status |
|---|---|
| Event family used | `omni_*` throughout — deduplicated totals, per §7. No mixing. |
| Pixel in use | **Diorin 3.0** `1101141849025942`, active, first-party cookie enabled |
| Last fired | Browser 2026-09-21 21:11 · Server 21:14 — both current |
| EMQ (purchase family) | **9.3** — strong |
| EMQ (PageView / ViewContent / AddToCart) | **6.1** — adequate; these carry only ip/user_agent/fbp/fbc, no hashed PII |
| Data freshness | ViewContent + PageView + Purchase **real_time**; AddToCart + InitiateCheckout **hourly** |
| Backfill risk (§7) | Sep 22 is an **open day** — 13% of conversions arrived late on this account family. Sep 22's numbers will move. |
| ⚠️ Stale dataset | **DIROIN** `3417721508403034` still listed active, **last fired 2026-04-07**. Dead pixel, five months cold. Confirm nothing references it, then retire it. |

**Conclusion: tracking is healthy. The zeros are behavioural, not instrumental.** This matters —
it removes the most comfortable explanation and forces the real one.

---

## Per-ad breakdown — and what Meta chose

| Ad | Spend | % spend | CPM | CTR (all) | Link CTR | Click→LPV | Cost/LPV | Hook proxy | Hold |
|---|---|---|---|---|---|---|---|---|---|
| **DM2** English-Everyday | $15.40 | 58.4% | $0.24 | 2.59% | 2.09% | **52.9%** | $0.0220 | **9.1%** | 38.9% |
| **DM3** Hinglish-Festive | $6.86 | 26.0% | $0.31 | 2.72% | 2.10% | 64.2% | $0.0230 | 17.5% | 20.5% |
| **DM1** Hinglish-Locker | $4.10 | 15.6% | $0.35 | **2.95%** | **2.17%** | **73.4%** | $0.0222 | **19.0%** | 20.4% |

**Meta funded the worst ad.** DM2 took 58.4% of spend while posting the **lowest CTR, the lowest
hook rate, and the worst click→arrival rate of the three.** DM1 — best CTR, best link CTR, best
hook, and 20 percentage points better at actually landing people on the site — received the least.

Meta is not malfunctioning; it is doing precisely what it was told. DM2 has the cheapest CPM, so it
produces the cheapest LPV ($0.0220 vs $0.0222 and $0.0230) — a **0.9% edge** on the optimisation
event. On that 0.9% Meta routed nearly four times the budget. **The optimisation event is
selecting for cheap impressions, not for real visitors.**

§9.1–9.2 apply directly: spend allocation is not a verdict, and **DM1 at $4.10 is untested, not
small.** Do not kill it.

---

## Placement breakdown

| Placement | Spend | % | CPM | CTR (all) | Link CTR | Click→LPV | Cost/LPV |
|---|---|---|---|---|---|---|---|
| Facebook feed | $16.21 | 61.5% | $0.27 | 2.83% | **2.32%** | **51.5%** | $0.0226 |
| Instagram Reels | $4.82 | 18.3% | $0.33 | 2.51% | 1.63% | **82.0%** | $0.0246 |
| Facebook Reels | $3.70 | 14.0% | $0.22 | 2.51% | 2.03% | 64.6% | **$0.0171** |
| Instagram feed | $1.34 | 5.1% | $0.24 | **1.64%** | **1.18%** | 74.6% | $0.0268 |
| Instagram Stories | $0.29 | 1.1% | $0.84 | 4.64% | 2.61% | 55.6% | $0.0580 |

- **Facebook feed takes 61.5% of spend and has the worst arrival rate in the campaign (51.5%).** It buys the most clicks and loses half of them. Strong suspicion of accidental/low-intent taps.
- **Instagram Reels is the quality placement: 82.0% click→arrival**, comfortably closest to the 83.5% healthy benchmark. It gets 18.3% of budget.
- Platform split is **Facebook 75.5% / Instagram 24.5%** — the mirror image of §10's LIVE finding on Sanskruti (Instagram 82.8% of spend at 4.51×). Worth knowing this account is being pushed the opposite way.
- Instagram Stories is **untested** at $0.29 — the 4.64% CTR is noise at 345 impressions. Do not act on it.

---

## Age / gender breakdown — the structural miss

| Segment | Spend | % | CPM | CTR (all) | Link CTR | Click→LPV | Cost/LPV |
|---|---|---|---|---|---|---|---|
| F 25–34 | $4.12 | 15.6% | $0.34 | 3.05% | 2.19% | 67.2% | $0.0229 |
| F 35–44 | $4.34 | 16.5% | $0.33 | 3.12% | 2.47% | 65.4% | $0.0205 |
| F 45–54 | $0.44 | 1.7% | $0.33 | **3.35%** | **3.12%** | 63.4% | **$0.0169** |
| M 25–34 | $9.16 | **34.7%** | $0.25 | 2.64% | 2.11% | 56.1% | $0.0210 |
| M 35–44 | $7.63 | **28.9%** | $0.25 | 2.37% | 1.92% | 51.5% | $0.0249 |
| M 45–54 | $0.65 | 2.5% | $0.26 | 1.96% | 1.80% | 58.7% | $0.0241 |
| **All female** | **$8.90** | **33.8%** | — | — | — | **66.0%** | **$0.0213** |
| **All male** | **$17.44** | **66.2%** | — | — | — | **54.3%** | $0.0226 |

**The ad set is named `Broad F25-45 IN`. Two-thirds of the money went to men.**

The name describes an intent that the targeting does not enforce. A mangalsutra is worn by married
women; the copy is written to her (*"Asli mangalsutra locker mein rehta hai"*). **$17.44 of $26.36
bought male impressions.**

And the women are not merely the right audience — they are the better buy on every column:

- Women out-click men on **CTR at every age band** (3.05 / 3.12 / 3.35 vs 2.64 / 2.37 / 1.96).
- Women out-click men on **link CTR at every age band**.
- Women arrive far better: **66.0% vs 54.3%** click→LPV.
- Despite a **32% higher CPM** ($0.33 vs $0.25), women still deliver a **cheaper landing page view** ($0.0213 vs $0.0226).

Meta is buying men because male impressions are cheap, and the LPV objective rewards cheap. Note
also **F 45–54 posts the best link CTR in the entire campaign (3.12%) and the cheapest LPV
($0.0169) on $0.44 of spend** — the age ceiling appears to run past 45, and the segment above 45 is
completely unfunded. Per §10, treat this as a hypothesis for a test, not a permanent exclusion.

---

## The message-match problem behind the zeros

Verified live on `diorin.com/collections/mangalsutra` on **2026-09-22**, the same page the ads point at:

| Surface | What it says |
|---|---|
| **The ads** | "2 mangalsutra ₹699 mein" · headlines "2 Mangalsutra · ₹699" and "Festive Offer · 2 for ₹699" |
| **Collection page** | 19 SKUs at **₹699 each**, compare-at ₹1,099 |
| **Product badge** | `BUY 1 GET 1` on all 19 SKUs |
| **PDP quantity widget** | `Extra 10% off` at quantity 2 |
| **Cart drawer** | `Free Shipping From $100` — **dollars, on an India store** |

A visitor arriving from "2 for ₹699" sees a ₹699 price tag, a BOGO badge, a 10%-off nudge, and a
dollar-denominated shipping threshold. **Four different answers to "what do I pay for two?"**
This is the same conflict already logged against the account's ATC→Purchase rate of 0.65%
(16 purchases from 2,450 ATC over 30 days) against Diorin's healthy 6–7% band.

§5's diagnosis for a dead funnel stage names this first: *"the ad made a promise the landing page
does not continue."*

> ⚠️ **Margin gate, unchanged and still unresolved.** At 2-for-₹699, breakeven ROAS 2.0 requires
> COGS ≤ ~₹175/piece (~₹140 after shipping). `context/economics.md` puts brand gross margin at ~50%,
> implying ~₹350/piece — a **negative gross margin on the pair**. Pair COGS is still unverified.
> Per `context/diwali-mangalsutra-offer-2026-09-21.md`, get it from Piyush before any scale decision.

---

## §12 read order — where this campaign actually stops

Stop at the **first** stage that is off. Fix that. Touch nothing downstream.

| # | Stage | Reading | Status |
|---|---|---|---|
| **0** | **Objective** | `OUTCOME_TRAFFIC` / LANDING_PAGE_VIEWS | 🔴 **STOP HERE** |
| 1 | CTR (all) | 2.56% | ⚠️ Below the 3.0–8.4% Sales band |
| 2 | Link CTR | 2.02%, 78.8% of CTR(all) | ✅ Intent is real |
| 3 | CPM | $0.26 | 🔴 Cheapest = worst band |
| 4 | Frequency | 1.008 | ✅ Excellent |
| 5 | Outbound → LPV | **53.4%** vs 83.5% | 🔴 **Second break** |
| 6 | LPV/CV → ATC | 1,184 → **0** | 🔴 **Third break** |
| 7 | ATC → Checkout | — | ⬜ Not reached |
| 8 | Checkout → Purchase | — | ⬜ Not reached |
| 9 | AOV | — | ⬜ Undefined |
| 10 | Economics | Pair COGS unverified | 🔴 Gate not cleared |

**Stage 0 is the constraint.** §12's LIVE evidence is unambiguous: *"$2,033 of Traffic/Awareness
bought 76% of impressions and 0.34% of purchases. ROAS 0.12."* This campaign is reproducing that
result at smaller scale, on schedule.

> **Hard rule from §12: never raise budget while a stage is broken.** More spend into this funnel
> buys more drop-off, not more orders. **Do not scale this campaign.**

---

## What the campaign actually proved

Two days and $26.36 did buy real information, and it is worth separating from the failure:

1. **The audience pool is wide open.** Frequency 1.008 on 92,555 people reached. Nothing is exhausted.
2. **The creative generates genuine intent, not just engagement.** Link CTR at 78.8% of CTR (all) is well above the PRIOR's 50% and the single strongest signal in the report.
3. **The videos hold people who get past 3 seconds.** Hold rate 30.4% clears the ≥25% bar. The script works; the opening does not.
4. **Women are the better buy on every column**, and are getting one third of the money.
5. **DM1 is the best creative on four of five quality columns** and is being starved.
6. **Tracking is sound** — so no future zero on this account can be blamed on the pixel.

---

## Recommended actions, in §12 order

Stated as recommendations. **No account changes were made in producing this report.**

### Stage 0 — the constraint
1. **Stop buying landing page views.** Build the Diwali mangalsutra push as `OUTCOME_SALES` optimising **Purchase**. Per §5: ask for landing page views and Meta finds people who load pages; ask for purchases and it finds buyers. This is already the open question logged in `mangalsutra-video-ads-built` — the data now settles it.
2. **Before that campaign goes live, fix the offer.** Pick **one** mechanic. Confirm the BOGO cart rule actually applies on `/collections/mangalsutra`, and remove the `Extra 10% off` nudge and the `Free Shipping From $100` dollar threshold. Four answers to one question is the most likely reason 1,184 arrivals produced nothing.
3. **Clear the margin gate first.** Get pair COGS from Piyush. At ~50% GM the 2-for-₹699 pair is currently gross-margin negative, which no ROAS improvement can rescue.

### Stage 5 — arrival
4. **Land the ads on a product page, not a 48-card collection grid.** This also makes ViewContent meaningful — right now stage 6 has no denominator and cannot be diagnosed at all.
5. **Shrink the landing page.** 1.0 MB of HTML on Indian mobile is the most likely remaining cause of the 46.6% click-to-arrival loss, since TTFB (96 ms) rules out the server.

### Creative
6. **Re-cut the first 3 seconds only.** Hook 12.1% against a ≥25% floor; hold 29.4% passes. Per §4, do not rewrite the videos — replace the opening frames and the thumbnail.
7. **Keep DM1 running and fund it deliberately.** Best CTR, best link CTR, best hook, best arrival, least spend. On the next build, split the ads into separate ad sets or use ABO so Meta's cheap-impression bias cannot starve it again.

### Targeting
8. **Lock gender to female and extend the age ceiling to 54.** Women deliver a cheaper LPV despite a 32% higher CPM, and F 45–54 posts the best link CTR in the campaign on $0.44. Per §10, run it as a test, not a permanent exclusion — the honest follow-up question is what creative men respond to.

### Housekeeping
9. **Retire the dead `DIROIN` pixel** (`3417721508403034`, last fired 2026-04-07) once nothing references it.
10. **Re-read Sep 22 after it closes.** It is an open day; §7's LIVE case saw 13% of conversions arrive by late attribution.

---

## Source and verification

All figures pulled live from the Meta Ads API on **2026-09-22** via `ads_get_ad_entities`,
`ads_get_datasets`, `ads_get_dataset_quality`, `ads_get_dataset_stats` and `ads_get_creatives`
against ad account `1296971795644150`. Landing page checked directly over HTTPS the same day.
Benchmarks and column definitions are from
`00-Shared/Marketing-Expert-Kit/20-meta-columns-reference.md` — **PRIOR** benchmarks are
unverified US e-commerce hypotheses, **LIVE** benchmarks are from Sanskruti by Diorin
(account `1562516501912448`, 90 days to 2026-09-01) and are one brand, one season, one market.

**Nothing in this file has cleared `verification-before-shipping`. Do not publish any of it
externally, and per the vault's hard rule 5, nothing about Diorin's results goes public on MLabs.**

Related: [[20-meta-columns-reference]] · [[19-account-diagnostics-ladder]] ·
[[Diorin Diwali Mangalsutra Launch Guide]] · [[2026-09-21-zeraki-teardown-and-entry-plan]] ·
[[diwali-mangalsutra-offer-2026-09-21]]
