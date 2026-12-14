#!/usr/bin/env bash
# Phase 2 of the fast flow: render already-built projects one after another with 2 Chrome workers
# (low-memory mode off: this 8 GB PC keeps ~600 MB free with 2 workers). Same CRF 14 quality.
HERE="$(cd "$(dirname "$0")" && pwd)"; AV="$(dirname "$HERE")"
export HF_FLAGS="--no-low-memory-mode --workers 2" SKIP_CHECK=1
for ID in "$@"; do
  NAME=$(python -c "import json,sys; print(json.load(open(sys.argv[1],encoding='utf-8'))['name'])" "$AV/specs/$ID.json")
  S=$(date +%s); bash "$HERE/render.sh" "$NAME"; echo "$ID took $(( $(date +%s) - S )) s"
done
echo RENDERS DONE
