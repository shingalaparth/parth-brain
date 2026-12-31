#!/usr/bin/env bash
# Scaffold a new MLabs motion edit from the approved template, then prepare the voiceover.
# usage: bash new_motion_edit.sh "<Folder Name>" ["<voiceover.mp3|wav>"] [script.txt]
#   - creates  D:\Exported video from capcut\1 Mehul_labs\Ai edits\<Folder Name>\  or fills a folder Parth already made with only
#     the MP3 in it (with no voiceover argument it takes the one audio file in that folder)
#   - copies the template code (this skill) + fonts/three.js/gsap (from the last approved project)
#   - adds the shared kit (kit/: light worlds, website bees, honeycomb wipe, Surat map, cue-based 3D props, sfxlib, two-pass finish)
#   - saves the voiceover in source/, makes analysis/vo48.wav, word timings, and the tightened voice.wav (no music is made: Parth adds it in CapCut)
# After this: write the scenes (index.html text + scene3d.mjs props) from the printed speech chunks + analysis/words-check.json.
set -euo pipefail
SKILL="$(cd "$(dirname "$0")" && pwd)"
EDITS="${MLABS_EDITS:-D:/Exported video from capcut/1 Mehul_labs/Ai edits/2 MLabs}"
ASSETS="D:/Exported video from capcut/1 Mehul_labs/Ai edits/8 Shared/_mlabs_shared/assets"   # vendor (three.js, gsap) + fonts live here, not in the vault (moved 2026-10-26 when the old edit projects were cleaned up)
NAME="$1"; VO="${2:-}"; SCRIPT_TXT="${3:-}"
P="$EDITS/$NAME"
[ -e "$P/index.html" ] && { echo "already has an edit: $P"; exit 1; }
if [ -z "$VO" ]; then VO="$(ls "$P"/*.mp3 "$P"/*.wav 2>/dev/null | head -1 || true)"; fi
[ -f "$VO" ] || { echo "no voiceover given or found in $P"; exit 1; }
mkdir -p "$P/source" "$P/analysis" "$P/out" "$P/references" "$P/public/audio"
cp -r "$SKILL/template/." "$P/"
cp -r "$ASSETS/vendor" "$ASSETS/fonts" "$P/public/"
cp -r "$SKILL/kit/public/." "$P/public/"
cp "$SKILL/kit/analysis/"* "$P/analysis/"
rm -f "$P/analysis/make_music.py" "$P/analysis/make_music_pulse.py"
python "$SKILL/kit/prepare_bees.py" "$P/public/bees" > /dev/null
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
