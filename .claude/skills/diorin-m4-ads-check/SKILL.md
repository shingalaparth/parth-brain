---
name: diorin-m4-ads-check
description: Read-only check of the Diorin INR Meta account (25809647898640333) the way Sam Piliero's M4 course says to. Daily mode catches broken things only (rejected/limited ads, spend not delivering, a day above 175% of budget, lifetime spend near the spend cap, pixel/Purchase missing). Thursday mode adds weekly decision suggestions from Sam's pause / maximum-budget / retention-frequency rules plus the 10 Dec stop line. Never acts. Output is a short phone summary. Use when asked to "run the M4 check", "check the M4 campaigns", "Sam's weekly check", or by the VPS timer.
---

> **Copied into Parth Shingala's brain on 2026-12-17 from Mehul's vault (read-only source). Paths on this Windows PC:**
> - Mehul's notes (`01-Diorin/`, `00-Shared/`, `06-MLabs/`…) → read them in Mehul's live brain `E:\Business\Brains\mehul_brain\` at the same path (read-only; updated by GitHub pull).
> - `/Users/mehulkalathiya/Downloads/Diorin Creative/` → `E:\Z temps\Diorin Creative\` · logos `D:\Editing Project\Diorin\Logo\` · Mac-only paths (CoWork, HyperFrames plugin cache, Mangasutra Edit) are not on this PC.
> - Write new work into Parth's brain (`30-Ventures/<venture>/` for own ventures, `35-Work-for-Others/<business>/` for Diorin, `30-Ventures/<venture>/clients/<client>/` for a venture's clients, `35-Work-for-Others/clients/<client>/` for Parth's own clients), tasks, projects and decisions into that business's own `tasks/`, `projects/`, `decisions/` (`add.py` does it); log every activity with `add.py log`. **Never write into `E:\Business\Brains\mehul_brain`.** Live ad-account changes need the owner's OK.
> - **Reading vs writing:** read Mehul's files where they are (read-only). When this skill says to append to or update a file in Mehul's brain, write that row or note into Parth's brain instead, using Parth's folders: `06-MLabs/...` → `30-Ventures/mlabs-growth/` (HiveBundles products → `30-Ventures/hivebundles/`), `01-Diorin/...` → `35-Work-for-Others/diorin/`. Data and scans go in `evidence/`, plans and reviews in `strategy/`, decisions in `decisions/` (`add.py new decision`). Create the folder with its folder note (named after the folder) if it is missing.

# Diorin M4 ads check

Read-only. **Never** pause, activate, edit or create anything in Meta or Shopify. Suggestions only; Mehul decides.

Up: [Hermes jobs index](../../../05-Automation/hermes/jobs/_index.md) · job spec `05-Automation/hermes/jobs/diorin-m4-ads-check.md`

## 0. Fixed config

| Item | Value |
|---|---|
| Meta account | `25809647898640333` (INR). Use the ID, never the name. No other account. |
| Pixel | `1470380767995225` |
| Prospecting | `DIO · M4 · Prospecting CBO` `120248333338910068`, ₹3,000/day, spend cap ₹21,000 |
| Retention | `DIO · M4 · Retention` `120248333338990068`, ₹500/day, spend cap ₹5,000 |
| Live since | 4 Dec 2026 00:00 IST |
| Target CPA | ₹331 (M4 plan, king goal). 3× = **₹1,000** (plan rounds 993 up). Breakeven CPA ₹350-413 |
| Store | Shopify `diorin.com` (diorin-design.myshopify.com), INR. Shopify UTM orders beat Meta purchases |
| Sources | `00-Shared/m4-method.md` §3, §3b, §4 · Sam lessons 40, 41 · `01-Diorin/Diorin/Ads-Log/2026-12-03-m4-prelaunch-review.md` · `01-Diorin/Diorin/ads-research/campaign-plans/2026-11-27-m4-prospecting-cbo-plan.md` §8 |

If a campaign's budget or cap read live differs from this table, use the live value and say "config drift: <field> table X, live Y".

**Mode:** Thursday (IST) = DAILY + WEEKLY. Any other day = DAILY only. The caller may force `mode=weekly`.

`D` = yesterday IST (closed day). Never judge from today's partial data.

## 1. Pull (one `client_conversation_id` for all Meta calls; batch independent calls)

1. `ads_get_ad_accounts` → `25809647898640333` must be ACTIVE and `is_queryable`. If not: output `🔴 BLOCKED: <reason>` and stop.
2. Campaigns, `object_ids` = both IDs:
   - `date_preset=maximum`, fields `id,name,effective_status,delivery,daily_budget,spend_cap,amount_spent,omni_purchase,cost_per_omni_purchase,start_time` → lifetime spend vs cap.
   - `time_range={D..D}` same fields + `frequency` → yesterday's spend.
3. Ads, `level=ad`, filter `campaign.id IN [both]`, `time_range={D..D}`, fields `id,name,adset_name,campaign_id,effective_status,delivery,amount_spent,omni_purchase`.
4. `ads_get_errors` `entity_ids=[both campaign IDs]`.
5. `ads_get_dataset_stats` dataset `1470380767995225`, `granularity=day`, last 3 days (Unix seconds), `aggregation=event`.

WEEKLY adds:

6. Ads, same filter, three windows: last 14d, last 7d, last 3d (closed days only: `time_range` ending D), fields `id,name,adset_name,campaign_id,amount_spent,omni_purchase,cost_per_omni_purchase,purchase_roas`.
7. Ad sets of prospecting, last 7d, fields `id,name,amount_spent,omni_purchase,cost_per_omni_purchase,purchase_roas`.
8. Retention campaign, frequency for last 7d and last 30d (ad set level is fine).
9. Shopify (if reachable; `get-shop-info` first, must be diorin.com): orders since 4 Dec 2026 whose UTM shows Meta (`utm_medium=paid_social` or source facebook/instagram/fb/ig). Use `run-analytics-query` grouped by UTM if it works, else `list-orders` and read landing site / UTM. Count orders and revenue for prospecting (`utm_campaign` contains "Prospecting") and total. If unreachable, say "Shopify unavailable; using Meta purchases (attributed, not store truth)".

## 2. DAILY checks — flag only what is broken

| # | Check | Flag when |
|---|---|---|
| D1 | Rejected / limited ads | any ad `effective_status` DISAPPROVED, WITH_ISSUES or PENDING_REVIEW > 24h, or `delivery` shows limited/error; any `ads_get_errors` row |
| D2 | Not delivering | a campaign ACTIVE with yesterday spend < 20% of its daily budget, or ₹0 |
| D3 | Overspend | yesterday spend > 175% of daily budget (₹5,250 prospecting, ₹875 retention) |
| D4 | Near the cap | lifetime spend (maximum) ≥ 80% of `spend_cap`: say ₹ left and days left at current pace. ≥ 100% = campaign stopped by cap |
| D5 | Pixel / Purchase | yesterday PageView = 0 or Purchase = 0 on the pixel while prospecting spent > ₹1,000; or no events at all |

"Learning limited" on a pack is expected in a CBO and is **not** a flag (plan §6).

## 3. WEEKLY suggestions (Thursday) — Sam's rules, suggestions only

Order: read 14d, then 7d, then 3d. A pattern must hold on the 7d window (14d if available). Never suggest from 3d alone.

- **Default is do not pause.**
- **Pause an ad** only if its CPA is steadily ≥ ₹1,000 (3× target) on 7d *and* 14d (or 7d with the 3d not better), **and** its 7d spend < 10% of prospecting budget (₹300/day = ₹2,100 per 7 days at ₹3,000/day). An ad with ₹1,000+ spend and 0 purchases counts as CPA ≥ ₹1,000.
- **Never pause** an ad taking ≥ 10% of the budget, even if bad. Instead suggest a **maximum spend % on its pack** a bit below its current share (course: 20% → 10-15%).
- **Losing pack** (pack CPA ≥ ₹1,000 on 7d while taking a big share): suggest lowering its maximum budget share, never pausing it.
- **No micro-cuts:** don't suggest pausing ads with tiny spend to save small amounts.
- **Lean further to don't-pause** if in the window there was an offer change, tracking/pixel change, a big upload of new ads, a sale or tentpole. Check the newest 2 files in `01-Diorin/Diorin/Ads-Log/` and say what you found.
- **Retention:** flag if 7d frequency > 4 or 30d frequency > 15 → suggest cutting retention budget. Retention is judged on frequency, not ROAS.
- **Stop line (ours, not Sam's), Thu 10 Dec only:** if prospecting lifetime spend ≥ ₹11,000 and Meta-UTM Shopify orders < 11 → **recommend pausing prospecting** (owner approves). If Shopify is unavailable say the stop line cannot be graded on store truth and give the Meta-purchase reading as a proxy.
- Anything a rule doesn't cover: no suggestion.

## 4. Output — the phone summary (this is the final message, nothing after it)

Plain text, max ~12 lines, no tables, numbers in ₹ with window stated.

```
Diorin M4 · <DAILY|WEEKLY> · D=<date>
<🟢 nothing broken | 🔴 N issue(s)>
Prosp: ₹<D spend>/₹3,000 · life ₹<x>/₹21,000 · <n> Meta purch
Ret: ₹<D spend>/₹500 · life ₹<x>/₹5,000 · freq7d <f>
🔴 <one line per flag: what, entity ID, number vs threshold>
WEEKLY:
1. <suggestion: action, entity ID, evidence 14d/7d/3d, rule>
Stop line: <pass|fail|n/a> (<spend> spent, <orders> Meta-UTM orders)
Suggestions only. Nothing was changed.
```

If nothing is broken on a daily run, still output the 3 status lines (Mehul asked for a message after every check).

## 5. Never

- Never call any `ads_*` tool that writes (`ads_update_entity`, `ads_activate_entity`, `ads_create_*`, `ads_duplicate_entity`, delete, catalog/pixel writes).
- Never put customer names, phones, emails or addresses in the summary. Order counts only.
- Never claim RTO or contribution margin (not tracked).
