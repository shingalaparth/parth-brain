---
title: Diorin Review Voice Correction
type: creative-guideline
status: active
updated: 2026-10-06
---

Record the owner's corrected internal sample voice and verification of the replacement batches.
Up: [creative index](index.md)

## Owner direction

Mehul rejected family and gifting narratives in the 200-row samples: mum being happy, didi wearing the piece, birthday gifts, and puja/saree stories involving other people. He requested direct product reactions, subjective confidence in the brand, no repeated review bodies across category files, and an increase to 400 samples for every sheet. “All sheets” was interpreted as all five existing categories, including rings; an optional scope question received no answer during this work.

## Rule corrected

Updated `/Users/mehulkalathiya/.codex/skills/jewelry-reviews/SKILL.md` with a Diorin-specific owner correction. The previous rule and examples encouraged the rejected narratives. The corrected default uses the reviewer's own reaction to colour, visible finish, shape, design or feel; tiny reactions may be fragments. Longer samples describe a specific product observation without inventing a recipient's reaction or an occasion story. Brand trust is an occasional subjective opinion.

The correction also requires duplicate detection across the entire delivery after ignoring case, punctuation, whitespace and emojis, and rejects paragraphs reused solely by swapping product names. The skill's gifting examples now apply only when the owner explicitly requests that voice. The skill validator passed.

## Historical first rewrite — files

| Category | CSV | Samples |
|---|---|---|
| Rings | [Current ring samples](internal-review-samples/ring/INTERNAL-SAMPLE-reviews-2026-10-06.csv) | 400 |
| Necklaces | [Current necklace samples](internal-review-samples/necklace/INTERNAL-SAMPLE-reviews-2026-10-06.csv) | 400 |
| Bracelets | [Current bracelet samples](internal-review-samples/bracelet/INTERNAL-SAMPLE-reviews-2026-10-06.csv) | 400 |
| Bangles | [Current bangle samples](internal-review-samples/bangles/INTERNAL-SAMPLE-reviews-2026-10-06.csv) | 400 |
| Mangalsutras | [Current mangalsutra samples](internal-review-samples/mangalsutra/INTERNAL-SAMPLE-reviews-2026-10-06.csv) | 400 |

Ring rows 1–200 use a gold-colour concept; rows 201–400 use a silver-colour concept. All CSVs have exactly `rating,name,subject,body`; no customer email, date, product ID or import columns were added. The 2026-10-03 ring CSV remains linked as history from [[index]]. The four older category CSVs were no longer present at final verification; this task did not delete them, and all five current CSVs remained intact.

## Historical first rewrite — verification

The saved files were checked against their generation metadata and the owner's corrected voice. Each category contains:

- 400 sample rows, split equally between Hinglish and English.
- 160 tiny bodies of 1–3 words, 200 short bodies of 4–12 words, and 40 long bodies of 25–45 words.
- Every ten rows contain four tiny, five short and one long sample, with five Hinglish and five English bodies.
- Every ten rows contain exactly two different, non-adjacent emojis on tiny or short bodies. Subjects and long bodies contain none.
- Ratings of 260 five-star, 100 four-star and 40 three-star samples. Long bodies have four or five stars; three-star wording stays calm.
- 280 female and 120 male synthetic names. Community weights and first-name/surname repetition limits follow the skill per 20 rows.
- Short, language-matched subjects, distinct from their bodies, with no subject appearing more than three times per 20 rows.

Across the five current CSVs, all 2,000 normalized review bodies and synthetic full names are unique. Product-name substitution checks were applied to the detailed body text. Body screening found no family/gift narratives, invented occasion stories, unsupported longevity/anti-tarnish/medical/real-gold claims, colons or em dashes. Samples were spot-read for the corrected voice; source and revised ranges were inspected and rendered through the spreadsheet tool.

## Evidence limits

These are fictional internal mockup and voice-reference samples. They do not establish actual buyer satisfaction, material quality, wear experience, brand reliability or durability. No real customer feedback or SKU testing was supplied. The owner's proposed anti-tarnish wording was replaced by visible colour/finish observations; especially for mangalsutra, the claim restriction in `context/audience.md` remains applicable.

## Follow-up request — claim confirmation pending

Mehul explicitly reiterated that rings need their own sheet and requested “anti tarnish” and “skin safe” wording in some samples. The ring file already contains 400 samples. Claim-bearing additions await his confirmation of which products have those verified properties; the current product context does not establish skin safety, and [[context/positioning|Positioning]] records the anti-tarnish line as pending. The confirmation question was sent in this chat. No claim-bearing review bodies have been added while that factual gap remains open.

## Subsequent scope — small voice pilot

Mehul subsequently rejected the recurring frames in the larger set, confirmed that he had edited ring entries, and narrowed the next deliverable to 50 ring samples only. [[2026-10-06-ring-voice-preview|The separate ring pilot]] was accepted and expanded to 400. The original verification above describes historical generated versions and does not certify later owner edits or the current category wording.

## Current category rewrite — 2026-10-06

After accepting the 400-ring direction, Mehul requested bangles, bracelets, necklaces and mangalsutras next. Rewrote those four existing CSVs in place with 400 individually authored bodies each. The source skill now records this authorization and carries the accepted product-focused voice forward.

Each file contains 200 simple-English and 200 Roman-Hinglish bodies, shuffled with five of each in every ten-entry block. The existing synthetic names and ratings were retained. Each file has 400 unique full names, 260 five-star, 100 four-star and 40 three-star samples. Across the four files, all 1,600 full names are unique.

Most comments are brief observations of design, colour, visible finish, shape or perceived quality. Necklace and mangalsutra examples also use pendant and bead concepts; bangles use pair/set concepts and bracelets include link/chain concepts. These are fictional sample concepts, not verified details of a particular SKU. No family, gifting, outfit, hand, mirror or watch narrative was used. No durability or skin-safety assertion was added.

Saved-file checks:

| Category | Rows | 1–3 words | 4–12 words | 13+ words |
|---|---|---|---|---|
| Bangles | 400 | 67 | 331 | 2 |
| Bracelets | 400 | 73 | 325 | 2 |
| Necklaces | 400 | 59 | 339 | 2 |
| Mangalsutras | 400 | 55 | 343 | 2 |

Word counts use whitespace-separated words. Brevity follows the owner's accepted direction rather than the older fixed long-review/emoji quotas. All files retain the exact `rating,name,subject,body` header. Subject language, length, body distinction and repetition limits were checked, as were first-name and surname repetition limits.

All 2,000 normalized bodies across these four files and the accepted ring preview are unique after ignoring case, punctuation, whitespace and emoji. Fuller bodies also passed a product-name-substitution check. Representative first, middle and final ranges were inspected through the spreadsheet tool, and a changed preview from every category was rendered and visually reviewed.

The three other CSVs, including both ring files, match their before-edit hashes. Source hashes were checked again before overwriting the four authorized files. The files remain fictional internal samples and provide no evidence of real buyer satisfaction, product durability or brand reliability.

## Earring addition — 2026-10-06

The owner then requested earrings in the same direction. Created [400 earring samples](internal-review-samples/earrings/INTERNAL-SAMPLE-reviews-2026-10-06.csv) with individually written short product reactions. The source skill records the earring extension and preservation of all existing CSVs.

Verified from the saved file and authoring metadata:

- Exactly 400 rows and the four-column `rating,name,subject,body` header.
- 200 simple-English and 200 Roman-Hinglish bodies, with five of each in every ten-entry block.
- 88 one-to-three-word bodies, 308 four-to-twelve-word bodies and four fuller comments. Word counts use whitespace-separated words; brevity follows the accepted owner direction.
- Ratings total 260 five-star, 100 four-star and 40 three-star samples. Three-star metadata was reserved for calmer brief reactions. Subjects match language and rating tone, contain one to three words, differ from bodies and meet the per-twenty repetition limit.
- 400 unique synthetic names, with 280 female and 120 male combinations. First names and surnames were paired within the skill's community lists. Community weights and first-name/surname repetition limits were checked. Names avoid all existing CSV names and the recognized public-figure exclusion list.
- All 2,400 normalized bodies across the six current category files are unique. Fuller comments passed a product-name-substitution check. Rejected narratives and unsupported durability/skin-safety claims were screened out.
- First, middle and final ranges were inspected through the spreadsheet tool; a changed preview was rendered and visually reviewed.
- All seven pre-existing CSVs match their before-creation hashes, including both ring files.

The earring file is fictional internal voice-reference text. It does not establish real customer feedback or verified product quality, safety or durability.
