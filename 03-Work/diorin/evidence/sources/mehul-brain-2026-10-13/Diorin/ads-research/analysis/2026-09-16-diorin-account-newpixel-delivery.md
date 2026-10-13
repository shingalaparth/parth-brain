---
title: Diorin — New-Pixel Window Delivery Report (10–16 Sep 2026)
type: paid-performance
account: DN4899C-Diorin (1296971795644150)
window: 2026-09-10 → 2026-09-16
updated: 2026-09-16
method: V1 column preset per 00-Shared/Marketing-Expert-Kit/20-meta-columns-reference.md
---

# Diorin — New-Pixel Window (10–16 Sep 2026)

> **Pixel was changed and restarted after 10 Sep.** Nothing before that date is comparable. This account is in **learning phase** — 6 purchases against the ~50-conversion threshold. Read everything below as early signal, not a verdict.
> ROAS = Meta-attributed gross. RTO and contribution margin untracked.

## Account totals, this window

| Metric | Value |
|---|---|
| Spend | $462.59 (~₹40,700) |
| Purchases | 6 |
| Revenue | $64.74 |
| ROAS | **0.14** |
| CPA | $77.10 (~₹6,785) |
| **CPA needed for 3.0** (AOV ₹950) | **~₹317** |
| Add-to-carts | 1,354 |
| ATC → purchase | **0.44%** |

## Campaign table

| Campaign | ID | Status | Obj | Spend | Freq | CPM | CTR | LPV | ATC | **ATC/LPV** | **ATC→Purch** | Purch | CPA | ROAS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| New Traffic Campaign | `...010297710576` | ACTIVE | Traffic | $180.83 | 1.59 | **$0.09** | 1.00% | 10,418 | 37 | **0.36%** | — | 1 | $180.83 | 0.06 |
| New Sales Campaign | `...079942490576` | ACTIVE | Sales | $153.96 | **2.90** | $0.44 | 1.04% | 1,998 | 78 | 3.9% | **6.4%** | 5 | $30.79 | 0.34 |
| ADD TO CART | `...046741070576` | ACTIVE | Sales | $126.89 | 1.63 | $0.60 | 4.07% | 6,040 | **1,239** | **20.5%** | **0%** | **0** | — | — |
| New Sales Campaign | `...124083040576` | ACTIVE | Sales | $0.91 | 1.68 | $0.27 | 1.09% | 11 | 0 | — | — | 0 | — | — |

---

## The finding that matters: ADD TO CART

**$126.89 → 1,239 add-to-carts → 0 purchases.**

The ATC rate is 20.5% — the best funnel entry in the account, 4× the site benchmark of 5.3%. People are adding to cart in volume and **not one of them checked out.**

**This is not the pixel.** The Purchase event is firing on the new pixel — the other two campaigns recorded 5 and 1 purchases in the same window. The ATC event is firing too (1,239 recorded). Both events work.

So it is one of two things:

1. **The campaign is optimizing for the Add to Cart event, not Purchase.** The name says so. Meta is doing exactly what it was told: finding people who add to cart. Those are a different population from people who buy.
2. **Checkout is broken or blocked for this traffic** — payment step, COD availability, shipping gate.

**Check #1 first** — open the ad set, look at the conversion event. If it says Add to Cart, that is the whole answer.

## Other campaign-level reads

**New Traffic Campaign `...010297710576` — junk inventory, same pattern as the Rakhi account.**
CPM $0.09, CPC $0.01, 2.06M impressions, 10,418 landing page views, **37 add-to-carts (0.36%)**. Against the 5.3% site benchmark that is 15× below. Delivery works; the audience is worthless.
→ Exclude Audience Network and off-platform placements. Judge on ATC/LPV, target 3%. Currently 0.36%.

**New Sales Campaign `...079942490576` — the only real signal in the account, and it is saturating.**
Frequency **2.90** — into the guide's "watch it / plan the next audience" band, and the highest in either account. Only 121,113 reach. ATC→purchase 6.4% is healthy; CPA $30.79 is not.
→ Do not raise budget — frequency will go past 3. Widen the audience or duplicate the ad set to draw a different pool first.

**New Sales Campaign `...124083040576` — $0.91 spent, 11 LPV.** No data. Either give it real budget or turn it off; it is occupying a slot and teaching nothing.

**Every campaign in this account is under $0.60 CPM.** In the Rakhi account, the only campaign that converted profitably ran $5.32 CPM. Diorin is buying the cheapest inventory on the network across the entire account — that is an account-wide placement fault, not a per-campaign one.

---

## Account-level actions

1. **Audit the conversion event on every active campaign.** Set all to **Purchase**. The 1,239-ATC / 0-purchase result is the signature of optimizing one step too early.
2. **Exclude Audience Network and off-platform placements account-wide.** Facebook Feed + Instagram Feed + Reels only. Every campaign here is under $0.60 CPM; the working benchmark from the Rakhi account is ~$5.
3. **Verify the new pixel end-to-end before spending more.** Events Manager → Test Events → complete one real purchase. Confirm Purchase fires with the correct value and currency, and that it deduplicates against CAPI. Purchase is firing, but value accuracy is unproven and every ROAS number above depends on it.
4. **Respect the learning phase.** 6 purchases in 7 days. Meta needs ~50 per ad set per week to exit learning. Running 4 campaigns on $460 splits the signal four ways and none of them will ever learn. **Consolidate to one or two campaigns.**
5. **Rename everything.** Two active campaigns share the name "New Sales Campaign". Use `DIO | Sales | Format | Date`.
6. **3.0 is not reachable on media changes alone.** Best-ever CPA in this account is ₹605; 3.0 at ₹950 AOV needs ₹317. Bundles to lift AOV to ₹1,500–1,800, plus cart recovery — `economics.md` levers #1 and #3. Set the near-term target at **2.0**, not 3.0.

## Do today, in order

1. Open `ADD TO CART` `120249046741070576` → check the conversion event. If it is Add to Cart, switch to Purchase or pause.
2. Exclude Audience Network account-wide.
3. Test-fire the new pixel's Purchase event with a real order.
4. Consolidate to 1–2 campaigns so learning phase can complete.
5. Do not raise budget on `...079942490576` — frequency 2.90 already.

## Related

- [[2026-09-16-rakhi-account-navratri-delivery|Rakhi Navratri Delivery Report]]
- [[../context/economics|Unit Economics and Cash]]
