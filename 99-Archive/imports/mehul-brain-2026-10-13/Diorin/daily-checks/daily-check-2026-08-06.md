---
title: "Daily Ad Check — 2026-08-06  (Diorin restarted Aug 5 after 4 dark days — best blended ROAS in the window)"
type: daily-check
updated: 2026-08-06
---

# Daily Ad Check — 2026-08-06  (Diorin · Aug 5 performance + Thursday action plan)

**Account:** DN4899C-Diorin (`act_1296971795644150`) · USD · timezone `Asia/Kolkata`
**Store:** diorin.com — GA4 property `513237781`
**Source:** Live pull via **Windsor MCP** — `facebook` account daily Jul 27–Aug 5, `facebook` 60-day daily series, campaign daily Jul 27–Aug 5, adset Aug 5, hourly Aug 5, lifetime spend + `spend_cap`; `googleanalytics4` daily Jul 23–Aug 5 and channel split Jul 29–Aug 5.
**Compared against:** no prior Diorin daily check — **this is the baseline note.** Every later check compares here.
**FX used:** ₹83 / $1 — the vault convention carried from the Sanskruti by Diorin notes. ⚠️ **Not re-verified this session.** All rupee figures are conversions, not measurements.

> ⛔ **The Meta Ads MCP cannot see this account.** `ads_get_ad_accounts` returns only the five Rakhi/Diorinrakhi accounts; every `ads_*` call on `1296971795644150` returns *"Ad account not found or you do not have access."* **Windsor is the only connector for Diorin.** That means **no activity log, no Opportunity Score, no delivery-error list** — rung 1 can prove *that* delivery stopped but not *who* stopped it, and rung 6 is unavailable. This is now written into the skill.

---

## Bottom line

**The account was completely dark for four days — Aug 1, 2, 3 and 4, $0.00 spend, zero impressions — and restarted on Aug 5 at $66.67.**

That is not the day's story, though. The day's story is that **the restart is the best-performing spend this account has put out in the entire pulled window.** Blended gross ROAS **2.11** — the only day above the 2.0 breakeven line in fourteen days of GA4 data. CPA **$7.41**, against $8.75–$10.42 before the blackout. LPV→Purchase **1.33%**, the best of the three comparable days.

**But 2.11 is not the number to run the business on.** The four dark days accidentally handed you a holdout test: with zero ads, the store still did **0.67–1.0 orders a day**. Credit ads only with the delta and Aug 5's **incremental ROAS is 1.94–2.01** — sitting exactly on gross-margin breakeven, not above it.

**One P0:** lifetime spend is **$13,906** against an account spending limit of **$14,400.01**. Headroom **$494** — 7.4 days at the current $66.67/day, and **2.0 days** if the account goes back to anything like its June run rate.

**And one open question that outranks everything else in this note: why was the account dark Aug 1–4?** I cannot answer it from the data. See the two hypotheses below.

---

## The 60-day context — this is a wind-down, not a blip

A 5-day window would have shown you a restart. The 60-day series shows what actually happened:

| Window | Daily spend | Daily purchases | Read |
| --- | ---: | ---: | --- |
| Jun 7 – Jul 18 (42 days) | **$165 – $510** | 12 – 46 | the account at scale |
| Jul 19 | **$74.56** | 5 | **−69% overnight** vs Jul 18's $242.57 |
| Jul 19 – Jul 28 | $70 – $179 | 5 – 20 | plateau at ~40% of scale |
| Jul 29 | $26.03 | 3 | taper begins |
| Jul 30 | $16.54 | 1 | |
| Jul 31 | $8.27 | 0 | |
| **Aug 1 – Aug 4** | **$0.00** | 1 total | **dark** |
| **Aug 5** | **$66.67** | 9 | restart at ~13% of the June run rate |

Spend has moved **30×** inside eight weeks. Any check on this account that only looks back five days will misread it.

---

## Aug 5 scorecard

`D-1` (Aug 4) is a zero-spend day, so the comparison that carries information is **Aug 5 vs the last two comparable spending days, Jul 27 and Jul 28.**

### Account level, as pulled

| Metric | Jul 27 | Jul 28 | Aug 1–4 | **Aug 5** | Read |
| --- | ---: | ---: | ---: | ---: | --- |
| Ad spend | $111.12 | $93.82 | **$0.00** | **$66.67 (₹5,534)** | restart |
| Meta-attributed revenue | $134.81 | $96.53 | $17.82 | **$116.49 (₹9,669)** | |
| **Meta ROAS** | 1.21 | 1.03 | — | **1.75** | best of the three |
| Purchases | 11 | 9 | 1 | **9** | |
| **CPA** | $10.10 | $10.42 | — | **$7.41** | ✅ best |
| Impressions | 78,252 | 105,143 | 0 | 34,582 | |
| Reach | 59,242 | 82,145 | 0 | 23,640 | |
| Frequency | 1.32 | 1.28 | — | 1.46 | up, but on ⅓ the reach |
| Clicks | 2,785 | 3,016 | 0 | 832 | |
| Landing page views | 2,636 | 2,802 | 0 | 676 | |
| Add to cart | 95 | 56 | 2 | 62 | |
| Initiated checkout | 32 | 24 | 8 | 19 | |
| CTR | 3.56% | 2.87% | — | 2.41% | 🟡 *see below* |
| CPM | $1.42 | $0.89 | — | $1.93 | 🟡 *see below* |

### …and the same thing with the traffic campaign stripped out

Jul 27–28 include `Chintan -Traffic - 24July`, a `LINK_CLICKS` campaign that bought **1,705 and 1,846 landing page views for $14.81 and $15.09 and produced zero purchases.** It is not in the Aug 5 mix. Leaving it in makes Aug 5's CTR and CPM look worse than they are and its funnel look better than it is. Sales campaigns only:

| Metric | Jul 27 | Jul 28 | **Aug 5** | Read |
| --- | ---: | ---: | ---: | --- |
| Spend | $96.31 | $78.73 | **$66.67** | |
| Revenue | $134.81 | $96.53 | **$116.49** | |
| **ROAS** | 1.40 | 1.23 | **1.75** | ✅ best |
| Purchases | 11 | 9 | 9 | |
| **CPA** | $8.76 | $8.75 | **$7.41** | ✅ −15% |
| Impressions | 70,319 | 77,073 | 34,582 | |
| Clicks | 1,245 | 1,163 | 832 | |
| **CTR** | 1.77% | 1.51% | **2.41%** | ✅ **up, not down** |
| CPM | $1.37 | $1.02 | $1.93 | up — mix shift, see rung 2 |
| Cost per ATC | $1.12 | $1.41 | **$1.08** | ✅ best |

**The CTR "decline" in the first table is an artifact.** Stripped of the traffic campaign, click-through went *up* by a third.

---

## Cross-check — Meta vs GA4, and true blended ROAS

GA4 tracks Meta closely on this property, which is worth stating because it means the store side is trustworthy where it matters:

| Day | GA4 transactions | GA4 revenue | Meta purchases | Meta revenue | Meta as % of GA4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Jul 26 | 22 | $278.44 | 20 | $269.13 | 96.7% |
| Jul 27 | 13 | $166.77 | 11 | $134.81 | 80.8% |
| Jul 28 | 9 | $96.63 | 9 | $96.53 | 99.9% |
| **Aug 5** | **12** | **$140.93** | **9** | **$116.49** | **82.7%** |

**True blended gross ROAS, Aug 5 = $140.93 ÷ $66.67 = 2.11.** Meta claims 1.75; the store saw more revenue than Meta took credit for. Across the fourteen days of GA4 data this is **the only day above the 2.0 breakeven line**:

| Day | Jul 23 | Jul 24 | Jul 25 | Jul 26 | Jul 27 | Jul 28 | Jul 29 | Jul 30 | **Aug 5** |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Blended gross ROAS | 1.26 | 1.51 | 1.69 | 1.56 | 1.50 | 1.03 | 1.20 | 0.96 | **2.11** |

⚠️ **On the GA4 currency.** GA4 stamps `currency_code: INR` on the ecommerce rows but the values are **USD** — the property's reporting currency. Proof: 12 transactions ÷ $140.93 = **$11.74 AOV = ₹975** at ₹83, inside the ₹800–1,100 band in [[context/economics|economics.md]]; Meta independently measured **$12.94** the same day. Read the field as rupees and the AOV becomes ₹11.74, which is impossible. Every GA4 figure in this note is USD.

---

## 🔬 The finding that matters most: 2.11 is not the return on the ad spend

The four dark days were a free holdout test. Nobody designed it, but it is the only clean read of Diorin's organic baseline that exists.

**With zero ad spend and zero Meta impressions:**

| Day | Spend | GA4 transactions | GA4 revenue |
| --- | ---: | ---: | ---: |
| Aug 2 | $0.00 | 0 | $0.00 |
| Aug 3 | $0.00 | 1 | $11.73 |
| Aug 4 | $0.00 | 1 | $9.63 |
| **3-day baseline** | **$0.00** | **0.67/day** | **$7.12/day** |

(Aug 1 adds 2 orders / $25.78, but it can still carry an attribution tail from Jul 31's $8.27, so the wider 4-day read of **1.0 orders/day, $11.79/day** is the conservative bound.)

**Apply it to Aug 5:**

| | Blended | Incremental |
| --- | ---: | ---: |
| Orders credited to ads | 12 | **11 – 11.33** |
| Revenue credited to ads | $140.93 | **$129.14 – $133.81** |
| **ROAS** | **2.11** | **1.94 – 2.01** |
| **CPA** | $5.56 | **$5.88 – $6.06** |

**Roughly $7–12 a day of revenue arrives whether or not you spend, and blended ROAS quietly credits it to Meta.** At Diorin's volume that gap is 8–5% of ROAS — the difference between "above breakeven" and "exactly at it."

**Caveats, stated plainly:** n = 3–4 days, it spans a weekend, and an organic baseline measured immediately after a spending account goes dark is inflated by brand recall from the previous weeks' ads — so the true steady-state baseline is probably *lower* than 0.67/day, which would push incremental ROAS *up*. This is a useful estimate, not a measurement. **Re-measure it on the next dark day.**

---

## Why the day looks the way it does — the ladder

### Rung 1 — was the account allowed to spend? **This is the whole story, and I cannot close it.**

**Hourly, Aug 5 (IST — the account's own timezone):** delivery began at **02:00**, first meaningful spend at **04:00**, and ran unbroken through **23:59**. Peak hours 08:00–11:00 ($5.26 / $4.55 / $5.53 / $5.45). **So Aug 5 was a full day of delivery, not a partial one** — $66.67 is a real run rate, not a stub. (Hourly spend sums to $66.67 and hourly purchases to 9, both matching the account totals exactly.)

**Headroom:**

| | Amount |
| --- | ---: |
| Account spending limit (`spend_cap`) | **$14,400.01** |
| Lifetime spend (`last_2years`) | **$13,906.00** |
| **Headroom** | **$494.01** |
| Burn rate at the Aug 5 restart | $66.67/day |
| **Runway** | **7.4 days** |
| Runway if restored to the June rate (~$250/day) | **2.0 days** |

The skill's threshold is headroom > **3× daily run rate**. At $66.67/day that is $200 — **passing, with room.** At $250/day it is $750 — **failing.** So this is not blocking today, and it blocks the moment anyone scales.

**Why the account went dark — two hypotheses, and I can't separate them:**

**(A) Deliberate.** Budget was moved to Sanskruti by Diorin for Raksha Bandhan. The Rakhi account ran **$608.65 / $536.04 / $620.30** on Aug 2 / 3 / 4 — precisely the days Diorin ran $0.00 — against an Aug 28 deadline. Bootstrap-only means one pot of cash. This is the boring explanation and boring explanations are usually right.

**(B) A spending-limit or billing throttle.** Lifetime spend is **96.6%** of the account cap. The Jul 19 → Jul 31 decay was *monotonic* — $74, $70, $102, $110, $128, $147, $136, $179, $111, $93, $26, $16, $8, then zero — which is the shape Meta produces when it paces delivery down into a cap, not the shape a human pausing campaigns produces. Reconstructing backwards, headroom at the start of Jul 19 was ~$1,766, about seven days of burn at the then-current rate. That is roughly when Meta starts throttling.

**Settling it needs the activity log, which neither connector can give me.** Check Ads Manager → Campaign history for Jul 18 – Aug 5 yourself. **The answer changes the entire plan:** if (A), Aug 5's numbers are a clean restart and the account is healthy; if (B), you have been losing delivery for three weeks without knowing it and the cap has to be raised before anything else happens.

⚠️ One thing I will *not* infer: Windsor stamps **current** campaign status onto every dated row, so a row reading `ACTIVE` for Aug 3 tells you nothing about Aug 3. I can prove spend was zero. I cannot prove the campaigns were live.

### Rung 2 — did traffic arrive? Less of it, and better.

| Signal | Jul 28 → Aug 5 (sales-only) | Read |
| --- | --- | --- |
| Spend | $78.73 → $66.67 (−15.3%) | |
| Landing page views | 956 → 676 (−29.3%) | falls faster than spend |
| CPM | $1.02 → $1.93 (+89%) | **you paid up** |
| CTR | 1.51% → 2.41% (+60%) | **and got better clicks** |
| Frequency | 1.28 → 1.46 | up, on ⅓ the reach — concentration, not fatigue |

LPV fell nearly twice as fast as spend, which normally reads as an auction or creative problem. Here it is neither: **the budget concentrated into `CC IMGES`, which runs at a $3.23 CPM and converts at 2.31 ROAS, and away from the cheap-impression campaigns.** Higher CPM, fewer views, better views. Cost per add-to-cart went *down* ($1.41 → $1.08) while cost per landing page view went slightly up ($0.082 → $0.099) — that is the signature of buying quality rather than volume.

**No Shopify/GA4 sessions cross-check is possible.** See the measurement risk below.

### Rung 3 — did they convert? Yes, better than before.

| Rate | Jul 27 | Jul 28 | **Aug 5** |
| --- | ---: | ---: | ---: |
| Click → LPV | 74.8% | 82.2% | 81.3% |
| LPV → ATC | 9.24% | 5.86% | **9.17%** |
| ATC → Initiated checkout | 37.2% | 42.9% | 30.6% |
| IC → Purchase | 34.4% | 37.5% | **47.4%** |
| **LPV → Purchase** | **1.18%** | **0.94%** | **1.33%** ✅ |

**LPV→Purchase is the best of the three days. The site and the offer are not the problem** — do not let anyone spend today rebuilding a landing page. GA4 agrees independently: ATC→purchase was 13.8% on Aug 5 vs 11.2% (Jul 27), 14.5% (Jul 28), 12.6% (Jul 26) — flat, i.e. unchanged store behaviour. The ATC→checkout dip to 30.6% is offset entirely by IC→Purchase rising to 47.4%; net through the funnel is up.

### Rung 4 — which campaigns moved?

**Aug 5 board** (validated: spend, purchases, revenue, LPV, ATC and IC all sum exactly to the account totals):

| Campaign | Spend | Purch | Revenue | **ROAS** | CPA | LPV | ATC | IC | CTR | CPM | Learning |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **CC IMGES** | $37.48 | 7 | $86.45 | **2.31** | **$5.35** | 438 | 49 | 14 | 4.38% | $3.23 | 🟡 `FAIL` |
| **S  june-Cat-ADV** | $29.19 | 2 | $30.04 | **1.03** | $14.60 | 238 | 13 | 5 | 1.41% | $1.27 | `LEARNING` |
| **Account** | **$66.67** | **9** | **$116.49** | **1.75** | $7.41 | 676 | 62 | 19 | 2.41% | $1.93 | |

`CC IMGES` did **78% of the day's purchases and 74% of the revenue on 56% of the spend.** It is a single-adset campaign, one ad set named `CC IMGES`, and its `adset_learning_stage_info` reads **`FAIL`** — it left the learning window without clearing 50 optimisation events in seven days, which is exactly what four dark days will do to you.

`S  june-Cat-ADV` is a single retargeting ad set (`RT`), still `LEARNING`, at 1.03 ROAS and a $14.60 CPA — half the account's spend for 22% of its orders.

**Three-day history, such as it is:**

| Campaign | Jul 27 | Jul 28 | *(7-day gap)* | Aug 5 |
| --- | ---: | ---: | :---: | ---: |
| CC IMGES | 0.58 | 1.49 | — | **2.31** |
| S  june-Cat-ADV | 0.50 | 1.23 | — | **1.03** |

**Neither qualifies for an action.** The skill requires a rolling *3-day* read and there is a seven-day hole in the middle of this one. Aug 5 is day 1.

**Reconciliation, Jul 28 → Aug 5 (closes exactly):**

| Campaign | Δ spend | Δ purchases | Δ revenue |
| --- | ---: | ---: | ---: |
| CC IMGES | **+$21.97** | **+5** | **+$63.30** |
| S  june-Cat-ADV | +$13.54 | 0 | +$10.72 |
| S -7june-sales *(now $0)* | −$17.62 | −2 | −$21.39 |
| SI - Hoop *(now $0)* | −$13.97 | −2 | −$23.15 |
| AT TH Au Ads *(now $0)* | −$15.98 | −1 | −$9.51 |
| Chintan -Traffic - 24July *(now $0)* | −$15.09 | 0 | $0.00 |
| **Net** | **−$27.15** | **0** | **+$19.97** |

Account moved $93.82 → $66.67 (−$27.15) ✅, 9 → 9 purchases ✅, $96.53 → $116.49 (+$19.96, 1¢ rounding) ✅.

**Read: the same 9 orders for $27 less, and $20 more revenue.** Four campaigns went to zero and cost the account 5 orders; `CC IMGES` alone replaced all 5 on $22 more spend.

### Rung 5 — creative

Not indicated. Frequency 1.46 is low, CTR is up 60%, CPA is down 15%. No fatigue signal anywhere.

### Rung 6 — free levers and hygiene

**Unavailable.** Opportunity Score and the delivery-error list require the Meta Ads MCP, which has no access to this account, and Windsor exposes neither. This rung stays blank on Diorin checks until an MCP connection to `1296971795644150` exists.

What *is* visible from the campaign list: **four campaigns have not spent a cent across the whole Jul 27 – Aug 5 window** — `Chintan 9 june-Cat-ADV -All`, `SI - Influlancer Reel Ad`, `Ad 3 Cbo S`, `SI | ABO`. Two of them (`SI - Influlancer Reel Ad`, `SI | ABO`) carry a null daily budget.

---

## ✅ What got better

1. **Blended gross ROAS 2.11** — the only day above 2.0 breakeven in fourteen days of GA4 data.
2. **CPA $7.41**, down from $8.75–$10.42. Best in the window.
3. **LPV → Purchase 1.33%**, best of the three comparable days. The funnel improved; it wasn't bought.
4. **IC → Purchase 47.4%** vs 34–38%.
5. **CTR 2.41%** on sales campaigns vs 1.51–1.77%. Up 60%.
6. **Cost per add-to-cart $1.08**, best in the window.
7. **Concentration is working.** Two campaigns produced the same 9 orders that six produced on Jul 28, for $27 less.
8. **Meta and GA4 agree** to within 0–20% on revenue across four checked days. The measurement problems on this account are all on the *traffic* side, not the *money* side.

---

## 🔴 Standing risks

### P0 — the Aug 1–4 blackout is unexplained (opened 2026-08-06)

Four days, $0.00, on a brand doing ~₹7L/month. **Until you know whether it was deliberate or a throttle, no plan for this account is trustworthy.** The activity log is the answer and it is not reachable through either MCP — check Ads Manager → Campaign history for Jul 18 – Aug 5 by hand.

### P0 — spending-limit headroom is $494 (opened 2026-08-06)

$13,906 lifetime against a $14,400.01 cap = **96.6% consumed.** 7.4 days at the current $66.67/day; **2.0 days** at anything approaching the June run rate. The skill's threshold (3× run rate) passes today at $200 and fails at $750. **Raise the cap before you raise a budget, not after.**

### P1 — unit economics unproven (opened 2026-08-06; the underlying gap is older)

**2.11 blended and 1.75 Meta-attributed are gross-sales ROAS, not contribution.** Breakeven 2.0, operating target 2.5 per [[context/economics|economics.md]]. COGS, COD %, **RTO %**, shipping and payment fees are still listed there as *not currently tracked*. Until they are, true contribution breakeven is unknown and every ROAS figure in this note is an upper bound. This repeats every day it stays open.

### P1 — GA4 traffic data is unusable on diorin.com (opened 2026-08-06)

GA4 reported **13,754 `Paid Social` sessions on Aug 4 — a day with $0.00 ad spend and zero Meta impressions** — with 0 add-to-carts and 0 transactions. On Aug 5 it reported 7,952 Paid Social sessions against Meta's own 676 landing page views, an 11.8× overstatement. Real Meta traffic appears to be landing in `Unassigned` (5,987 sessions, 54 ATC, 3 transactions on Aug 5, up from ~30 sessions the day before), which means **the ads carry no UTMs.**

Consequences, and they are not small: **no site conversion rate, no channel split, and no sessions-vs-LPV cross-check can be computed on this brand.** GA4 `transactions`, `purchase_revenue`, `add_to_carts` and `checkouts` remain reliable — the blended-ROAS number above rests only on those.

### P2 — measurement and hygiene

- **`CC IMGES` ad set reads `learning_stage_info: FAIL`** — the account's only good campaign never cleared learning. Expected after four dark days; watch whether it clears with two consecutive full days.
- **Four campaigns have never spent** in the pulled window: `Chintan 9 june-Cat-ADV -All`, `SI - Influlancer Reel Ad`, `Ad 3 Cbo S`, `SI | ABO`.
- **Daily budgets are unconfirmed.** The API reads `1700` for `S  june-Cat-ADV` (= $17.00/day in cents) on a day it spent **$29.19**. Either the value is stale or the unit is wrong. Verify in Ads Manager before treating any budget number here as real.
- **No Opportunity Score or delivery-error visibility** on this account through any connector.

---

## ▶️ Action plan for TODAY (Thu Aug 6)

**A. Answer the question that gates everything else:**

1. **Open Ads Manager → Campaign history, Jul 18 – Aug 5, and find out why the account went dark.** Deliberate reallocation to Rakhi, or a spending-limit / billing throttle? Ten minutes. Nothing else on this list is worth doing before you know.
2. **Raise the account spending limit.** $494 of headroom on a $14,400.01 cap. It survives today's $66.67/day; it does not survive any scale-up. Business Settings → Payment Settings → Account Spending Limit.

**B. Do not touch a single campaign.**

3. **No scaling `CC IMGES`, no killing `S  june-Cat-ADV`.** Aug 5 is day 1 after a four-day blackout, both ad sets are in or have failed learning, and the skill's rolling-3-day rule has a seven-day hole in it. `CC IMGES` at 2.31 needs Aug 6 and Aug 7 to confirm. `S  june-Cat-ADV` at 1.03 needs three *consecutive* days below 2.0 — Aug 5 is day 1 of that count. **Prefer no action to a wrong action.**

**C. Hygiene — five minutes, zero risk:**

4. **Archive the four never-spent campaigns:** `Chintan 9 june-Cat-ADV -All`, `SI - Influlancer Reel Ad`, `Ad 3 Cbo S`, `SI | ABO`.
5. **Confirm the real daily budgets** on `S  june-Cat-ADV` and `CC IMGES` in Ads Manager. The API's `1700` cannot be reconciled with $29.19 of spend.

**D. Measurement — this is the highest-value non-urgent work:**

6. **Put UTMs on every Meta ad.** 5,987 `Unassigned` sessions and 13,754 phantom `Paid Social` sessions on a zero-spend day mean GA4 currently cannot tell you where a single order came from. This is the same failure the Rakhi account has with `order_referrer_source`.
7. **Get COGS / COD % / RTO % / shipping / fees from Piyush.** Every ROAS figure in this note is gross-sales. At 2.11 blended and ~2.0 incremental you are sitting on the breakeven line and cannot tell which side of it you are on.

**E. The number to carry forward:**

8. **Use 1.94–2.01 incremental, not 2.11 blended, when deciding whether to scale.** The store makes $7–12 a day without you. Do not pay Meta for it.

---

## Carry into next check

1. **Why was Aug 1–4 dark?** Deliberate, or throttled? (P0, opened today.)
2. **Spending limit raised?** New headroom vs 3× the then-current run rate.
3. **`CC IMGES` — did 2.31 hold on Aug 6?** Two more days gives the first valid 3-day read on this account.
4. **`S  june-Cat-ADV` — Aug 5 was day 1 below 2.0.** Is Aug 6 day 2? Three consecutive days qualifies it for a kill; not before.
5. **Did `CC IMGES` clear `learning_stage_info: FAIL`** once it had two consecutive full days?
6. **Is $66.67/day the plan, or a ramp back toward the June $250/day?** The headroom answer changes completely between the two.
7. **Does the blended-vs-incremental gap hold?** Re-estimate the organic baseline on the next dark day — today's estimate rests on 3 days and is probably conservative.
8. **UTMs shipped?** Is GA4 still reporting `Paid Social` sessions on zero-spend days?
9. **Unit economics — COGS / COD % / RTO % obtained?** (P1, repeats until closed.)
10. **How does concentration hold up?** Two campaigns matched six campaigns' order volume on Aug 5. Does that survive a second day, or was it the restart bounce?

---

<!-- nav -->
**Index:** [[daily-checks/_index|Daily Checks Index]] · **Skill:** [[00-Shared/daily-ads-check/SKILL|Daily Ads Check skill]] · **Economics:** [[context/economics|Unit Economics & Cash]]
