# Pardewale static ads

Parth rejected statics built in code (2026-12-19). Generate them in **ChatGPT** through Claude in Chrome and run the prompts yourself.

## Start from what already sold
The client's own ads that brought orders are in the evidence note "Pardewale own ads ranked by results" and in `PW\Working static creatives\`. "Copy to copy" means: same layout, colours and text style, changing only the product and the avatar message. Name the source ad for each new static.

## Look
- Brand parts only (logo, headline, band) in deep red and white, never gold. Curtain and room colours: whatever looks best.
- Logo small, about 11% of the width; headline first, product second, brand quiet but readable.
- People and rooms look like real photographs.
- No "Shop now" or any button.
- One creative idea per ad. A problem ad visibly shows the problem.
- A round: about 2 bold concept creatives, the rest simple and clean.

## Making them
- Attach the reference ad (layout only) and the real product photo (copy exactly). Use `PW\Data\logo.jpg`.
- Best result: ask the model to leave an empty strip and add the real logo with code (circle mask), so it is exact and the same size every time.
- One chat per image; every change goes in that same chat.
- Clear a restored draft before typing (ctrl+a, Delete).
- Count images first: the free plan stopped at about 10 a day; he has a second, Plus account.
- Check every output: spelling, numbers on tapes and rulers, left and right labels, logo, colours.
- Save 1:1 or 4:5 as he asks. Name: `PW-<avatar>-<next number>-<what it shows>.jpg` (e.g. `PW-A2-5-tiny-workshop.jpg`), no price, version or "M1" words; replaced versions go to `PW\Archive\`.

Claims rules in SKILL.md apply here too.

## Creative concept round (worked 2026-12-19, manufacturer statics)
1. Find 6 Pinterest references, put them numbered on one sheet, let him pick. Make nothing before the pick.
2. One new ChatGPT chat per image. Attach the picked reference (crop from the sheet, "layout and style only") and, when a room or curtain is shown, a real install photo ("keep that curtain exactly").
3. Name the real machinery in the prompt (industrial sewing machine, eyelet punching machine, fabric roll stand, cutting table, thread cones, measuring tape).
4. Ask for an empty area for the logo, then add `Data\logo.jpg` with code (about 118 px on 1080; a white ring on dark backgrounds).
5. Ideas that he liked: tiny workers making a giant curtain; "Jo aap dekhte hain / jo aap nahi dekhte".

## Price mark (2026-12-19)
- Every price, also one copied from an older ad, is read from the store that day for the exact size shown. `https://pardewale.in/search/suggest.json?q=<words>` gives min and max; `/products/<handle>.js` gives each size. Ask slowly: the store answers 429.
- "Starting Rs 499, per curtain, 4ft x 5ft" was Blackout Plain on 2026-12-19. Do not put it on custom-size or blind creatives.
- **Price inside the headline first** (he rejected the round mark on the tiny-workshop ad, 2026-12-19): "Curtains starting from / Rs 499 (very large) / Seedha manufacturer se aapke ghar." Change words in the same ChatGPT chat ("keep the photograph exactly, change ONLY the headline block"; small charcoal line, very large maroon price, thin divider, serif). Never retype a designed headline with a system font: he saw it at once (2026-12-19). If opening the new image crashes the page, save it with a small page script that downloads the last large image.
- Only where there is no headline room: a round maroon mark (not a button), about 230 px on 1080, in an empty spot; white with maroon text on dark pictures. Add "direct from manufacturer" inside it when the creative does not already say it.
- Current statics all sit in `PW\Final creatives PW\Static creatives\`; the version a new one replaces goes to `PW\Archive\` straight away (he does not want old and new side by side, 2026-12-19).

## Brand name under the logo (his pick, 2026-12-19)
Logo 112 px at top centre (y 36), "PARDEWALE" under it in spaced capitals (Montserrat Bold 40, gap 8, deep maroon, baseline y 200), on 1080x1350. The text inside the logo circle is too small to read on a phone.

## Full picture, not a white header (2026-12-19)
The photo fills the whole 4:5 frame; text sits on the calm part of the picture (white or cream on dark, maroon on light), maroon band at the bottom, logo and name at the top. To convert an older white-header ad: attach it in a new ChatGPT chat and ask to "extend the SAME photograph so it fills the whole frame", remove old text and logo, keep the top 16% clear, then set the new text there. Logo and name are added with code.

## Curtains must be ones the store sells (2026-12-19)
- Before an ad is made or reused, match its curtain to a live product in Shopify (draft products are not on sale). Prefer best sellers: `shopifyqlQuery` "FROM sales SHOW net_items_sold, orders GROUP BY product_title, product_id SINCE -364d UNTIL today".
- For a row of products with prices, place the store's own product photos into the layout with code: prints stay exact. Product photos: `products.json` or `featuredMedia`.
- To put a curtain into a room scene, attach the ad and the product photo in ChatGPT and ask to replace only the curtain.
