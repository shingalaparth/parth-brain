---
name: diorin-listing
description: List a new batch of Diorin mangalsutras (or other jewellery) from supplier photo zips. Use when Parth gives a folder of zips (e.g. D:\Downloads\6764931865604946361 with 1_listing.zip ...) or says listing / upload products / SKU / CSV for Meesho, Amazon, Flipkart, Myntra, Eternz, Ajio. Gives Shopify drafts, SKU photo folders, an image-to-SKU map and the team's listing CSV.
---

# Diorin product listing

Adapted on 2026-12-14 from Parth Bhanderi's `diorin-listing` skill (his brain, read-only; reported) and the first full run by Parth Shingala. Diorin is Mehul's store: check you are on **diorin.com** before any write.

## What Parth gets (in `<zip folder>\Listing\`)

| File | For |
|---|---|
| `Mangalsutra_NNN\Mangalsutra_NNN_1.jpg …` | the photos of each SKU (copies; zips stay) |
| `Diorin_Image_to_SKU_Map.csv` | every zip and old image name → SKU and new image name |
| `Diorin_SKU_Picture_Sheet.jpg` | one picture, SKU beside its photos |
| `Diorin_Mangalsutra_A-B_Listing.csv` | the team's marketplace master columns first, then image files, image links and website text |
| `Diorin_Mangalsutra_A-B_for_listing.zip` | photos + the three files above, to hand to whoever lists on other platforms |

**Parth's rule (2026-12-14):** the person listing must never have to guess which image goes with which SKU. Check twice before making anything.

Script: `scripts/listing.py` (needs Python, ffmpeg, curl). Last batch's input: `example-batch.json`. Don't rewrite the script; write a new batch.json. `<work>` = a temporary folder, `<zips>` = Parth's folder, `<skill>` = this folder.

## 1. Check before anything

1. `python -I <skill>/scripts/listing.py unzip <zips> <work>`.
2. **SKU number:** highest `Mangalsutra_NNN` in Shopify **including drafts** (`productVariants(query:"sku:Mangalsutra_1*")`), then look at the team records below. Continue from the highest.
3. **Duplicates:** write `<work>/store.tsv` (`SKU<TAB>image url`, every photo of every mangalsutra):
   `products(first:50, after:$after, query:"sku:Mangalsutra*"){pageInfo{hasNextPage endCursor} nodes{variants(first:1){nodes{sku}} media(first:4){nodes{preview{image{url}}}}}}`
   then `listing.py dupcheck <work> <work>/store.tsv`. Score 0.90+ = already listed.
4. **Look at every photo** close up (a contact sheet of all pendants): one design per zip, and a second by-eye check against the store pictures. The score only catches resent photos, not a new photo of an old design.
5. Same pendant with another chain (spaced / full beads) is its own SKU (Bhanderi's brain, reported).

## 2. Ask Parth (every batch)

Price and MRP, stock, website drafts or live, and the missing specs (base metal, plating, chain length, size, weight, HSN, GST). His answers on 2026-12-14: **₹699 / MRP ₹1,099, stock 25, drafts, specs written "To confirm"**. Note: the team's marketplace sheet of 2026-10-31 used ₹1,999. Never invent a spec.

## 3. Names and words

- Title = **goddess name + "Mangalsutra"** only. SEO title = name + design words + "Mangalsutra". No "| Diorin".
- **Never use** (owner rules, Mehul's brain `01-Diorin/Diorin/ads-research/analysis/2026-10-31-mangalsutra-goddess-names.md`; reported): Sita / Vaidehi / Janaki, Radha / Radhika, Sati, Draupadi / Panchali, Dhumavati, Kali, Chamunda, Kalaratri, Chhinnamasta, Swaha, Kushmanda, Indira, Padmini, Rati, Santoshi.
- No name twice and no second name for a goddess already used (Indrani = Shachi; Tulsi = Vrinda). Check all titles in Shopify first. Avoid Urmila and others known for long separation (interpretation).
- Copy says only what the photo shows: "gold-tone", "black bead-style", "clear accents", "pavé". Never diamond, CZ, real gold, silver, brass, 18K, anti-tarnish or waterproof unless Parth confirms it for these pieces.
- SEO description ≤160 characters.

## 4. Build and create

1. Write `batch.json` like `example-batch.json` (`chain` is `full` or `spaced`; a design that is already listed goes in `skip` with its live image links).
2. `listing.py build batch.json <zips> <work>`.
3. Shopify connector, load the `admin-graphql` skill (with `references/inventory.md`). `stagedUploadsCreate` with one input per photo file name (`resource: IMAGE`, `httpMethod: POST`, `mimeType: image/jpeg`), asking `stagedTargets{url resourceUrl parameters{name value}}`. The big reply is saved to a file by itself.
4. `listing.py upload <that file> <zips> <work>`.
5. `listing.py vars <work>` → paste into one `productSet` mutation with aliases p1, p2 … (status DRAFT).
6. Add the new products to the Mangalsutra collection (see Store IDs). Verify with `nodes(ids:[…])`: SKU, price, stock, 4 photos `READY`, in the collection. Search by tag lags a few minutes, so verify by ID.
7. `listing.py outputs <work>`: stops if any online photo is not the intended file. Look at the picture sheet before sending.

## 5. Only when Parth says so

- **Make live:** status ACTIVE **and** `publishablePublish` to Online Store and Facebook & Instagram (`productSet` alone does not publish). Then check the any-2 offer in the cart.
- **Sanskruti by Diorin:** `switch-shop`, same SKUs, swap every "Diorin" for the brand name. On 2026-12-14 its public store stopped at SKU 078.

## 6. Record

`add.py new note "…" --business diorin --section execution`, the decision note for Parth's picks, `Diorin hot.md`, `brain.py check`.

## Store IDs (Diorin)

| What | ID |
|---|---|
| Location Avirat Jewellers Sarthana | `gid://shopify/Location/96710623589` |
| Category Necklaces | `gid://shopify/TaxonomyCategory/aa-6-8` |
| Online Store | `gid://shopify/Publication/250867253605` |
| Facebook & Instagram | `gid://shopify/Publication/257143538021` |

**The Mangalsutra collection is a hand-picked list, so add every new product to it** (first run, 2026-12-14: the drafts were not in it until added). `collectionUpdate(collection:{id:"gid://shopify/Collection/475603173733", sourcesToUpdate:[{condition:{id:"gid://shopify/CollectionConditionsSource/3728671077", inclusion:{selectionsToAdd:[{productId:…}]}}}]})`, then check `inCollection`. The two offer collections are built from other collections (sources); check that the new products show in them too. Never say a collection fills itself without reading its `sources`.

## Team records (Drive, read-only)

- Stock and SKU sheet "Mangalsutra Final stock India": `14mwYqyqwo36mpqWhHZ9X731Cet-8Kq9QjBF4jD11dvk`
- Marketplace master sheet (the CSV columns) "Diorin_Mangalsutra_Merged_All_Listings": `1p1umHBCFLAbdRVI_Yjf2yPip35Geof4i1ta34X6QMp0`
- Team photo folders named by SKU, under folder `1i6Nzjt-zIEsIlrHJ6RCT8YKU1q-piBOB`
- "All platforms" = Ajio, Eternz, Myntra, Meesho, Flipkart and our store (Mehul's task, 2026-10-23, reported); Amazon is listed too.
