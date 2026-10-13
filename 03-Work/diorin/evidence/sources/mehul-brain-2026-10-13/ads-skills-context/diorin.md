---
title: Ads Skill Context — Diorin
type: skill-context
brand: Diorin
updated: 2026-09-24
---

# Diorin: ads skill context

> Pointers first. If a value here disagrees with the canonical file it points to, the canonical file wins; fix this file.

## Read these at run time (canonical)

| What | File |
|---|---|
| Brand → account routing | `01-Diorin/META-ADS-ACCOUNT-ROUTING.md` |
| Economics: margin, breakeven and target ROAS, monthly ceiling | `01-Diorin/Diorin/context/economics.md` |
| Priorities and owner decisions | `01-Diorin/Diorin/context/priorities.md` |
| Hard spend constraints (monthly ceiling, markets) | `01-Diorin/system/ad-rules.md`. Hard constraints only; its fixed scaling bands are overridden by Kit 12/21/25 |
| Latest paid audit and plans | newest dated files in `00-Shared/Ads-ROAS-Brain/` |
| Kit method | `00-Shared/Marketing-Expert-Kit/00-start-here.md` → scenario files |

## Slots (verified 2026-09-24; re-verify live on each run)

| Slot | Value |
|---|---|
| Meta ad account | `1296971795644150` (DN4899C-Diorin), **USD**, agency/reseller-owned (Meetsocial / `684085081667854`) |
| Account timezone | Verify via API on each run. Earlier campaigns were scheduled at `00:00+05:30` (IST) |
| Connector | Meta Ads MCP (`ads_*`). It needs the business and Instagram permissions granted at reconnect |
| **Canonical pixel (dataset)** | **Diorin 3.0 `1101141849025942`** (business Kelly La Maison `105797182172173`). Dead or legacy pixels: Diorin 2.0 `1470380767995225`, KELLY DIORIN `1621010105779167`, DIROIN `3417721508403034`, NEW DIORIN `1583465856050882` |
| Catalog | `999720785713906`. Single source: the Shopify integration. Must list Diorin 3.0 as an event source |
| Sales-channel publication (Meta) | `gid://shopify/Publication/257143538021`. A product must be published here to reach the catalog |
| Facebook Page | Diorin `877808652087680` |
| Store | Shopify MCP, `diorin.com` (`diorin-design.myshopify.com`), INR. Store orders are the truth |
| Checkout | Shiprocket Fastrr (India). The Shopify checkout is not used by Indian buyers |
| FX | ~₹88 / $1 (state it in every note) |
| Paid notes folder | `00-Shared/Ads-ROAS-Brain/` |
| Launch-approval owner | Mehul |
| Standing Best-Seller set | Shopify collection `475583480165` (top 40) ↔ Meta product set `1587543433121583` |

## Brand-specific notes for planning
- Historic winners were catalog and static-image Purchase campaigns (best CPA $6.21–7.27). Traffic, Add-to-cart and Engagement objectives never produced a profitable week. See the audit of 2026-09-24.
- Low-stock variants (≤5 units) often carry deliberately high prices (₹2,499–4,499). Exclude them from ad product sets.

Up: [ads-skills-context index](README.md)
