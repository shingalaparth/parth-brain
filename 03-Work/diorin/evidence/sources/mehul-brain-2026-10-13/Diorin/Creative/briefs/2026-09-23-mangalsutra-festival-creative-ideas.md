---
title: "Mangalsutra Sales Campaign — 6 Creatives (3 concepts × original + alternative)"
type: brief
brand: Diorin
category: Mangalsutra
account: 1296971795644150 (Diorin)
objective: OUTCOME_SALES → Purchase
updated: 2026-09-23
research: Apify facebook-ads-scraper run ksaiaqMmEMPuaHkIR (2026-09-21, 245 Zeraki ads, 59 mangalsutra) + SRC-mangalsutra-festive-2026-09-23 + 2026-09-22 LPV column report
status: ideas — not produced, not launched
---

# Mangalsutra Sales — 6 Creatives

## Before you shoot: what the data says

**Fresh Apify pull was blocked on 2026-09-23** (`Monthly usage hard limit exceeded`). Everything
below comes from the full 2026-09-21 pull (2 days old) plus today's Ad Library capture. Re-pull
when Apify resets if a decision depends on current Zeraki volume.

### What Zeraki keeps paying for (59 live mangalsutra ads)

Zeraki launches ads, lets Meta pick winners, and **duplicates the winners**. So an ad that is both
old and copied many times is the best winner signal we have without their spend data.

| Signal | Evidence | What it tells us |
|---|---|---|
| **Most-duplicated body** | `The perfect Mangalsutra for every saree, suit, and special occasion.` — **20 copies**, relaunched 8 Jul → 17 Sep | **Outfit-matching** is their proven converter |
| **Oldest survivor** | Ad `1342319547866477`, live since **22 Jun** (3 months): `Itne Sundar Designs, itni premium Quality — aur kaha milenge` | Hinglish + design range + price reveal holds long-term |
| **Emotional survivor** | `A Mangalsutra is more than jewellery—it's a symbol of love.` — live since 7 Jul, also runs as DPA | Love/meaning line works as the frame around the offer |
| **Husband angle** | `Jo biwi se kare pyar vo zeraki se kese kare inkar` — live since 8 Aug | Gift-from-husband works, but only **1 ad** — under-used |
| **Price-news hook** | `699 main 2 Mangalsutra ✨ Zeraki Mangalsutra prices have changed.` | Price-change "news" framing |
| **Format** | 50 of 59 = **VIDEO (85%)**; 100% `Shop now`; creator reels with `@zerakijewels` handle | Video-first, creator voice |

### What nobody is running (our openings)

1. **Karva Chauth — 29 Oct 2026.** This is *the* mangalsutra festival (married women, solah shringar).
   Only ~8 active India ads match "mangalsutra diwali", and **none** is a D2C festive offer. Zero
   Zeraki mangalsutra ads mention Karva Chauth. **Largest open gap.**
2. **The locker idea** — `Asli mangalsutra locker mein rehta hai`. 0 of 2,034 category ads
   (11 Sep) and 0 of 59 Zeraki ads use it. It is also **our own best ad**: DM1 won 4 of 5 quality
   columns in the traffic test (best CTR 2.95%, best hook 19.0%, best arrival 73.4%).

### What our own test taught us

- **The first 3 seconds failed**, not the script: hook proxy **12.1%** against a 25% floor, average
  watch 3 seconds. So **every creative below opens with the mangalsutra on a neck plus on-screen
  text in frame 1.** No logo intro, no slow pan.
- **Women only, age 25–54.** Men took 66% of spend and did worse on every column.
- **Put each concept in its own ad set (ABO)** so Meta can't give all the budget to the cheapest
  ad again. DM2 took 58% of spend while being the weakest ad.

### Banned claims (from `mangalsutra-static-ad-plan-20.md` §0)

No **anti-tarnish / waterproof / hypoallergenic**, no **warranty / guarantee**, no **longevity**
("lasts years", "forever", "won't fade"). Zeraki says all of this; we sell the *occasion* and the
*daily wear* instead.

### ⚠️ Offer line: must match what the cart charges

`{OFFER}` in every script below is a placeholder. The cart on 2026-09-23 charged **₹1,398 for two**
(`diorin-bogo-badge-charges-double`). A Sales campaign optimises for Purchase, so an ad promising
2-for-₹699 that is charged ₹1,398 at checkout will get clicks but no sales.

| Cart state | Use this `{OFFER}` |
|---|---|
| Pair discount **works** at checkout | `2 mangalsutra — ₹699 total` |
| Pair discount **not yet working** | `₹699 · Free shipping · COD` (each) |

"Free shipping" and "COD" also appear in every script. **Not yet verified**: the cart bar currently
reads `Free Shipping From $100`. Confirm both on one real checkout, or cut them from the copy.

---

## Concept 1 — The Locker ("Asli locker mein, yeh roz gale mein")

**Why:** our best-tested hook (DM1) and no competitor uses it. Needs a stronger opening this time.
**Buyer:** married woman who owns a gold mangalsutra but keeps it locked away for fear of theft or loss.

### 1A — Original · 9:16 video · 15–18 s · Hinglish VO + captions

| Time | On screen | Text / VO |
|---|---|---|
| **0–2 s** | Close-up: hand turns a steel almirah locker key, door opens, red velvet box inside. Hard cut to her neck wearing the Diorin mangalsutra. | Text: **"Asli mangalsutra locker mein. Yeh roz gale mein."** |
| 2–6 s | She is in a local train, at a sabzi mandi, dropping kids at school. Quick cuts, mangalsutra visible each time. | VO: *"Sone wala function ke liye. Roz ke liye — yeh."* |
| 6–11 s | Flat lay of 3–4 designs, hand picks two. | VO: *"19 designs. Office, ghar, bazaar — sab ke liye."* |
| 11–15 s | Offer card over product. | Text + VO: **`{OFFER}`** · *Free shipping · COD available* |
| 15–18 s | End card: logo + "Shop now". | |

- **Primary text:** `Asli mangalsutra locker mein rehta hai. Roz ke liye chahiye ek jo bina tension ke pehen sako. 💛 {OFFER} · Free shipping · COD available. Apna design chuno 👇`
- **Headline:** `Roz pehno. Bina tension.`

### 1B — Alternative · 9:16 video · 12–15 s · POV / text-on-screen (no VO needed)

Same idea, **relatable-moment opening** instead of the locker visual. Tests which opening stops
the scroll.

| Time | On screen | Text |
|---|---|---|
| **0–2 s** | She is at the door, about to leave, touches her bare neck and looks worried. | **"POV: Mummy ne kaha mangalsutra pehen ke jao… par asli wala bahar le jaane se darr lagta hai 😅"** |
| 2–7 s | She opens a Diorin box, puts it on, checks the mirror, smiles. | **"Isliye yeh wala. Roz ke liye."** |
| 7–12 s | 3 quick outfit shots — kurti, saree, western top. | **`{OFFER}`** |
| 12–15 s | End card. | **"Shop now"** |

- **Primary text:** `Har roz ke liye asli sona bahar kaun le jaata hai? 😅 Yeh raha daily wala. {OFFER} · Free shipping · COD`
- **Headline:** `The daily mangalsutra`

---

## Concept 2 — Karva Chauth (the unclaimed festival)

**Why:** biggest open gap in the category. Karva Chauth is 29 Oct, when married women actively
shop for shringar. Launch now to allow for delivery time. **Check the delivery cutoff against a
panchang and your courier before writing a date into the ad.**

### 2A — Original · 9:16 video · 15–20 s · Hinglish · festive shringar

| Time | On screen | Text / VO |
|---|---|---|
| **0–2 s** | Close-up of hands with mehendi, Karva Chauth thali (diya, chalni, sindoor), mangalsutra laid across the thali. | Text: **"Karva Chauth 29 Oct. Thali ready. Mangalsutra?"** |
| 2–7 s | Shringar sequence: bindi → sindoor → she clasps the Diorin mangalsutra. | VO: *"Solah shringar mein sabse khaas — mangalsutra."* |
| 7–12 s | Evening shot: red saree, chalni, moonlight, mangalsutra catching the diya light. | VO: *"Is saal naya design."* |
| 12–16 s | Two designs side by side: one festive, one daily. | Text + VO: **`{OFFER}`** — *"Ek Karva Chauth ke liye, ek roz ke liye."* |
| 16–20 s | End card with order-by date. | **"Order by {CUTOFF} for delivery before Karva Chauth"** |

- **Primary text:** `🌕 Karva Chauth 29 Oct ko hai. Thali ready hai — mangalsutra naya hai? ✨ {OFFER} · Free shipping · COD. Order by {CUTOFF} for delivery before the festival.`
- **Headline:** `Karva Chauth ka mangalsutra`

### 2B — Alternative · 9:16 video · 10–15 s · "Send this to your husband"

Takes Zeraki's husband-gift angle (their `Jo biwi se kare pyar` ad has run since 8 Aug) but
**speaks to her**, so it still works in a women-only ad set. The action we want is a WhatsApp share
to the husband.

| Time | On screen | Text |
|---|---|---|
| **0–2 s** | She holds the phone up to the camera, WhatsApp chat named "Hubby ❤️" open, typing. | **"Karva Chauth gift ka hint dena hai? Yeh video bhej do 👀"** |
| 2–7 s | Chat shows her sending the product link; reply: "Kaunsa wala? 😅" | **"Bas itna likhna: 'Yeh wala.'"** |
| 7–11 s | Product close-up on neck, two designs. | **`{OFFER}`** |
| 11–15 s | End card. | **"Share with him 👉 Shop now"** |

- **Primary text:** `Is Karva Chauth hint mat do — link bhej do 😉 {OFFER} · Free shipping · COD available`
- **Headline:** `Bhej do usko 💌`

---

## Concept 3 — One mangalsutra for every outfit (Zeraki's proven winner, done better)

**Why:** Zeraki's most-duplicated mangalsutra ad (20 copies over 10 weeks) sells **outfit
matching**. We make the idea visual instead of listing it in emoji bullets, and it also explains
why she should buy two.

### 3A — Original · 9:16 video · 12–15 s · outfit transition reel (no VO; trending audio)

| Time | On screen | Text |
|---|---|---|
| **0–1.5 s** | Mirror shot, mangalsutra on neck, she snaps her fingers. | **"1 mangalsutra. 5 looks."** |
| 1.5–10 s | 5 snap/spin transitions, same mangalsutra each time: office kurti → saree → jeans + top → suit → nightsuit at home. | Label each: **Office · Pooja · Weekend · Family function · Ghar pe** |
| 10–13 s | Two designs laid side by side. | **"Aur 2 le lo toh? `{OFFER}`"** |
| 13–15 s | End card. | **"Shop now"** |

- **Primary text:** `Saree ho, suit ho ya jeans — ek hi mangalsutra, har look pe perfect. ✨ {OFFER} · Free shipping · COD`
- **Headline:** `Har outfit ka mangalsutra`

### 3B — Alternative · 9:16 creator / UGC reel · 20–30 s · talking to camera

Copies what works for Zeraki and Viharna: **22% of Zeraki's ads are creator reels**, and their
oldest mangalsutra survivor is a creator-voice ad. Film with a real married woman (creator or
customer), handheld, natural light. Not studio.

| Time | On screen | Script (her words — paraphrase allowed, keep it natural) |
|---|---|---|
| **0–2 s** | She opens a Diorin parcel on the bed, pulls out the mangalsutra, holds it to the camera. | **"Maine abhi abhi ₹699 mein mangalsutra liya aur honestly…"** *(only if cart state allows; otherwise "Maine Diorin se mangalsutra mangwaya aur honestly…")* |
| 2–10 s | Puts it on, turns to the mirror. | *"Design dekho. Bilkul heavy nahi hai, roz pehen sakti hoon."* |
| 10–18 s | Shows the second piece. | *"Doosra festive wala — Karva Chauth pe yeh pehnungi."* |
| 18–25 s | Holds the phone showing the collection page. | *"`{OFFER}`, free shipping, COD bhi hai. Link neeche hai."* |

- **Primary text:** `Honest review 💛 Roz wala + festive wala, dono ek order mein. {OFFER} · Free shipping · COD`
- **Headline:** `Real customer, real review`
- **Rule:** only say what the creator actually experienced. No "anti-tarnish", no "lasts forever",
  no invented customer counts. Keep the `with Diorin` partnership label (branded content) turned on.

---

## Test setup (keep it simple)

| Setting | Value | Why |
|---|---|---|
| Objective | Sales → Purchase | Traffic produced 1,184 LPV and 0 purchases |
| Structure | **3 ad sets (one per concept), 2 ads each (A + B)**, ABO equal budget | Stops Meta giving all spend to one cheap ad |
| Audience | Women 25–54, India, broad | Women beat men on every column |
| Placements | FB/IG Feed + Reels + Stories only. **No Audience Network.** | Zeraki runs 0 AN ads; our cheap CPM was junk inventory |
| Landing | Product page of the design shown in the ad (A); `collections/mangalsutra?sort_by=best-selling` (B) | Tests landing page alongside creative |
| Judge by | Hook ≥25% → ATC/LPV ≥3% → CPA. ROAS only after day 7 | Per 2026-09-22 report |
| Kill | Hook <15% after 3,000 impressions → recut first 3 s. No purchase at 2× target CPA → pause | |

**Production priority if you can only make 3:** 2A (festive gap, time-sensitive) → 1A (proven
hook) → 3A (Zeraki's proven winner). Make the B versions in the second batch.

## Sources

- Apify `apify/facebook-ads-scraper` run `ksaiaqMmEMPuaHkIR`, 2026-09-21 → `Diorin-Marketing-Brain/.raw/sources/zeraki-apify-2026-09-21.json` (59 mangalsutra ads filtered by landing URL or body text)
- `Diorin-Marketing-Brain/.raw/sources/mangalsutra-festive-competitors-2026-09-23.json` (festival dates, Viharna creator ads, Diwali gap probe)
- `ads-research/analysis/2026-09-22-mangalsutra-lpv-column-report.md` (DM1/DM2/DM3 results, gender split)
- `ads-research/analysis/2026-09-21-zeraki-teardown-and-entry-plan.md`

Related: [[mangalsutra-offer-copy-fix-2026-09-23]] · [[2026-09-21-zeraki-teardown-and-entry-plan]] · [[mangalsutra-static-ad-plan-20]]
