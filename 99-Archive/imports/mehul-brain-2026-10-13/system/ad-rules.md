# Ad Rules — Mechanical Budget Decisions (No CEO Needed)

> Encodes economics.md: 50% margin → breakeven ROAS 2.0. Team applies these exactly; AI applies them when filling the decision sheet. CEO only sees exceptions.

## Hard constraints (never violated)

- Total monthly spend: ₹4–8L (economics.md). Never exceed ₹8L without CEO sign-off.
- No international ad spend until India checkpoint passed (kill-criteria.md).
- New campaign structure = Advantage+ by default (Q2 data: ADV+ 2.03 vs ABO 1.06–1.28).

## Scale rules (apply weekly)

| Condition (trailing 7 days, spend ≥ ₹15K) | Action                              |
| ----------------------------------------- | ----------------------------------- |
| ROAS ≥ 2.5                                | Budget +30%                         |
| ROAS 2.0–2.5                              | Budget +20%                         |
| ROAS 1.5–2.0                              | Hold budget, queue creative refresh |
| ROAS 1.2–1.5                              | Budget −30%                         |
| ROAS < 1.2 after ₹25K spend               | **Kill campaign**                   |

### Where these numbers come from (added 2026-07-11, after Mehul asked)

Not an external study — drafted rules anchored to Diorin's own data + documented Meta mechanics:

- **2.0 anchor** = breakeven ROAS = 1 ÷ 50% gross margin (01-Diorin/Diorin/context/economics.md, founder interview). Everything above earns per rupee; below loses. If margin changes, recompute and shift every band.
- **₹15K/7-day minimum** ≈ 16 purchases at Diorin's Q2 cost-per-purchase (~₹930 = $7,917 ÷ 713); **₹25K kill threshold** ≈ 27 purchases — enough events that a kill isn't noise. Meta's own stabilization standard is ~50 optimization events/7 days; at current spend levels these bands accept judging on fewer events. Raise the minimums as spend grows.
- **+20% step** = the documented safe-edit limit: budget changes above ~20% reset Meta's learning phase; below usually don't. **+30% for ROAS ≥2.5** deliberately accepts a possible learning reset because performance clearly justifies it.
- **Band cut-points (2.5 / 1.5 / 1.2)** = judgment calls by the system designer around the 2.0 anchor: safety margin above, fixable-with-creative zone below, and unfixable zone. Mehul-editable defaults (flagged in system-adoption.md), not constants.

Sources for the Meta mechanics: [Niblin — learning phase resets](https://niblin.com/blog/meta-ads-learning-phase), [Benly — learning phase optimization](https://benly.ai/learn/meta-ads/learning-phase-optimization), [Modern Marketing Institute — exiting learning phase](https://www.modernmarketinginstitute.com/blog/how-to-exit-the-meta-ads-learning-phase-fast-and-start-scaling-profitably-in-2026).

## Creative refresh triggers (auto-queue a brief, see prompts/creative-briefs-prompt.md)

- Frequency > 2.5 on any active audience
- CTR drops >25% week-over-week
- Any campaign in "hold" band two weeks running

## Standing structure (always-on, not weekly decisions)

- **Cart abandonment retargeting** — always on. 5,608 ATCs vs 713 purchases in Q2 is the biggest leak (benchmarks.md: 13% vs 25%+ norm). Offer: free shipping, NOT % discount (positioning.md: not a discount-first brand).
- **Occasion calendar** — spend shifts +40% into Rakhi (Jul–Aug), Diwali, Valentine's windows; creative prepped 3 weeks ahead (market.md: 67% of category sales are occasion-driven).

## Escalate to CEO only if

- A kill decision would drop total active spend below ₹3L/mo
- Blended weekly ROAS < 1.3 two weeks running (structural problem, not campaign problem)
- Any proposal to discount >15% or change pricing

Up: [system index](README.md)
