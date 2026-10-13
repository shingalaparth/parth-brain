---
title: Launch Note — Catalog Best Seller Top40
type: launch-note
skill: d2c-ads-launch
brand: Diorin
updated: 2026-09-24
status: ACTIVE; delivery from 2026-09-24 12:25 IST (owner waived the 00:00 start)
---

# Launch note: Catalog Best Seller Top40

**Account** `1296971795644150` (USD, IST) · **pixel** Diorin 3.0 `1101141849025942` · **catalog** `999720785713906` · **product set** `1587543433121583` (40 products, 79 in-stock variants).
**Plan basis:** [[2026-09-24-catalog-video-roas3-plan]] plus owner decisions in chat on 2026-09-24 ($60/day, Top-40 set, day-3 stop rule). There was no formal Launch Spec because this campaign predates `d2c-ads-plan`; the spec below was reconstructed from those decisions.

## History
The campaign was first activated at 11:13 IST on 2026-09-24, mid-day, with no spend cap. That is incident #11. It spent $0 because the ad was still in review. The `d2c-ads-launch` audit then:
- added a $180 spend cap, which auto-paused the campaign;
- paused the old ad set (Meta will not change the start time of an ad set it considers started);
- rebuilt the ad set and ad scheduled for 00:00 IST on 25 Sep.

## Gate table (2026-09-24 ~12:15 IST)

| Gate | Result | Evidence |
|---|---|---|
| A Account and money | PASS* | Account active. Live alongside: Mangalsutra Sales ($24/day). Total exposure $84/day ≈ ₹2.2L/month, under the ₹4–8L ceiling. *Account spending limit to be confirmed by the owner in Billing |
| B Pixel | PASS | 3.0 received PageView, ViewContent, ATC and IC in the last 24h. Channel = 3.0, no hard-coded pixel (site check earlier today). Purchase dedup verified earlier today |
| C Catalog | PASS | Catalog connected to 3.0. 595 source items = published variants. Set has 79 items, all in stock and eligible. Ghosts: page 1 all hidden (53 hidden today). Prices: 6 of 6 match between catalog and site |
| D Site and checkout | PASS | /collections/best-seller loads with 40 products in rank order. No promo in the ad. COD is working (cod_purchase events). Stock covers several times the planned purchases |
| E Economics | PASS | AOV ₹1,100 × 50% gives breakeven CPA ₹550 ($6.25). Loss cap $180. Worst day $105. Worst week: Thu–Sat prorated, about $180 (plus Meta's 25% mid-week flex), and hard-capped at $180 total by the spend cap |
| F Structure | PASS | OUTCOME_SALES, CBO $60, highest volume, Purchase + product set, broad India with Advantage+ audience, FB+IG only (no Audience Network), 7d click / 1d view |
| G Creative and identity | PASS* | Copy says "from ₹799": true, lowest set price is ₹799. "COD available": true. Identity was accepted after the connector reconnect. Catalog URLs carry `utm_source=facebook`. *AI-disclosure left unset; the creative uses catalog product photos |
| H Pacing | PASS after fix | Spend cap $180 added. New ad set starts 2026-09-25 00:00 IST, pacing standard (confirmed in the create spec) |
| I Incident checks | PASS | #1 and #11 fixed by gate H. #3, #4, #5 and #6 pass. #7 not applicable (no promo). #9 identity resolved |

## Read-back (live API)

| Field | Spec | Live |
|---|---|---|
| Campaign `120249281898610576` | Sales, CBO $60, spend cap $180 | OUTCOME_SALES · $60 · cap $180 · Highest volume · **PAUSED** |
| Ad set `120249282605660576` (new) | Purchase on 3.0 + set 1587543433121583, start 25 Sep 00:00 IST | matches · start `2026-09-25T00:00+0530` · **PAUSED** |
| Ad `120249282615620576` (new) | creative `1423979517460742` | created · **PAUSED** |
| Old ad set `120249281900120576` / ad `120249282348170576` | retire | **PAUSED** (never delivered) |

## Launch-watch triggers (to be agreed)

| When | Trigger | Action |
|---|---|---|
| T+60 min after the first delivery | spend >15% of $60 (>$9) | alert; pause if still over at the next check |
| T+60 min | spend >25% (>$15) | pause, resume 00:00 the next day |
| later checks | pace ratio = spend ÷ ($60 × fraction of the day) >1.5 → alert; >2.0 or spend ≥$60 before 16:00 → pause, resume 00:00 | per the skill |
| any check | ≥$6.25 spend with 0 LPV; CPM junk; <50% of clicks reach the landing page | pause |

Reviews: **Day 3 = 27 Sep**. If there are fewer than 8 Shopify orders at about $180 spend, stop and review; the spend cap stops it there anyway. **Day 7 = 1 Oct.** Any scaling goes through the Kit 12/21 gate.

## Approval
Mehul, 2026-09-24 ~12:35 IST: *"Please activate this ... Now you can activate this campaign and set up this schedule to check yourself and remind me."* Activated campaign `120249281898610576`, then ad set `120249282605660576`, then ad `120249282615620576`, all ACTIVE.

## Waived risk (gate H step 1), recorded verbatim
Mehul, 2026-09-24 ~12:15 IST: *"I warned you can start the campaign today ... Please start from today itself. ... I don't think so it will spend more amount ... So please start and check for two days."*
Action: ad set `120249282605660576` start moved from 2026-09-25 00:00 to **2026-09-24 12:25 IST** (it had not started yet, so the edit was allowed) and renamed "... Start 24Sep 12:25". The $180 spend cap and standard pacing remain. Mid-day front-load risk accepted by the owner; covered by the watch below.

## Launch watch log
- Scheduled check: **daily at 14:30 and 19:30 IST**, task `diorin-catalog-top40-daily-watch` (cron `30 14,19 * * *`, from 2026-09-24). Push notification only on AMBER/RED; pace measured against $2.50 per active hour. It stops by itself once the campaign is paused or capped. The 4 earlier one-time tasks are disabled. Disable the daily task after the Day-3 review (27 Sep) unless the owner wants it kept.
- 2026-09-24 14:37 IST: scheduled run FAILED (no data). The task ran in "don't ask" mode with no tool approvals, so Meta, Shopify, Edit and Push were all denied. Nothing was checked or logged by the task.
- 2026-09-24 15:29 IST (manual, main session): spend $12.46 in ~3.1h active (pace 1.6×), impr 6,228, CPM $2.00, link clicks 115, LPV 81 (70%), ATC 11, Meta purchases 0 (catalog), Shopify orders today 1 (₹592), lifetime $12.47/180, Mangalsutra spend $11.65 (1 purchase). Old ad set ARCHIVED ($0.01). AMBER (pace >1.5), but path healthy: 70% of clicks land and 11 ATCs. No pause.
- 2026-09-24 15:38 IST (manual): catalog spend $13.37 (~3.2h, pace 1.7×), CPM $2.04, clicks 126, LPV 86 (68%), ATC 12, IC 1, purchases 0. Mangalsutra: V1 $5.95 / 10 ATC / 4 IC / 1 purchase; V2 $6.42 / 1 ATC / 0 purchases. Shopify orders today 1. Opportunity score 54; top rec = AI backgrounds on the catalog ad (+36 pts), deferred (no edits in the first 72h; product-accuracy risk). No changes.
