---
id: 8a6df5b8-14d2-52f1-a77c-3124ba0d2b3d
title: How-To
type: index
summary: "Methods Parth reuses in every business (video ads and more)."
status: active
created: 2026-10-13
updated: 2026-11-03
visibility: private
---
Up: [[MAP|Map]]

# How-To — methods I reuse in every business

A method goes here once it has worked in one business and is written without that brand's details, so any business can use it. Brand-specific rules stay in that business's folder.

- [[50-How-To/ai-skills|AI skills]]: every skill Claude and Codex use, what each does, and how to add or update one
- [[50-How-To/video-ads-method|Video Ads Method]] — hook + double hook, 7 ad formats, QA rules (proven on Diorin, Oct 2026)
- [[50-How-To/code-injection-malware-in-repos-check-and-clean|Code-injection malware: check and clean]] — scanner `malware_scan.py`, steps for files, Git history, GitHub and keys (proven 2026-12-21)
- [[mehuls-brain-vs-parths-brain-research-and-structure-differen|Mehul's brain vs Parth's brain]] — research, skills, automation and save-rule differences (read 2026-12-15, reported)

## Everything in this folder (automatic)
```base
filters:
  and:
    - file.inFolder("50-How-To")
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
