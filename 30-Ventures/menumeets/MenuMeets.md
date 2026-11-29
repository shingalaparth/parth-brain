---
id: d2e3cdf8-5224-4474-8362-68e49954e4b2
title: "MenuMeets"
type: business
summary: "Parth's own venture (CTO): MenuMeets, a POS-first restaurant operations platform for small Indian food businesses."
relationship: own
business_owner: "Co-founders: Parth Bhanderi (COO), Parth Shingala (CTO), Ashish (CMO), Mahesh Patel (CFO) — reported"
my_role: "CTO, Implementation Head"
stage: paused
website: ""
monthly_revenue: ""
next_step: "None. On hold for a long time; Parth is not working on it (owner-confirmed 2026-11-27)."
area: menumeets
status: active
created: "2026-11-18"
updated: "2026-11-27"
visibility: private
---
Up: [[30-Ventures/Ventures|Ventures]]

# MenuMeets

**Parth's own venture.** Parth is the **CTO and Implementation Head**. Live state: [[30-Ventures/menumeets/MenuMeets hot|hot]] · Plans/tasks: 40-Planning (area: `menumeets`).

> **Source:** everything below is **reported**, from Parth Bhanderi's brain (`E:\Business\Brains\My-Brain\20-Ventures\MenuMeets\MenuMeets.md`, last updated 2026-10-18; read-only, read 2026-11-18). Parth has not confirmed it here yet.

## What it is
- **A vendor-centric restaurant operations platform** for small Indian food businesses. It is an internal restaurant operating system, not a consumer marketplace like Zomato or Swiggy.
- **Positioning:** POS-first. QR ordering is optional and never forced. It runs Captain, Cashier and KOT roles. The focus is simple, low-cost and controllable operations.
- **Customers:**
  - Phase 1: small cafés and restaurants of 20–60 seats.
  - Phase 2: food courts, cinema concessions and franchise outlets.

## Team and decision rights (reported)
| Person | Role | Owns |
|---|---|---|
| [[15-People/parth-bhanderi\|Parth Bhanderi]] (called "Parth Patel" in his brain) | COO, Product & Operations | product direction, feature priority, go-to-market, processes |
| **Parth Shingala** (me) | CTO, Implementation Head | how approved work is built: coding and architecture. Scope and timing stay with the COO. Guardrail: don't over-engineer |
| Ashish | CMO, Brand, UX & Sales Enablement | brand, UX, messaging, visuals, pitch ideas |
| Mahesh Patel | CFO, Investor & Strategy Advisor | valuation, funding, finance; no daily operational control |

The equity split is **unknown**.

## Product state (reported 2026-10-10)
- **Built:**
  - QR menu in English, Hindi and Gujarati.
  - POS (works offline), KOT display, Captain app and cashier flow.
  - Table sessions, invoices, inventory and analytics.
  - Food-court, cinema and franchise support, and role-based access.
- **Stack:**
  - Backend: Node.js, Express, MongoDB, Redis (optional), Socket.IO, JWT, Cloudinary.
  - Frontend: React + Vite, Redux Toolkit, Tailwind, PWA.
- **Assessment:** production-safe for a pilot and early scale.
  - Load estimates are planning assumptions until load-tested: about 100 shops, 500 orders/hour and 1,000 users.
  - On free infrastructure the pilot fits about 4–5 shops.
- **Quick wins pending:** Gzip/Brotli compression, React error boundaries and Cloudinary image optimization.

## Unknown (do not invent)
- Pilot customers, revenue, launch date, equity split.
- Whether the details above are still current (the source is from Oct 2026).

## Open tasks
```base
filters:
  and:
    - file.inFolder("40-Planning/tasks")
    - 'area == "menumeets"'
    - 'state != "done"'
    - 'state != "canceled"'
views:
  - type: table
    name: Tasks
    order:
      - file.name
      - state
      - due
      - summary
```
