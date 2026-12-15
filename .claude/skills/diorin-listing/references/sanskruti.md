# Sanskruti by Diorin

Sister store, own brand: shop name "Sanskriti By Diorin" (Shopify spelling), sanskrutibydiorin.com, `n6e1ap-z2.myshopify.com`. Vendor and brand tag are exactly `Sanskruti by Diorin`. Never mix its brand into Diorin or the other way round.

## State (measured 2026-12-15, public store, published products only)
Newest product 2026-10-31; last mangalsutra SKU 078; nothing from SKU 107-124 (the 28 Nov batch and the 14 Dec batch). Shopify drafts are invisible from outside, so check the store itself before creating.

## Rules (reported unless noted)
- A copy to another store keeps the text, SKUs, prices and stock and swaps the brand (Parth, 2026-10-24).
- Parth's picks for SKU 107-124 (owner-confirmed 2026-12-15): same goddess names as Diorin, drafts first, price 699, MRP 1,099, stock 25.
- Photos: use the Diorin photo links as `originalSource` and set `filename` to the SKU name (`Mangalsutra_107_1.jpg`), so the Sanskruti files are not named after the old photo numbers (the 28 Nov batch was shot as 079-089).

## Two ways to do it

**A. Another AI that has Sanskruti access (what Parth chose on 2026-12-15).** Nothing to switch here.
1. Make the files: `L sanskruti-csv <diorin export> <out folder> [products.json]`. The export is a Diorin query of the SKUs with `title handle status vendor productType tags descriptionHtml category{id} seo variants media metafields` (big, so it is saved to a file).
2. Give Parth `Sanskruti_Mangalsutra_A-B_Listing.csv`, `Sanskruti_Image_to_SKU_Map.csv` and the message file `Sanskruti_message_for_AI.txt` (copy the last one and change the SKU range).
3. When the AI reports, ask it for the table. To prove it, read Sanskruti back and run `L sanskruti-compare <work> <reply>` (needs `sanskruti-vars` run once so `sanskruti_expected.json` exists).

**B. Claude does it with the connector.** `switch-shop` revokes the Diorin sign-in and Parth must reconnect the Shopify connector in Settings → Connectors and pick Sanskruti; to return to Diorin he reconnects again. Until then no Diorin work is possible. Then: `store_info` (must say Sanskriti By Diorin), SKU check, look up the location and the Mangalsutra collection, `L sanskruti-vars <work> <export> <location id> <chunk 1-3>` and one `productSet` call per chunk, add to the collection, read back, `sanskruti-compare`.

## Checks before and after (either way)
- Store identity first; SKUs, handles and titles must not exist, drafts and archived included.
- Drafts only; no channels; nothing else touched.
- After: 4 photos ready per product, in order; stock 25; vendor and tags carry the full brand; the Mangalsutra collection has them.
- Mangalsutra_110: photos 2-4 are PNGs the team changed after listing (measured 2026-12-15); copy as they are on Diorin.

## Message for the other AI
Template: `D:\Downloads\6764931865604946361\Listing\Sanskruti\Sanskruti_message_for_AI.txt` (made 2026-12-15). It has: store identity check, existing-SKU check, field-by-field creation rules, collection, read-back table, and "no publishing, no guessing, no blind retry".
