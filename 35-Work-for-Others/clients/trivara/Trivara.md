---
id: 043dc60d-684b-4d32-8f2a-9acfd8461632
title: "Trivara"
type: business
summary: "Client work, not Parth's own venture (owner-confirmed 2026-11-18): Trivara, an outside Surat business (Trivara Logistics, a Shopify shipping app). Parth's backend web-dev work for it."
relationship: client
business_owner: "Unclear (reported)"
my_role: "Backend web development (reported)"
stage: closed
website: "https://www.trivaralogistics.com/"
monthly_revenue: ""
next_step: "None. Software delivered; engagement closed (owner-confirmed 2026-11-27)."
area: trivara
status: active
created: "2026-11-18"
updated: "2026-11-27"
visibility: private
---
Up: [[35-Work-for-Others/clients/Clients|Clients]]

# Trivara

**Client work, not my own venture** (owner-confirmed 2026-11-18). Trivara is an outside business. Parth Bhanderi's brain still lists it under his ventures. Live state: [[35-Work-for-Others/clients/trivara/Trivara hot|hot]] · Plans/tasks: 40-Planning (area: `trivara`).

> **Source:** **reported**, from Parth Bhanderi's brain (`E:\Business\Brains\My-Brain\20-Ventures\Trivara\Trivara.md`, updated 2026-10-18 and 2026-10-27; read-only, read 2026-11-18).

## What is known (reported)
- There was backend web-development work on it, tracked in Notion.
- **Trivara Logistics** is a Shopify shipping app (developer: TRIVARA LOGISTICS, Vesu, Surat; launched 2 June 2026). Its features are order sync, AWBs, tracking, COD and NDR.
- **2026-10-22:** Parth Bhanderi said Trivara is **"an outside business"**. He also said "they are not actually our clients", meaning they are not MLabs clients.
- Trivara and its staff are **kept out of all MLabs outreach**. They are marked Do Not Contact in the MLabs leads list.

## Decision
- **2026-11-18 (owner-confirmed):** Parth decided that Trivara is client work, not a venture. Its folder moved from `30-Ventures/` to `35-Work-for-Others/clients/`, with `relationship: client`.

## Unknown (do not invent)
- Who owns it and who the contact is, exactly what Parth built, whether he was paid, whether the work is still active.

## Open tasks
```base
filters:
  and:
    - file.inFolder("40-Planning/tasks")
    - 'area == "trivara"'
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
