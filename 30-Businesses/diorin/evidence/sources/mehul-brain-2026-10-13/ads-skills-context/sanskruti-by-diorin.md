---
title: Ads Skill Context — Sanskruti by Diorin
type: skill-context
brand: Sanskruti by Diorin
updated: 2026-09-24
---

# Sanskruti by Diorin: ads skill context

> Pointers first. If a value here disagrees with the canonical file, the canonical file wins; fix this file.

## Read these at run time (canonical)

| What | File |
|---|---|
| Brand → account routing | `01-Diorin/META-ADS-ACCOUNT-ROUTING.md` |
| Economics | `01-Diorin/Diorin/context/economics.md` (shared with Diorin) |
| Sub-brand notes and seasonal research | `01-Diorin/sanskrutibydiorin/AGENTS.md`, `festival-research/SEASONAL-RESEARCH.md` |
| Daily-check history | `01-Diorin/sanskrutibydiorin/daily-checks/` |
| Kit method | `00-Shared/Marketing-Expert-Kit/00-start-here.md` |

## Slots (re-verify live on each run)

| Slot | Value |
|---|---|
| Meta ad account | `1562516501912448` (DN4899C-RakhiByDiorin), **USD** |
| Canonical pixel (dataset) | `1046030481714187`, used by the Navratri Collections campaign built 2026-09-22. Confirm it is receiving events on the first run (`ads_get_dataset_stats`) |
| Store | Shopify `rakhibydiorin.com` (`n6e1ap-z2.myshopify.com`), INR. The Shopify MCP may be authed to diorin.com: use `switch-shop` knowingly |
| Store-data gotcha | On this store the checkout-completion session metric always reads 0. Count orders from `orders` |
| Operating ROAS target | 5.0 (2.0 breakeven, 2.5 floor). Source: the daily-ads-check config |
| FX | ~₹83–88 / $1 (state it in every note) |
| Paid notes folder | `01-Diorin/sanskrutibydiorin/` |
| Launch-approval owner | Mehul |

## Brand-specific notes for planning
- Traffic objective never paid back on this account ($332 → 1 purchase). Winners sat in the $1.87–4.75 CPM band.
- Front-load fix used on 2026-09-22: `pacing_type: ["standard"]` + `start_time` 00:00 IST. Day 1 then paced normally across the full day.
- Stock depth is thin (seasonal SKUs around 10 units each). The stock check in gate D matters here.

Up: [ads-skills-context index](README.md)
