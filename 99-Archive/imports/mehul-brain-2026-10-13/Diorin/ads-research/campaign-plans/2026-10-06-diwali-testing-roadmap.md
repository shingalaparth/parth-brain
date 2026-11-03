---
title: Diorin Diwali Testing Roadmap — offer, funnel, creative (2026-10-06)
type: campaign-plan
brand: Diorin
status: proposal — not approved; nothing built or changed in Meta or Shopify
updated: 2026-10-06
---

# Diorin — Diwali testing roadmap: stop diagnosing the past, test the multipliers

Forward plan for 7 Oct → 10 Nov 2026. It answers "what do we test to reach ROAS 2.0", not "what failed".
Up: [ads-research README](../README.md) · Runs alongside: [Diwali 399 plan](2026-10-05-diwali-statics-plan.md) · [launch](../launches/2026-10-05-diwali-399-launch.md) · Latest read: [10-06 funnel audit](../../Ads-Log/audit/2026-10-06-meta-audit-midday-funnel.md)

Method: Marketing Expert Kit [00](../../../../00-Shared/Marketing-Expert-Kit/00-start-here.md) decision order · [17](../../../../00-Shared/Marketing-Expert-Kit/17-controlled-testing-system.md) one variable per test · [21 §10](../../../../00-Shared/Marketing-Expert-Kit/21-finance-led-scaling-system.md) offer engineering · [27](../../../../00-Shared/Marketing-Expert-Kit/27-offers-store-and-cro.md) offer/CRO · [28](../../../../00-Shared/Marketing-Expert-Kit/28-lifecycle-and-retention.md) owned channels. Economics: [economics.md](../../context/economics.md) (50% margin, **unverified at current prices**). FX ₹88/$1.

## 1 · The one idea

The past is used here for one thing only: the starting numbers. Day 1 of the Diwali 399 campaign (6 Oct, to ~12:10 IST, n = 2 orders, direction only):

| Step | Today | Rate |
|---|---|---|
| Landing page view | 143 at **$0.18 (₹15.8)** each | — |
| Add to cart | 20 | 14% |
| Checkout started | 5 | **25%** ← weakest step |
| Purchase | 2 | 40% |
| Order value | ₹675 | — |

Every ad rupee buys one visitor. So ROAS is just **revenue per visitor ÷ cost per visitor**:

```
revenue per visitor = conversion rate × order value = 1.4% × ₹675 = ₹9.5
ROAS = ₹9.5 / ₹15.8 = 0.60
ROAS 2.0 needs ₹31.7 per visitor.  ROAS 2.5 needs ₹39.6.
```

The gap is **3.3×**. A better image does not close a 3× gap. Traffic is already cheap and the cart rate is already good. The money is lost **after** the click. Two multipliers close it:

| Path to ROAS 2.0 | Conversion | Order value | ₹ per visitor | ROAS |
|---|---|---|---|---|
| Today | 1.4% | ₹675 | 9.5 | 0.60 |
| Fix cart → checkout only (25% → 50%) | 2.8% | ₹675 | 18.9 | 1.19 |
| Raise order value only | 1.4% | ₹1,400 | 19.6 | 1.24 |
| **Both** | **2.8%** | **₹1,150** | **32.2** | **2.03** |
| Both, stronger | 2.8% | ₹1,400 | 39.2 | 2.47 |

Projection, not a result. Two warnings: cost per visitor rises in the Diwali auction and when budget scales; a bigger basket can lower conversion. That is exactly why these are **tests**, not assumptions.

So the testing order for Diwali is **funnel → offer → creative angle → scale**, not creative first. Creative tests stay, but they are the third lever.

**One test metric for everything:** gross margin ₹ per landing page view (₹ per visitor × margin). It lets an offer, a page and a creative be compared on one scale. Purchases are few, so read the leading signals too: cart rate, checkout rate, cart value.

## 2 · Calendar (the hard edges)

| Date | Event | What it means |
|---|---|---|
| Sun 11 Oct | Diwali 399 day-6 read (already planned) | First boundary to change anything |
| 12 → 20 Oct | **Sprint 1: test** | Offer test, funnel fixes, angles, retargeting, owned channels |
| Wed 21 Oct | **Decision day** | Pick the winning offer × angle; gate for scale |
| 21 → 31 Oct | **Sprint 2: scale window** | Peak buying. Karwa Chauth Thu 29 Oct |
| 29 / 31 Oct | Delivery cutoffs, Dhanteras / Diwali (`sanskrutibydiorin/festival-research/01-festival-calendar-and-tiers.md`; site promises 3–7 days) | After this, physical-delivery ads lose their promise |
| 1 → 8 Nov | Last-minute + Bhai Dooj (Tue 10 Nov) | Gift cards, Bhai Dooj brother → sister angle |
| 11 Nov → | Retention | Reviews and repeat from the Diwali cohort |

The current **Diwali 399 campaign** (`120249476260830576`) is not touched before 11 Oct. From 12 Oct it becomes the **control**: "₹399 single item".

## 3 · The tests

Priority = size of the multiplier × how fast it can run. Each test changes **one** thing.

### P1 · F1 — Cart → checkout repair (funnel, site-wide, ₹0 ad spend)

- **Hypothesis:** shoppers leave between cart and checkout because Diwali timing, cost and payment are unclear at that moment.
- **Change, all at once on Sun 11 Oct night** (site-wide, so every ad arm gets it equally and the offer test stays clean):
  1. Cart and PDP line: "Order by 29 Oct → delivered before Dhanteras" (only after Shiprocket confirms the lanes).
  2. Cart: COD + free delivery visible before the checkout button.
  3. Prepaid nudge in checkout: ₹50 off or a free gift pouch on prepaid. Also cuts COD/RTO risk (62% of recent orders COD, per 10-02 audit).
  4. Gift-wrap / gift-note option shown in the cart.
- **First:** Mehul places one real order from the ad link on a phone (already on the 10-06 to-do) and writes down every step where a buyer could stop. Fix what that shows before guessing.
- **Measure:** Meta checkout-started ÷ add-to-cart. Baseline 25% (6 Oct). Win: ≥ 40% over 12–18 Oct. Before/after comparison, so label it **directional**.
- **Owner:** Mehul (theme / checkout app settings).

**Update 2026-10-06 evening, Shiprocket Checkout funnel for 6 Oct (all traffic, owner-pasted):** checkout initiated 16 → OTP initiated 8 (50%) → logged in 8 → address 8 → payment initiated 6 (75%) → orders 4 (66.7%); prepaid 0%; conversion 25%. So the biggest leak is **inside** checkout, at the first (mobile number) screen, not only cart → checkout. Meta's 5 checkouts by midday are under Shiprocket's 16 for the day (different window and traffic, so not a clean comparison). One day, n = 16: direction only. Next: the same funnel for the last 7 and 30 days.

**Live walk-through 2026-10-06 (Claude in browser, mobile 375px, ₹399 ring, stopped before entering a number):**
- Cart page says "Taxes, discounts and shipping calculated at checkout." No COD, free-delivery or delivery-date line near the BUY NOW button.
- First Shiprocket screen: order summary ₹399 (no fee shown yet), a **coupon-code box above the phone field**, "Enter mobile number — Provide your mobile number to continue" with **no reason, no COD / free-delivery / delivery-date line**, and a blue banner "Loved by 2 Lakh+ Customers Across India" (unverified claim, see §6). Trust icons sit at the very bottom.
- Read: shoppers hit a cold number demand plus a coupon box (invites a code search) with nothing answering "what will I pay and when does it arrive". Fixes: hide the coupon field (or apply the offer automatically), reword the phone prompt, add COD · free delivery · date line, drop the 2 Lakh+ banner. Payment screen not seen (needs a number): COD fee still unverified.

### P1 · F2 — Recover the carts that already leave (owned, ₹0 CAC)

- About 20 carts a day are leaving (6 Oct). Check whether the checkout provider (Fastrr / Shiprocket) abandoned-cart WhatsApp/SMS is **on**. If it is not, switch it on: one message at ~1 h with the cart link and the delivery-before-Diwali date. No discount in message 1.
- **Measure:** recovered orders per week, counted in Shopify. Attributed, not proven caused (Kit 28).
- **Owner:** Mehul. Needs consent rules checked in the provider.

### P2 · O1 — Offer test: which offer makes the most margin per visitor (biggest lever)

New campaign, **ABO, 3 ad sets × $12/day**, OUTCOME_SALES / Purchase / pixel 3.0, broad India, same 3 creatives in every ad set with **only the offer line and landing page changed**:

| Ad set | Offer | Landing | Breakeven CPA (at 50% GM, unverified) |
|---|---|---|---|
| O-A control | "Diwali Sale, from ₹399" (today's offer) | `limited-time-offer` collection | ₹675 order → ₹337 ≈ **$3.83** |
| O-B gift box | "Diwali Gift Box: any 3 pieces for ₹X, gift-wrapped" | new box-builder or curated box page | ₹1,299 box → ₹650 ≈ **$7.38** (if margin holds) |
| O-C gift with purchase | "Free [₹399 piece] on orders above ₹999" | same collection, threshold bar in cart | ₹1,050 order → ₹525 ≈ **$5.97** (minus gift cost) |

- Why these three: Kit 21 §10 — flat discounts are the trap; "buy more, get more" and gift-with-purchase usually beat them because they raise basket value. Diwali buyers buy several gifts at once (sister, mother, bhabhi, colleague): a box fits the real job.
- **Before launch, owner input:** landed cost of the box pieces and the free gift, plus packaging. The 10-02 audit warns that a bundle at a discount can keep the same ₹ margin while only lifting ROAS. Price ₹X so the box's **gross margin ₹ per order is at least 1.6× O-A's**.
- **Cap:** $12 × 3 × 9 days ≈ **$325 (₹28.6K)**; campaign spend cap $330.
- **Read 21 Oct:** gross margin ₹ per landing page view, CPA vs each arm's own breakeven, cart value. At ~10 purchases per arm, only a difference of ~1.5–2× is real. If arms are within that band, **keep the control** and say "inconclusive" (Kit 27).
- **Honest limit:** ad sets with different URLs are not a random split. Meta can send each arm different people. Directional. A clean random split needs a Shopify A/B app (e.g. Intelligems / Shoplift, paid): optional, not required.

### P2 · C1 — Angle test: who is the Diwali buyer?

From 12 Oct, trim the existing 399 campaign to ~$25/day: the surviving ads in one ad set (~$10) plus a new ad set "Angles" ($15/day) with 3 new ads on the control offer, one angle each:

| Angle | Promise | Why test it |
|---|---|---|
| Gift for her (gifter) | "Diwali gift she'll wear every day. Gift-wrapped, delivered before Dhanteras." | 6 Oct: men took 68% of spend and placed **both** orders (n = 2, direction only). Men may be buying gifts. Test it on purpose instead of fighting it |
| Karwa Chauth for wife | "Her Karwa Chauth gift, under ₹999" | 29 Oct is inside the window; husband-buyer, clear deadline |
| Diwali look (self) | "Your Diwali outfit, finished. From ₹399" | Segment A self-buyer, today's default |

- Cut the ads Meta is not spending on (S1, S4, S5, S6, V5: under 400 impressions each on 6 Oct) at the 11 Oct read, so the budget is not spread thinner. Kit 17 §1: $50/day supports 3–5 live ads per ad set, not 11.
- **Read:** cost per add-to-cart and per purchase by angle, plus the gender split per angle.
- The winning angle goes onto the winning offer on 21 Oct.

### P3 · R1 — Warm retargeting: "your cart, before Diwali"

- Diorin has never sold to its own warm pool on pixel 3.0 with a deadline message. Ad set: website visitors 14d + add-to-cart 14d, purchasers excluded, **$8/day**, the delivery-cutoff message, carousel of the viewed category.
- Low risk, quick read: CPA here should be well under the cold arms. Stop if CPA > $7 after $40.

### P3 · Owned and zero-ad-spend channels (they raise store revenue ÷ ad spend directly)

| Test | Action | First read | Owner |
|---|---|---|---|
| Past customers | WhatsApp / email Diwali early access to past buyers (consent checked), with the gift box | Orders by 18 Oct | Mehul |
| Real reviews | Judge.me is installed but collects ~2.6% of orders (10-02 audit). Send review requests to Sep–Oct buyers now so PDPs have proof before the scale window. Real reviews only; internal sample reviews never go on the site | Reviews by 20 Oct | Mehul |
| Corporate Diwali gifting | One simple page or PDF: "Team Diwali gifts from ₹399 a piece, gift-wrapped, your card". 30 outreach messages (offices, clinics, CA firms, schools in your network). One bulk order of 30 pieces at ₹399 (≈ ₹12K) ≈ a week of today's ad revenue, with no ad spend | Replies / orders by 20 Oct; ships by 28 Oct | Mehul |
| Gift cards (late buyers) | Shopify gift card "Diorin Diwali e-gift" for 1–8 Nov, after delivery cutoffs. Zero delivery risk | Sales 1–8 Nov | Mehul |

## 4 · Decision day, Wed 21 Oct — the scale gate

Scale only the combination that passes **all** of:

1. Winning offer × angle at CPA ≤ its own breakeven CPA (O-A $3.83 · O-B ~$7.38 · O-C ~$5.97, after Mehul's margin numbers), on ≥ 8 purchases.
2. Checkout-started ÷ cart ≥ 40% after F1.
3. Store orders (Shopify) rose with spend. Meta purchases alone do not count.
4. Stock of the winning box/SKUs covers ≥ 3× the expected orders to 31 Oct.

| Gate result | Sprint 2 (21–31 Oct) |
|---|---|
| Pass | Move the winner into one Sales campaign. Budget steps **+30% every 48 h** while CPA stays under breakeven: $50 → $65 → $85 → $110 → $145 → ~$190/day by 30 Oct. Add the retargeting ad set at $10–15. Karwa Chauth ads 22–28 Oct. Optional: landing test, curated "Diwali Gift Edit" (~15 pieces by recipient) vs the 153-item collection, as two ad sets with the same ad |
| Partial (one lever worked) | Keep the working lever, hold budget at ~$50–75/day, run the next test on the other lever |
| Fail | Hold at control spend, stop new cold arms, put hours into F2, past customers and corporate gifting |

Stop rules in Sprint 2: any day CPA > 2× breakeven on ≥ $40 spend → step budget back one level; 3 such days → stop that campaign.

## 5 · Budget and "how big"

| Phase | Spend | ₹ (×88) | Status |
|---|---|---|---|
| Diwali 399 to 11 Oct (live) | ~$250 | ₹22K | already approved, $350 cap |
| Sprint 1, 12–20 Oct (O1 $36 + trimmed 399 campaign $25 + R1 $8) | ~$70/day × 9 ≈ $630 | ₹55K | **needs approval** — this is the learning cost |
| Sprint 2, gate pass | ramp $50 → $190/day + retargeting ≈ $1,250 | ₹1.1L | only if the gate passes |
| Total Diwali, worst / best case | ~$880 / ~$2,130 | ₹77K / ₹1.9L | inside the ₹4–8L/month ceiling (`system/ad-rules.md`) |

**How big, as projections (not promises):**

| Scenario | Ad spend 12–31 Oct | Paid revenue at that ROAS | Plus owned channels |
|---|---|---|---|
| Gate fails (ROAS ~0.8) | ~$630 | ~₹44K | cart recovery + past buyers + 1–2 corporate orders |
| Gate passes at ROAS 2.0 | ~$1,900 | ~₹3.3L | same |
| Gate passes at ROAS 2.5 | ~$1,900 | ~₹4.1L | same |

For scale: store truth was ~₹57K/month in Aug/Sep (10-02 audit). A passing Diwali is roughly a 6–7× month. More important than the Diwali month: a proven offer × funnel at ROAS ≥ 2 is the thing that has **never existed** at Diorin (Meta ROAS never above 1.17). Once it exists, budget can grow every month without losing money. That is the path to the ₹100 Cr goal; spending more before it exists only loses faster.

## 6 · What we deliberately do not do

- No Traffic, Engagement or Awareness campaigns for sales (incident 8; Traffic-LPV settled as wrong).
- No new creatives dropped into the offer test mid-sprint. One variable per test.
- No verdict from 2 orders. No edits inside a campaign's first 72 h.
- No Google Search or new channels this Diwali: no tracking setup, not enough budget to split.
- No claims on ads or site that are not proven ("2 Lakh+ customers", "4.58★ 400+ buyers", "real gold").

## 7 · Owner inputs needed (each blocks one test)

| Input | Blocks |
|---|---|
| Landed cost of the gift-box pieces, free gift, packaging | O-B / O-C pricing |
| Shiprocket confirmation: delivery by 29 / 31 Oct for main lanes | F1 promise, all deadline copy |
| OK on prepaid incentive (₹50 off or gift pouch) | F1 item 3 |
| Who builds the box page and cart changes, and by when (needs 11 Oct night) | F1, O-B |
| Approval of Sprint 1 spend ~$630 (₹55K) | O1, C1, R1 |
| Is abandoned-cart messaging on in Fastrr / Shiprocket? | F2 |

## Unverified

Margin at current prices; RTO and COD share; cost per visitor in the Diwali auction; whether the 6 Oct gender pattern holds (n = 2); delivery times for the cutoff dates; Shopify gift card and checkout-app abilities on the current plan.
