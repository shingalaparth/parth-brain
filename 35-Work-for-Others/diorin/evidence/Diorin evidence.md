---
id: 3afc4dfb-5dea-507d-adf7-28e68eef817e
title: Diorin — Evidence
type: index
summary: "Diorin evidence folder: video counts, product-footage map, registry snapshot, reports, source copies."
status: active
created: 2026-10-13
updated: 2026-10-13
visibility: private
---
Up: [[35-Work-for-Others/diorin/Diorin|Diorin]]

# Diorin — Evidence

- [[35-Work-for-Others/diorin/evidence/2026-10-12-video-inventory-and-count|Video inventory & count]]
- [[35-Work-for-Others/diorin/evidence/product-footage-map|Product → footage map (verified)]]
- [[35-Work-for-Others/diorin/evidence/video-registry-snapshot-2026-10-13.csv|Video registry snapshot (csv)]]
- [[35-Work-for-Others/diorin/evidence/reports/2026-10-13-ready-25-report|READY-25 report]]
- [[35-Work-for-Others/diorin/evidence/reports/2026-10-13-batch-2-report|BATCH-2 report]]
- [[35-Work-for-Others/diorin/evidence/sources/2026-10-11-02-campaigns-adsets-ads|Source: 02 build sheet]]
- [[35-Work-for-Others/diorin/evidence/sources/2026-10-12-03-video-count-and-hook-plan|Source: 03 count + hook plan]]
- [[35-Work-for-Others/diorin/evidence/sources/2026-10-11-edit-plan|Source: edit plan]]
- Import from Mehul's brain — Diorin core (135 files) (archived 2026-11-03; live: Mehul's brain `mehul_brain/01-Diorin/`)

## Everything in this folder (automatic)
```base
filters:
  and:
    - 'type != "index"'
    - or:
        - file.inFolder("35-Work-for-Others/diorin/evidence")
        - and:
            - file.inFolder("35-Work-for-Others/diorin")
            - 'type == "evidence"'
    - not:
        - file.inFolder("35-Work-for-Others/diorin/evidence/sources")
views:
  - type: table
    name: All evidence
    order:
      - title
      - summary
      - file.folder
      - updated
    sort:
      - property: updated
        direction: DESC
```
