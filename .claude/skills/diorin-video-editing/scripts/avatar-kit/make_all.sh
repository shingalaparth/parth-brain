#!/usr/bin/env bash
# Build + render every avatar creative that has a voice file, one at a time (8 GB RAM), into ../FINAL.
#   bash make_all.sh                 all six (needs voice/<id>.mp3 or .wav for each)
#   bash make_all.sh married-2 burned-1   only these
# Voice files: ../voice/<id>.mp3 (or .wav). Without one, that video is skipped and listed at the end.
export TMP="D:/hf-tmp" TEMP="D:/hf-tmp" PYTHONIOENCODING=utf-8
mkdir -p D:/hf-tmp
HERE="$(cd "$(dirname "$0")" && pwd)"
AV="$(dirname "$HERE")"
IDS=("$@")
[ ${#IDS[@]} -eq 0 ] && IDS=(married-1 married-2 married-3 burned-1 burned-2 burned-3)
SKIPPED=()
for ID in "${IDS[@]}"; do
  V=""
  for ext in mp3 wav m4a; do [ -f "$AV/voice/$ID.$ext" ] && V="$AV/voice/$ID.$ext" && break; done
  if [ -z "$V" ]; then SKIPPED+=("$ID"); continue; fi
  NAME=$(python -c "import json,sys; print(json.load(open(sys.argv[1],encoding='utf-8'))['name'])" "$AV/specs/$ID.json")
  echo "=== $ID ($NAME) ==="
  python -u "$HERE/build_video.py" "$AV/specs/$ID.json" --voice "$V" || { echo "BUILD FAILED $ID"; continue; }
  bash "$HERE/render.sh" "$NAME"
done
[ ${#SKIPPED[@]} -gt 0 ] && echo "SKIPPED (no voice file): ${SKIPPED[*]}"
echo ALL DONE
