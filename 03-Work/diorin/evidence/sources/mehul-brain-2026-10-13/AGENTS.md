<!-- AGENTS.md and CLAUDE.md are identical on purpose (Codex reads AGENTS.md, Claude Code reads CLAUDE.md). Edit one, copy to the other. -->
# 01-Diorin — Map for AI Agents

Everything Diorin, two brands, two Meta accounts. **Resolve the brand first**: `META-ADS-ACCOUNT-ROUTING.md` is the canonical brand → account rule. Never mix the two brands' numbers in one table.

| Brand | Folder | Meta account | Store |
|---|---|---|---|
| Diorin (main, year-round D2C jewelry) | `Diorin/` | `1296971795644150` (`DN4899C-Diorin`, USD) | diorin.com |
| Sanskruti by Diorin (festival sub-brand) | `sanskrutibydiorin/` | `1562516501912448` (`DN4899C-RakhiByDiorin`, USD) | rakhibydiorin.com (INR) |

Entry: `00-START-HERE.md` (human hub). Each brand folder has its own `AGENTS.md`/`CLAUDE.md` (agent contract) (the human map is `00-START-HERE.md`).

## Shared template — both brands

| Folder | Holds |
|---|---|
| `context/` | Owner truth: priorities, economics, audience, positioning, products. Read before any decision. Diorin also holds `GROWTH-EXECUTION-PLAN` and `FOUNDER-GROWTH-PLAYBOOK`. |
| `Ads-Log/` | Append-only dated ad events (`YYYY-MM-DD-topic.md`); `Ads-Log/audit/` = account audits |
| `ads-research/<type>/` | Plans and analysis by type: `analysis/ campaign-plans/ launches/ setup/ creative-plans/ static-ads/ hooks/` |
| `campaigns/` | One folder per Meta campaign, `NN_Name_ROAS-x.xx`, each with a README |
| `daily-checks/` | Daily Meta + Shopify review notes |
| `creative/` | Briefs, raw assets, analysis, competitor swipe |
| `festival-research/` | Seasonal and festival research (Sanskruti; Diorin placeholder) |
| `system/` | Diorin: brain registries, `AGENTS.md`, `hot`/`index`, `guide/`. Sanskruti: placeholder. |

Diorin extras: three brains — `Diorin-Second-Brain/` (evidence), `Diorin-Marketing-Brain/` (strategy), `Diorin-Local-SEO-Brain/` (GBP/NAP/citations). Sanskruti extras: `retargeting/`, `outputs/`, `tmp/`.

Top-level: `ads-skills-context/` (brand facts, incident and experiment logs read by the `d2c-ads-plan` / `d2c-ads-launch` skills) · `system/` (founder-internal weekly cycle, ad rules, prompts; not needed by either brand's marketer). Shared method lives at vault-root `00-Shared/`, not here.

## Where things go

| Output | Goes to |
|---|---|
| Dated ad plan, launch, handoff, data snapshot | `<brand>/Ads-Log/` or `<brand>/ads-research/<type>/` |
| Account audit | `<brand>/Ads-Log/audit/` |
| Meta campaign record | `<brand>/campaigns/` |
| Brief or creative asset | `<brand>/creative/` |
| Launch incident or experiment result | `ads-skills-context/` |
| Brand-free reusable method | vault-root `00-Shared/` |

## Hard rules

1. Gross-margin breakeven ROAS 2.0; operating target 2.5; true contribution breakeven unknown until shipping, RTO, fees, contribution margin are tracked. Ad math obeys `Diorin/context/economics.md` (Sanskruti: `sanskrutibydiorin/context/economics.md`).
2. Use the account **ID**, never the display name. Shopify MCP may be authed to one store only — confirm with `get-shop-info` before reading sales.
3. Facts and numbers ship only after the `verification-before-shipping` skill.
4. Raw captures and scraped site data (`Diorin-Second-Brain/wiki/site/`) are read-only.
5. Never mutate Meta, Shopify, GBP, GA4, or GSC unless Mehul explicitly asks for execution.
6. No credentials, tokens, customer PII in notes.

## Start every session (both brands)

1. Read `META-ADS-ACCOUNT-ROUTING.md`. Resolve the brand and its Meta account **before any Meta or Shopify call**.
2. Read `00-START-HERE.md` for the folder map, then the brand folder's `AGENTS.md`.
3. Read that brand's `context/priorities.md` and `context/economics.md`.
4. Method: vault-root `00-Shared/Marketing-Expert-Kit/00-start-here.md` (follow that kit's `AGENTS.md`). Brand context sets facts and constraints; the kit sets method.
5. Ads work: also `ads-skills-context/README.md`.
6. Then read the brand folder's own `AGENTS.md`/`CLAUDE.md`; it overrides this file inside that brand. Diorin brain work: `Diorin/AGENTS.md` (→ `Diorin/system/hot.md` → `index.md`).
7. Open only the notes the task needs.

## Authority

| Question | Authority |
|---|---|
| Business truth: priorities, positioning, economics, products | brand `context/` |
| What is approved, assigned, next (Diorin) | `Diorin/context/GROWTH-EXECUTION-PLAN.md` |
| Measured site/channel facts | `Diorin/Diorin-Second-Brain/` |
| Organic/paid strategy | `Diorin/Diorin-Marketing-Brain/` |
| GBP, NAP, citations | `Diorin/Diorin-Local-SEO-Brain/` |
| Brand → Meta account | `META-ADS-ACCOUNT-ROUTING.md` |
| Festival calendar and season plans (Sanskruti) | `sanskrutibydiorin/festival-research/` |

Conflicting notes: confirm metric definitions and date windows match, then business truth from `context/`, measured facts from newest reproducible evidence. Show the disagreement; never average incompatible values.

## Write protocol

- Dated ad events → `<brand>/Ads-Log/`; plans/analysis → `<brand>/ads-research/<type>/`; campaign records → `<brand>/campaigns/`; audits → `<brand>/Ads-Log/audit/`; briefs → `<brand>/creative/`.
- Raw captures are immutable; add a new dated source instead of overwriting.
- Every number states its window and source; write `no data` when absent; label projections. Meta-attributed ROAS ≠ GA4 Paid Social ROAS.
- Never mix the two brands' numbers in one table (separate accounts, currencies, seasons).
- Update `hot.md`/`index.md`/log of the responsible brain after meaningful work.
- Do not mutate Meta, Shopify, GBP, GA4, or GSC unless Mehul explicitly asks. No credentials or customer PII in notes.
