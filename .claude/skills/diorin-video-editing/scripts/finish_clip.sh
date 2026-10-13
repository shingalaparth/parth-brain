#!/bin/sh
# Orchestrator step after a sub-agent returns READY: end card -> hf check -> Studio -> EDIT-INDEX row.
# Usage: sh finish_clip.sh VNN "<signature move / notes for the index>"
v=$1; note=$2
M="$HOME/Downloads/Mangasutra Edit"; P="$M/batch/$v"; n=$(echo "$v" | tr -dc '0-9')
HF="node $HOME/.claude/plugins/cache/hyperframes/hyperframes/0.8.149/skills/hyperframes/scripts/plugin-cli.mjs"
tail -1 "$P/BRIEF.md" | grep -q "^READY" || { echo "$v: BRIEF.md does not end with READY"; exit 1; }
grep -q "₹699" "$P"/compositions/*.html || { echo "$v: no ₹699 on screen (R12)"; exit 1; }
python3 -I "$(dirname "$0")/add_endcard.py" "$P" "$M/_common" || exit 1
res=$(cd "$P" && $HF check 2>&1); echo "$res" | grep -q "Check passed" || { echo "$res" | tail -15; exit 1; }
echo "$res" | grep -qE "✗|⚠" && { echo "$res" | grep -E "✗|⚠" | head -5; echo "$v: check has warnings — fix before finishing"; exit 1; }
sh "$M/open-studio.sh" "$v"
python3 -I - "$M/EDIT-INDEX.md" "$n" "$note" <<'PY'
import sys
p, n, note = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(p).read(); i = s.index(f"| {n} |"); j = s.index("\n", i); row = s[i:j].split("|")
row[4] = " built (READY, + end card, ₹699 ✓) "; row[7] = f" {note} "
open(p, "w").write(s[:i] + "|".join(row) + s[j:])
PY
echo "$v finished"
