# Making the image in ChatGPT (Claude in Chrome)

His Plus account at `https://chatgpt.com/`. New chat for each image; every change to that image goes in the same chat (save its link in the notes).

## Attach
`find` "file input Attach photos", then `file_upload` with: the reference crop, and the real product photo. Copy files into the scratchpad first.

## Prompt
One line (Enter sends). Parts, in order:
1. "Create an image, portrait 4:5 (1080x1350), a premium advertisement for <what the business is>."
2. "The attached picture 1 is only a style and layout reference. Make an ORIGINAL scene in that style."
3. "Picture 2 is our real product: keep it exactly, same <fabric, print, colour, fittings>."
4. The scene, naming real things (for a maker: the machines, e.g. industrial sewing machine, eyelet punching machine, fabric roll stand, cutting table, thread cones, measuring tape).
5. "TEXT, exact spelling, nothing else:" each line in quotes, with size, colour hex and type style ("elegant high-contrast serif", or "bold condensed").
6. "Keep the top 14 percent empty for a logo, do not draw any logo. No buttons, no Shop now, no badge, no other words or watermarks, no text on a face."

## Common changes (same chat)
- Lettering: "Keep the photograph exactly as it is. Change ONLY the headline block on the left ..." (small charcoal line, very large price in the brand colour, thin divider, serif).
- White header to full picture: "Extend the SAME photograph so it fills the whole frame with no white area", remove old text and logo, then set the new text.
- Swap the product in a room: "Replace ONLY the curtains with the exact curtain in picture 2 ... keep every headline word, icon, room and plant exactly."

## Waiting and saving
Wait 60 to 110 seconds, screenshot. If the connection drops after sending, read the page before sending again. Opening the image viewer can crash the page, so save with:
```js
const im=[...document.querySelectorAll('img')].filter(i=>i.naturalWidth>800); const last=im[im.length-1]; const b=await (await fetch(last.src)).blob(); const a=document.createElement('a'); a.href=URL.createObjectURL(b); a.download='NAME.png'; document.body.append(a); a.click(); a.remove(); b.size
```
It lands in `D:\Downloads`. Keep the untouched ChatGPT file beside the finished one.

## Use the old chat, not a new one (Parth 2026-12-21, owner-confirmed)
For a change to an ad that already has a ChatGPT chat (a new language, 9:16, a fix), open that chat (`https://chatgpt.com/c/<id>`) and attach the finished image there. Do not start a new chat per image. Keep the chat links in the project note. An ad with no saved chat borrows a chat of a similar ad. 9:16: ask to extend the scene above and below, keep all words, logo and price mark, text out of the top 12 percent, and the photo itself continues to the bottom edge (never a taller flat band); result is 941x1672, resize to 1080x1920.

## Four images at once, and 9:16 (2026-12-22, worked)
- One tab per image, attach and send in all, then collect: about 30 to 60 seconds each. Click the message box by its `find` ref; `#prompt-textarea` is not there.
- Name the product exactly from its photo (round or square stone, number of beads); a wrong word in the prompt changes the product. Zoom each pendant beside the real photo before sending.
- **9:16 is a new composition, not the square plus a colour block (Parth 2026-12-22, owner-confirmed).** Ask for "a fresh native 9:16, as if the same photo was taken vertically; the photograph fills the whole frame from the top edge to the bottom edge, no flat coloured area anywhere", say what is in the lower part (lap and hands, kitchen counter, bag), and put the offer on a slim ribbon at about 78 percent of the height with the photo continuing below it. Top 10 percent calm for the logo. Never pad, mirror or extend with code. Output is 916x1717 or 941x1672; crop to 9:16.
- **Real people:** "a real photo taken by a family member on a phone", an ordinary woman with a round face, pores, flyaway hair, no beauty smoothing, busy with something and laughing at someone beside the camera, in a lived-in room. This passed where "natural woman smiling" looked like an AI model.
