#!/usr/bin/env bash
# Phase 1 of the fast flow: build every video (voice prep, shots, mix) one after another, no rendering.
export TMP="D:/hf-tmp" TEMP="D:/hf-tmp" PYTHONIOENCODING=utf-8
HERE="$(cd "$(dirname "$0")" && pwd)"; AV="$(dirname "$HERE")"
IDS=("$@"); [ ${#IDS[@]} -eq 0 ] && IDS=(married-1 married-2 married-3 burned-1 burned-2 burned-3)
for ID in "${IDS[@]}"; do
  echo "=== build $ID"
  python -u "$HERE/build_video.py" "$AV/specs/$ID.json" --voice "$AV/voice/$ID.mp3" 2>&1 | grep -Ev "^[A-Za-z].*@[0-9]" || echo "BUILD FAILED $ID"
done
echo BUILDS DONE
