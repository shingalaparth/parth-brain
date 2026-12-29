---
id: 0b5b3f98-cd73-4fc3-ba68-223e99ed9b95
title: "Diorin ads report 23 Dec 2026 - last 30 days, Meta and Shopify"
type: evidence
summary: "Meta (account 25809647898640333) and Shopify (diorin.com), 23 Nov-22 Dec 2026, read 2026-12-23: campaigns, ads, ROAS, state, scale/hold/stop, what was not seen"
area: diorin
up: "[[Diorin evidence|Diorin — Evidence]]"
status: active
created: "2026-12-23"
updated: "2026-12-23"
visibility: private
---
Up: [[Diorin evidence|Diorin — Evidence]]


# Diorin ads report, 23 Dec 2026

**Scope:** Diorin only, Meta ad account `25809647898640333`, 23 Nov to 22 Dec 2026 (30 closed days, today left out). Read-only: nothing was changed. Claims: measured unless marked.

## Sources and read time
- **Meta Ads** (official connector), read 2026-12-23: campaigns, 63 ads with spend, ad state, errors, opportunity score. Meta's own attribution; purchases and value are what Meta credits.
- **Shopify** diorin.com (INR, IST), read 2026-12-23, same dates: all store orders and sales.
- **Breakeven ROAS about 2.0 and target cost per order Rs 331:** reported (Diorin 9 Dec note and the M4 check skill, from Mehul's notes); not re-checked.

## Account totals (ads with spend, sum of ad rows)
| | Meta | Shopify |
|---|---|---|
| Spend | Rs 94,496 | not applicable |
| Orders | 164 purchases | 145 orders (all channels) |
| Sales | Rs 110,811 purchase value | Rs 119,788 total sales (net Rs 117,098) |
| ROAS | 1.17 (value / spend, my sum) | store sales / ad spend = 1.27 (all orders, ads or not) |

- Meta counts more purchases (164) than the store has orders (145). The cause was not checked.
- Meta credits Rs 110,811 of the store's Rs 119,788 (93%). The store also has orders that are not from ads, so Meta likely credits some sales it did not cause. Not proven.
- Not seen: which Shopify orders came from which ad. The Shopify campaign-attribution query returned no rows.
- Store orders by week (Shopify): 23 Nov 5, 30 Nov 22, 7 Dec 32, 14 Dec 58, 21-22 Dec 28 (two days).
- Shopify sales channels in the window: "tracking app" 97 orders, "Diorin: FV3" 48. What each channel is was not checked.

## Ad score
- Meta **opportunity score: 87 out of 100** (account level only). Meta's recommendations: send Facebook Login ID with Purchase (+5 points), combine 4 similar ad sets (+2), Advantage+ audience on 2 ad sets (+1). Meta's own advice, not verified here.
- No delivery errors on the 3 main campaigns checked. 3 old Instagram follower ads show **DISAPPROVED** (campaign paused).
- Meta's creative quality ranking and 3-second hook rate: **not seen** (the hook field came back empty).

## Campaigns
| Campaign | State | Spend | Orders | ROAS | Cost per order |
|---|---|---|---|---|---|
| DIO M4 Prospecting CBO | active, Rs 8,250/day, cap Rs 140,000 | 81,556 | 159 | 1.34 | 513 |
| Sales Campaign (from 20 Dec) | active, Rs 1,500/day | 4,281 | 7 | 1.18 | 612 |
| New Traffic Campaign (from 12 Dec) | active | 5,265 | none (traffic) | n/a | n/a |
| New Sales Campaign (15 Dec) | paused | 2,000 | 1 | n/a | 2,000 |
| DIO M4 Retention | paused | 1,644 | 0 | 0 | n/a |
| Hiring Surat staff (Oct) | paused | 1,541 | 0 | n/a | n/a |
| IG Follower Growth | paused | 893 | 0 | n/a | n/a |

- **Config drift:** the M4 check skill says Rs 3,000/day and a Rs 21,000 cap. Live is Rs 8,250/day and Rs 140,000. Live values used.
- **Cap:** M4 spent Rs 81,556 of Rs 140,000 since 3 Dec; Rs 58,444 left, about 7 days at Rs 8,250/day (my arithmetic).
- Traffic campaign: 11,953 landing page views, 3 add-to-carts, 0 orders, Rs 0.44 per page view.

## Creatives (Prospecting and Sales campaigns, 30 days)
Verdicts follow the Meta audit and M4 check rules: suggestions only, Mehul decides. "Last 7 days" = 16-22 Dec.
| Ad | State | 30-day spend / orders / ROAS | Last 7 days | Verdict |
|---|---|---|---|---|
| Married 5 Locker (P04) | active | 15,523 / 54 / 2.41 | 15,363, 54 orders, cost 284, ROAS 2.44 | **SCALE candidate**: above breakeven and under Rs 331 |
| Married 4 Sone Jaisa (P04) | active | 13,709 / 32 / 1.59 | 5,995, 20 orders, cost 300, ROAS 2.42 | **HOLD**: 30 days weak, last 7 days strong |
| preeeverse influencer (P08) | active | 6,950 / 16 / 1.28 | 6,322, 16 orders, ROAS 1.41 | **HOLD, watch**: below breakeven but a big share; the rule says lower its share, never pause |
| Married 2 Box Mein Ya Gale Mein (P01) | ad set paused | 19,402 / 26 / 0.96 | 2,668, 7 orders, ROAS 1.44 | **STOP** (already paused) |
| Married 1 Shine Chali Jati Hai (P01) | ad set paused | 9,356 / 14 / 1.10 | 353, 0 orders | **STOP** (already paused) |
| New Sales Ad - Copy (Sales Campaign) | active | 4,281 / 7 / 1.18 | same (3 days old) | **WAIT**: under 7 days |
| Married 5 copy (P11) | ad set paused | 2,153 / 6 / 0.93 | same | stopped |
| Burned 2 Photo Mein Kuch Aur (P02) | ad set paused | 1,912 / 3 / 1.10 | 873, 1 order | stopped |
| Kitne Haathon Se (P03) | ad set paused | 1,787 / 2 / 0.56 | 137, 0 | stopped |
| Finally salary aa gayi (P07) | ad set paused | 1,038 / 2 / 2.41 | 0 | too small to judge |
| No order with Rs 700 or more spent | paused | P09 Static Build Your Own 913, SF Cafe 848, P10 Married 5 copy 712, D1 Ad 2 Real Product 710 | | stopped |

- **Too early to judge** (all under Rs 300 spent): the 6 new static ads (18 Dec), creators P12 and P13 (21-22 Dec; one creator ad shows 1 order on Rs 197, too small to count), Creator 2 and 3.
- Married 5 Locker went from 0 orders on Rs 391 (17 Dec note) to the best ad. It has been live since 12 Dec, so nearly all its data is the last 7 days.
- Ad sets P01, P02, P03, P05, P06, P07, P09, P10 and P11 are paused (read from ad status). The ads that show as active sit in P04, P08, P12 and P13.

## Not seen
Hook rate; Meta quality ranking; which store orders came from which ad; the other Diorin accounts (Rakhi By Diorin, Diorinrakhi, two read-only Diorin copies, a USD Rakhi account); store profit (cost of goods, returns); results older than 23 Nov.

Earlier snapshots: [[2026-12-21-diorin-meta-results-last-week-14-20-dec-and-new-campaigns|21 Dec]] · [[2026-12-17-avatar-ads-hook-rate-and-results-by-creative-17-dec|17 Dec]].

## Linked from
<!-- links.py: notes that link here, kept by `python 90-System/tools/links.py fix`; do not edit by hand -->
- [[2026-12-28-the-musk-method-one-bottleneck-a-week-nicolas-ibarra|The Musk Method: one bottleneck a week (Nicolas Ibarra)]]
<!-- /links.py -->
