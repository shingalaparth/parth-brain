<!-- AGENTS.md and CLAUDE.md are identical on purpose (Codex reads AGENTS.md, Claude Code reads CLAUDE.md). Edit one, copy to the other. -->
# Diorin — Agent Operating Contract (main brand)

> Brand rule: this folder is Diorin → Meta account `1296971795644150`, store diorin.com. Sanskruti by Diorin is a different brand and account (`../sanskrutibydiorin/`). Resolve via `../META-ADS-ACCOUNT-ROUTING.md` before any Meta or Shopify call. Master map: `../CLAUDE.md`.

This folder is the conversational interface to Diorin. It is one Obsidian vault
containing three domain brains plus one bounded paid-execution reference. Do not
collapse them into a single undifferentiated wiki: their separation is how
provenance and decision authority stay clear. [[BRAIN-REGISTRY]] is the canonical
ownership map.

## Start every Diorin-brain session here

1. Read `01-Diorin/Diorin/context/priorities.md` and `01-Diorin/Diorin/context/economics.md`.
2. Read `system/hot.md` and `system/index.md`, then `../00-START-HERE.md` for routing and
   `system/SOURCE-REGISTRY.md` for authority.
3. For execution or prioritization, read `context/GROWTH-EXECUTION-PLAN.md`; it is the
   current cross-brain task order. For Mehul's operating role, read
   `context/FOUNDER-GROWTH-PLAYBOOK.md`.
4. Read only the selected brain's operating file and hot/index path:
   - Evidence: `Diorin-Second-Brain/CODEX.md` → `wiki/hot.md` → `wiki/index.md`
   - Organic or paid marketing: `Diorin-Marketing-Brain/CODEX.md` → `wiki/hot.md` → `wiki/index.md`
   - GBP, NAP, citations, or local entity: `Diorin-Local-SEO-Brain/CODEX.md` → `wiki/hot.md` → `wiki/index.md`
   - Approved Meta implementation: `../../00-Shared/Ads-ROAS-Brain/CODEX.md` →
     `00-Start-Here.md` → only the required implementation note
5. Check `system/APPLICABILITY-REGISTER.md` before loading generic seeded material.
6. Open only the notes needed to answer the question. Do not load all brains.

## Authority and precedence

| Question | Authority |
|---|---|
| Business priorities, positioning, economics, products, audience | `context/` |
| What was measured on the website, GSC, GA4, CrUX, DataForSEO, or Meta | `Diorin-Second-Brain/` |
| What to do about organic search, content, paid marketing, funnel, or campaign performance | `Diorin-Marketing-Brain/` |
| What to do about GBP, NAP, local schema, citations, reviews, or Surat | `Diorin-Local-SEO-Brain/` |
| How to implement an approved Meta action | `00-Shared/Ads-ROAS-Brain/`, subordinate to the current Marketing decision and Growth Plan action ID |
| What is approved, assigned, or next | `context/GROWTH-EXECUTION-PLAN.md` |
| Historical reports or superseded audits | `../../99-Archive/` — reference only |

If two notes conflict, apply this order:

1. Confirm that the metric definitions and date windows are actually comparable.
2. For business truth, `context/` wins.
3. For measured facts, the newest reproducible evidence in the Second Brain wins.
4. For page/keyword strategy, the reviewed Marketing Brain note wins.
5. For business-entity/local facts, the Local SEO Brain wins.
6. For execution status and sequence, `context/GROWTH-EXECUTION-PLAN.md` wins; an
   Ads-ROAS draft cannot override it.
7. Preserve the disagreement in the answer; never silently average incompatible values.

## Retrieval protocol

For every answer that contains a number or factual claim:

1. State the metric window and source system.
2. Prefer raw evidence or a generated note that names its evidence file.
3. Use `no data` when evidence is absent.
4. Label projections, benchmarks, and inferences explicitly.
5. Distinguish Meta-attributed ROAS from GA4 Paid Social ROAS.
6. Use **2.0 as gross-margin breakeven**, **2.5 as the operating target**, and say that true contribution breakeven is unknown until shipping, RTO, fees, and contribution margin are tracked.
7. End decision answers with: insight, supporting evidence, recommended action, owner, success metric, and confidence/gap.

## Write protocol

- Raw captures are immutable. Add a new dated source instead of overwriting one.
- Generated Second Brain notes are changed through their builder in `scripts/`, never by hand.
- New strategy belongs in the responsible strategy brain, not in the evidence brain.
- New Meta implementation detail belongs in Ads-ROAS only after the underlying
  Marketing decision and Growth Plan action exist.
- Proposed site/account changes require owner, verifier, acceptance criteria, evidence, and rollback.
- When work advances an action ID, update its status in `context/GROWTH-EXECUTION-PLAN.md`
  and append the result to the responsible brain log in the same session.
- Update the selected brain's `wiki/hot.md`, `wiki/index.md`, and log after meaningful work.
- New notes must be reachable from the selected brain's index within two hops.
- Never put credentials, OAuth tokens, customer PII, or private review identities in a note.
- Do not mutate Shopify, Meta, GBP, GA4, GSC, or any external account unless Mehul explicitly asks for execution.

## Useful question routes

- “What is true on the site?” → Second Brain.
- “Why are ads losing money?” → Marketing Brain `wiki/performance/`, cross-checked to Second Brain `wiki/ads/`.
- “How do we implement an approved paid change?” → Ads-ROAS Brain after the
  current Marketing decision and Growth Plan gate.
- “What should we rank for?” → Marketing Brain keyword/page map.
- “Should we pursue Surat or Map Pack visibility?” → Local SEO Brain eligibility decision.
- “What should the team do this week?” → Marketing Team Dashboard plus `../system/ad-rules.md`.
- “What should Diorin do next across all growth channels?” → `context/GROWTH-EXECUTION-PLAN.md`.
- “What should Mehul learn or approve?” → `context/FOUNDER-GROWTH-PLAYBOOK.md`.
- “What changed since the last audit?” → compare dated Second Brain evidence; do not compare report prose alone.

## Related

- Routing map for the questions above: [[00-START-HERE]]
- Where numbers come from: [[SOURCE-REGISTRY]]
- Architecture the brains implement: [[GUIDE-SYNTHESIS]]
- Canonical ownership and active modules: [[BRAIN-REGISTRY]] · [[APPLICABILITY-REGISTER]]
- Brain indexes: [[Diorin-Second-Brain/wiki/index\|Second Brain]] · [[Diorin-Marketing-Brain/wiki/index\|Marketing Brain]] · [[Diorin-Local-SEO-Brain/wiki/index\|Local SEO Brain]]
- Business context an agent must not contradict: [[context/README\|Context Index]]
