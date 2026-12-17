---
id: dc7c46a8-fc15-4b8e-98ae-85b290786745
title: "R3 colour grade B chosen and numbers spoken as English words"
type: decision
summary: "Parth picked start grade B (soft warm, neutral whites) for R3 and wants every number spoken as English words (thirty-minute, seven); v3 final made."
area: mlabs-growth
reason: ""
sources: []
approved_by: Parth Shingala
effective: "2026-12-15"
up: "[[R3 Business Brain two AI test reel decisions|R3 Business Brain two AI test reel decisions]]"
status: active
created: "2026-12-15"
updated: "2026-12-15"
visibility: private
---
Up: [[R3 Business Brain two AI test reel decisions|R3 Business Brain two AI test reel decisions]]

# R3 colour grade B chosen and numbers spoken as English words

## Decision
Parth (owner-confirmed 2026-12-15, after seeing the 3-second start samples N, A, B, C, D): **"go with B"**. Grade B = soft warm look: neutral white wall, warmer skin and midtones, slightly lifted blacks, luminance-only curve (`LOOKS["B"]` in `r3_build.py`). It replaces the v2 grade, which he called bad (it turned the neutral white wall orange and speckled).
Also: every number is **spoken as English words** ("thirty-minute call", "seven creative ideas", "thirteen din"), never Hindi ("tees", "saat", "terah"). He has told me this many times. Rule: `mlabs-motion-edit` rules 20-21, `scripts/r3/tts_numbers.py`, [[mistakes|mistakes list]].

## Why
His ear and eye: the Hindi number reading and the orange wall broke the look. Samples: `R3\out\grade samples\`. Result: [[2026-12-15-r3-v3-final-made-grade-b-number-lines-re-voiced|R3 v3 final]]. Earlier: [[2026-12-15-r3-v2-changes-cut-start-captions-up-bees-music|v2 changes]].

## Check later
Whether Parth likes how "thirty-minute" and "Seven creative ideas" sound (Whisper cannot judge pronunciation; his ear decides). Open doubt: "ek hi prompt do AI ko diya" still has the Hindi small numbers "ek" and "do" (idiom); change only if he asks.
