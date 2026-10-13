---
title: Daily Checks — Index (Diorin)
type: index
updated: 2026-10-03
---

# Daily Checks — Index (Diorin)

Short daily account checks for **DN4899C-Diorin** (`act_1296971795644150`, USD, timezone `Asia/Kolkata`) and the diorin.com store (GA4 property `513237781`). Each note covers the previous day's performance and the actions for today. Newest last.

**How these get produced:** run the [[00-Shared/daily-ads-check/SKILL|daily-ads-check skill]] — Section 0 carries the Diorin config, Section 1b the Windsor pull recipe.

> ℹ️ **As of 2026-10-01 the Meta Ads MCP reaches this account** (activity log + Opportunity Score available). Notes through 2026-08-09 were Windsor-only and had neither.

**Not to be confused with** [[sanskrutibydiorin/daily-checks/_index|the Sanskruti by Diorin daily checks]] — different account, different connector, different currency.

| Date | Note | What's in it |
|---|---|---|
| 2026-08-06 | [[daily-checks/daily-check-2026-08-06\|Daily Check 2026-08-06]] | **Baseline note.** Account dark Aug 1–4 ($0.00, four days), restarted Aug 5 at $66.67 — **blended gross ROAS 2.11, the only day above 2.0 breakeven in 14 days.** But the dark window doubles as a free holdout: organic runs 0.67–1.0 orders/day, so **incremental ROAS is 1.94–2.01**, sitting on breakeven. New P0s: the blackout is unexplained, and spending-limit headroom is $494 (96.6% of the cap consumed). GA4 traffic data proven unusable. |
| 2026-08-07 | [[daily-checks/daily-check-2026-08-07\|Daily Check 2026-08-07]] | **Aug 6 = first profitable day. Meta ROAS 2.36, blended 3.20, incremental 2.99–3.07 — clears the 2.5 target.** Same 9 orders on 18% less spend; CPA $6.07. `S  june-Cat-ADV` reversed 1.03 → 2.24 and took 6 of 9 orders — **the 3-day rule prevented a bad kill.** Both campaigns now above breakeven. ⚠️ **Corrects yesterday's blended-ROAS headline** — GA4 restated Aug 5 down 25%, so Aug 5 was 1.76, not 2.11. |
| 2026-08-08 | [[daily-checks/daily-check-2026-08-08\|Daily Check 2026-08-08]] | *(written retroactively 08-09)* **Aug 7 back below breakeven — Meta ROAS 1.80, blended 1.81, 8 orders, CPA $6.64.** A soft-traffic day (fewest clicks/LPVs, dearest clicks); per-visit conversion actually rose. `CC IMGES` carried it (2.87, 3rd day up); `S june-Cat-ADV` the drag (0.84). ⚠️ **Corrects the 08-07 headline** — GA4 backfilled Aug 6 down from $174.89 to $129.33, so Aug 6 blended was **2.37, not 3.20**, with **zero organic cushion** (Meta = 99.7%). |
| 2026-08-09 | [[daily-checks/daily-check-2026-08-09\|Daily Check 2026-08-09]] | **Aug 8 = worst day since the restart — ROAS 0.73, blended 0.74, 4 orders, CPA $12.66.** Two straight sub-breakeven days; break is at IC→purchase (small-n + tired June/July creative). Delivery & traffic fine. **Action plan: raise spending limit (~$16k, headroom only $535/7.9 days), launch the [[rakhi-statics-campaign-plan\|Rakhi SisterGift statics]] at ₹1,500/day, hold `S june-Cat-ADV` one more day then kill→reallocate, don't touch `CC IMGES`.** No video campaign is running — nothing to close. |
| 2026-10-01 | [[daily-checks/daily-check-2026-10-01\|Daily Check 2026-10-01]] | **Sep 30: ROAS 0.58, 1 order, CPA $12.70 — account down to ~$10–13/day** after Catalog Top40 and Mangalsutra 2@699 were paused (spend −66% Sep 25–27 → Sep 28–30; orders fell with it, delivery not site). 6-day ROAS 0.99; lifetime 1.05 (gross). Click→LPV broke on the paused `New Sales Ad - Copy`. Two overlapping $10/day campaigns now live. First note since 08-09; first via Meta MCP. |
| 2026-10-03 | [[daily-checks/daily-check-2026-10-03\|Daily Check 2026-10-03]] | **Oct 2: Meta ROAS 0.57, blended MER 0.92 once one EXPIRED ₹2,118.60 checkout is removed; 7-day CPA $16.09 vs $3.64 affordable — 4.4× over.** First session with Shopify MCP actually bound to diorin.com. Three live campaigns ~$37–39/day. P0s: the `799 Hook Videos vs Statics` campaign runs **only videos** (statics creatives built 2026-10-01, never added); the two `New Sales Campaign`s are duplicates of each other; two EXPIRED ₹2,118.60 checkouts + a ≈₹3.2K Oct 3 refund corrupt every blended number; `order_referrer_source` empty on 19/19 orders. Proposal: pause the Copy + `v_necklace`, hold the 799 test to Oct 5 under a $45 cap, scale nothing. Nothing executed. |

---

**Related:** [[context/economics|Unit Economics & Cash]] · [[00-Shared/daily-ads-check/SKILL|Daily Ads Check skill]]

## Also linked (auto, vault-lint)
### 01-Diorin/Diorin/daily-checks
- [Daily Check 2026-10-01 (Diorin)](daily-check-2026-10-01.md) — Account DN4899C-Diorin 1296971795644150 (USD, Asia/Kolkata) · Store diorin.com · FX ₹83/$1 (vault convention, 
- [Daily Check 2026-10-03 (Diorin)](daily-check-2026-10-03.md)
