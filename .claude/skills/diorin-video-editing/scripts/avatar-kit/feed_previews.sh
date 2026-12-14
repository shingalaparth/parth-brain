#!/usr/bin/env bash
# What Meta Feed shows of a 9:16 video: the middle 1:1 square (y 420-1500) and the middle 4:5 (y 285-1635).
# usage: bash feed_previews.sh "<FINAL mp4>"  -> FINAL/_feed-previews/<name> - 1x1.mp4 and - 4x5.mp4 (preview quality, not for upload)
IN="$1"; AV="$(cd "$(dirname "$0")/.." && pwd)"; OUT="$AV/FINAL/_feed-previews"; mkdir -p "$OUT"
N="$(basename "$IN" .mp4)"
ffmpeg -v error -y -i "$IN" -vf "crop=1080:1080:0:420" -c:v libx264 -crf 20 -preset veryfast -c:a copy "$OUT/$N - 1x1.mp4"
ffmpeg -v error -y -i "$IN" -vf "crop=1080:1350:0:285" -c:v libx264 -crf 20 -preset veryfast -c:a copy "$OUT/$N - 4x5.mp4"
echo "previews: $OUT/$N - 1x1.mp4 , 4x5.mp4"
