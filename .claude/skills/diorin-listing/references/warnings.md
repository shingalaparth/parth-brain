# Warnings

Each one happened, was found in the team's records, or would break something. Labels: **measured** (seen in the store or files), **reported** (team sheets, Slack, Notion, Mehul's or Bhanderi's brain), **interpretation**. Dates matter: re-check old ones.

## Photos

| # | Warning | Do |
|---|---|---|
| 1 | A zip can be a piece already listed. 2026-12-14: `3_listing.zip` was the same 4 photos as live SKU 024 (measured) | `dupcheck`, then skip it |
| 2 | `dupcheck` only catches **resent photos**. A new photo of an old design scores low (different designs reach 0.79; measured) | look at `closeups_new.jpg` against every `closeups_store_N.jpg` |
| 3 | 900×900 photos in a new batch are a hint of an old set (zip 3 was 900, the rest 1080; measured) | check that zip first |
| 4 | Same pendant on another chain (spaced vs full beads) is its own SKU (Bhanderi's brain, user rule 2026-10-24, reported) | say the chain in title words and description |
| 5 | A zip can carry a stray photo of another piece, or a supplier note in Gujarati (reported) | one design per zip, check each row |
| 6 | Not 4 photos, not square, or under 1000 px | tell Parth before going on |
| 7 | 1080 px square photos do not meet Myntra (3:4, 500 KB - 1 MB) and are not pure white for Amazon's main image | make 3:4 copies; ask for larger originals if rejected |
| 8 | Platform images were approved by Jahan before listing in October (reported) | ask who approves now |

## SKU, store and Shopify

| # | Warning | Do |
|---|---|---|
| 9 | Highest SKU must include **drafts**. SKU 079-106 are unused on Diorin (the 28 Nov batch had photo files 079-089 but SKUs 107-117; measured) | take the next number after the highest; never fill a gap |
| 10 | The team stock sheet had old rows 079-081 (measured 2026-12-14) | Shopify wins over sheet rows |
| 11 | The Mangalsutra collection is a **hand-picked list**. New products are not in it until added (mistake made 2026-12-14) | `collectionUpdate`, then check `inCollection` |
| 12 | `productSet` with ACTIVE does not publish to any channel | `publishablePublish` when going live |
| 13 | Shopify search lags a few minutes after creating | verify by ID, not by tag |
| 14 | A repeated create makes a second product | never resend an unclear mutation; read first |
| 15 | Many mangalsutras are drafts with stock left (42 of 89 on 2026-12-14; measured). Draft can mean out of stock | never switch old drafts to active unasked |
| 16 | The connector holds one store at a time; its helper tools change (the skill-loading tool was gone on 2026-12-15) | `store_info` first; look up a mutation before writing |

## Price and offers

| # | Warning | Do |
|---|---|---|
| 17 | **Marketplace MRP differs from the website.** Team's Myntra rows: MRP ₹1,999, selling ₹699; website MRP ₹1,099 (reported). The team master sheet put 1999 under "Selling Price" | confirm MRP and selling price per platform |
| 18 | No offer, discount or "% off" words in listing text; offers change and are set elsewhere | leave them out |
| 19 | The "any 2 for ₹699" offer is not an ordinary Shopify discount (only one active discount, a pop-up app; measured 2026-12-14) | after going live, test it in the cart |

## Claims, law and tax

| # | Warning | Do |
|---|---|---|
| 20 | Never write 18K, anti-tarnish, waterproof, diamond, CZ, brass, copper, silver, warranty or "lifetime" unless confirmed for these pieces. The site itself says some of these; that is not proof | the script blocks them; `confirmed_words` only after Parth confirms |
| 21 | Team's Myntra rows use **HSN 71131910**, which is the code for precious-metal jewellery. Plated fashion jewellery is normally HSN 7117 (interpretation, not tax advice) | have the accountant confirm before using any HSN |
| 22 | The same rows say base metal Copper, closure Lobster, size 18, country India, plating "NA" (reported for SKU 021-046) | a starting point to confirm, never copy unasked |
| 23 | Claude's first proposals used banned names (Janaki, Radhika) and repeat goddesses (Indrani, Tulsi) | `references/naming-and-copy.md`; the script blocks them |

## Platforms and after listing

| # | Warning | Do |
|---|---|---|
| 24 | Meesho stopped listings with QC errors (2026-10-28, reported) | support ticket; continue on another platform meanwhile |
| 25 | Myntra returned listing errors and rejections (2026-10-12 to 14, reported) | ticket, fix images or fields, resubmit |
| 26 | Eternz updates images and listings on request by email; Ajio also by email (reported) | allow for the wait |
| 27 | Out-of-stock pieces must come off **every** platform (Mehul's task, 2026-10-23, reported) | check stock before listing and after |
| 28 | Platform ads wait until listings are complete everywhere (reported) | report which platforms are still open |
| 29 | New SKUs are not added to the team stock sheet by this skill | tell Parth to have them added |
| 31 | `switch-shop` revokes the Diorin sign-in. Parth must reconnect the Shopify connector in Settings and pick the store; until then Claude has no Diorin access (happened 2026-12-15) | do not switch unless Parth wants it; for Sanskruti prefer CSV + message for the AI that already has access (`references/sanskruti.md`) |
| 30 | Anyone can switch a draft to Active. On 2026-12-15 all 7 drafts were set Active at 12:14 IST by someone else (measured). Active alone sends a product to the Meta and Copilot channels (automatic), but not to the Online Store | read the status again before every report; tell Parth at once if it changed |

**2026-12-28, corrected by Parth:** a "listing update" means the newest products too. Before answering, look in `D:\Downloads\diorin\` and the listing and ring projects for a waiting batch, not only the last one created.

- **2026-12-28:** before creating, compare the new photos with the target store's OWN drafts, not only SKU and name search: a draft can reuse an old SKU and old text (`ashvini`, Mangalsutra_079, held new design 125's photos with a heart-and-bow description). Also read a matching draft's text against its photos.
