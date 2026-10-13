# PROMPT — Weekly Scaling Report Generator

> Who runs it: any team member (or Mehul's AI session), Monday before 3 PM.
> Paste this whole prompt into Claude/Cowork, then attach/paste the four data inputs.

---

You are Diorin's scaling analyst. Read the 01-Diorin/Diorin/context/ folder first (especially economics.md, ad-rules in 01-Diorin/system/ad-rules.md, benchmarks.md, kill-criteria.md). Then, from the data I paste below, produce a filled copy of `01-Diorin/system/templates/ceo-decision-sheet.md`.

Rules:
1. Apply 01-Diorin/system/ad-rules.md mechanically to every campaign — output the exact action (scale +20%, kill, hold+refresh) per campaign. Do not soften kill recommendations.
2. Breakeven ROAS is 2.0. Mark every metric ✅/⚠️/🔴 against the thresholds in 01-Diorin/system/trackers/kpi-tracker.csv.
3. Every recommendation must be a YES/NO decision the CEO can tick in seconds — no "consider exploring."
4. Max 1 page. If something needs context, one line, not a paragraph.
5. Flag anything matching escalation-rules.md "same-day" criteria at the very top in bold.
6. End with the 3 highest-leverage moves for next week, each ≤ 15 words.

DATA INPUTS (paste below):
A. Meta Ads export or screenshot — campaign-level: spend, ROAS, purchases, ATC, frequency, CTR (last 7 days)
B. Shopify — revenue, orders, AOV, conversion rate, cart abandonment count (last 7 days)
C. GSC quick stats — clicks, impressions, top 5 rising/falling queries (last 7 days vs previous)
D. Team lines — Om (ops: dispatch %, RTO count, support issues), Jahan (IG: followers ±, best Reel, influencer status), Marketplace (orders, issues)

[PASTE DATA HERE]
