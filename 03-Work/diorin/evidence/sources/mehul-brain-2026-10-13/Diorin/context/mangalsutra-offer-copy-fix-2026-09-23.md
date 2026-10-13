---
title: Mangalsutra Offer — Site Copy Fix Spec
type: context
owner: Mehul Kalathiya
updated: 2026-09-23
status: SPEC-ONLY — not applied, diorin.com not reachable from this session
---

# What to change on diorin.com

Owner-requested 2026-09-23. **Not applied** — see blocker at the bottom.

## Apply now (safe in any cart state)

### 1. Delete the PDP quantity nudge
- **Where:** product page quantity widget, `incentiveText`
- **Current:** `Buy 2 → Extra 10% off`
- **Action:** delete the whole nudge
- **Why:** contradicts the pair price. Two mechanics for the same purchase.

### 2. Delete / rewrite the cart bar
- **Where:** cart-drawer announcement bar
- **Current:** `Free Shipping From $100`
- **Action:** delete it, or replace with `Free shipping on every order` — but only if that is actually true
- **Why:** dollars on an India store. Meaningless threshold, and the line above already promises free shipping.

## HOLD until the cart rule is fixed

### 3. Card badge
- **Where:** collection card badge, all 19 mangalsutra SKUs. Rendered by `snippets/diorin-bogo.liquid`
- **Current:** `BUY 1 GET 1`
- **Target:** `2 FOR ₹699`
- **DO NOT APPLY YET.**

**Why hold:** verified 2026-09-23 by live Ajax cart test — `POST /cart/add.js` then `GET /cart.js` — two
mangalsutra return **₹1,398**, `total_discount: 0`, `cart_level_discount_applications: []`. Same for a
mix-and-match pair. `snippets/diorin-bogo.liquid` computes a **display-only** discount and applies no
checkout discount (= finding C05 in the 2026-09-22 site copy audit, status *Deferred*).

`BUY 1 GET 1` is vague marketing. **`2 FOR ₹699` is a specific price promise.** Putting an exact price on
the card while the cart charges double turns a soft mismatch into a stated price the checkout breaks.
Worse for the customer than today.

**Order:** fix the cart discount rule → run one real test checkout → then apply change 3.

## Target wording once the cart honours the pair

Identical on all four surfaces — grid badge, PDP, cart bar, ad:

> **Buy any 2 mangalsutra — pay ₹699 total. Discount applies automatically in the cart. Free shipping on every order.**

Until then only State-B ad copy (₹699 each) may run. See
[[2026-09-23-mangalsutra-festival-creative-ideas]].

## Blocker — why this was not applied

The Shopify MCP in this session is authenticated to **rakhibydiorin.com** (Sanskriti By Diorin), not
diorin.com. No local diorin.com theme checkout exists in the vault — `06-MLabs/digital-store/` is the
**rakhibydiorin.com** theme (contains `rakhi-card-track.liquid`), misfiled under the MLabs pillar and
holding no `bogo` snippet.

Routes to unblock, cheapest first:
1. Apply changes 1 and 2 by hand in Shopify admin — 5 minutes, no tooling needed.
2. Re-auth the Shopify MCP to diorin.com via `switch-shop`. **Cost: revokes the rakhibydiorin.com token**, which the in-flight Sanskruti Navratri work is using.
3. Pull the diorin.com theme locally (`shopify theme pull`) and edit under version control.

Related: [[diorin-mangalsutra-offer-site-conflict]] · [[diwali-mangalsutra-offer-2026-09-21]]
