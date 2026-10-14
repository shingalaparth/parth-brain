#!/usr/bin/env bash
# Post-render: loudness to -14 LUFS (social), a no-music copy for CapCut, and a frame sheet for review.
set -e
P="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$P/out"
NAME="$(basename "$P" | tr ' ' '-')"
SRC="$OUT/$NAME.mp4"
RAW="${1:-$OUT/hq-render.mp4}"
[ -f "$RAW" ] || { echo "missing $RAW"; exit 1; }
mv "$RAW" "$OUT/raw-render.mp4"
ffmpeg -v error -y -i "$OUT/raw-render.mp4" -map 0:v -map 0:a -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 256k -movflags +faststart "$SRC"
ffmpeg -v error -y -i "$OUT/raw-render.mp4" -i "$OUT/voice-and-sfx-no-music.wav" -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 256k -shortest -movflags +faststart "$OUT/$NAME-no-music.mp4"
rm "$OUT/raw-render.mp4"
ffmpeg -v error -y -i "$SRC" -vf "select='eq(n\,15)+eq(n\,90)+eq(n\,165)+eq(n\,222)+eq(n\,262)+eq(n\,305)+eq(n\,480)+eq(n\,610)+eq(n\,680)+eq(n\,725)+eq(n\,775)+eq(n\,860)+eq(n\,900)+eq(n\,975)+eq(n\,1010)',scale=270:-1,tile=5x3" -frames:v 1 -fps_mode passthrough "$P/analysis/final-sheet.jpg"
for f in "$SRC" "$OUT/$NAME-no-music.mp4"; do
  echo "$(basename "$f"): $(ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of csv=p=0 "$f" | tr '\n' ' ')"
  ffmpeg -nostats -i "$f" -af ebur128 -f null - 2>&1 | grep -a -A3 "Integrated" | grep -a "I:"
done
