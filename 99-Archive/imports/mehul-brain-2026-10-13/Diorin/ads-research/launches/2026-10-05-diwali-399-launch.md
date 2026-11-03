---
title: Diwali 399 Statics + Videos — Launch Note (2026-10-05)
type: launch
brand: Diorin
status: activated, scheduled start 2026-10-06 00:00 IST
updated: 2026-10-05
---

# Diorin — Diwali 399 Statics + Videos: launch note

Plan: [2026-10-05-diwali-statics-plan](../campaign-plans/2026-10-05-diwali-statics-plan.md) (v5, §0b–0e). Up: [ads-research index](../README.md)
Account `1296971795644150` (DN4899C-Diorin, USD, timezone Asia/Kolkata). FX ₹88 / $1.

## Objects (all built by `d2c-ads-launch`, 2026-10-05 ~21:30–22:10 IST)

| Object | ID | Live read-back |
|---|---|---|
| Campaign `DIO \| Sales \| Diwali 399 Statics + Videos \| Purchase \| Oct26` | `120249476260830576` | ACTIVE, OUTCOME_SALES, ABO, spend cap **$350**, start 2026-10-06 00:00 +05:30 |
| Ad set Statics | `120249476267600576` | ACTIVE, $30/day, start 00:00 IST, pacing standard, Purchase on Diorin 3.0 `1101141849025942`, highest volume, 7d click + 1d view |
| Ad set Videos | `120249476269160576` | ACTIVE, $20/day, same settings |
| Ads S1–S6 (statics, 4:5, creatives `1575260157169573`, `1088380340676867`, `1651707136568455`, `949082631120070`, `894826786917134`, `1402815548145727`) | `120249476303120576`, `…304840576`, `…307840576`, `…312090576`, `…317330576`, `…320700576` | ACTIVE, PENDING_REVIEW |
| Ads V1–V5 (creatives `1070724259162606`, `1095641266207008`, `2140038766899041`, `4364541353858876`, `2880660012290706`) | `120249476322930576`, `…324430576`, `…406440576`, `…407610576` (IN_PROCESS), `…409100576` | ACTIVE, PENDING_REVIEW |

Targeting as built: India; women only (hard); age 21–44 as an Advantage+ suggestion; Advantage+ placements (FB, IG, Audience Network, Threads, WhatsApp). Page Diorin `877808652087680`; all 8 first creatives resolve an `effective_instagram_media_id`. Landing: statics by category (`/collections/bracelet|ring|earrings|necklace?sort_by=price-ascending`), V1/V2 `limited-time-offer`, V3/V4/V5 necklace/bracelet/earrings; UTMs `utm_campaign=dio_diwali_oct26`.
`New Sales Campaign` `120249377106550576` **PAUSED** at activation (Mehul's OK earlier in chat).

## Gate table

| Gate | Result | Evidence |
|---|---|---|
| A account and money | PASS; spending limit **NOT VERIFIED** | Account ACTIVE, timezone Asia/Kolkata. Only ACTIVE campaign was `New Sales Campaign` $20/day, now paused. Billing limit cannot be read by API; owner did not confirm |
| B pixel | PASS (stats), site check NOT POSSIBLE | Diorin 3.0 receiving PageView→Purchase through 2026-10-05; 7d raw Purchase 54 vs 19 store orders (≈3×, known triple-fire), Meta counted 10. `_fbq` not in page context (Shopify sandboxed web pixel) |
| C catalog | n/a | No catalog ads |
| D site and offer | PASS | 5 landing URLs HTTP 200; ring page shows ₹399 item first (browser); hook SKUs in stock: 72 + 75 + 67 + 40 units. Offer/COD/checkout: owner says tested and fixed, not re-tested by me |
| E economics | PASS | Breakeven CPA ≈ $4.55 at ₹800 AOV and 50% margin (**margin unverified at new prices**); loss cap $350; worst day $87.50, worst week $350 |
| F structure | PASS with flag | Gender is a **hard** women-only limit (plan said suggestion) |
| G creative and identity | PASS with waivers | See waivers |
| H pacing | PASS | start 00:00 IST on campaign and both ad sets; `standard` pacing; spend cap; no edits for 72 h |
| I incident log | PASS with flags | #1 held; #2/#3 canonical pixel; #8 gender read back from API; #15 static in Reels/Stories accepted by owner; #18 no edits 72 h; #19 see waiver; #20 IG resolves |

## Approval and waived risks (word for word where quoted)

Approval: Mehul, 2026-10-05 ~22:10 IST, reply to the full read-back and 5 questions: **"Go for it that ok"**. Taken as approval to activate as shown, starting 2026-10-06 00:00 IST.

Waived or accepted by that approval (listed here because the owner's reply did not answer each question separately):
1. **Burned-in price on V3, V4, V5** (incident 19): "In just 399rs" over a ₹699 necklace, bare "399rs" over ₹979–1,649 bangles and ₹949 hoops. Landings show the ₹399 item first. Not fixed.
2. **No per-placement images:** Placement Asset Customization is not enabled for this account in Ads MCP; each static runs one 4:5 file everywhere.
3. **Women-only hard limit** kept as built.
4. **Account spending limit** not confirmed.
5. **AI-content disclosure** not set (owner's decision; left unset).
6. Margin at the revised prices unverified; claims "waterproof / anti tarnish" owner-asserted, not proven in the vault.
7. Video cover images are 160 px auto-thumbnails; audio licensing not checked.

## Pause triggers (agreed in the plan)

First-hour spend > 25% of an ad set's daily budget ($7.50 statics, $5 videos): pause that ad set and resume at 00:00. Pace ratio > 1.5 alert, > 2.0 pause. Spend ≥ $4.55 with 0 landing-page views: pause. No budget edits or pauses for 72 h otherwise (incident 18).

## Review dates

Thu 8 Oct: read only (placements, gender, age). **Sun 11 Oct 00:00:** stop if spend ≥ $175 and ≤ 2 Meta purchases; this is the one edit window (placement exclusions). **Wed 14 Oct:** Day-7 gate. Cap $350 expected to be hit about 13 Oct. Success needs CPA ≤ $6 and AOV ≥ ₹700 on store orders.

## Changes after activation (2026-10-05, before the 00:00 start)

- **Videos 3, 4, 5 added; then 2 and 4 archived** at Mehul's request. Video 1's landing moved to `/collections/bracelet`; V3 → necklace, V5 → earrings.
- **Hook copy (Hooks Expert Kit):** all 9 live ads replaced with hook versions (new creatives). **Live ads now:** statics S1–S6 `120249476680220576`, `…681700576`, `…683680576`, `…685420576`, `…687000576`, `…688400576`; videos V1 `120249476690740576`, V3 `120249476693470576`, V5 `120249476695150576`. The 10 older copies are **ARCHIVED**.
- **Awareness campaign added** `120249476873800576` (`DIO | Awareness | Diwali 399 Showcase | Reach | Oct26`): ad set `120249476878570576`, Reach, $6/day, India women (hard) 21–44 suggestion, all placements, 2026-10-06 00:00 → 2026-10-13 00:00 IST, spend cap $100 (Meta minimum; real ceiling about $42). Ads: A1 `120249476957330576` (video 2), A2 `120249476958340576` (video 5), both landing on **https://diorin.com/** with `utm_campaign=dio_diwali_aware_oct26`. Approval: Mehul, "For Awarness one We should redirect them to our landing homepage itself. and if all ok then let's schdile" (2026-10-05 ~21:56 IST). Read by reach, cost per 1,000 and 3-second view cost, not purchases. Homepage loaded in about 7 s on my test, which is slow on mobile.

