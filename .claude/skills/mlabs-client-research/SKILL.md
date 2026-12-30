---
name: mlabs-client-research
description: Full research for a new client or brand (temporary draft, 2026-12-16) - say back and wait for yes, read the website, find competitors, count their live Meta ads, keep only the valuable ones, customer problems and avatars, lanes and first creatives, plan and verdict, then a client-safe report and PDF. Use for "research this client", "find competitors", "do research on this brand", "what can we do for this brand". For ad creative briefs only, use meta-research.
---

# Client research (draft)

Made from the first run, Pardewale (MLabs Growth client, 2026-12-15). **Temporary:** Parth said to save the flow now and organise it later. Change it freely when he corrects something.

Example output to copy the shape of:
`30-Ventures/mlabs-growth/clients/pardewale/strategy/2026-12-15-pardewale-final-report.html` (plus its PDF) and `.../evidence/2026-12-15-pardewale-competitors.html`.

## Inside the creative funnel flow (Parth 2026-12-30)
When `creative-funnel-flow` runs a set of ads, its step 1 is the say-back and its start card has the questions. Use from here only: finding competitors (3), counting their ads (4) and saving ads as files. Write one row per saved ad to the job's `inputs/competitor-ads.md`: brand, link, start date, days running, copies, format, first line, what is seen, what is said.

## 0. Say back first, then wait for "yes"
Write, in plain short English: what I understand he wants · what I will open and look at · what I will not do · what I may not see · questions (which platforms, how deep, may I use your Chrome, time limit, **what footage do we have, and which problems in my notes are already solved**). **Start only after yes.** This is the Research rule in `CLAUDE.md`.

## 1. Set up
- Client folder: `python 90-System/tools/add.py new business "<Client>" --relationship client --of mlabs-growth`.
- Facts Mehul already has: read `E:\Business\Brains\mehul_brain` (read only). Label them **reported by Mehul**, with the path.
- Labels on every claim: seen · measured · reported · our reading · idea. Every number has a date.

## 2. The client's website
Shopify: `/products.json?limit=250`, `/collections.json`, best-selling sort, policy pages, page code (GA4, pixel, Google Ads tag, review app). Record price range, what sells, delivery days, COD and returns, claims (marked as their own claims). Go slowly: the store returns 429 after many requests.

## 3. Find competitors (big list first)
- **Meta Ad Library keyword scans**, India, active ads: the product words, their variants, local-language words, the brand name itself. Count ads per advertiser.
- **Web search in groups:** online brands, national brands, marketplace brands, category specialists, local makers, showrooms, Instagram-first sellers. Keep the source URL of every name.
- Helper agents are fine for page IDs and web discovery (write JSON to the scratchpad).
- Keep same-name pages and foreign pages apart. Do not pad the list.
- **MLabs' own competitor or advertiser searches (Parth 2026-12-21):** first read `30-Ventures/mlabs-growth/context/mlabs-competitor-review-good-and-scrap-list.md` and skip every page id marked Scrap; never list a scrapped advertiser again. Put new finds in that table as "not reviewed".

## 4. Count their live ads
Page view: `https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=IN&view_all_page_id=<PAGE_ID>&media_type=all`
Keyword view: `...&q=<words>&search_type=keyword_unordered&media_type=all`
Per brand: total live, how many mention the product, video vs other, running 60+ days, oldest, buttons, a few ad IDs (`https://www.facebook.com/ads/library/?id=<ID>`), and screenshots of the ads.

Tested reader (built-in browser, `javascript_tool`; change the date):
```js
(async()=>{ for(let i=0;i<12;i++){ window.scrollTo(0,document.body.scrollHeight); await new Promise(r=>setTimeout(r,1300)); } const t=document.body.innerText; const total=(t.match(/~?([\d,]+) results?/)||[])[1]; const parts=t.split(/Library ID: /).slice(1); const now=new Date('YYYY-MM-DD'); const ads=parts.map(p=>{const i0=p.indexOf('Sponsored'); const sd=(p.match(/Started running on ([^\n]+)/)||[])[1]; return {age:sd?Math.round((now-new Date(sd))/864e5):null, vid:/\b\d:\d\d \/ \d:\d\d\b/.test(p), cta:(p.match(/\n(Shop now|Learn more|Send WhatsApp message|Order now|Get offer|Sign up|Contact us|Book now|Send message|Call now|Get quote|Buy now|Get directions)\n/i)||[])[1]||'', txt:p.slice(i0+9,i0+110).replace(/\n+/g,' ').trim()}}); const ages=ads.map(a=>a.age).filter(a=>a!=null); const cta={}; ads.forEach(a=>{const k=(a.cta||'none').toLowerCase(); cta[k]=(cta[k]||0)+1}); return JSON.stringify({total,read:ads.length,video:ads.filter(a=>a.vid).length,over60:ages.filter(a=>a>=60).length,oldest:Math.max(...ages),cta,sample:ads.slice(0,6).map(a=>[a.age,a.vid?'V':'I',a.txt.slice(0,80)])}); })()
```
- The Ads MCP `ads_library_search` also works with `page_ids`; its `search_terms` match body text only, so keyword counts are lower bounds.
- Say how many ads were **read** against the total. A part read gives a wrong "oldest".
- The Library shows only live ads, no spend or sales. Long running is a sign, not proof.

## 5. Check presence
Instagram followers, posts and bio: `meta[name=description]` on the public profile. **Take the handle from the brand's own website footer**, never guess it.

## 6. Keep only the valuable ones
State the rule in the report. First run: **10+ live ads and an Instagram page of 18K+ followers**. Adjust to the category and say so. The long list stays in its own file.

## 7. Customer words
Reviews on the client's and competitors' stores, review sites, forums. Reddit was refused by both browsers on 2026-12-15: if a site is refused, write **not seen** and do not try another route. YouTube and Instagram comments only if Parth wants them. Never fill the gap.

## 8. Analysis and plan (ideas come last, each with a "Because")
1. Verdict at the top.
2. The valuable competitors, and the top 5 then next 5 to study, with their ad flow (first thing shown, button, where it goes, what keeps running).
3. Who the customer is and the problems, each with what shows it.
4. 3 to 5 avatars and lanes: use `creative-lanes-roadmap`. Take competitors' avatars and hooks, not their visuals.
5. Creatives, which run first, budget assumption, now / next / later, 4-week plan.
6. Not seen, and what we need from the client.

## 9. Client-safe version and PDF
- Voice is **"we"** (MLabs). Remove: "for Parth", what Parth told me to skip, "Mehul's brain", "evidence folder", file paths. Grep for them before handing over.
- Proper names: `<Client>-Competitor-Research-and-Marketing-Plan-<date>.pdf`, `<Client>-Competitor-List-<date>.pdf`.
- Print CSS: A4 landscape, hide the menu and filter, keep colours, verdict box `break-inside:avoid`, body about 12px, tables about 10px.
```powershell
& "C:\Program Files\Google\Chrome\Application\chrome.exe" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=5000 --print-to-pdf="<full path>.pdf" "file:///<full path>.html"
```
- Check links: `python .claude/skills/mlabs-client-research/scripts/check_links.py <file.html>`.
- Open the PDF and look at it. Say what was not checked. **Never send it: Parth sends.**

## 10. Save
`evidence/` for research, `strategy/` for the plan (`add.py new note ... --business <client> --section ...`), a decision for every choice Parth makes, the hot note, `add.py log`, `links.py fix`, `brain.py check` (0 errors). Old versions go to `99-Archive/`.

## Lessons from the first run
- Links plus guesses is not research. He rejected it.
- "Don't do more research, use what we have": stop the helpers at once and build from saved evidence.
- Guessed Instagram handles were wrong for three brands.
- The first client files still said "for Parth" and "evidence folder".
- The big list took long; agree on size and time in the say-back.
- Meta insights only reach back 37 months (error 3018). "All ads ever" needs the ad list (`get_ads`, follow paging) not the results; say the data window every time. Creatives in the client's design folders are not proof they ran as ads: match by image hash or ad name first.

### How many ads, and why one looks strong (Parth 2026-12-30)
- For creatives: **20 videos and 20 statics for each of the top 3 competitors**, fewer for the others. He said 4 + 4 per brand was "not enough".
- For every ad shown to him: days running, number of copies, first line, and one line on why it looks strong. From outside nobody can see spend or sales, so never write "winning"; write "running 111 days, 5 copies".
- Name competitors whose service we cannot match (home visit, showroom) and take only their idea.
- Shoot references for a client are silent b-roll clips, with one short message in plain words.

### Saving competitor ads as files (Parth 2026-12-28)
Library page view `...&view_all_page_id=<ID>&media_type=video` (or `all`; `media_type=image` returned nothing). Scroll until the count stops growing, read each card (`Library ID`, `Started running on`, `<video src>` or the largest `<img>`), keep one per creative (same file name = same creative), oldest first, curtains or blinds in the ad text only. Download with plain `urllib` from the links (they work without login; `video.src` is the 360p file, images are 600 px). Copy long links exactly (a typo gives HTTP 403: fetch that one link again). Browser downloads and posts to localhost are blocked, so the links go through the shell. A page can have fewer distinct creatives than asked (say so, do not pad). Output: `Pardewale\Data\Competitor ads\<brand>\Videos|Statics` + `manifest.json`, summary as PDF (HTML printed with Edge headless).

### Faster way to save many ads (Parth 2026-12-28, tested)
A local collector `recv3.py`-style server (python, 127.0.0.1) serves a tiny page; the Library tab does `location.href='http://127.0.0.1:<port>/c#'+base64(json)` with the chosen ads (id, rank, age, copies, text, media link); the page POSTs the json to its own server, which downloads every file and writes `manifest.json`. No links pass through the chat (copying long links by hand caused typos and HTTP 403). Rank = place in the page list (the Library orders a page by most shown). `media_type=image` returns nothing: use the all-ads view and keep the cards with no video. Videos: transcribe with faster-whisper (small, int8, about 2 videos a minute on this PC).
