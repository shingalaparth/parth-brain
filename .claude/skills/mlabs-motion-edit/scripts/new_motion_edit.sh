#!/usr/bin/env bash
# Scaffold a new MLabs motion edit from the approved template, then prepare the voiceover.
# usage: bash new_motion_edit.sh "<New Folder Name>" "<voiceover.mp3|wav>" [script.txt]
#   - creates  D:\Exported video from capcut\Mehul_labs\Ai edits\<New Folder Name>\
#   - copies the template code (this skill) + fonts/three.js/gsap (from the last approved project)
#   - saves the voiceover in source/, makes analysis/vo48.wav, word timings, and the tightened voice.wav (no music is made: Parth adds it in CapCut)
# After this: write the scenes (index.html text + scene3d.mjs props) from the printed speech chunks + analysis/words-check.json.
set -euo pipefail
SKILL="$(cd "$(dirname "$0")" && pwd)"
EDITS="${MLABS_EDITS:-D:/Exported video from capcut/Mehul_labs/Ai edits}"
ASSETS="D:/Exported video from capcut/Mehul_labs/Ai edits/Motion Edit of MLabs 1/public"   # vendor (three.js, gsap) + fonts live here, not in the vault
NAME="$1"; VO="$2"; SCRIPT_TXT="${3:-}"
P="$EDITS/$NAME"
[ -e "$P" ] && { echo "already exists: $P"; exit 1; }
mkdir -p "$P/source" "$P/analysis" "$P/out" "$P/references" "$P/public/audio"
cp -r "$SKILL/template/." "$P/"
cp -r "$ASSETS/vendor" "$ASSETS/fonts" "$P/public/"
slug="$(echo "$NAME" | tr '[:upper:] ' '[:lower:]-' | tr -cd 'a-z0-9-')"
printf '{\n  "id": "%s",\n  "name": "%s",\n  "createdAt": "%s"\n}\n' "$slug" "$NAME" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" > "$P/meta.json"
sed -i "s/\"name\": \"[^\"]*\"/\"name\": \"$slug\"/" "$P/package.json"
ext="${VO##*.}"
cp "$VO" "$P/source/voiceover-original.$ext"
[ -n "$SCRIPT_TXT" ] && cp "$SCRIPT_TXT" "$P/SCRIPT.md"
ffmpeg -v error -y -i "$P/source/voiceover-original.$ext" -ac 1 -ar 48000 "$P/analysis/vo48.wav"
python "$SKILL/transcribe_words.py" "$P/analysis/vo48.wav" "$P/analysis/words-orig.json" ${SCRIPT_TXT:+"$SCRIPT_TXT"}
python "$P/analysis/tighten_voice.py"
python "$SKILL/transcribe_words.py" "$P/public/audio/voice.wav" "$P/analysis/words-check.json" ${SCRIPT_TXT:+"$SCRIPT_TXT"}
VOICE_S=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$P/public/audio/voice.wav")
DUR=$(python -c "print(round($VOICE_S + 0.2 + 1.9, 1))")   # voice starts at 0.2 s, ~1.9 s end-card hold
echo
echo "Ready: $P   (video length ~${DUR}s -> root data-duration; edit the events in analysis/build_audio.py, then run: python analysis/build_audio.py $DUR). No music: Parth adds it in CapCut."
echo
python "$SKILL/speech_chunks.py" "$P/public/audio/voice.wav" 0.2
echo
echo "Next: anchor the scenes to the speech chunk starts above (exact, video time). Use words-check.json only for the order of words inside a chunk (Whisper drifts up to 0.3 s)."
