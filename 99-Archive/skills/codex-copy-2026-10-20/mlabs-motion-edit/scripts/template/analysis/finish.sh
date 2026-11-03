#!/usr/bin/env bash
# Post-render. ONE deliverable only (Parth, 2026-10-14): out/<Folder-Name>-no-music.mp4
#   = the rendered picture + voice + sound effects, NO music, loudness -14 LUFS (two-pass loudnorm).
# Also writes analysis/final-sheet.jpg (15 evenly spaced frames) for the visual review.
# usage: bash analysis/finish.sh [render.mp4]   (default out/hq-render.mp4; if it is gone, re-muxes the picture of the existing final)
set -e
P="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$P/out"
NAME="$(basename "$P" | tr ' ' '-')"
FINAL="$OUT/$NAME-no-music.mp4"
RAW="${1:-$OUT/hq-render.mp4}"
WAV="$OUT/voice-and-sfx-no-music.wav"
[ -f "$WAV" ] || { echo "missing $WAV (run analysis/build_audio.py first)"; exit 1; }
if [ -f "$RAW" ]; then mv "$RAW" "$OUT/raw-render.mp4"; elif [ -f "$FINAL" ]; then mv "$FINAL" "$OUT/raw-render.mp4"; else echo "missing $RAW"; exit 1; fi
M=$(ffmpeg -hide_banner -nostats -i "$WAV" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
LN=$(python -c "import json,sys; j=json.loads(sys.argv[1]); print(f\"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true\")" "$M")
ffmpeg -v error -y -i "$OUT/raw-render.mp4" -i "$WAV" -map 0:v -map 1:a -c:v copy -af "$LN" -ar 48000 -c:a aac -b:a 256k -shortest -movflags +faststart "$FINAL"
rm "$OUT/raw-render.mp4"
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$FINAL")
STEP=$(python -c "print(max(1, int($DUR * 30 / 15)))")
ffmpeg -v error -y -i "$FINAL" -vf "select='not(mod(n\,$STEP))',scale=270:-1,tile=5x3" -frames:v 1 -fps_mode passthrough "$P/analysis/final-sheet.jpg"
echo "$(basename "$FINAL"): $(ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of csv=p=0 "$FINAL" | tr '\n' ' ')"
ffmpeg -nostats -i "$FINAL" -af ebur128 -f null - 2>&1 | grep -a -A3 "Integrated" | grep -a "I:"
