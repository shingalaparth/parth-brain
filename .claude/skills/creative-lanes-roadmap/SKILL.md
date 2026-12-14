---
name: creative-lanes-roadmap
description: Build the creative testing roadmap — define avatars on the six psychographic variables, build the avatar x angle lane matrix, prioritise lanes by market share, audit the account for missing ad formats, and run the bi-weekly retro that decides pivot-or-drop. Use for "what creative should we make next", "we keep running out of ad ideas", "define our customer avatar", "which angle should we test first", "what formats are missing from the account", "run a creative retro".
---

> **Copied into Parth Shingala's brain on 2026-10-13 from Mehul's vault (read-only source). Paths on this Windows PC:**
> - Mehul's notes (`01-Diorin/`, `00-Shared/`, `06-MLabs/`…) → read them in Mehul's live brain `E:\Business\Brains\mehul_brain\` at the same path (read-only; updated by GitHub pull).
> - `/Users/mehulkalathiya/Downloads/Diorin Creative/` → `E:\Z temps\Diorin Creative\` · logos `D:\Editing Project\Diorin\Logo\` · Mac-only paths (CoWork, HyperFrames plugin cache, Mangasutra Edit) are not on this PC.
> - Write new Diorin work into `35-Work-for-Others/diorin/` (Parth's brain), its tasks, projects and decisions into `35-Work-for-Others/diorin/tasks/`, `projects/`, `decisions/` (`add.py` does it); log every activity with `add.py log`. **Never write into `E:\Business\Brains\mehul_brain`.** Live Meta account changes need Mehul's OK.


# Creative Lanes Roadmap

The creative-strategy layer from Marketing Expert Kit **file 21 §8–§9**, run against a live account.

**Read `00-Shared/Marketing-Expert-Kit/21-finance-led-scaling-system.md` §8–§9** for the full method,
and **`16-ai-creative-brief-system.md`** for the brief/production contract this roadmap feeds.

**The one idea:** post-Andromeda, **creative does the targeting.** So the unit of testing is not an
audience — it is a **lane**.

> **Lane** = one avatar × one angle (× one offer, when the offer is under test)
> **Batch** = one lane delivered in one format → one batch lives in one ad set

**Division of labour:** this skill decides *what to make and in what order*. `16-ai-creative-brief-system`
turns a chosen lane into a production brief. `meta-scaling-optimizer` decides what to kill once it
runs. Do not write briefs here.

---

## 0 · Resolve the brand, and load real evidence before inventing anything

Stop at the first that answers: user named a brand → session established one → working directory →
**otherwise ask.**

Then load, before writing a single avatar:

- The brand's context files (`01-Diorin/<brand>/context/` — who buys, money math)
- Current account performance (`ads_get_ad_entities` at ad level, last 30–90d) — **what already
  worked is the strongest evidence you have about who the avatars are**
- Existing lanes already tested, from the ad set naming convention and any prior roadmap

**Never invent an avatar from general knowledge about a category.** If there is no first-party
evidence, §2 is the job — do that first and say so.

---

## 1 · Mode select

| The ask | Mode | Section |
|---|---|---|
| "Who are we actually selling to" | **A — Define avatars** | §3 |
| "What do we test next / in what order" | **B — Lane matrix + roadmap** | §4 |
| "What's missing from our creative" | **C — Format gap audit** | §5 |
| "Run the retro" · "what did we learn" | **D — Retro + pivot-or-drop** | §6 |
| Full pass | §2 → A → B → C. Run D on the next cycle | |

---

## 2 · Research first — this is the step that decides everything downstream

Wrong research means every rupee spent afterwards is a cost, not an investment. Spend most of the
time here.

**Sources, in order — your own first, then repeat all four for competitors:**

1. Your **product reviews** (site, and Amazon listing if any)
2. **Reddit** — where opinions are most authentic and the language is most usable
3. **Organic social comments** — Instagram, Facebook, TikTok
4. **Your ad comments** — top creatives carry the most engagement, so the most material

Competitor passes are where market-share opportunities live: what their customers say fell short,
what disappointed them, what expectations went unmet. Those become your messaging.

**Read real text. Do not substitute a model's general knowledge of the category** — the whole point
is capturing *how people actually write and phrase it*, so the copy can speak the way they speak.

### Extract exactly these six things

| Extract | Why |
|---|---|
| **Pain** before purchase | The problem-aware entry point |
| **Trigger** — what made them buy, how they found you | The moment the ad has to recreate |
| **Objections** that held them back (price, insufficient info) | Answer these on the PDP *and* in creative |
| **Other solutions tried before yours** | Calling out failed attempts resonates instantly and lands your product harder as the solution |
| **Transformations** — before/after | Proof material |
| **Golden-nugget reviews** | The specific line usable verbatim as ad copy. Not "I'm obsessed with this" — something like *"I'm a gym instructor and I sweat half the day, I'm shocked this lasts"* |

Store the raw extracts with their source URL and date. Quotes used in ads must be traceable —
`verification-before-shipping` applies to anything customer-facing.

---

## 3 · Mode A — define avatars

**An avatar is psychographics, never demographics.** Age, gender, income, statistical data do not
belong in it. Attitudes, aspirations, hobbies, interests, beliefs, lifestyle do.

Six variables, in this order:

| # | Variable | What to write |
|---|---|---|
| 1 | **Desire** | The end outcome or the person they want to be. **Distinguish want from mass desire:** "I want to clear my acne" is a *want*; feeling attractive / in control / relief / pain avoidance / convenience is the *mass desire* that already exists and is emotionally charged |
| 2 | **Experience** | The contextual situations that formed the desire |
| 3 | **Emotion** | Purchase intent is emotional; the experience triggers the emotion. Name the specific emotions |
| 4 | **Awareness level** | unaware → problem aware → solution aware → product aware → most aware |
| 5 | **Belief** | Their current view of reality — **this is where the objections are.** The ad's job is to show a new belief |
| 6 | **Behaviour** | What they currently do, dictated by their beliefs. Calling out current behaviour cuts through noise faster than anything else |

Write **3–5 avatars**, each on all six variables, each traceable to §2 evidence. Label them A1, A2…

**Quality bar:** if an avatar could be swapped for any competitor's customer without changing a word,
it is not finished. The doctor test — the customer must feel examined, not glanced at.

---

## 4 · Mode B — the lane matrix and the roadmap

**Angle** = the strategic framing of the message / the belief and position being sold. Label G1, G2…

Build the matrix:

```
          G1        G2        G3        G4        G5
    A1    L1        L2        L3        ...
    A2    ...
    A3
```

5 avatars × 5 angles = **25 lanes**. × 3 delivery types (static / video / carousel) = **75 batches**.
Layer ad formats and the pipeline never empties. That is the point: *you never run out of things
to test.*

### Prioritise

Estimate **what share of the target market falls into each avatar × angle combination** — from §2
evidence where it exists, AI-assisted research where it does not, **and label which is which.**
Test the heaviest-weighted lanes first, then work down. That ordered list **is** the roadmap.

**Budget reality:** at low spend you can hold only one or two lanes in market at a time. State
explicitly how many concurrent lanes the brand's budget supports — one testing ad set per lane, and
a lane needs enough spend to reach a read. Do not hand a founder a 25-lane roadmap they can run in
four years.

### Why lanes at all

Keep hitting the same avatar with the same angle and the pool exhausts — frequency climbs, CPA
climbs, performance falls. New lanes are new audience pockets for the algorithm, and they are the
mechanism for lifting the CBO ceiling in `meta-scaling-optimizer` §4.

---

## 5 · Mode C — format gap audit

Pull the last 90 days at ad level, classify every ad by format, and **report what is missing.** The
account works as a system; each format moves someone one step closer.

The reference portfolio:

- **Partnership ads** (creator posts from their own handle, brand puts spend behind it)
- **Founder-led / storytelling** — and specifically founder content that **leans into controversy**
- **UGC**
- **New-style content**
- **Benefit callouts**
- **Product highlight**
- Us-vs-them · split screen · grid · units-sold / restock announcements · carousels · product-line
  introductions · whitelisting

**Prioritise whatever is missing entirely** over another variation of what is already there.

**Why controversy works:** Meta's own annual reporting says the content driving the most off-platform
clicks is consistently breaking-news and clickbait-shaped — intrigue and curiosity. Controversy buys
the extra seconds; the storytelling then does the work. *For Diorin/MLabs: controversy must stay
within `diorin-quality-bar` and `mehul-voice-and-style`. Do not manufacture a controversy about a
person, a competitor, or an unverified claim.*

**Partnership ad setup:** ad level → toggle partnership on → *Add a partnership* → search creator →
select your IG + FB → send review request. Then put the **creator as first identity, brand second**,
use **dynamic identity**, add landing page + CTA. **Do not change the caption** — you lose the
organic post's accumulated engagement.

### Swipe file rules — these change what you take from a competitor

| Source | Take | Do NOT take |
|---|---|---|
| **Direct competitors** | Winning **avatars and angles** — what they double down on, their hooks | **The visual.** Launching lookalike ads dilutes the market, shows the same audience the same ad, spikes CPMs, and everyone loses |
| **Indirect competitors / other niches** | Creative inspiration. Statics: use the **composition** as a template. Video: use the **script structure** as a template — everything filling it comes from your brand, product and §2 research | — |

Signals an ad is actually working: Meta Ad Library sorts by **impressions**; Atria / Foreplay /
Motion sort by **longest-running**. A long-running ad is almost certainly selling. The
`ads_library_search` tool and the Apify Facebook Ads scraper can both pull competitor ads —
`ads_library_search` first.

---

## 6 · Mode D — retro and pivot-or-drop

**Cadence: bi-weekly.** One exception, below.

### The retro

Analyse **winners and losers**, from the closed period only.

- **Winners** → what specifically worked (hook, angle, format, avatar)? That is what you iterate on
  next.
- **Losers** → decide: *is this lane still under-tested* (iterate, keep testing) *or has it been
  tested multiple times* (log the learning, avoid it in future)?

### The pivot-or-drop rule

> After **3–5 intentful batches** in a lane you have enough signal. Either keep testing that lane
> with more batches, or drop it and move budget, time and energy elsewhere.

"Intentful" is load-bearing: a batch that never got spend was not a test. Cross-check spend at ad set
level before counting it — an unspent batch counts toward nothing, and the fix for it lives in
`meta-scaling-optimizer` §6.

### The 24–48 hour exception

**When a winner is confirmed, iterations jump the bi-weekly queue.** Media buyer identifies the
winner → relays it → variations briefed within 24–48 hours → production.

**Why iterations outrank new tests:** production time and ad spend behind a *proven* concept beat the
same resources spent on unproven ads. That is the difference between a flywheel and the
start–stop–restart loop.

### Then go back to §2

Research → lanes → brief → produce → launch → analyse → iterate → **research again.** That is the
flywheel. Skipping the retro is what turns it back into a treadmill.

---

## 7 · Output

Write to the brand's folder — `01-Diorin/<brand>/creative/` or `03-Clients/<name>/creative/`, dated.
The roadmap file holds: the avatars (all six variables each), the lane matrix with priority
weighting, the concurrent-lane budget reality, the format gap list, and the tested-lane ledger with
batch counts so the pivot-or-drop rule has something to count.

Never write brand creative into `00-Shared/` — that layer is method only.
