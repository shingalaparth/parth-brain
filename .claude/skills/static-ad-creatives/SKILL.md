---
name: static-ad-creatives
description: Make or change static image ads (Meta statics, posters, product creatives) for any of Parth's businesses or clients - check which real products and prices to show (best sellers from the store), find design references on Pinterest, let Parth pick, generate in ChatGPT, add the real logo, price and brand name, and check everything before sending. Use whenever Parth asks for a "static", "creative", "poster", "ad image", "design references", "add price on the creative", "change the curtain / product in the image", or wants an existing ad image fixed, even if he does not name a tool or a brand.
---

# Static ad creatives

The way of working Parth approved on 2026-12-19 (Pardewale). Brand facts (colours, logo, avatars, folders, claims) come from that brand's own skill or notes: for Pardewale read `pardewale-ad-creatives` first.

The order matters. The costliest mistake so far was making good-looking ads with products and prices that were not real: curtains the store does not sell, and Rs 329 on a curtain that costs Rs 559. So products and prices come first, design second.

## Inside the creative funnel flow (Parth 2026-12-30)
A set made through `creative-funnel-flow`: the products come from its start card and the design brief from `image-graphic-designer.md`, so do not stop again for a product pick or a sheet of references. The board of two options in section 2 is the flow's step 7. Prices are still read that day.

## 1. Products and prices, before any design

1. Get the live store data. With Shopify: run `store_info` first and check it is the right store; only read. Never switch the connector to another store without asking.
2. Best sellers: see [references/store-data.md](references/store-data.md). Pick 5 to 6 and show him the list with units, starting price and size. Wait for his pick.
3. For every product that will appear, note: on sale (status ACTIVE, not draft) · price for the exact size shown · custom size price · its real product photo.
4. Lowest price in the store and best sellers' starting price are often different numbers. Say both once, then write the one he chooses.
5. Tell him about prices in the store that look wrong (a large size far cheaper than the small one).

No store access: take prices from the public website that day and say so. Never copy a price from an older ad.

## 2. Format first, then references from Pinterest

**Choose the format before the picture (Parth 2026-12-30):** [references/formats.md](references/formats.md), 15 image-ad formats from Fraser Cottrell. In one set use different formats, not one layout with other words. Then look for a reference in that format.

See [references/pinterest.md](references/pinterest.md). Give 5 to 6 numbered references on one sheet (`scripts/sheet.py`), one line each on how it becomes this brand's ad, and your pick. Make nothing until he chooses. A go-ahead such as "start creative making" means start here, not at ChatGPT (Parth 2026-12-19, Diorin necklaces): only his words "skip references" skip this step. He picks one or two; "make it similar" means same idea and layout with our own scene, product and words.

**A new concept or angle always gets a visual board first (Parth 2026-12-22, owner-confirmed):** for each ad 2 options, each as a rough drawing of the layout with the real product and the real headline, next to its Pinterest reference, and your pick marked. Wait for his choice, then generate. "Now make creatives" or "do not think too much" does not skip this when the idea is new. Only small changes to an approved ad go straight to ChatGPT.

## 3. Make it in ChatGPT

See [references/chatgpt.md](references/chatgpt.md). One chat per image, the picked reference attached as layout only, the real product photo attached as "keep exactly", an empty area asked for the logo.

When the product itself must be exact and the layout is flat (a row of products with prices), place the store's own photos into the layout with code instead of asking ChatGPT to redraw them.

## 4. How he wants it to look

- **People must look photographed (Parth 2026-12-19, Diorin):** attach a real candid photo (from Pinterest) beside the layout reference and product, and ask for that skin texture, colour, contrast and light. Say "a DIFFERENT woman with a different face": never copy a real person's face into an ad.
- **Real-looking woman, wording that worked (2026-12-22):** "normal married woman of 33, not a model, slightly full face, visible pores, faint under-eye shadows, a small mole, shot by her sister on a phone near a window, no beauty filter", with two real photos attached. Always count beads and stones against the product photo; attach a close-up of the product if they differ.
- **What looked like AI to him (2026-12-22):** a face straight to the camera, wide toothy smile, shiny cheeks, plain blank wall. What fixed it: body turned a little, small closed-lip smile, side window light, matte skin, a real lived-in room behind, "documentary photo, 50 mm lens". For a dull "before" side use low colour, not full black and white. Ask him which product is the "market" one before drawing it.
- **The headline must say what the picture shows**; give him 4 to 5 lines to pick.
- **1:1 first, 9:16 only after he approves the 1:1. A static is finished only when both exist** (Parth 2026-12-29: the first Pardewale set came only in 4:5). Read the client's size rule before making.
- **The plan names the person, clothes, room and light** of every option, so he can change them before the picture is made.
- **Lettering is designed like the chosen reference**, inside the picture, not a generic band; the product stays large and obvious in every layout.
- Leave "an empty strip at the top" out of the wording if possible; if ChatGPT leaves a flat white band, ask it in the same chat to continue the photo into it.

- Brand colours for brand parts; no buttons, no "Shop now".
- Never add a "Made with AI" label or any AI tag (Parth 2026-12-30).
- No decorative flowers, petals or sprigs as props (Parth 2026-12-30: they show the image is AI made).
- The photo fills the whole frame. A white header above a picture reads as blank.
- Price written into the headline ("Curtains starting from / Rs 499 (very large) / next line"), or in the bottom band. A round price sticker did not sit well.
- Real logo added with code (`scripts/add_logo.py`), with the brand name written under it: the text inside a small logo cannot be read on a phone.
- Words change in the same ChatGPT chat. Retyping a designed headline with a system font shows at once.
- A problem ad shows the problem; one idea per ad.

- **Brand name next to our product only (Parth 2026-12-22):** the brand word or a note must not sit near the competing item (a gold box, another brand); use an arrow to our product or remove the other item.
- **Clean over clever (Parth 2026-12-22):** one photo, one headline, one offer. No mix of frames, bubbles, tears and ticks; keep the brand's own colours so the brand is recognised.
- **Different ideas in one set (Parth 2026-12-22):** do not build every ad of a set on the same contrast (gold vs daily). Each static gets its own idea.

## 5. Check before sending

Open every image and look.

- [ ] Every product in it is one we sell today, and looks like its photo (print, colour, eyelets).
- [ ] Every price matches that product and size, read today.
- [ ] A custom-size line is not next to a price that only fits a ready size.
- [ ] Spelling, numbers on tapes and labels.
- [ ] Both 1:1 and 9:16 are there, each with its own layout.
- [ ] The ad text above the picture is written, from the finished picture.
- [ ] The 9:16 is a full picture down to the bottom edge, no empty colour block.
- [ ] No text on a face, nothing clipped (painting over old text can cut a headline's tails).
- [ ] The real logo, brand colours, no invented claim. Say once that AI scenes are not the real factory or a customer's home.

## 6. Files and records

- **Diorin, once approved:** move the ads into a `FINAL` folder and name them after the line on the ad, like his final videos: `Mangalsutra 1 - Gold Wala Locker Mein - 1x1.jpg` (Parth 2026-12-22). Only finished ads in `FINAL`; plans go to `Archive\plans`, references to `_raw from ChatGPT`.
- **Diorin (Parth moved them 2026-12-19):** every static round goes in `D:\Exported video from capcut\1 Mehul_labs\Ai edits\1 Diorin\Static ads\<Diorin ... statics>\`, never loose in `Ai edits`. A picture waiting for his yes also goes to `Ai edits\0 TO CHECK` (Parth 2026-12-30).

- Name: `<BRAND>-<avatar>-<next number>-<what it shows>.jpg`, for example `PW-A2-5-tiny-workshop.jpg`. No price, "final" or version words.
- The folder he looks at holds only current files. Move the replaced one to the client's `Archive\` the same moment; never delete.
- Brain: a decision for what he picked, a short execution note with the ChatGPT chat links, the log line, `links.py fix`, `brain.py check`. When he corrects something, fix this skill too.

**HTML plan or research page:** use the fixed format in `50-How-To/creative-plan-page-format.md` (Parth 2026-12-30).
