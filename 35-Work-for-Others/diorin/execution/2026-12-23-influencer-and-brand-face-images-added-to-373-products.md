---
id: 6123a468-cf5b-427b-a3cd-08b55819d0c1
title: "Influencer and brand face images added to 373 products"
type: execution
summary: "2026-12-23: influencer grid + Mallobika Banerjii image added as the last two gallery images on 373 of 375 active Diorin products; 2 box products held; how to undo."
area: diorin
up: "[[Diorin execution|Diorin — Execution]]"
status: active
created: "2026-12-23"
updated: "2026-12-23"
visibility: private
---
Up: [[Diorin execution|Diorin — Execution]]

# Influencer and brand face images added to 373 products

**Asked by Parth (owner-confirmed):** add `influncer.png` and `brand face.png` (from `D:\Downloads`) as the last two images on all 375 active products.

## Done (measured, 2026-12-23)
- 373 of 375 active products have both, influencer image first, then Mallobika Banerjii. Every product was read again after the change: old photos, their order and the first photo are unchanged, 0 problems. Two pages opened on diorin.com (H Charm Necklace in Gold and Silver, Dhriti Mangalsutra).
- Draft and unlisted products were not touched. The theme was not touched.

## Held: 2 products
Diorin Mangalsutra Box and Diorin Jewelry Box have only one photo each. The theme shows a product's first Shopify photo at the end, so the influencer image would become the main picture there. Waiting for Parth.

## Why colour products have 4 new images in Shopify admin
The theme shows only photos whose alt text equals the chosen colour ("Gold" / "Silver"). So 269 Gold + Silver products got one pair labelled Gold and one labelled Silver; a buyer sees two. 15 products got only the Gold pair, 89 without a colour filter got one plain pair.

**Rule for the next image added to all products:** alt text must be exactly Gold or Silver on products with a Color option, or the photo stays hidden. One shared file per colour, attached to many products.

## Known: one product photo still comes after them
On 361 of 646 product and colour views the theme puts the product's first photo at the very end, after these two. Changing that is a small theme edit (`snippets/new-product-media-gallery.liquid`); not done, needs Parth's OK.

## Paused by Parth (2026-12-23, owner-confirmed)
He first asked to fix the photo that shows after the two images, then said to drop it for now. Shopify had logged out before the fix started, so the theme is unchanged and the 2 box products still do not have the images. Start again only when he asks.

## Undo
Shopify `fileUpdate` with `referencesToRemove` (product IDs) for these files; the product photos stay.

| Set | Influencer file | Brand face file | Products |
|---|---|---|---|
| Gold | 52601619120485 | 52601619153253 | 269 + 15 |
| Silver | 52601619186021 | 52601619218789 | 269 |
| Plain | 52601602605413 | 52601602638181 | 89 |

Product lists before and after: `D:\App data\Diorin store backups\2026-12-23 brand images\`.
