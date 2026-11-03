---
title: Diorin Creative Index
type: index
status: active
updated: 2026-10-10
---

Index creative references and internal sample assets.
Up: [creative map](README.md)

## Mangalsutra 25-video batch — 2026-10-12

- [25-video ad batch](briefs/2026-10-12-mangalsutra-25-video-batch.md): all 25 HyperFrames projects built for the price-timing test (cell A: price after the offer, V01–07; cell B: price in the first 1–3s, V08–25). Mehul renders.

## Mangalsutra hook video — 2026-10-12

- [Any 2 for ₹699 hook video v3](briefs/2026-10-12-mangalsutra-any2-699-hook-video.md): 9:16 ad cut (v3: normal speed, captions placed around the product) from raw `02.mp4` with kinetic captions and a trust pill in the first 3s. Built with HyperFrames; the render and project are stored locally, not in git.

## SyncX import mapping — 2026-10-10

- [Combined 2,500-row synthetic import CSV](internal-review-samples/syncx-import-2026-10-10/import-csv/synthetic-diorin-syncx-all-2500-2026-10-10.csv) — Diorin only, DN SKUs excluded, category retained and pictures blank.
- [Import package and verification](internal-review-samples/syncx-import-2026-10-10/README.md) — maps the five current batches to 184 registered product IDs; includes per-category files and a product/SKU audit. Source: current catalog captures, the supplied template and actual SyncX parser checks, 2026-10-10. The owner approved 77 minimal corrections in the import copies; originals remain intact. CSV preparation only; no live import executed.

## Four new category batches — 2026-10-09

- [500 bracelet reviews](internal-review-samples/bracelet/synthetic-bracelet-reviews-500-2026-10-09.csv)
- [500 earring reviews](internal-review-samples/earrings/synthetic-earrings-reviews-500-2026-10-09.csv)
- [500 mangalsutra reviews](internal-review-samples/mangalsutra/synthetic-mangalsutra-reviews-500-2026-10-09.csv)
- [500 necklace reviews](internal-review-samples/necklace/synthetic-necklace-reviews-500-2026-10-09.csv)

These are fictional testing datasets with the schema `name,rating,review,category`. Each file contains 340 five-star, 150 four-star and 10 three-star rows; 350 English and 150 Roman Hindi rows; 400 reviews of at most 12 words; and 450 main-topic versus 50 secondary-topic rows. The bodies were individually authored; the export script assigns names, ratings and order without generating text variations. Bangles are excluded at the owner's request.

Verification source: the completed CSVs, companion manifests, mechanical QA reports and manual receipts in each category folder, dated 2026-10-09. Normalized full names and exact body text were checked across all five current category files, including the fresh ring batch. Older deleted tests are excluded. Similarity warnings require the recorded manual interpretation and do not establish universal semantic uniqueness. These rows represent assorted fictional product concepts, without verified SKU assignments, and await owner feedback.

The sections below retain the historical work record; earlier filenames may no longer exist after the owner's reset. The five current files are the four above and the fresh ring file below.

## Fresh 500-ring batch — 2026-10-09

- [500 fictional ring reviews](internal-review-samples/ring/synthetic-ring-reviews-500-fresh-2026-10-09.csv) — new batch in the owner's requested folder; historical files deliberately excluded for the fresh start.
- Source: the completed CSV, its companion manifest, mechanical QA report, and manual QA receipt in the same folder, dated 2026-10-09. Counts: 500 rows; 340 five-star, 150 four-star, 10 three-star; 350 English and 150 Roman Hindi; 200 at 1–4 words, 200 at 5–12, 75 at 13–25, 25 at 26–45. Main topics total 450; secondary topics total 50 (30 fit, 10 packaging, 10 delivery).
- Normalized full names and body text are unique within this batch. Mechanical checks found no errors and one linguistic warning; manual review retained the two photo comments because one addresses overall size and the other thickness. This does not prove universal semantic novelty or actual product performance. Rows describe assorted fictional ring designs, without a verified SKU assignment; awaiting owner feedback.

## Language clarification test — 2026-10-09

- [[2026-10-09-ring-language-test|Corrected 20 rings: complete Hindi and English sentences]] — four Hindi rows revised; fictional CSV checked against both earlier tests (50 rows).

## Updated topic test — 2026-10-09

- [[2026-10-09-ring-topic-test|20-ring topic test]] — fictional CSV with 18 main-topic rows and 16 short reviews; checked against the earlier 30-ring test.

## Review topic correction — 2026-10-09

- [[2026-10-09-review-topic-correction|90/10 topic priorities and new categories]] — Design, Color, and Trust added; validator updated. No regeneration yet.

## Fresh skill test — 2026-10-08

- [[2026-10-08-ring-short-test|30-ring short review test]] — fictional CSV with 24 short reviews; awaiting owner feedback.

## Review length correction — 2026-10-08

- [[2026-10-08-review-length-correction|Short review default and discarded experiment]] — owner rejected the verbose 500-ring batch; the skill now requires 80% short reviews. No replacement generated.

## Current samples — 2026-10-06

The current voice reference is the accepted ring pilot, expanded in place to 400. After approving that direction, the owner requested the same style for bangles, bracelets, necklaces, mangalsutras and then earrings. All six current category files have 400 samples each, with brief product reactions and distinct normalized body text across the current set.

- [400-ring voice samples](internal-review-samples/ring-voice-preview/INTERNAL-SAMPLE-reviews-2026-10-06.csv) — individually written fictional samples, mostly short product reactions.
- [[2026-10-06-ring-voice-preview|Ring voice notes]] — owner direction, expansion checks and preservation of existing files.

## Updated category files — 2026-10-06

Four existing category files were rewritten in place using the accepted ring direction. The earring file was added afterwards. Both ring files were preserved during this work.

| Product | Current CSV | Rows |
|---|---|---|
| Necklaces | [Necklace samples](internal-review-samples/necklace/INTERNAL-SAMPLE-reviews-2026-10-06.csv) | 400 |
| Bracelets | [Bracelet samples](internal-review-samples/bracelet/INTERNAL-SAMPLE-reviews-2026-10-06.csv) | 400 |
| Bangles | [Bangle samples](internal-review-samples/bangles/INTERNAL-SAMPLE-reviews-2026-10-06.csv) | 400 |
| Mangalsutras | [Mangalsutra samples](internal-review-samples/mangalsutra/INTERNAL-SAMPLE-reviews-2026-10-06.csv) | 400 |
| Earrings | [Earring samples](internal-review-samples/earrings/INTERNAL-SAMPLE-reviews-2026-10-06.csv) | 400 |

- [[2026-10-06-review-voice-correction|Voice correction and verification]] — owner feedback, source rule change, category rewrite checks and claim limits. Category wording represents fictional product concepts, without a verified SKU assignment.

## Retained earlier ring batch

- [Earlier ring samples](internal-review-samples/ring/INTERNAL-SAMPLE-reviews-2026-10-06.csv) — retained with the owner's edits; this category rewrite did not change it. The accepted ring voice reference is linked above.

## References and historical samples

- [[README|Creative map]] — production briefs, assets and research.
- [[2026-10-03-review-voice-research-palmonas|Review voice research]] — reference behind the jewelry-reviews skill.
- [Internal ring review samples](INTERNAL-SAMPLE-reviews-2026-10-03.csv) — 200 fictional samples for unpublished mockups, widget layout tests and team voice reference.

## Historical ring sample batch — 2026-10-03

The CSV follows `/Users/mehulkalathiya/.codex/skills/jewelry-reviews/SKILL.md`. The owner requested gold- and silver-plated rings; the equal split is a working assumption. Count review rows after the header.

| Review rows | Sample product |
|---|---|
| 1–100 | Gold-plated ring |
| 101–200 | Silver-plated ring |

Verified from the completed CSV and generation metadata:

- Header is exactly `rating,name,subject,body`, with 200 review rows.
- Every 10 rows contain five Hinglish and five English bodies, one 25–45-word review, four or five tiny reviews and four or five short reviews.
- Every 10 rows contain two different emojis in separate, non-neighbouring tiny or short bodies; subjects and long reviews have none.
- Ratings total 130 five-star, 50 four-star and 20 three-star samples. Three-star text is calm and positive; long reviews have four or five stars.
- Names are synthetic combinations from the skill's community lists: 140 female and 60 male names. All full names are unique; community weights and first-name/surname repetition limits were checked per 20 rows.
- Subjects are one to three words, match body language and rating tone, differ from their body, and repeat at most three times per 20 rows.
- Bodies are unique, with shuffled order, occasional typos and English, Hinglish and mixed-language long reviews.
- Wording was checked for prohibited claims, negative themes, fancy wording, colons and em dashes.

These are invented voices and experiences, not customer evidence or verified product facts. Specific SKU details, actual customer feedback and real wearing experiences were not supplied. Use only as internal samples, as the skill requires; never publish or import them as customer reviews.

## Historical additional batches — 2026-10-03

The four original category CSVs were no longer present at the final 2026-10-06 verification. The current files are linked above; the historical verification record below is retained.

Owner follow-up requested 200 each for necklaces, bracelets, bangles and mangalsutras. These files use general category wording. Each CSV has exactly the four required columns and 200 rows, with 100 English and 100 Hinglish bodies, 80 tiny reviews, 100 short reviews and 20 long reviews.

Verified separately for each file and each block of ten: four tiny bodies, five short bodies, one 25–45-word body, five English and five Hinglish bodies, and two different non-adjacent emojis on tiny or short bodies. Long reviews have two or three sentences, four or five stars and no emoji. Each file has 130 five-star, 50 four-star and 20 three-star rows, and 140 female and 60 male synthetic names. Community weights, name repetition limits, subject language/length/repetition and prohibited wording were checked. Subjects differ from bodies; body texts are unique within each product file. Order is shuffled, and small typing slips appear in roughly one review per ten.

All 1,000 synthetic full names are unique across the five CSVs. Mangalsutra samples contain no longevity, anti-tarnish, medical or real-gold claims. All batches remain internal fictional samples, with no real customer or SKU evidence supplied.
