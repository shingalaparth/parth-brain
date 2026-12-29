S=$(ls ../vidssave*.mp3)
A="afade=t=in:d=0.03,afade=t=out:st=19.6:d=1.36"
M=$(ffmpeg -hide_banner -ss 9.82 -t 20.967 -i "$S" -af "$A,loudnorm=I=-14:TP=-1:LRA=20:print_format=json" -f null - 2>&1 | sed -n '/{/,/}/p')
g(){ echo "$M" | grep "\"$1\"" | grep -o '[-0-9.]*"$\|[-0-9.]*",$' | tr -d '",'; }
ffmpeg -v error -y -ss 9.82 -t 20.967 -i "$S" -af "$A,loudnorm=I=-14:TP=-1:LRA=20:linear=true:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh),aresample=48000" song_cut.wav; ls -la song_cut.wav
