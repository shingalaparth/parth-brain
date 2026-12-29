---
id: 99aecd4f-f7a8-5fe3-a463-f098d7339f7c
title: Me
type: index
summary: Facts about Parth only — profile, working style, work history; life areas get notes when Parth supplies them.
status: active
created: 2026-10-13
updated: 2026-12-14
visibility: private
---
Up: [[MAP|Map]]

# Me

Facts about Parth only. Business facts belong in `30-Ventures/` (my ventures) or `35-Work-for-Others/` (businesses I work for, and `clients/`). Other people's targets, money and schedules (for example Mehul's) never go here.

| Note | What's inside |
|---|---|
| [[10-Me/profile\|Profile]] | Who Parth is, his businesses, partners and role (confirmed vs reported) |
| [[10-Me/working-preferences\|Working preferences]] | How Parth wants AI and work done |
| [[10-Me/professional-history\|Professional history]] | Dated work record (reported vs verified) |
| [[10-Me/patterns/Patterns\|Patterns]] | My stories, rackets, filters and identity patterns (Landmark), one note each, counted from the journal; plus my [[10-Me/patterns/identity-map\|identity map]] |
| [[10-Me/money\|Money]] | Income, spending, who owes me, patterns, the monthly money check (private, never shared) |
| [[10-Me/health-and-gym\|Health and gym]] | Gym log analysis, push-ups, weekly sets, research and next steps (private) |
| [[10-Me/money-categories\|Money categories]] | How messy the Money Manager categories are and 6 structure ideas (private) |
| [[10-Me/journal/Journal\|Journal]] | One entry per day, by year and month (`journal/YYYY/YYYY-MM/YYYY-MM-DD.md`) |

**Life areas** (health, personal money, relationships, habits, career) get a note each once Parth gives the information. Set so far: [[10-Me/money|Money]] (2026-11-24), [[10-Me/health-and-gym|Health and gym]] (2026-12-14).

## Everything in this folder (automatic)
```base
filters:
  and:
    - file.inFolder("10-Me")
    - 'type != "index"'
views:
  - type: table
    name: In this folder
    order:
      - title
      - summary
      - updated
    sort:
      - property: updated
        direction: DESC
```
