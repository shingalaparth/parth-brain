---
name: ecom-brand-audit
description: Audit a D2C e-commerce brand against the 8–9 figure pattern and output what is blocking scale. Scores the store /100 across market, research, creative, funnel, offer, retention, channels and team; runs the landing-page, creative and funnel-break-point sub-audits; ends in top-5 break points, a 30-day test backlog and a 90-day roadmap. Use for "audit my brand", "audit the store", "score my store", "why aren't we scaling", "what's blocking us from 8 figures", "full brand audit", "what should we fix first". Read-only; it never changes an ad account or a store.
---

> **Copied into Parth Shingala's brain on 2026-12-17 from Mehul's vault (read-only source). Paths on this Windows PC:**
> - Mehul's notes (`01-Diorin/`, `00-Shared/`, `06-MLabs/`…) → read them in Mehul's live brain `E:\Business\Brains\mehul_brain\` at the same path (read-only; updated by GitHub pull).
> - `/Users/mehulkalathiya/Downloads/Diorin Creative/` → `E:\Z temps\Diorin Creative\` · logos `D:\Editing Project\Diorin\Logo\` · Mac-only paths (CoWork, HyperFrames plugin cache, Mangasutra Edit) are not on this PC.
> - Write new work into Parth's brain (`30-Ventures/<venture>/` for own ventures, `35-Work-for-Others/<business>/` for Diorin, `30-Ventures/<venture>/clients/<client>/` for a venture's clients, `35-Work-for-Others/clients/<client>/` for Parth's own clients), tasks, projects and decisions into that business's own `tasks/`, `projects/`, `decisions/` (`add.py` does it); log every activity with `add.py log`. **Never write into `E:\Business\Brains\mehul_brain`.** Live ad-account changes need the owner's OK.
> - **Reading vs writing:** read Mehul's files where they are (read-only). When this skill says to append to or update a file in Mehul's brain, write that row or note into Parth's brain instead, using Parth's folders: `06-MLabs/...` → `30-Ventures/mlabs-growth/` (HiveBundles products → `30-Ventures/hivebundles/`), `01-Diorin/...` → `35-Work-for-Others/diorin/`. Data and scans go in `evidence/`, plans and reviews in `strategy/`, decisions in `decisions/` (`add.py new decision`). Create the folder with its folder note (named after the folder) if it is missing.

> **Vault root:** `/Users/mehulkalathiya/Downloads/CoWork`. Every path below is relative to it, whatever the working directory.

# Ecom Brand Audit — 8–9 figure pattern

Method source: `00-Shared/Ecom Brand Breakdown Vault/` — 66 breakdowns of 8–9 figure DTC brands plus playbooks.
**The vault is the method. This skill is the runner.** Read the playbooks fresh every run; never answer from
memory of them and never copy their contents into this file. If the vault changes, the next run picks it up.

Scope: **one brand, one audit, one dated file.** Advisory only. No Meta / Shopify / GA4 / GBP mutation.

---

## 0 · Resolve the brand and the pipes

Stop at the first rule that answers: user named it → session already established it → working directory
disambiguates (`01-Diorin/Diorin/`, `01-Diorin/sanskrutibydiorin/`, `03-Clients/<name>/`, `07-HabitMile/`)
→ **otherwise ask.** Never guess between Diorin brands: separate accounts, currencies and seasons.

Then read, in order:

1. `01-Diorin/META-ADS-ACCOUNT-ROUTING.md` (any Diorin brand) — brand → Meta account.
2. `01-Diorin/ads-skills-context/<brand>.md` — account, pixel, catalog, store, FX, notes folder, and the
   canonical files to read. Read every file it points to. **If it names a file that no longer exists, say so;
   do not fill the gap from memory.**
3. That brand's `context/economics.md` and `context/priorities.md`. These beat the vault on every number.
4. `01-Diorin/ads-skills-context/incident-log.md` — settled questions. An audit that re-raises a settled
   item is a defect.

## 1 · Load the audit method (read, don't restate)

| Always | File |
|---|---|
| Master scorecard + section weights | `00-Shared/Ecom Brand Breakdown Vault/03-Playbooks/Store Audit Checklist.md` |
| Symptom → cause → fix table | `.../03-Playbooks/Funnel Break Points Diagnostic.md` |
| Thresholds | `.../05-Agent-RAG/Benchmarks and Numbers.md` |
| Branch choices (funnel, offer, format, channel) | `.../05-Agent-RAG/Decision Trees.md` |

Conditional: `.../03-Playbooks/Landing Page Audit.md` (scoring section D) · `.../03-Playbooks/Creative Audit.md`
(scoring section C) · `.../04-Niche-Maps/Niche - <category>.md` · `.../03-Playbooks/Diorin Application Playbook.md`
(any jewelry brand) · 1–3 `01-Brand-Profiles/` notes as evidence for each recommendation · `.../05-Agent-RAG/Retrieval Index.md`
when the question doesn't map to a section above.

## 2 · Pull live evidence — date-stamp every number

Use the connectors named in the brand context file. Minimum:

| Evidence | Feeds |
|---|---|
| Meta: last 30d + 90d by campaign/ad — spend, purchases, ROAS, CPA, CTR, CPM, hook rate, format mix; count of ads launched vs ads that reached meaningful spend | C, G |
| Store: orders, AOV, CVR, returning-customer rate, product/category sales (120d), stock on candidate SKUs | A, D, E, F |
| Pixel/dataset: 7d Purchase count vs store orders, event sources | G — a broken pixel voids the scores that depend on it |
| Site, on mobile first: PDP/LP/advertorial/cart/checkout | D |
| Brand notes + experiment log, last 30d | every section — do not re-propose a failed test |

**Unreachable source → write `not verified` and name the score it blocks.** Never infer a number.
Score 0 means observed-as-missing; `not verified` is not 0.

## 3 · Score /100 and show the evidence

Sections and weights come from the Store Audit Checklist (A 10 · B 10 · C 20 · D 20 · E 10 · F 10 · G 10 · H 10).
Each item 0 missing / 1 partial / 2 strong. One line of evidence per item — a number with its window and source,
or what you saw on the page. **No bare scores.**

Sections C and D are rolled up from the sub-audits: run the Creative Audit and Landing Page Audit on their own
scales, then normalise each to /20. Do not mix the scales in one table.

Then take the band action from the checklist's scoring table (<40 foundational · 40–60 loop · 60–80 horizontal · >80 expansion).

## 4 · Translate before you prescribe

The vault's thresholds are a US-market agency's rules of thumb and its revenue/ad-count figures are the author's
estimates (SimilarWeb / ad library). Two consequences, both mandatory:

- **Label them directional**, and separate (a) what a brand demonstrably does, (b) the author's estimate,
  (c) your inference.
- **Convert, don't import.** `~$60 minimum AOV`, `$100–200 min test spend`, `$100–200/day CBO` are USD on US
  margins. Restate them in this brand's currency and economics before using them as a pass/fail. Ad math obeys
  the brand's `context/economics.md` (gross-margin breakeven ROAS 2.0, operating target 2.5; true contribution
  breakeven unknown until shipping, RTO and fees are tracked) — **never the vault's numbers.**

A vault threshold that contradicts an owner decision loses. Show the disagreement; never average the two.

## 5 · Output

Write one file. Nothing else is the deliverable.

| Brand | Path |
|---|---|
| Diorin / Sanskruti | `01-Diorin/<brand>/ads-research/analysis/YYYY-MM-DD-brand-audit.md` |
| Client | `03-Clients/<client>/ads-research/analysis/YYYY-MM-DD-brand-audit.md` |
| HabitMile | `07-HabitMile/evidence/YYYY-MM-DD-brand-audit.md` |

Structure, in this order:

1. **Header** — brand, account ID, store, currency + FX, windows audited, files read with their dates,
   and everything that came back `not verified`.
2. **Score table** — section · score/weight · the one number or observation that set it.
3. **Top 5 break points** — each as `symptom → likely cause → fix`, routed through the Funnel Break Points
   Diagnostic, each citing a `[[Pattern]]` note and 1–3 `[[Brand]]` notes. Ranked by money at stake, not by
   how easy the fix is.
4. **30-day test backlog** — table: `# · hypothesis · avatar · angle · concept · hook · page · metric · threshold`.
   Every row needs a kill threshold and a loss cap in the brand's currency.
5. **90-day roadmap** — sequenced, each item owning one break point from §3.
6. **What this audit could not see** — the gaps, and what evidence would close each one.

Then update the responsible brain's `hot.md` / `index.md` / log per the brand's write protocol.

## 6 · Gates

- Run `verification-before-shipping` on every number before the file ships.
- Every number states its window and source. Meta-attributed ROAS ≠ GA4 Paid Social ROAS ≠ store truth —
  three different things, never one row.
- Never mix two brands' numbers in one table.
- Competitor and vault brand figures are snapshots. Re-verify any that a decision hinges on, or label the
  decision as resting on an unverified snapshot.
- Flag ethics/policy risk where the vault's tactics touch it: fabricated testimonials, medical claims,
  hidden subscription terms, AI actors presented as patients. Flag it; do not quietly design it in.
- Do not recommend creative volume while hit rate is under 5% — fix research and hypotheses first.
  Do not recommend unaware statics straight to a PDP.
- No credentials, tokens or customer PII in the output.

## 7 · Hand-off

This skill diagnoses. It does not plan or build.

`d2c-ads-plan` takes a break point and turns it into one campaign plan · `d2c-ads-launch` builds and goes live
from that plan · `ecom-profit-engine` answers whether the business may spend more at all — run it **first** when
the audit's answer looks like "spend more" · `daily-ads-check` is the daily read, not this.
