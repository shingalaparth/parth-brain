---
title: Windsor Data Pull & Business Input Reconciliation
type: data-check
owner: Mehul Kalathiya
created: 2026-08-03
tags: [ads, windsor, data, reconciliation, diorin]
---

# Windsor Data Pull & Business Input Reconciliation

> [!warning] Dated reconciliation
> This uses a campaign-level export pulled 2026-07-26. Context economics remains
> canonical until a newer owner-confirmed value is recorded there.

## Data source

**Windsor.ai facebook connector**, account `1296971795644150` (DN4899C-Diorin). Live
Windsor MCP tool wasn't loaded in this session — used the vault's existing export at
`Diorin/Diorin-Second-Brain/evidence/meta_ads_90d.json`, pulled **2026-07-26**, window
Apr 21–Jul 20 2026. **Campaign-level only — no ad-set or ad-level data exists anywhere in
the vault.** Re-pull live via Windsor MCP before relaunch for current numbers and to get
ad-set granularity if Windsor supports that dimension for this account.

## Top campaigns — spend, CTR, CPM, frequency, ROAS (adds granularity to 01-Diagnosis.md)

| Campaign | Objective | Spend $ | CTR | CPM $ | Freq | Purchases | Value $ | ROAS |
|---|---|---|---|---|---|---|---|---|
| S -7june-sales | SALES/ABO | 4,178.46 | 2.81% | 2.29 | 2.49 | 405 | 5,215.72 | 1.25 |
| Chintan-31stmay-sales-ABO | SALES/ABO | 2,212.50 | 2.72% | 2.01 | 2.29 | 188 | 2,349.91 | 1.06 |
| S june-Cat-ADV | SALES/ADV+ | 1,594.18 | 1.60% | 1.37 | **3.33** | 250 | 2,819.72 | 1.77 |
| Chintan 9 june-Cat-ADV | SALES/ADV+ | 1,490.59 | 1.29% | 1.17 | **3.21** | 192 | 2,142.37 | 1.44 |
| Chintan -M-1st June -Eng | ENGAGEMENT | 1,043.47 | 0.08% | 0.02 | 2.44 | 2 | 17.16 | 0.02 |
| Chintan-15june-sales-ABO 1 | SALES/ABO | 867.34 | 2.51% | 1.15 | 1.78 | 63 | 863.05 | 1.00 |
| CC IMGES | SALES | 58.23 | 4.91% | 3.93 | 1.81 | 7 | 118.17 | 2.03 |

**New signal this pull adds:** the two Advantage+/Catalog campaigns run at the **highest
frequency in the account (3.21–3.33)** yet still deliver the best ROAS (1.44–1.77) — Meta's
algorithm is deliberately re-showing ads to a smaller, better-qualified pool, not spraying
wide. That's a healthy pattern, not fatigue — reinforces 01-Diagnosis.md §6 (don't chase a
fatigue fix that isn't there). CC IMGES's 4.91% CTR is the account's best by a wide margin —
the strongest evidence yet that the creative itself (not the objective/structure) is what's
undersupplied with budget.

## Business input reconciliation — read before trusting the ROAS target

You supplied: **AOV ₹1,100, gross margin 60%, budget $3,000/mo starting, all-India.**
The vault's own most recent documents say something different:

| Input | Your number (2026-08-03) | Vault's number | Where |
|---|---|---|---|
| AOV | ₹1,100 | ₹1,015 (~$11.96) current | `Ads-ROAS-Brain/08-KPI-Dashboard.md`, `01-Diorin/Diorin/context/economics.md` |
| Gross margin | 60% | **~50% current** — 60% is labeled a **Phase-3, 6-month-out target**, not today's number | `Ads-ROAS-Brain/08-KPI-Dashboard.md`, `01-Diorin/Diorin/context/economics.md`, `01-Diorin/Diorin/GROWTH-EXECUTION-PLAN.md` (updated 2026-08-01) |

**This matters because breakeven ROAS moves a full 0.33 between the two margin numbers:**

```
Breakeven ROAS = 1 ÷ gross margin%
At 50% (vault's current number):  breakeven = 2.00
At 60% (your number):             breakeven = 1.67
```

Possible explanations are a pricing/sourcing change, a different margin basis,
or an aspirational/rounded input. Until finance verifies the definition and the
canonical `context/economics.md` is updated, use the current **~50%** owner canon
and **2.0 gross-margin floor**. Keep 60% only as an unconfirmed scenario.

Treat ₹1,100 as a dated founder input inside the canonical ₹800–1,100 range, not
as a newer measured AOV. Use the source/window appropriate to the decision.

## What this changes in the rest of the brain

- File 05's breakeven math should use 50% as current canon. The 60% case is a
  labeled scenario only, and neither case substitutes for true contribution
  breakeven after shipping, RTO, payment fees, and other variable costs.
- Budget is rescaled to the **$3,000/mo starting point** (~₹2.5L) across files 00/02/05 —
  see the updated campaign budget table in file 02.
- **Confirm the real current gross margin with Piyush/finance before locking any external
  target or investor-facing number based on this brain.** This is a 5-minute conversation
  that changes whether "hit 3.0 ROAS" is a comfortable win or a bar that still loses money.

## Best-seller confirmation (from Windsor's peers in the vault — GA4 landing-page data)

`Diorin/Diorin-Second-Brain/wiki/analytics/analytics-brain.md` (same 90d window) independently
confirms your input: `/collections/necklace` is a top-2 revenue landing page; the panther
bracelet — SKUs `the-empress-panther-duo-chain-gold-bracelet` and
`crystal-panther-chain-silver-bracelet` — places top-4 by both sessions and revenue. No
unit/order-count SKU report exists in the vault (only session/revenue proxies), so exact
"#1 bestseller" ranking by units isn't independently verifiable, but both your named
products are confirmed strong performers, not a guess. Creative direction in file 04 has
been updated to lead with both.

## Creative assets — a real gap, not just a data gap

No ad creative (images/videos/briefs) exists anywhere in the vault for the **main Diorin
brand** — only `sanskrutibydiorin/` (a different, seasonal sub-brand, out of scope) has a real
creative library. `system/prompts/creative-briefs-prompt.md` is a brief-writing template,
not existing assets. **Net-new creative production is on the critical path before
relaunch** — see the updated [06-Prelaunch-Fixes.md](06-Prelaunch-Fixes.md).

---

Prev: [[08-KPI-Dashboard]] · Next: end of series · Index: [[00-Start-Here\|Ads-ROAS Index]]
