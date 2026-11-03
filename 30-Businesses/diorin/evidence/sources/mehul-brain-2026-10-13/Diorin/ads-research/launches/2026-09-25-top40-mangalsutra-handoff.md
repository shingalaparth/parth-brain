---
title: Diorin — Top40 + Mangalsutra optimisation handoff
type: paid-performance
updated: 2026-09-25
status: handoff — build in a fresh session with d2c-ads-launch
account: 1296971795644150 (DN4899C-Diorin, USD)
source: Meta Ads MCP reads 2026-09-25; account 90d baseline pulled same session
---

# Handoff — Top40 + Mangalsutra

Everything below was read live from the Meta API on 2026-09-25. No estimates
unless labelled. Next session: do **not** re-derive. Start at §6.

---

## 1. The baseline that makes everything else readable

Account `1296971795644150`, **last 90 days**, $8,477.26 spend:

| Step | Count | Rate |
|---|---|---|
| Landing page views | 117,477 | — |
| Add to cart | 7,519 | 6.4% of LPV |
| Initiate checkout | 1,923 | **25.6% of ATC** |
| Purchase | 708 | **36.8% of IC** |
| Revenue | $8,732.02 | ROAS 1.03 |

AOV = **$12.33 (~₹1,090)** — matches the audit's ₹1,088.

**25.6% ATC→checkout is what this site can already do.** Any campaign below that
has an audience/format problem, not a site problem. 1,215 checkouts were lost in
90d (~₹13.2 lakh) — that gap is checkout-page work, outside the ad account.

---

## 2. Top40 — what happened

`DIO | Sales | Catalog Best Seller Top40 | Purchase | Sep26`
campaign `120249281898610576` · ad set `120249282605660576`

- **PAUSED** (by Mehul, 25 Sep 09:11 IST). Daily budget **$30** (cut from $60).
- Spend cap **$180**, spent **$48.97** → **$131 of cap unspent**.
- Ran **one day only**: 24 Sep, ~11.5h, started 12:25 IST (mid-day → incident #1 front-loading).
- Ad set `status: ACTIVE`, `effective_status: CAMPAIGN_PAUSED` — **flipping the campaign ON restarts it**. `start_time` 2026-09-24T12:25 has passed; Meta blocks start_time edits on a started ad set (incident #11), so a 00:00 start needs an ad-set rebuild.

Funnel: 20,502 impr · CPM $2.39 · CTR 2.47% · 506 clicks · 376 LPV · 47 ATC · 6 IC · 3 purchases · $41.00 · **ROAS 0.837 · CPA $16.32 · AOV ~₹1,210**

vs baseline: LPV→ATC **12.5%** (2× better than account) · ATC→IC **12.8%** (half the account rate).
So Top40 buys carts well and converts them badly. Audience/format, not site.

### By placement

| Placement | Spend | LPV | ATC | IC | Orders | Rev |
|---|---|---|---|---|---|---|
| IG Stories | $4.35 | 53 | 10 | 2 | 2 | **$32.52** |
| IG Feed (app) | $23.60 | 146 | 28 | 4 | 1 | $8.48 |
| **IG Reels** | **$12.51** | 142 | **3** | **0** | **0** | **$0** |
| **FB Reels** | **$4.21** | 22 | **0** | **0** | **0** | **$0** |
| FB Feed (mobile) | $2.51 | 8 | 3 | 0 | 0 | $0 |
| IG Feed desktop | $0.21 | 2 | 3 | 0 | 0 | $0 |
| remainder | ~$1.58 | ~3 | 0 | 0 | 0 | $0 |

### By age/gender

| Segment | Spend | LPV | ATC | IC | Orders | Rev |
|---|---|---|---|---|---|---|
| **F 25-34** | $12.27 | 115 | **27** | **5** | 2 | **$32.52** |
| M 18-24 | $4.88 | 51 | 3 | 1 | 1 | $8.48 |
| F 18-24 | $4.03 | 58 | 6 | 0 | 0 | $0 |
| F 35-44 | $8.26 | 54 | 1 | 0 | 0 | $0 |
| M 25-34 | $4.89 | 30 | 2 | 0 | 0 | $0 |
| F 45-54 | $4.58 | 29 | 2 | 0 | 0 | $0 |
| F 55-64 | $4.01 | 13 | 5 | 0 | 0 | $0 |
| M 35-44 | $1.87 | 13 | 1 | 0 | 0 | $0 |
| 45-65+ rest | $4.04 | 13 | 0 | 0 | 0 | $0 |

F 25-34 = 25% of spend → 57% of carts, 83% of checkouts, 79% of revenue, **ROAS 2.65**.
Age 35+ = **$22.76 (46% of spend), 9 ATC, 0 checkouts, 0 orders**.
Men = $14.50 (30%), ROAS 0.58 — incident #8 repeating.

---

## 3. Mangalsutra — what happened

`DIO | Sales | Mangalsutra 2@699 | Purchase | Sep26`
campaign `120249272537940576`

- **ACTIVE.** Ad set `120249272539890576` (MS Video 1) $12/day, in learning phase.
- Ad set `120249272541150576` (MS Video 2) $12/day **PAUSED** — CTR 0.91% vs Video 1's 2.43%. Leave paused.
- One day (24 Sep): $17.98 · 6,748 impr · CPM $2.66 · CTR 1.66% · 80 LPV · 23 ATC · 8 IC · 2 purchases · $14.83 · **ROAS 0.825 · CPA $8.99 · AOV $7.42 (~₹655)**

| Step | Mangalsutra | Account 90d |
|---|---|---|
| LPV → ATC | **28.8%** | 6.4% |
| ATC → Checkout | **34.8%** | 25.6% |
| Checkout → Purchase | 25% (2/8) | 36.8% |

### By placement

| Placement | Spend | LPV | ATC | IC | Orders |
|---|---|---|---|---|---|
| **IG Reels** | $7.95 | 34 | **15** | **6** | 1 |
| IG Feed | $4.95 | 16 | 3 | 1 | 1 |
| IG Stories | $2.24 | 17 | 4 | 1 | 0 |
| FB Reels | $1.52 | 7 | 1 | 0 | 0 |
| FB Feed | $1.09 | 5 | 0 | 0 | 0 |
| FB Stories | $0.23 | 1 | 0 | 0 | 0 |

### By age/gender — already clean (F 25-54, no Advantage+ broad, zero male spend)

| Segment | Spend | LPV | ATC | IC | Orders | ROAS |
|---|---|---|---|---|---|---|
| F 25-34 | $11.28 | 46 | 14 | 5 | 1 | 0.66 |
| **F 35-44** | $5.00 | 26 | 6 | 1 | 1 | **1.48** |
| F 45-54 | $1.70 | 8 | 3 | 2 | 0 | 0 |

### The real Mangalsutra blocker is price, not targeting

AOV ₹655. At 50% GM → gross profit ₹327 → **max CPA $3.71**. Paid **$8.99** — 2.4× over.
Placement/age tuning cannot close a 59% CPA gap. **2@₹699 is priced below what paid
acquisition can carry.** Top40's AOV was ₹1,210 on the same traffic.

---

## 4. Two corrections — do not carry the wrong lesson across

**(a) Reels is not bad. Catalog carousel *inside* Reels is bad.**
Same account, same days:

| | Top40 (catalog carousel) | Mangalsutra (video) |
|---|---|---|
| IG Reels LPV | 142 | 34 |
| IG Reels ATC | 3 (**2.1%**) | 15 (**44%**) |
| IG Reels checkouts | 0 | 6 |

Cut Reels from Top40. **Keep Reels on Mangalsutra** — it is that campaign's ATC engine.

**(b) The age-35+ cut is product-specific, not an account rule.**
Top40 35+: 9 ATC, 0 checkouts. Mangalsutra F 35-44: ROAS 1.48, its best segment.
Married women buy mangalsutra. Do not hard-cut 35+ account-wide.

---

## 5. Honest expected outcome

Top40 changes move ROAS ~0.84 → ~1.3–1.6. **Not to 2.5.**
The blocker to 2.5 is AOV ₹1,090 account-wide = runbook item **W4**. Ad settings
cannot fix AOV. Breakeven ROAS 2.0, operating target 2.5 (`context/economics.md`).

---

## 6. Build spec — next session

Load `d2c-ads-launch`. Build/edit PAUSED, read back every field via API, activate
only on Mehul's approval. Gate H applies: scheduled 00:00 IST start, pacing
standard, pace-watch at T+60.

### Top40 — edit ad set `120249282605660576`

| Field | Now | Change to | Why |
|---|---|---|---|
| Advantage+ Placements | ON | **OFF → manual** | needed to exclude Reels at all |
| Placements | all | IG Feed, IG Stories, IG Explore, FB Feed | Reels = $16.72 → 3 ATC, 0 IC |
| Advantage+ Audience | ON | **OFF** | will not respect age as a hard cap |
| Age | 18-65 | **keep 18-65** | see correction (b); 9 carts too thin to cut |
| Campaign daily budget | $30 | **$25** | $131 cap ÷ 5 days |
| Ad-set start | 24 Sep 12:25 (started) | rebuild with next 00:00 IST | incident #11 — cannot edit, must rebuild |

Then **split IG Stories into its own ad set** ($4.35 → $32.52, ROAS 7.48; starving inside the pooled budget).

Spend cap stays $180 ($131 left). **Stop rule: $60 further spend with <5 Shopify orders → stop.**
Review: Day 3 = 28 Sep, Day 7 = 2 Oct.

### Mangalsutra — edit ad set `120249272539890576`

| Field | Now | Change to | Why |
|---|---|---|---|
| Placements | all | **IG only** (Reels, Feed, Stories) | FB = $2.84, 13 LPV, 1 ATC, 0 checkouts |
| Age/gender | F 25-54 | **unchanged** | already clean |
| Daily budget | $12 | **unchanged** | hold until AOV fixed |
| MS Video 2 `120249272541150576` | PAUSED | **leave paused** | CTR 0.91% vs 2.43% |

**No spend cap recorded on this campaign — add one ($100 USD floor; Meta rejects lower).**

**Blocking economics item (owner decision, not an ad task):** raise the mangalsutra
offer AOV to ~₹1,199 (2 + chain, or 3-piece). That lifts breakeven CPA ₹3.71 → ~$6.80,
which the current $8.99 can plausibly reach. Until then this campaign cannot pay back.

---

## 7. Open / unverified — state these, don't assume

- **Cart/BOGO is NOT the problem.** Mehul tested checkout-level offer 2026-09-25: working, display is intentional. Incident #7 and runbook W0 are **closed** for this line of investigation. Do not re-raise.
- Shopify MCP connector points at `rakhibydiorin.com` (Sanskruti), **not diorin.com** — diorin.com cannot be queried from the Shopify MCP in these sessions.
- All Top40/Mangalsutra splits rest on **one day**: 47 + 23 carts, 6 + 8 checkouts, 3 + 2 orders. The zeros (46% of spend → 0 checkouts; Reels → 0 checkouts) are hard signal. **The ROAS figures are not** — 3 purchases cannot prove ROAS.
- Account opportunity score 89/100. Meta's top suggestion: switch to **Maximize value of conversions** ("You could get 7% higher ROAS"). Not applied — needs conversion volume this account does not have yet.
- `ads_insights_performance_trend` returns no data for either campaign (1 day of history).

## 8. Log rows to add after the build

- `ads-skills-context/experiment-log.md` — update the Top40 row: stopped at $48.97 / 3 orders (cap not reached), relaunched with placement + Stories-split changes.
- `ads-skills-context/incident-log.md` — new row: catalog carousel in Reels placement = 2.1% ATC vs 44% for video; Gate check = never run catalog/carousel creative in Reels or Stories-video placements without a format-matched asset.

Up: [ads-research index](../README.md)
