#!/usr/bin/env bash
# New video job with the standard folders and the HyperFrames avatar kit, then the footage intake.
#   bash new_job.sh "<Job name>" [footage file or folder ...]
# DIORIN_EDITS=<dir> makes it somewhere else (for a test).
set -euo pipefail
KIT="$(cd "$(dirname "$0")" && pwd)"; SNAP="$KIT/../avatar-kit"
EDITS="${DIORIN_EDITS:-D:/Exported video from capcut/1 Mehul_labs/Ai edits}"
SHARED="$EDITS/Avatar 1,2 diorin creatives/_diorin_shared"      # live copy: fonts + gsap live here
[ -d "$SHARED" ] || SHARED="D:/Exported video from capcut/1 Mehul_labs/Ai edits/Avatar 1,2 diorin creatives/_diorin_shared"
J="$EDITS/$1"; shift
[ -e "$J/_diorin_shared" ] && { echo "job already exists: $J"; exit 1; }
mkdir -p "$J/raw" "$J/analysis" "$J/specs" "$J/voice" "$J/projects" "$J/FINAL" "$J/_diorin_shared"
cp -r "$SNAP/." "$J/_diorin_shared/"
if [ -d "$SHARED/fonts" ]; then cp -r "$SHARED/fonts" "$SHARED/vendor" "$J/_diorin_shared/"
else echo "WARNING: fonts/vendor not found in $SHARED - copy them before building"; fi
echo "Job: $J"
[ $# -gt 0 ] && PYTHONIOENCODING=utf-8 python "$KIT/intake.py" "$J" "$@"
echo "Next: read analysis/INTAKE.md, write specs/<id>.json, make ONE sample, get Parth's yes."
