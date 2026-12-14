#!/usr/bin/env bash
# Render one avatar creative (one at a time: 8 GB RAM), then mux the mix (loudnorm -14 LUFS two-pass) into ../FINAL/<name>.mp4
#   bash render.sh "<project folder name>" [check]      e.g.  bash render.sh "Married 1 - Shine"
# "check" = only run hyperframes check, no render.
mkdir -p D:/hf-tmp
export TMP="D:/hf-tmp" TEMP="D:/hf-tmp" TMPDIR="D:/hf-tmp"
AV="$(cd "$(dirname "$0")/.." && pwd)"   # folder of this kit, so renaming the project folder never breaks it (2026-12-10)
P="$1"
cd "$AV/projects/$P" || exit 1
if [ -z "$SKIP_CHECK" ]; then npx --yes hyperframes@0.8.152 check > analysis/check.log 2>&1; fi
echo "$P check exit $?"
tail -n 12 analysis/check.log
[ "$2" = "check" ] && exit 0
rm -f out/hq-render.mp4
npx --yes hyperframes@0.8.152 render --crf 14 --player-ready-timeout 180000 ${HF_FLAGS} --output out/hq-render.mp4 > analysis/render.log 2>&1
echo "$P render exit $?"
[ -f out/hq-render.mp4 ] || { tail -n 20 analysis/render.log; exit 1; }
WAV="out/final-mix.wav"
[ -f "$WAV" ] || WAV="out/voice-and-sfx-no-music.wav"
M=$(ffmpeg -hide_banner -nostats -i "$WAV" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
LN=$(python -c "import json,sys; j=json.loads(sys.argv[1]); print(f\"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true\")" "$M")
mkdir -p "$AV/FINAL"
ffmpeg -v error -y -i out/hq-render.mp4 -i "$WAV" -map 0:v -map 1:a -c:v copy -af "$LN" -ar 48000 -c:a aac -b:a 256k -shortest -movflags +faststart "$AV/FINAL/$P.mp4"
echo "$P -> FINAL $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$AV/FINAL/$P.mp4")"
