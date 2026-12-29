---
name: diorin-listing
description: List new Diorin mangalsutras or other jewellery from supplier photo zips - photo and duplicate checks, SKUs, goddess names, Shopify drafts, photo folders by SKU, image-to-SKU map, the team's listing CSV and Myntra/Eternz image copies. Use whenever Parth says listing / list these / upload products / SKU / CSV for Meesho, Amazon, Flipkart, Myntra, Eternz or Ajio, or gives a folder of zips (like D:\Downloads\6764931865604946361).
---

# Diorin product listing

Diorin is Mehul's store; Parth lists for it (work-for). First full run: 2026-12-14 (SKU 118-124). Built from that run, the team's records and Parth Bhanderi's older `diorin-listing` skill (read-only source, reported).

**Parth's words (2026-12-14):** the person listing on another platform must know which image goes in which SKU. Check twice before making anything. If in doubt, ask.

**Before you start:** read `references/warnings.md`. **While working:** tick `references/checklist.md`.

| Read | When |
|---|---|
| `references/warnings.md` | always, before any write |
| `references/checklist.md` | every batch |
| `references/naming-and-copy.md` | naming, descriptions, claim words |
| `references/platforms.md` | Shopify shape, Myntra, Eternz, Amazon, others |
| `references/workflow-and-team.md` | who does what, team sheets, after listing |
| `references/sanskruti.md` | copying to Sanskruti by Diorin (CSV + message for another AI, or the connector) |

## Six rules that never bend

1. **Check the photos twice** (script and your own eyes) before creating anything.
2. **Never guess** SKU, price, stock, metal, plating, weight or HSN. Ask, or write "To confirm".
3. **Drafts first.** Going live, Sanskruti and marketplaces each need Parth's OK.
4. **One SKU = one design = one folder**, and every file name carries the SKU.
5. **A listed piece is never listed again.** Skip it and say so.
6. **Confirm the store is diorin.com** before any write.

## What Parth gets (in `<zips>\Listing\`)

| File | For |
|---|---|
| `Mangalsutra_NNN\Mangalsutra_NNN_1.jpg …` | photos of each SKU (copies; zips stay) |
| `Diorin_Image_to_SKU_Map.csv` | zip + old image name → SKU + new image name |
| `Diorin_SKU_Picture_Sheet.jpg` | one picture: SKU beside its photos |
| `Diorin_Mangalsutra_A-B_Listing.csv` | team marketplace columns first, then image files, image links, website text |
| `Diorin_Mangalsutra_A-B_for_listing.zip` | photos + the three files, to hand over |
| `Platform_Myntra_1080x1440\`, `Platform_Eternz_webp\` | only when listing on those |

## Workflow

`L` = `python -I <skill>/scripts/listing.py`, `<zips>` = Parth's folder, `<work>` = a new temporary folder.

| # | Step | Command / action | Do not continue until |
|---|---|---|---|
| 0 | Set up | read the brain rules, confirm the store (`store_info`), ask which platforms | store is diorin.com |
| 1 | Unzip | `L unzip <zips> <work>` | every `CHECK` line is explained |
| 2 | Store list | run the store query below, then `L storelist <saved reply> <work>` | all pages read, drafts included |
| 3 | Duplicates | `L dupcheck <work>` | you know which zips are already listed |
| 4 | Look | `L closeups <work>`, open `closeups_new.jpg` and every `closeups_store_N.jpg` | one design per zip; no old design re-photographed |
| 5 | Ask Parth | price, MRP, stock, drafts or live, specs, platforms (only what you cannot find) | answered |
| 6 | Write `batch.json` | copy `example-batch.json`; names and text by `references/naming-and-copy.md` | |
| 7 | Build | `L build batch.json <zips> <work>` | prints `all checks passed` |
| 8 | Upload | `stagedUploadsCreate` (below), then `L upload <saved reply> <work>` | `uploaded N` |
| 9 | Create | `L vars <work>`, paste into one `productSet` mutation (aliases p1, p2 …) | no `userErrors` |
| 10 | Collection | `collectionUpdate` (below) | `inCollection` true for each |
| 11 | Verify | read every product **by ID** | SKU, price, stock, photos `READY`, collections |
| 12 | Files | `L outputs <work>` (stops if an online photo is not the intended file) | `wrong: none` |
| 13 | Platform copies | `L platform-images <work>` (Myntra / Eternz only) | you looked at the crops |
| 14 | Send | look at the picture sheet, send the zip, say what is still "To confirm" | |
| 15 | Record | brain notes and decisions for Parth's picks, all with `add.py … --project mangalsutra-listings` (one thing, one folder), `Diorin hot.md`, `add.py log`, `links.py fix`, `brain.py check` | 0 errors |
| 16 | Only on Parth's OK | go live, Sanskruti, tell the team (stock sheet, platforms) | |

The script stops with `STOP:` on: a zip not in `batch.json`, a set already listed, an existing SKU or name, a banned name, an unconfirmed claim word, a SKU gap, meta over 160 characters, a wrong online photo. Fix the cause; never edit the script to get past a stop.

## Store calls

Load the Shopify connector's admin guide if it offers one; otherwise look up each mutation's schema once before writing.

**Store list** (ask for 100 so the big reply is saved to a file; page with `after` if `hasNextPage`):
```graphql
query($first:Int,$after:String){ products(first:$first, after:$after, query:"sku:Mangalsutra*"){
  pageInfo{hasNextPage endCursor}
  nodes{ title variants(first:1){nodes{sku}} media(first:4){nodes{preview{image{url}}}} } } }
```

**Upload slots:** `stagedUploadsCreate(input:[{filename:"Mangalsutra_NNN_1.jpg", mimeType:"image/jpeg", resource:IMAGE, httpMethod:POST}, …])` → `stagedTargets{url resourceUrl parameters{name value}} userErrors{field message}`. One input per photo.

**Create:** `p1: productSet(input:$p1, synchronous:true){ product{id title status} userErrors{field message} }` for each. Status is DRAFT. If the reply is unclear, **read the store before sending again**.

**Mangalsutra collection** (hand-picked list):
```graphql
mutation($collection:CollectionUpdateInput){ collectionUpdate(collection:$collection){ collection{id} userErrors{field message} } }
# {"collection":{"id":"gid://shopify/Collection/475603173733","sourcesToUpdate":[{"condition":{
#   "id":"gid://shopify/CollectionConditionsSource/3728671077","inclusion":{"selectionsToAdd":[{"productId":"…"}]}}}]}}
```

**Verify:** `nodes(ids:[…]){ ... on Product{ title status variants(first:1){nodes{sku price compareAtPrice inventoryQuantity}} media(first:8){nodes{status alt}} collections(first:8){nodes{handle}} } }` — expect `mangalsutra`, `jewelry-box-offer`, `mangalsutra-pack-offer`.

**Go live (only on OK):** set status ACTIVE **and** `publishablePublish` to Online Store and Facebook & Instagram. Then open the product on diorin.com and check the any-2 offer in the cart.

| Store ID | Value |
|---|---|
| Location (Avirat Jewellers Sarthana) | `gid://shopify/Location/96710623589` |
| Category Necklaces | `gid://shopify/TaxonomyCategory/aa-6-8` |
| Online Store | `gid://shopify/Publication/250867253605` |
| Facebook & Instagram | `gid://shopify/Publication/257143538021` |

## batch.json

| Field | Meaning |
|---|---|
| `date` | batch date; becomes tag `Mangalsutra-New-YYYY-MM-DD` |
| `price`, `mrp`, `stock`, `location` | website values Parth confirmed |
| `items[]` | `zip`, `sku`, `name`, `design`, `chain` (`full`/`spaced`), `motif`, `desc`, `tags`, `stones`, `meta` |
| `skip[]` | already listed: `zip`, `sku`, `title`, `reason`, `urls` (live photo links) |
| `specs` (optional) | CSV column → confirmed value, e.g. `{"Base Material":"…"}`; only values Parth confirmed for these pieces |
| `confirmed_words` (optional) | claim words Parth confirmed, e.g. `["18k"]` |

**Parth's answers on 2026-12-14** (ask again each batch): ₹699, MRP ₹1,099, stock 25, drafts, specs "To confirm".

**Compare-at (MRP) rule, Parth 2026-12-29:** for jewellery other than mangalsutra the compare-at price sits just above the selling price so the product shows **25-30% off** (₹699 → ₹999). Never propose an MRP that shows 50-80% off. Mangalsutra: he said leave them. Decision: `35-Work-for-Others/diorin/decisions/2026-12-29-lower-compare-at-price-on-jewellery-except-mangalsutra-and-t.md`.

Older version (2026-12-14): `99-Archive/skills/diorin-listing-2026-12-15/`.

Loose photo folders, or rings and mangalsutras together: `scripts/mixed.py build <items.json> <work>` (example `D:\Downloads\diorin\listing-items.json`), then `listing.py upload`, `mixed.py vars`, one productSet call, add to the Mangalsutra and Ring (`gid://shopify/Collection/475542061413`) collections.
After the drafts exist: `mixed.py finish <products.json> <live.json>` puts the photo links in the CSV and writes the Sanskruti CSV and message.
For the team (other platforms): `listing.py platform-images <work>`, look at the crops, then `mixed.py team <products.json> <live.json>`.
