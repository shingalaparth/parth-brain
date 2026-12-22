# Pinterest references (Claude in Chrome, his account)

Open `https://in.pinterest.com/search/pins/?q=<words>` in a new tab. Run several different searches, not one: the product's own category gives sale banners, the good ideas come from other trades.

Searches that worked (2026-12-19, curtain maker): `factory direct ad creative design` · `curtain ads creative poster` · `factory to home no middleman ad creative` · `miniature workers giant product advertising creative stitching` · `sewing thread fabric roll creative advertisement home`. Swap in the product and the message.

Jewellery, married woman (2026-12-22): `creative ad locker safe gold jewellery campaign` · `mangalsutra daily wear ad creative` · `everyday jewellery women cooking working lifestyle campaign ad india necklace` · `hindi copy relatable housewife ad poster creative brand` · `whatsapp chat relatable ad creative jewellery brand` · `comparison ad us vs others jewellery checklist design india`. Then open the best pin: its related pins on the right were often a closer match.

When he asks for a plan with many designs (12 to 15), group them under each ad, mark one pick per ad, and give an HTML file with a choose button per design.

Scroll once or twice per search and screenshot.

## Get the pin links and pictures
```js
[...document.querySelectorAll('a[href*="/pin/"]')].map(a=>{const i=a.querySelector('img');if(!i)return null;const r=i.getBoundingClientRect();if(r.width<100||r.top<80||r.top>600)return null;return Math.round(r.left+r.width/2)+','+Math.round(r.top+r.height/2)+' '+a.getAttribute('href').replace(/[^0-9]/g,'')+' '+i.src.replace('/236x/','/736x/')}).filter(Boolean).join('\n')
```
The first two numbers are the position on screen: match them with the screenshot.

## See the chosen ones large
Inject a full-screen white overlay with three pictures side by side and a number on each, screenshot with `save_to_disk`, repeat for the next three, then stack the two screenshots into one sheet. Do not download other people's images beyond that.

Send the sheet, a table (number, what it shows, how it becomes this brand's ad, pin link), your pick, and wait. Note in the brain: seen the picture only, no performance data. Close the tab.
