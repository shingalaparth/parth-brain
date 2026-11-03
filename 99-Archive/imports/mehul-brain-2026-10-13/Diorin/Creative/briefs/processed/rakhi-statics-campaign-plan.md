---
title: "Diorin — Rakhi SisterGift Statics — Campaign Plan (ready to launch)"
type: plan
brand: Diorin
account: "act_1296971795644150 (DN4899C-Diorin)"
updated: 2026-08-09
status: awaiting-approval
---

# Rakhi SisterGift Statics — Campaign Plan (DRL / main Diorin account)

**One-line:** launch a fresh **Advantage+ Sales** campaign of **5 ready static creatives** selling Diorin jewellery as the Raksha Bandhan gift a **brother gives his sister**, at **₹1,500/day (~$18)**, into a **T−19 occasion window** (Raksha Bandhan = Aug 28). This is the account's first fresh-creative lever in weeks; it needs no campaign killed to start.

Built from [[sister-gift-jewellery-statics|the sister-gift statics brief]] + the 5 finished creatives in `Diorin/creative/`. Obeys [[ad-rules|ad-rules.md]] (Advantage+ default, occasion +40%, static) and [[context/economics|economics.md]] (breakeven 2.0, target 2.5).

> ⏳ **Nothing is created yet.** This is the plan for approval. On your go-ahead I can build it via the Windsor write actions (create campaign → ad set → ads, all **paused**), or you build it in Ads Manager from the spec below. Account mutations are never done automatically.

---

## Why now (from today's data)

- Account is **fully paid-dependent** (Meta = ~99% of store revenue) and **sliding**: 3-day blended ROAS **2.37 → 1.81 → 0.74**, two straight days below breakeven.
- Both live campaigns run **old June/July catalog + generic image assets**; the 60-day series shows a deliberate wind-down from ~$250/day to ~$50/day. The account needs a **new angle**, not more budget on stale creative.
- **Static images are already the account's best format** — `CC IMGES` held 2.3–2.9 for three days at 3.9% CTR (3–4× the catalog-RT). So static is the proven lever, and Rakhi is the highest-intent gifting window of the quarter (~67% of category sales are occasion-driven).
- **No video campaign is running** — nothing to shut down; skip video for this push.

---

## The narrative (रक्षाबंधन)

**Through-line: "Chocolate melts. This doesn't."** A Diorin Raksha Bandhan is the gift that **outlasts the day** — brother → sister, a piece she'll actually wear, not a thread or a box of sweets that's gone by evening. Entry price **₹799**, trust built in (anti-tarnish, 18K gold-plated, AAA+ CZ, gift-ready box).

Two registers, split by lane:
- **Lane A — premium / cold:** English, aspirational, product-forward. *"Some bonds don't need words."* Reads as jewellery, not a sale. (The scraped category winners — Nola, Nouria, Araiya — all run this register; #2.png runs the proven line verbatim.)
- **Lane B — conversion / mass & retarget:** punchy Hinglish, festive, offer + badge on-image. *"Bhai, is baar chocolate mat dena."* Ugly-but-converts.

**The differentiator nobody else uses:** the sibling **fight → love** truth (*"Ladte roz ho. Is baar jeet jao."*). Every competitor is soft-sentimental; the playful register is open whitespace and matches Mehul's own read of the relationship.

---

## Creatives — 5 ready, mapped to angles

All are 1080×1350 feed statics, branded Diorin, ₹799 entry, with trust strips. Files in `Diorin/creative/`. (`Diorin New creatives.png` / `…2.png` are byte-dupes of 1 and 2 — ignore.)

| Ad name | File | Hook (on-image) | Angle | Lane |
| --- | --- | --- | --- | --- |
| `SisterGift_MoreThanWords_V01` | `2.png` | **Some bonds don't need words** — "gift her something timeless" | #1 more-than-words (proven verbatim) | **A** (cold/premium) |
| `SisterGift_ChocolateKhatam_V01` | `1.png` | **Chocolate khatam. Yeh nahi.** — "she'll wear every day after", ANTI-TARNISH | #2 lasts-forever | A/B |
| `SisterGift_ChocolateMatDena_V01` | `3.png` | **Bhai, is baar chocolate mat dena** — "the gift she actually wants" | #4 kills gifting paralysis (male buyer) | **B** |
| `SisterGift_JeetJao_V01` | `4.png` | **Ladte roz ho. Is baar jeet jao.** — "the sister you argue with — and adore" | #6 fight→love (differentiator) | **B** |
| `SisterGift_UskaReaction_V01` | `5.png` | **Uska reaction dekhne layak hoga** — "open, gasp at, and actually wear" | #1/#6 her-reaction | **B** |

Good spread: 1 English/premium + 4 Hinglish/conversion, across earrings, pendant, bracelet, connection ring, key pendant. Enough variety for one Advantage+ ad set (Meta favours 3–6 creatives).

---

## Structure (spec to build)

**Campaign** — `Rakhi_SisterGift_Statics`
- Objective: **Sales** (`OUTCOME_SALES`), **Advantage+** (CBO on).
- Daily budget: **₹1,500 (~$18/day)** — deliberately slow start (matches the weak catalog-RT it may replace).
- Attribution: default 7-day click / 1-day view.

**Ad set** — `SisterGift_Broad`
- Optimization: **Purchase** (`OFFSITE_CONVERSIONS`) on the Diorin pixel/dataset (`promoted_object` = pixel_id + PURCHASE).
- Audience: **Advantage+ Audience (broad)**, India, all placements. Age suggestion 25–45. No manual interests (don't invent IDs).
- One ad set to start — do not fragment $18/day across multiple ad sets.

**Ads** — the 5 statics above, each as its own ad in the ad set, so Meta can pick winners.
- Each ad → **Raksha Bandhan / sister-gift landing page** (see gate below), **UTM-tagged**.
- Primary text: use the brief's support/offer line per angle; CTA "Shop Now".

---

## Rules & guardrails (from ad-rules + the brief)

- **Graduation:** any static that hits **≥5 purchases, ROAS > 4.0, 48h stable** → duplicate into Core Sales / scale +20%/day (never >+50% overnight; it resets learning).
- **Kill a creative:** ROAS < 2.0 for **3 consecutive days** at meaningful spend. Not on one day.
- **Learning dip is expected:** first 2–3 days will look bad. Do **not** react. First honest read at 48–72h.
- **Occasion pacing:** ad-rules allow +40% into Rakhi. Ramp only *after* the campaign proves ≥2.5 for 3 days **and** the spending limit is raised.
- **Scale funded by killing the loser:** if `S june-Cat-ADV` prints a 3rd straight sub-2.0 day (Aug 9), kill it and move its ~₹1,500/day here — doubling this campaign to ₹3,000/day without adding net account spend.

---

## Gates before launch (do these first)

1. **Raise the account spending limit to ~$16,000.** Current headroom is **$535.60 = 7.9 days** once this campaign spends — does not reach Aug 28. **Hard blocker.**
2. **Confirm/create the Raksha Bandhan sister-gift landing page** on diorin.com (the 5 featured SKUs: teardrop earrings, solitaire pendant, bracelet, connection ring, key pendant). Statics must not dump onto the homepage.
3. **Pixel/dataset healthy** and PURCHASE events firing (needed for purchase optimization).

---

## Launch checklist

- [ ] Spending limit raised to ~$16,000
- [ ] Rakhi landing page live + URL confirmed, UTMs built
- [ ] Campaign `Rakhi_SisterGift_Statics` created (ADV+ Sales, CBO ₹1,500/day) — **paused**
- [ ] Ad set `SisterGift_Broad` (Purchase / A+A / India) created — **paused**
- [ ] 5 static ads uploaded + named + linked to landing page — **paused**
- [ ] Final review, then set live
- [ ] Log launch in tomorrow's daily check; first performance read 48–72h out

---

**Related:** [[sister-gift-jewellery-statics|Sister-gift statics brief (angles + swipe)]] · [[daily-checks/daily-check-2026-08-09|Daily Check 2026-08-09]] · [[ad-rules|ad-rules.md]] · [[context/economics|economics.md]]
