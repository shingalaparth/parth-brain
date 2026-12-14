#!/usr/bin/env bash
# bash render_v2_folder.sh "<folder inside FINAL>" "<project>" ["<project>" ...]
# renders each project and writes two files into FINAL/<folder>: full mix, and the same picture with voice + sound effects but NO music (for adding own audio)
HERE="$(cd "$(dirname "$0")" && pwd)"; AV="$(dirname "$HERE")"; OUT="$AV/FINAL/$1"; shift; mkdir -p "$OUT" D:/hf-tmp
export TMP=D:/hf-tmp TEMP=D:/hf-tmp TMPDIR=D:/hf-tmp
for P in "$@"; do
  cd "$AV/projects/$P" || exit 1
  if [ -z "$MUX_ONLY" ]; then
    npx --yes hyperframes@0.8.152 check > analysis/check.log 2>&1; echo "$P check exit $?"; grep -E "issues|errors" analysis/check.log
    rm -f out/hq-render.mp4
    npx --yes hyperframes@0.8.152 render --crf 14 --player-ready-timeout 180000 --no-low-memory-mode --workers 2 --output out/hq-render.mp4 > analysis/render.log 2>&1; echo "$P render exit $?"
  fi
  [ -f out/hq-render.mp4 ] || { tail -20 analysis/render.log; exit 1; }
  for K in "final-mix.wav|" "voice-and-sfx-no-music.wav| - NO MUSIC"; do
    W="out/${K%|*}"; T="${K#*|}"
    M=$(ffmpeg -hide_banner -nostats -i "$W" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
    LN=$(python -c "import json,sys; j=json.loads(sys.argv[1]); print(f\"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true\")" "$M")
    ffmpeg -v error -y -i out/hq-render.mp4 -i "$W" -map 0:v -map 1:a -c:v copy -af "$LN" -ar 48000 -c:a aac -b:a 256k -shortest -movflags +faststart "$OUT/$P$T.mp4"
    echo "-> $P$T $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$OUT/$P$T.mp4")"
  done
done
echo ALL DONE
