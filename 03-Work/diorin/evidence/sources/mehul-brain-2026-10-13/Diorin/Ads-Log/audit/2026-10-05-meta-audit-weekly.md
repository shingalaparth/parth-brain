---
title: Meta Audit (weekly) — Diorin — 2026-10-05
type: audit
status: active
updated: 2026-10-05
---

Read-only weekly audit of Diorin's Meta account with live data. Nothing was changed in Meta or Shopify.
Up: [Ads-Log README](../README.md)

**Account** DN4899C-Diorin `1296971795644150` · USD · attribution 7d_click + 1d_view (from `learning_stage_info`) · **Store** diorin.com, Shopify bound (`get-shop-info` confirmed), INR · **FX** ₹83/$1 vault convention (`ads-skills-context/diorin.md` says ~₹88; MER below uses 83, ~5% lower at 88) · **Window** 7d = 2026-09-28 → 2026-10-04 (IST days) · Pulled 2026-10-05.
**Method gap:** the `meta-audit` skill points to `../_meta-ads-kit/references/` (thresholds, math, structure). That folder does not exist in this vault. Thresholds below come from `01-Diorin/system/ad-rules.md` and Marketing-Expert-Kit 21, not the skill's own kit.
**Not set:** loss cap and account average CPP (no criteria file). Breakeven ROAS 2.0 / target 2.5 from `context/economics.md`.

## Bottom line

Account is far below breakeven and nothing is near a scale or kill gate yet. Do not raise budgets. The problem is the funnel and unit economics, not one campaign.

| Metric (7d) | Value | vs breakeven 2.0 |
|---|---|---|
| Spend | $158.62 (~₹13.2K) | — |
| Meta purchases / value | 10 / $74.27 | — |
| Meta ROAS | **0.47** | 🔴 |
| Meta CPA | **$15.86** | max affordable ≈ $3.64 (below) |
| Store net sales / orders | ₹12,158 / 19 | — |
| Store net MER (all orders, organic included) | **0.92** | 🔴 |

Affordable CPA: 7d store net ₹603/order × 50% margin = ₹302 ≈ $3.64 (same method as [[daily-check-2026-10-03]] daily check). CPA is ~4.4× that. Yesterday (Oct 4): spend $37.71, Meta ROAS 0.58, 3 purchases; store 4 orders ₹2,989 net, MER 0.95.

## Verdicts

Spend gate per `ad-rules.md`: ≥₹15K in 7d (~$180) before any scale/kill. No live entity has reached it, so every row is WAIT, not kill.

| Entity | Verdict | Trigger | Spend (7d) | Exact action |
|---|---|---|---|---|
| `New Sales Campaign` `120249377106550576` ACTIVE | **WAIT / hold** | ROAS 0.59, CPA $12.35, 6 purchases, freq 1.49 | $74.09 | No change. Budget was doubled $10→$20 on Oct 2 (activity log), ad set still `LEARNING` with 3 conversions. Review Oct 9 |
| `DIO \| Sales \| 799 Hook Videos vs Statics` `120249413101780576` ACTIVE | **WAIT** | ROAS 0.18, 1 purchase, CPA $46.91 | $46.91 | No change. Review Oct 9 (7 days after Oct 2 start). `v_bracelet` $18.04 → 0 purchases, `v_mix` $18.93 → 1; sub-gate, do not pause single ads inside a working ad set (Kit 21 §7) |
| `New Sales Campaign - Copy` `120249411846660576` PAUSED | Done | Duplicate of parent, ROAS 0.70 on $21.16 | $21.16 | Paused Oct 3 7:20 PM via MCP. Keep paused |
| `Catalog Best Seller Top40` `120249281898610576` PAUSED | Info | 28d ROAS 1.13, CPA $13.41, CTR 2.85% on $93.90 | 28d only | Best recent ROAS but still < 2.0. Not a scale signal |
| `Mangalsutra 2@699` `120249272537940576` PAUSED | Info | 28d ROAS 0.76, CPA $9.72 | 28d only | Leave paused |

Ad level (7d, all sub-gate): `New Sales Ad` 6 purchases $60.89 ROAS 0.72 · `v_mix` CTR 2.71% (landing-page rule applies: CTR ≥2% with 1 purchase is a site/checkout problem, not a creative kill) · `v_necklace` paused Oct 3 (CTR 0.52%) · `v_earrings` $3.87, `v_rings` $2.47 starved by the other two.

## Structure and health

- `ads_get_errors` on both active campaigns: none. No disapprovals found.
- Frequency 1.2–1.5 on every entity: **no creative fatigue**. Account CTR slid 2.05% → 1.13–1.34% across the week, but with low frequency that is mix shift, not fatigue.
- **Hook campaign name is false:** it holds 5 video ads, no statics ad set. Per the Oct 3 daily check, 3 static creatives and a v1 video set were built Oct 1 and never used (not re-verified today). Build the statics ad set or rename; otherwise never report this as a video-vs-static result.
- Active daily budget ≈ $35 (~₹2.9K/day, ~₹87K/month) vs the ₹4–8L/month range in `ad-rules.md`. Do not "fix" that by spending more while ROAS is 0.47.
- Meta opportunity score 95. Recommendations (Advantage+ catalog; Maximize value on old paused ad sets) are low-value: the value-goal ones point only at paused ad sets. Not acting on them.
- Daily performance trend tool returned no data for ad level; trend read from the daily series instead.

## Store-side items (from store query today, plus the 10-03 note)

- Verified today: Oct 3 `total_sales` −₹606.62 vs net ₹272.78 (a refund/expired-cart day); Oct 1–4 volume 3–5 orders/day.
- Carried from [[daily-check-2026-10-03]], **not re-verified today:** two EXPIRED checkouts at ₹2,118.60; empty `order_referrer_source` on all orders (paid vs organic not separable); COD share and RTO % untracked.

## What Mehul needs to do

1. **Change nothing in Meta until Oct 9.** Both live campaigns are under the spend gate and in learning. A budget raise now repeats the Oct 2 mistake.
2. **Fix the hook campaign's test design:** build the statics ad set or rename the campaign (needs your OK; it is a build, high-risk).
3. **Investigate the checkout leak before more creative:** Hook campaign logged 25 ATC on Oct 2 with 0 purchases; identify the ₹2,118.60 expired checkouts and the Oct 3 refund; fix order attribution (UTMs).
4. **Set a loss cap** for this repair phase (none recorded). The skill cannot test "past the loss cap" without it.
5. **Decide whether the vault should hold the `_meta-ads-kit` references** the skill expects, or keep using `ad-rules.md` + Kit 21.
6. **Oct 9 review:** if 7d spend hits ~$180 and ROAS stays <1.2, kill that campaign per `ad-rules.md`; if the account still has MER <2.0 and CPA > $3.64 the Phase 4 gate in [[2026-10-02-brand-audit]] stays shut.

## Unverified

Account timezone this run; contribution margin, RTO %, repeat rate (all untracked); whether the unused statics still exist; loss cap; FX rate.

## Action executed 2026-10-05

Mehul approved: `DIO | Sales | 799 Hook Videos vs Statics | Purchase | Oct26` `120249413101780576` set ACTIVE → PAUSED via Ads MCP, read back as PAUSED. Reason: campaign holds no statics ad set, cannot answer its own test; ROAS 0.18 on $46.91. Ads kept, not deleted. Only `New Sales Campaign` ($20/day) remains active. Relaunch as a real video vs static test after the checkout leak is fixed.
