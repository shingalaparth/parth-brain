---
title: 01-Diorin — Master Start Here
type: hub
scope: entry-point
updated: 2026-09-29
tags: [start, hub, diorin, sanskruti]
---

# 01-Diorin — Start Here

> [!NOTE]
> **AI agents: read [[AGENTS]] (identical copy: `CLAUDE.md`) first.** This page is the human-friendly shortcut.

The one entry point for everything in `01-Diorin/`. Humans and AI agents read this first, then go to a brand's own `AGENTS.md`.

> [!IMPORTANT]
> **Two brands, two ad accounts, two stores. Resolve the brand before any Meta or Shopify call:** [[META-ADS-ACCOUNT-ROUTING]].

| Brand | Folder | Meta ad account | Shopify store |
|---|---|---|---|
| **Diorin** — year-round 18K gold-plated fashion jewellery | `Diorin/` | `1296971795644150` (`DN4899C-Diorin`, USD) | diorin.com |
| **Sanskruti by Diorin** — festival-season jewellery and gifts (Rakhi, Ganesh, Navratri, Diwali) | `sanskrutibydiorin/` | `1562516501912448` (`DN4899C-RakhiByDiorin`, USD) | rakhibydiorin.com (`n6e1ap-z2.myshopify.com`, INR) |

Use the account **ID**, never the display name. The Shopify MCP may be connected to one store only; confirm with `get-shop-info` first. Never mix the two brands' numbers in one table.

## What is in this folder

| Path | What it is | Why it exists |
|---|---|---|
| [[00-START-HERE\|Diorin/]] | Main brand: context, ads, creative, two brains (Second / Local SEO) | Everything about diorin.com |
| [[00-START-HERE\|sanskrutibydiorin/]] | Festival sub-brand: context, campaigns, ads research, festival research, creative, audit | Its own account, data and seasons; inherits Diorin's positioning |
| [[META-ADS-ACCOUNT-ROUTING]] | Brand → Meta account routing | Stops agents using the wrong account |
| [[ads-skills-context/README\|ads-skills-context/]] | Brand facts, incident log and experiment log for the `d2c-ads-plan` and `d2c-ads-launch` skills | The skills read this on every run |
| [[system/README\|system/]] | Founder-internal: Monday decision cycle, ad rules, prompts, checklists | How Mehul runs the Diorin 4h block; not for contractors |
| Root `00-Shared/` (outside this folder) | Shared method and skills: [[00-Shared/README\|Shared README]] | One copy of the method for both brands and mlabs |

## Same shape in both brands

`AGENTS.md` · `CLAUDE.md` · `context/` (owner truth) · `Ads-Log/` (dated plans, launches, audits) · `ads-research/` (plans by type) · `campaigns/` (one record per Meta campaign) · `creative/` · `daily-checks/` · `festival-research/` · `system/`. A folder can be empty until it is needed. Only Diorin has brains (Second, Local SEO).

## Where to start — pick your role

**AI agent:** resolve the brand in [[META-ADS-ACCOUNT-ROUTING]] → that brand's `AGENTS.md` → its `context/` → [[00-Shared/Marketing-Expert-Kit/00-start-here|Marketing Expert Kit]] for method → [[ads-skills-context/README|ads-skills-context]] for ad work.

**Diorin's marketer:** [[00-START-HERE|Diorin Start Here]], then [[00-Shared/Marketing-Expert-Kit/00-start-here|the kit]]. You do not need `sanskrutibydiorin/` or `system/`.

**Sanskruti's marketer:** [[00-START-HERE|Sanskruti Start Here]], then the kit. You do not need `Diorin/` or `system/`.

**Founder:** [[00-START-HERE|Diorin]] · [[00-START-HERE|Sanskruti]] · [[system/README|system/]].

## Sharing rule (replaces the old sharing guide)

Give a contractor **their brand folder plus root `00-Shared/`**, never the whole of `01-Diorin/`. Never share `system/` (it is the rulebook for judging their work) or the other brand's folder (different currency, season and account, so it mis-benchmarks their own numbers). Ad-account access is granted in the platform, never in a file.

## Where new files go

| Output | Goes to |
|---|---|
| Dated ad plan, launch, handoff or audit | that brand's `Ads-Log/` (`YYYY-MM-DD-topic.md`) |
| Ad plan or analysis by type (hooks, static ads, campaign plan, launch, setup, analysis) | that brand's `ads-research/<type>/` |
| One Meta campaign record | that brand's `campaigns/` |
| Creative brief or asset | that brand's `creative/` |
| Launch incident or experiment result | `ads-skills-context/` |
| Reusable, brand-free method | root `00-Shared/` |

## Ground rules

- Evidence over opinion: numbers live in the file that captured them; date every metric and name its system.
- Brand isolation: cross-brand links are labelled and never required.
- Scraped page data under `Diorin/Diorin-Second-Brain/wiki/site/` is read-only.

## Inside each brand folder

### `Diorin/`

| Folder | What it holds | Why it is here |
|---|---|---|
| `context/` | Diorin business profile, economics, audience, market, competitors, positioning, kill criteria, offers, the [[01-Diorin/Diorin/context/GROWTH-EXECUTION-PLAN\|Growth Execution Plan]] and [[01-Diorin/Diorin/context/FOUNDER-GROWTH-PLAYBOOK\|Founder Growth Playbook]] | Facts and decisions every agent must read before acting |
| `Ads-Log/` | Dated paid-ads plans, launches, handoffs, audits | Append-only history; strategy is not edited here |
| `ads-research/` | Ads plans by type: `creative-plans/`, `static-ads/`, `hooks/`, `campaign-plans/`, `launches/`, `setup/`, `analysis/` | Structured ad thinking, same layout as Sanskruti |
| `campaigns/` | One record per Meta campaign run | Empty until Diorin campaign records are written |
| `creative/` | Briefs and creative analysis | Static and video briefs for the design and content team |
| `daily-checks/` | Dated daily account checks (last: 2026-08-09) | Diagnoses why orders moved; written by the `daily-ads-check` skill |
| `festival-research/` | Festival research | Empty placeholder for Diorin festivals (Valentine's, Bhai Dooj) |
| `Diorin-Second-Brain/` | Evidence: site crawl, GSC, GA4, CrUX, DataForSEO, Meta captures | "What is true?" Never holds recommendations |
| `Diorin-Local-SEO-Brain/` | Local entity work: GBP eligibility, NAP, citations, Surat | Only local decisions |
| `system/` | Brain navigation and rules: `AGENTS`, `hot`, `index`, `BRAIN-REGISTRY`, `SOURCE-REGISTRY`, `APPLICABILITY-REGISTER`, `GUIDE-SYNTHESIS`, `CHANGELOG`, `guide/` build transcripts | The brains are not used day to day; these files explain them when needed |

### `sanskrutibydiorin/`

| Folder | What it holds | Why it is here |
|---|---|---|
| `context/` | Sanskruti-only owner truth (inherits Diorin positioning) and `projections/` (Rakhi order and spend model) | Facts every agent must read first |
| `Ads-Log/` | Dated ad plans and launches; `audit/` holds the Rakhi account audit (money map, creative, funnel, action plan, handoff, stairway postmortem) | History and provenance |
| `ads-research/` | Ads plans by type: `creative-plans/`, `static-ads/`, `hooks/`, `campaign-plans/`, `launches/`, `setup/`, `analysis/` (Navratri, catalog bestseller, warm retargeting, traffic and AOV analysis) | Structured ad thinking per season |
| `campaigns/` | One folder per Meta campaign run so far (`NN_Name_ROAS-x.xx`) with a README and video analysis | Record of what ran and its ROAS |
| `creative/` | `briefs/` (BOF/MOF/TOF video, static ads, hook playbook, competitor research), `analysis/`, `raw/` (source reels and statics), `_competitor-swipe/` | Everything the content team produces from |
| `daily-checks/` | Dated daily account checks (30 Jul onward, latest 27 Sep) | Diagnoses why orders moved |
| `festival-research/` | Calendar and tiers, competitors, plus `ganesh-chaturthi/` and `navratri/` | Which festivals to sell into |
| `retargeting/` | Node tool that sends the approved GetGabs WhatsApp template to abandoned-cart numbers; read `HOW-TO-SEND.md`; has private `.env` | Cart recovery outside Meta |
| `system/` | Empty placeholder for brand rules | Same shape as Diorin |
| `outputs/`, `tmp/` | Tool leftovers (a statement export, CSV and PDF build files) | Not knowledge; safe to ignore |

## Also linked (auto, vault-lint)
### 01-Diorin/ads-skills-context
- [Ads Experiment Log](ads-skills-context/experiment-log.md)
- [Ads Launch Incident Log](ads-skills-context/incident-log.md) — Every row is a lesson. d2c-ads-launch gate I runs each Check that applies. Add a row whenever a launch goes wr
