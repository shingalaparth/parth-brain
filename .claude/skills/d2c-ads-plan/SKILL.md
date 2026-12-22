---
name: d2c-ads-plan
description: Plan a D2C paid-ads campaign (Meta first) before anything is built. Pulls live account, store and pixel evidence, runs the Marketing Expert Kit decision order, sets the economics (breakeven CPA, loss cap), and writes a dated plan with a Launch Spec that the d2c-ads-launch skill builds from. Use when asked to "plan a campaign", "ads plan", "what campaign should we run", "plan the Diwali/new product/catalog campaign", "D2C ad plan", or before any new campaign, relaunch or big structural change. Advisory only; it never changes an ad account.
---

> **Copied into Parth Shingala's brain on 2026-12-17 from Mehul's vault (read-only source). Paths on this Windows PC:**
> - Mehul's notes (`01-Diorin/`, `00-Shared/`, `06-MLabs/`…) → read them in Mehul's live brain `E:\Business\Brains\mehul_brain\` at the same path (read-only; updated by GitHub pull).
> - `/Users/mehulkalathiya/Downloads/Diorin Creative/` → `E:\Z temps\Diorin Creative\` · logos `D:\Editing Project\Diorin\Logo\` · Mac-only paths (CoWork, HyperFrames plugin cache, Mangasutra Edit) are not on this PC.
> - Write new work into Parth's brain (`30-Ventures/<venture>/` for own ventures, `35-Work-for-Others/<business>/` for Diorin, `30-Ventures/<venture>/clients/<client>/` for a venture's clients, `35-Work-for-Others/clients/<client>/` for Parth's own clients), tasks, projects and decisions into that business's own `tasks/`, `projects/`, `decisions/` (`add.py` does it); log every activity with `add.py log`. **Never write into `E:\Business\Brains\mehul_brain`.** Live ad-account changes need the owner's OK.
> - **Reading vs writing:** read Mehul's files where they are (read-only). When this skill says to append to or update a file in Mehul's brain, write that row or note into Parth's brain instead, using Parth's folders: `06-MLabs/...` → `30-Ventures/mlabs-growth/` (HiveBundles products → `30-Ventures/hivebundles/`), `01-Diorin/...` → `35-Work-for-Others/diorin/`. Data and scans go in `evidence/`, plans and reviews in `strategy/`, decisions in `decisions/` (`add.py new decision`). Create the folder with its folder note (named after the folder) if it is missing.

> **Vault root:** `/Users/mehulkalathiya/Downloads/CoWork`. Every path in this skill is relative to it, whatever the current working directory.

# D2C Ads Plan

This skill produces **one decision-ready plan** for **one campaign**. It never creates, edits or activates anything in an ad account. Building and going live is the job of `d2c-ads-launch`, which refuses to run without a plan written by this skill.

The method comes from the **Marketing Expert Kit**. The brand facts come from the **brand context file**. Both are read fresh on every run, and nothing from them is copied into this skill. If the vault changes, the next run picks it up automatically.

---

## 0 · Load the dynamic context (every run, in this order)

1. **Resolve the brand.** Stop at the first rule that answers:
   - the user named it;
   - the session already established it;
   - the working directory makes it clear;
   - otherwise ask. Never guess between brands: accounts, currencies and pixels differ.
2. **Read the brand context file:** `01-Diorin/ads-skills-context/<brand>.md`. For a client brand, use `03-Clients/<client>/ads-skills-context/<brand>.md`. It lists the account, pixel, catalog, store, FX, notes folder, and the canonical files to read (economics, routing, priorities, latest notes). Read every file it points to. **If it points to a file that no longer exists, say so. Do not fill the gap from memory.**
3. **Read the incident log** next to it (`incident-log.md`). Every incident listed there is a lesson the plan must respect.
4. **Read the Kit router:** `00-Shared/Marketing-Expert-Kit/00-start-here.md`. Then read only the Kit files the scenario router names for this situation. Kit files 21, 23, 24, 25 and 31 are almost always needed for a new campaign.
5. **Precedence when sources disagree:**
   - Owner decisions in the brand's `context/` files come first.
   - The Kit comes second. It is the canonical method since the 2026-09-22 owner decision in `CLAUDE.md`.
   - Older brand rule files (for example `01-Diorin/system/ad-rules.md`) come last. Their hard constraints (monthly spend ceiling, markets) still apply, but their fixed "+20%/+30%" scaling bands are overridden by Kit 12/21/25.

State in the plan which files and which dates you read.

## 1 · Pull the live evidence (date-stamp everything)

Use the connectors named in the brand context file. Minimum set:

| Evidence | How | Why |
|---|---|---|
| Account state | Meta: campaigns with status, objective, spend, purchases, ROAS, CPA for the last 30 and 90 days; list **everything currently ACTIVE** | Avoid double spend. See what has actually worked |
| Store truth | Shopify: orders, AOV, category and product sales (last 120d), stock of candidate products | Meta numbers are directional; the store is the truth |
| Pixel health | Dataset stats for the last 7d on the canonical pixel: Purchase count vs Shopify orders, event sources | A plan built on a broken pixel is void (Kit 22) |
| Catalog (if catalog ads) | Data-source count vs Shopify published variants; match rate; published ghosts | Kit 22 catalog workflow |
| Recent decisions | The brand notes folder and experiment log: last 30 days | Do not repeat a failed test; do not undo an owner decision |

If a source can't be reached, write **"not verified"** next to that item and name the conclusion it blocks. Never infer it.

## 2 · Run the Kit decision order (00-start-here)

1. **Outcome and success measure.** One sentence each, with a timeframe (for example "profitable first orders for the Top-40 bestsellers by 15 Oct").
2. **Operational, tracking and economics check.** Is checkout honest (ad price = site price = checkout price)? Is the pixel healthy? Is the stock there? A failure here becomes the plan's first action. It is not a footnote.
3. **Largest supported constraint.** Separate what you observed from what you are guessing.
4. **Scenario and method.** Name the Kit scenario row and the single method chosen (Kit 31). Give one line on why the alternatives lost.
5. **Bounded action.** Fill in section 3 below.

## 3 · Economics and the loss cap (Kit 21, 24, 12)

Compute and show your working:

- `breakeven CPA = AOV × gross margin`. Take AOV from the store (last 120 days) and margin from the economics file.
- `target CPA = AOV / target ROAS`, using the target from the economics or context file.
- **Loss cap** = the maximum total the owner will lose on this test if it fails. This number is required. If the owner hasn't given one, propose one and mark it as a proposal.
- **Planned expected purchases** = test spend / assumed CPA. This is an expectation, not a sample guarantee (Kit 24).
- Flag anything unknown (contribution margin, RTO) as unknown. Never present gross-margin breakeven as profit.

## 4 · Campaign design

Decide each item and give a one-line reason, citing the Kit file:

- **Objective and optimisation event (Kit 23).** Purchase unless there is a written reason. Past Traffic, Add-to-cart or Engagement results in the incident log count as evidence against those objectives.
- **Structure (Kit 24).** Use the simplest structure that answers the question. Say ABO or CBO and why. Say how existing ACTIVE campaigns are protected from overlap or double spend.
- **Products and offer (Kit 27).** Which product set, or which PDP or collection is the landing page. Confirm the offer mechanics work at checkout; do not just check that they display.
- **Audience and placements (Kit 07, 24).** Say which settings are hard constraints and which are suggestions to Meta. Exclude a placement only with evidence, and cite it.
- **Creative (Kit 26, 16).** The formats and assets that exist today versus those still to produce. Claims must be substantiated (`verification-before-shipping`).
- **Measurement (Kit 22, 02).** Say what counts as success, where it is read (store first), the attribution setting, and the UTMs.
- **Budget and pacing.** Daily budget, and the worst case under Meta's rules: up to **175% of daily budget in a day** and up to **7× the daily budget per Sun–Sat week** (Meta Help 190490051321426, verified 2026-09-24; re-verify if older than 90 days). Include the **campaign spend cap** (= loss cap), the scheduled start time, and the review dates.
- **Stop and scale rules.** Stop conditions tied to the loss cap and the purchase evidence. Scaling is only via the Kit 12/21 gate: every increase needs a cap, a review window, a rollback rule and an owner. Never a fixed "+20% every 3 days" (Kit 25).
- **Seasonal timing (Kit 25).** Work back from the real delivery cutoff and the stock position.

## 5 · Write the plan file

Write it to the brand's paid notes folder (from the context file) as `YYYY-MM-DD-<campaign-slug>-plan.md` with exactly these sections:

1. **Recommendation.** 3–5 lines covering what to run and why.
2. **Evidence read.** Sources, dates, windows, currency and FX, and anything "not verified".
3. **Economics.** Breakeven CPA, target CPA, loss cap, expected purchases, unknowns.
4. **Design.** The decisions from section 4, each with its Kit reference.
5. **Launch Spec.** This is the contract `d2c-ads-launch` builds from and checks against, field by field. Keep this table shape:

| Field | Value |
|---|---|
| Brand / ad account ID / currency / account timezone | |
| Pixel (dataset) ID / optimisation event | |
| Catalog ID / product set name and filter (if catalog) | |
| Campaign name / objective / CBO or ABO / bid strategy | |
| Daily budget / **campaign spend cap (loss cap)** / worst-day 175% amount | |
| Scheduled start (account timezone) / end or none | |
| Geography / age / gender / Advantage+ audience on or off | |
| Placements (include / exclude) | |
| Identity: Page ID / Instagram account | |
| Creative: format, assets, primary text, headline, CTA | |
| Landing URL + UTMs | |
| Launch-watch pause triggers (see d2c-ads-launch §H) | |
| Review dates / stop rule / scale gate | |
| Owner who approves activation | |

6. **Experiment record** (Kit 25 table): hypothesis, control and variation, unit, metric and guardrails, budget and stop condition, window.
7. **Open items.** Only the ones that block launch. Say who owns each one.

Then tell the user: *"Plan ready. Run `d2c-ads-launch` with this plan when you want to build it."*

## Hard rules

- No account changes. No "I'll just create it paused". That belongs to `d2c-ads-launch`.
- Never merge numbers from two brands or two ad accounts.
- Never invent prices, claims, benchmarks or IDs. Read them or mark them unknown.
- A plan with no loss cap, no stop rule or no store-truth metric is not finished.
