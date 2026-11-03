---
title: Meta Ads Account Routing
type: account-routing
owner: Mehul Kalathiya
created: 2026-09-21
updated: 2026-10-10
status: active
confidence: high
source: Founder confirmation, 2026-09-21
tags: [meta-ads, account-routing, diorin, sanskruti]
---

# Meta Ads account routing

This is the canonical brand-to-account routing rule for Meta Ads work. Resolve
the brand first, then use the exact account ID below. Display names are secondary
because they can change.

## Required order

| Order | Brand | Meta display name | Ad account ID | Currency |
|---:|---|---|---:|---|
| 1 | **Diorin** | `DN4899C-Diorin` | `1296971795644150` | USD |
| 2 | **Sanskruti by Diorin** | `DN4899C-RakhiByDiorin` | `1562516501912448` | USD |

## Alias resolution

- “Diorin” means account `1296971795644150` unless the request explicitly names
  the seasonal sub-brand.
- “Sanskruti by Diorin” and “Rakhi by Diorin” mean account
  `1562516501912448`.
- Clear speech-to-text variants such as “Sanskuri by Diorin,” “sunscreen by
  Diorin,” or “ratty by Diorin” resolve to **Sanskruti by Diorin** and therefore
  account `1562516501912448`.
- If a request genuinely remains ambiguous after applying these aliases, ask
  which brand before reading or changing account data.

## Operating rules

- Never merge the two accounts' spend, performance, campaign, or attribution
  numbers into one brand total.
- State the account ID, currency, source system, and metric window in reports.
- Historical notes may describe connector access differently. Use this note for
  brand routing; verify current connector availability at the time of work.
- This routing rule does not authorize an external mutation. Changes to Meta
  still require Mehul's explicit execution request and the applicable approval,
  evidence, acceptance, and rollback gates.

## Provenance

Mehul confirmed this mapping and order on 2026-09-21. A live Meta Ads MCP account
listing on the same date returned both account IDs with the display names above.

Related: [[00-START-HERE]] · [[GROWTH-EXECUTION-PLAN]] ·
[[Diorin-Marketing-Brain/wiki/index|Marketing Brain Index]] ·
[[Ads-ROAS-Brain/00-Start-Here|Ads-ROAS Start]]

## Owner decision 2026-10-10 — Diorin main brand moves to the INR account

Source: Mehul, chat 2026-10-10, after a founder meeting. Plan: `Diorin/ads-research/Relaunch Plan/01-campaign-plan-full-funnel-inr-account.md`.

- **Target account:** `25809647898640333` ("Diorin", INR, business Diorin.official `1381383726829507`). Verified ACTIVE, payment method on file, queryable, 2026-10-10.
- **Effective:** when the relaunch campaigns activate. **Until then `1296971795644150` (USD) remains the live Diorin account** and the table above still applies.
- **Pixel:** Diorin 3.0 `1101141849025942` is shared to the INR account and stays canonical. Diorin 2.0 `1470380767995225` (the INR account's old pixel) remains dead.
- The USD account is owned by a Meta reseller business ("脸谱网中国区总代理" `684085081667854`), not by Diorin; after the switch it is read-only history, never deleted.
- Sanskruti routing is unchanged.
