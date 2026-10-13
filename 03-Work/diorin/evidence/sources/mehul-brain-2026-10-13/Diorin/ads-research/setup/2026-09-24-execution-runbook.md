---
title: Diorin — Execution Runbook (from the 100-orders audit)
type: paid-performance
updated: 2026-09-24
status: runbook — execute in order, one fresh session per step
source: "[[2026-09-24-account-audit-and-100-orders-plan]] §7 §8 §9"
---

# Execution runbook — what to do, in what order, with which skill

> Rule: **money-losing spend stays capped until W1 passes.** Steps W0–W1 are free and
> unblock everything. Do not raise budget before they are done.
> Every step is one fresh Claude session. Paste the prompt verbatim.

## The one-line diagnosis

CPA $7.45 vs breakeven $6.18. The gap is **not** funnel structure — it is
ATC→purchase 13.4% (4,692 carts lost in 90d) and AOV ₹1,088. Fix the bottom,
then the top multiplies. See §9 of the audit.

---

## W0 — Checkout overcharge (BLOCKS EVERYTHING) · today

Ads promise 2 @ ₹699. Checkout charges ₹1,398. Every rupee of ad spend runs into this.

**Skill:** `shopify-admin` · **Tools:** Shopify MCP

```
Load the shopify-admin skill. Diorin (diorin.com). Ads promise mangalsutra 2 for
Rs 699 but checkout charges Rs 1,398 - no discount rule exists. Read
ads-research/campaign-plans/2026-09-24-account-audit-and-100-orders-plan.md section 5 first.
Create the correct Shopify automatic discount (Buy X Get Y or equivalent), then
verify by pricing 2 units in a real cart. Also audit the 3 clashing offer
mechanics live on the product page and the BOGO badge (display-only Liquid, no
discount behind it - see memory diorin-bogo-badge-charges-double). Report what
you changed and what you verified.
```

**Done when:** a real cart with 2 mangalsutra units totals ₹699, screenshot or query proof.

---

## W1 — Abandoned-cart recovery · this week

4,692 carts abandoned in 90d. Cheapest orders available, near-zero CAC.

**Skill:** `shopify-admin` + `marketing-skills:email-sequence`

```
Diorin (diorin.com). 4,692 abandoned carts in the last 90 days with no recovery
flow. Set up abandoned-cart recovery (WhatsApp + email). Check what is already
installed before adding anything. Write the sequence copy in Mehul's voice - load
the mehul-voice-and-style skill. Target: lift ATC->purchase from 13.4% toward 25%.
```

**Done when:** flow is live and sending. Measure ATC→purchase again after 14 days.

---

## W2 — R0 signal repair (free, protects against the next team change)

From audit §8. All 31 audiences are seeded on dead pixel Diorin 2.0.

**Tools:** Meta Ads MCP + Shopify MCP · account `1296971795644150`, pixel Diorin 3.0

```
Read ads-research/campaign-plans/2026-09-24-account-audit-and-100-orders-plan.md sections 2 and 8.
Execute R0 on Meta account 1296971795644150:
1. Export ~1,700 Shopify buyers, upload as a Customer List custom audience, build
   a 1% lookalike and an "all buyers" exclusion.
2. Rebuild on pixel Diorin 3.0 (1101141849025942): ATC-14d, ATC-30d, VC-30d,
   IC-14d, Visitors-30d, Purchasers-180.
3. Add UTMs to every live ad URL:
   utm_source=meta&utm_campaign={{campaign.name}}&utm_content={{ad.name}}
4. Report which 2.0-seeded audiences are safe to retire and when.
Do not change any budget or status without asking me first.
```

**Done when:** buyer list uploaded, 6 audiences exist on 3.0, UTMs live on all active ads.

---

## W3 — Pixel hygiene · alongside W2

Open items from audit §2.

```
Read ads-research/campaign-plans/2026-09-24-account-audit-and-100-orders-plan.md section 2.
On Diorin 3.0 (1101141849025942): confirm Purchase deduplication is working and
identify the 2 server senders (likely Shiprocket Fastrr CAPI + Shopify FB/IG
channel). Recommend which to remove. Check the catalog 999720785713906 image
fetch + match rate - it was connected to 3.0 on 24 Sep, target >= 80%. Also flag
the hard-coded pixel block in layout/theme.liquid that must be removed manually.
```

---

## W4 — AOV ₹1,088 → ₹1,400+ · before any budget increase

Raises breakeven CPA from $6.18 to ~$8, which the June account nearly hit at scale.

**Skill:** `ecom-profit-engine` + `shopify-admin`

```
Load the ecom-profit-engine skill. Diorin AOV is Rs 1,088, gross margin 50%,
breakeven CPA $6.18. Read context/economics.md and the audit section 3 hero SKUs.
Design and implement AOV lifts: "complete the look" bundles (Empress Panther
bracelet is 17% of all orders), a free gift-wrap threshold around Rs 1,299, and
set pricing. Show the new breakeven CPA at each AOV target.
```

---

## W5 — Relaunch spend · only after W0, W1, W4 pass

**Skill:** `d2c-ads-plan` → then `d2c-ads-launch`

```
Load the d2c-ads-plan skill. Read
ads-research/campaign-plans/2026-09-24-account-audit-and-100-orders-plan.md sections 5, 7, 8, 9.
Plan the festive relaunch on account 1296971795644150, pixel Diorin 3.0.
Constraints: Purchase objective only - no Traffic/ATC/Engagement/Awareness
campaigns. Structure C1-C5 from section 5. Retargeting capped at 5-10% with a
frequency cap of 2.5/week (pool is only ~4k). Phase gates from section 5.
Confirm W0 checkout fix and W4 AOV work are done before proposing any budget.
```

Then `d2c-ads-launch` builds it PAUSED, reads it back field by field, and goes live
only on owner approval.

---

## Ongoing

- **Daily:** `daily-ads-check` skill.
- **Weekly:** `running-diorin-weekly-cycle` skill. Reconcile Meta purchases against
  Shopify orders **by UTM** (impossible before W2 — that is why W2 is not optional).
- **Before shipping any number:** `verification-before-shipping` skill.

## Do NOT do

Per audit §7 and §9, with account evidence:

- No Awareness campaign — $574 → 0 purchases
- No Traffic campaign — $570 → 1 purchase
- No ATC-optimised campaign — $221 → 1 purchase
- No Messaging/Conversation campaign — no staffed response capacity
- No budget increase before W0 and W1 pass

## Gate to revisit awareness

All three must hold: blended ROAS ≥ 2.0 sustained · purchase campaigns saturated
(frequency rising while CPA rises at flat budget) · a funded holdout/lift test.
None hold today.
