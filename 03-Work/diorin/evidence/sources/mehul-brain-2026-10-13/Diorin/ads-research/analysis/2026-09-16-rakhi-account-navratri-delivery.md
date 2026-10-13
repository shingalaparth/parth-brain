---
title: Rakhi by Diorin — Navratri Window Delivery Report (10–16 Sep 2026)
type: paid-performance
account: DN4899C-RakhiByDiorin (1562516501912448)
window: 2026-09-10 → 2026-09-16
updated: 2026-09-16
method: V1 column preset per 00-Shared/Marketing-Expert-Kit/20-meta-columns-reference.md
---

# Rakhi by Diorin — Navratri Window (10–16 Sep 2026)

> Rakhi season is over. Every Rakhi creative is dead weight. This report covers **only** the Navratri-era window.
> Traffic and ATC campaigns are judged on **delivery quality** (frequency, CPM, CTR, LPV, ATC rate), **not** on ROAS — per your instruction that they exist to bring users in.
> ROAS = Meta-attributed gross. RTO and contribution margin still untracked (`context/economics.md`).

## Account totals, this window

| Metric | Value |
|---|---|
| Spend | $768.24 (~₹67,600) |
| Purchases | 29 |
| Revenue | $290.69 |
| ROAS | **0.38** |
| CPA | $26.49 (~₹2,331) |
| Derived AOV | $10.02 (~₹882) |
| **CPA needed for 3.0 ROAS** | **$3.34 (~₹294)** |
| Spend on Traffic + Awareness | $411.03 — **53.5%** |
| Spend on Sales | $357.21 → ROAS 0.81 |

---

## Section 1 — Traffic campaigns: is delivery quality correct?

**Verdict: delivery volume is fine. Delivery *quality* is the problem.**

| Campaign | Spend | Impr | Reach | Freq | CPM | CTR | Link clicks | LPV | ATC | **ATC / LPV** |
|---|---|---|---|---|---|---|---|---|---|---|
| New Traffic Campaign `...454392490043` | $184.40 | 645,996 | 532,704 | 1.21 | **$0.29** | 4.82% | 30,336 | 25,961 | 107 | **0.41%** |
| New Traffic Campaign - Copy `...469417230043` | $141.40 | 1,816,870 | 1,233,037 | 1.47 | **$0.08** | 4.06% | 72,182 | 44,732 | 47 | **0.11%** |
| New Traffic Campaign `...497670480043` | $43.93 | 389,695 | 335,594 | 1.16 | **$0.11** | 1.53% | 5,705 | 4,382 | 22 | **0.50%** |
| **Nav sales (control)** | $84.92 | 15,948 | 9,841 | 1.62 | **$5.32** | 4.79% | 664 | 586 | 206 | **35.2%** |

### What the columns say

**Frequency: healthy everywhere.** 1.16–1.47, all in the 1–2 "healthy prospecting" band from the guide. **Frequency is not your problem.** No saturation, no audience exhaustion. Do not touch targeting for frequency reasons.

**CPM is the tell.** $0.08–$0.29 against Nav sales at $5.32 — a **66× gap**. Per the guide, CPM is the cost of delivery; Meta charges what an audience is worth. At ₹7 per thousand impressions you are not buying Indian jewellery buyers, you are buying the cheapest inventory on the network (Audience Network, off-platform placements, low-value geos).

**CTR looks good and is lying.** 4.82% and 4.06% CTR would be excellent numbers — except the guide's warning applies exactly here: high CTR on junk inventory is accidental and mis-clicked traffic, not intent. CPC $0.00–$0.01 confirms it.

**The LPV → ATC rate is the proof.** This is the one column that cannot be faked:

- Traffic campaigns: **0.11% – 0.50%** add-to-cart rate
- Nav sales: **35.2%**
- Diorin site benchmark (`economics.md`): **5.3%**

Traffic campaigns are delivering people who land on the page and do nothing — **10× to 48× worse than the site's own baseline**. 75,075 landing page views across the three campaigns produced 176 add-to-carts and 1 purchase.

**Delivery is technically working (ads serve, pages load, people arrive). The audience is wrong.** That is a targeting and placement fault, not a budget or creative fault.

### Fix at campaign level — Traffic

1. **Exclude Audience Network and all off-platform placements.** Set placements to Facebook Feed + Instagram Feed + Reels only. Any campaign delivering CPM under ₹50 is on junk inventory — that is the diagnostic threshold to use going forward.
2. **Check the geo targeting on `...469417230043` first** — 1.82M impressions at $0.08 CPM is the most extreme case. Verify it is not delivering outside India.
3. **Re-set the success metric.** These campaigns should be judged on **cost per landing page view AND add-to-cart rate**, not clicks. Target: ATC/LPV above 3%. Today they are at 0.11–0.50%.
4. **If ATC rate does not clear 3% after placement fixes, kill them.** Cheap traffic that never adds to cart is not top-of-funnel, it is a leak.

---

## Section 2 — Sales campaigns, campaign by campaign

| Campaign | Status | Spend | Freq | CPM | CTR | LPV | ATC | **ATC→Purch** | Purch | CPA | ROAS |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Nav sales** `...448587960043` | ACTIVE | $84.92 | 1.62 | $5.32 | 4.79% | 586 | 206 | **6.3%** | 13 | **$6.53** | **1.79** |
| RBD ATC+Checkout 7d - Copy `...474803050043` | ACTIVE | $18.06 | 1.45 | $1.07 | 2.73% | 325 | 43 | **7.0%** | 3 | **$6.02** | **1.72** |
| New Sales Campaign `...483517550043` | ACTIVE | $37.35 | 1.28 | $5.02 | 4.37% | 269 | 123 | 4.9% | 6 | $6.23 | 0.73 |
| New Sales add to cart - Copy `...483635630043` | ACTIVE | $30.90 | 1.24 | $0.92 | 4.92% | 1,338 | 437 | **0.46%** | 2 | $15.45 | 1.62 |
| New Sales add to cart `...470581740043` | ACTIVE | $55.95 | 1.51 | $1.09 | 5.32% | 2,185 | 700 | **0.43%** | 3 | $18.65 | 0.36 |
| New Sales Campaign `...497887900043` | ACTIVE | $20.95 | 1.40 | $0.36 | 1.86% | **9** | 0 | — | 0 | — | — |
| Static 3 - Copy 2 `...448528230043` | PAUSED | $62.74 | 1.18 | $2.80 | 2.34% | 362 | 61 | 1.6% | 1 | $62.74 | 0.09 |
| New Sales Campaign `...448369230043` | PAUSED | $46.34 | **2.06** | $8.54 | **0.65%** | 24 | 1 | — | 0 | — | — |
| Navratri Awareness `...417898780043` | PAUSED | $41.30 | 1.11 | $1.28 | **0.22%** | — | — | — | 0 | — | — |

### Campaign-level reads and fixes

**Nav sales — the winner. Scale it.**
CPM $5.32 (real audience), ATC rate 35.2%, ATC→purchase 6.3%, CPA $6.53. It is the only campaign buying genuine Navratri intent. Only 15,948 impressions and 9,841 reach in seven days — it is starved, not maxed. Frequency 1.62 leaves plenty of pool.
→ **+20%/day while CPA stays under $6.50.** Ceiling is inventory (see risk below), not audience.

**RBD Add-to-Cart + Checkout 7d - Copy — best CPA in the account at $6.02.**
Retargeting, working as designed. Only $18.06 spent.
→ **Raise budget.** Guide tolerates frequency 2–3 on retargeting; it is at 1.45, so there is headroom.

**New Sales Campaign `...483517550043` — good funnel, weak order value.**
ATC rate 45.7% (highest in the account), CPA $6.23, but ROAS 0.73 — meaning the orders are small. This campaign finds buyers and sells them the cheapest thing.
→ **Fix the offer, not the targeting.** Push combos/sets in the creative to lift AOV.

**The two "New Sales add to cart" campaigns — the biggest leak in the account.**
1,137 add-to-carts → **5 purchases (0.43% and 0.46%)**. Against Nav sales' 6.3%, that is a **14× gap on the same store.** 700 ATCs on one campaign that produced 3 orders.
→ Two possible causes, check in this order: (a) the campaign is optimizing for the ATC event rather than Purchase — verify the conversion event is set to **Purchase**, not Add to Cart; (b) checkout friction on those products. CPM $0.92–$1.09 also suggests part of this audience is the same low-quality pool as the traffic campaigns.
→ **Switch optimization event to Purchase. If ATC→purchase does not move above 3% within ₹5,000, pause both.**

**New Sales Campaign `...497887900043` — broken, pause today.**
983 link clicks → **9 landing page views.** A 0.9% click-to-LPV ratio is not a performance problem, it is a technical failure: the page is not loading, the pixel is not firing, or the clicks are not real. Every other campaign runs 62–98%.
→ **Pause now and check the destination URL and pixel before relaunching.** $20.95 already spent producing nothing measurable.

**Static 3 - Copy 2 — correctly paused.** CPA $62.74, ROAS 0.09. Rakhi-era creative in a Navratri window. Leave off.

**New Sales Campaign `...448369230043` — correctly paused.** CTR 0.65%, CPC $1.32, frequency 2.06 on only 5,425 impressions, CPM $8.54. Expensive audience plus creative nobody clicks. Do not relaunch this creative.

**Navratri Awareness — correctly paused.** CTR 0.22%. $41.30 for no measurable downstream action. Per the guide, awareness objectives are judged on reach quality, and 29,273 reach at 0.22% CTR is not a warm pool worth retargeting.

---

## Section 3 — Account-level actions

**1. Fix the spend split first. It is the largest single lever.**
53.5% of spend ($411) went to Traffic + Awareness this window and produced 1 purchase. Sales campaigns got $357 and produced 29. Move to **80% Sales / 20% Traffic** until traffic's ATC rate clears 3%.

**2. Set an account-wide CPM floor as a junk-inventory alarm.**
Any campaign under **₹50 CPM** is buying worthless inventory. Right now that flags four campaigns. Add placement exclusions account-wide: no Audience Network, no off-platform.

**3. Standardise the conversion event on Purchase.**
The ATC→purchase gap (35.2% vs 0.43%) across campaigns on the same store strongly suggests some campaigns are optimizing for the wrong event. Audit every active sales campaign's optimization event.

**4. Adopt the V1 column preset in Ads Manager.**
Build it once per `20-meta-columns-reference.md` §1 and uncheck the in-app/website/offline/Meta sub-boxes. The diagnosis in this report came entirely from LPV → ATC → purchase ratios, which the default Performance view does not show.

**5. The 3.0 ROAS gate.**
CPA must be **≤ $3.34 (~₹294)** at the current ₹882 AOV. Best campaigns today are $6.02–$6.53 — roughly **2× off**, not 20×. Two routes, use both:
- Cut wasted spend (items 1–3 above) — mechanical, available this week.
- Lift AOV to ₹1,300+ with Navratri combos/sets — at ₹1,300 AOV, a $6.02 CPA is already **2.5 ROAS**.

**6. Build retargeting off Nav sales, not off traffic.**
Nav sales generated 206 add-to-carts in seven days. That is the warm pool worth chasing. The 75,075 landing page views from traffic campaigns are not — a 0.11% ATC rate means that audience has no intent to retarget.

## Risk that caps everything

Navratri stock is the **Sanskruti capsule: 118 oxidised SKUs on rakhibydiorin.com at ~10 units each**. Scaling Nav sales and RBD retargeting will hit stockouts within days at real budget. **Confirm SKU depth with Piyush before going past ~₹5,000/day.** Scaling into an out-of-stock catalogue converts a 1.79 ROAS campaign into a refund queue.

## Do today, in order

1. Pause `...497887900043` — broken landing page / pixel.
2. Exclude Audience Network account-wide; check geo on `...469417230043`.
3. Switch both "New Sales add to cart" campaigns to Purchase optimization.
4. +20% budget on Nav sales `...448587960043` and RBD ATC+Checkout `...474803050043`.
5. Confirm Navratri SKU depth before step 4 goes beyond ₹5,000/day.

## Related

- [[../../../00-Shared/Marketing-Expert-Kit/20-meta-columns-reference|Meta Columns Reference]]
- [[../context/economics|Unit Economics and Cash]]
- [[2026-09-16-account-fix-to-3-roas|Both-Account Fix Plan]]
