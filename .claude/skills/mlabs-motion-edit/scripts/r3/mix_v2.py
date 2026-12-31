import json, re, subprocess, wave
import numpy as np
W = r"D:\Exported video from capcut\1 Mehul_labs\Ai edits\2 MLabs\Content reels\R3\work"
MUSIC = r"D:\Downloads\vidssave.com Timeless (Instrumental) 256kbps.webm"
SR = 48000; VO0 = 4.9; HOOK_CUT = 0.5; MSTART = 19.5
M = json.load(open(W + r"\voice\vo2_map.json"))
def mapv(v):
    rem = 0.0
    for a, d in M["cuts"]:
        if v >= a + d: rem += d
        elif v > a: rem += v - a
    return (v - rem) / M["tempo"] - M["lead"]
TOTAL = VO0 + mapv(51.2); print("total", round(TOTAL, 2))
def rd(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    return a.reshape(-1, w.getnchannels()).mean(1)
def wr(p, a):
    w = wave.open(p, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
hk = rd(W + r"\voice\hook_fit.wav")[int(HOOK_CUT * SR):]; vo = rd(W + r"\voice\vo2.wav")
out = np.zeros((int(TOTAL * SR), 2), np.float32)
out[:len(hk), 0] += hk; out[:len(hk), 1] += hk
i = int(VO0 * SR); n = min(len(vo), len(out) - i); out[i:i + n, 0] += vo[:n]; out[i:i + n, 1] += vo[:n]
wr(W + r"\voice_only.wav", out)
# music level: measure the window we use, then set the bed about 27 dB below full scale (RMS)
m = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-ss", str(MSTART), "-t", str(TOTAL), "-i", MUSIC, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
mean = float(re.search(r"mean_volume: (-?[\d.]+) dB", m).group(1)); gain = -22.0 - mean; print("music mean", mean, "-> gain", round(gain, 1), "dB")
fo = 1.8
flt = (f"[1:a]atrim=start={MSTART}:duration={TOTAL + 0.5},asetpts=PTS-STARTPTS,volume={gain:.2f}dB,afade=t=in:st=0:d=0.5,afade=t=out:st={TOTAL - fo:.2f}:d={fo},aresample=48000,aformat=channel_layouts=stereo[mu];"
       f"[0:a]asplit=2[v1][v2];[mu][v2]sidechaincompress=threshold=0.02:ratio=4:attack=12:release=380:makeup=1[md];[v1][md]amix=inputs=2:normalize=0:duration=first[mx]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", W + r"\voice_only.wav", "-i", MUSIC, "-filter_complex", flt, "-map", "[mx]", "-ar", str(SR), "-ac", "2", W + r"\mix2_raw.wav"], check=True)
mj = subprocess.run(["ffmpeg", "-v", "info", "-i", W + r"\mix2_raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
j = json.loads(re.findall(r"\{[^{}]*\}", mj)[-1]); print("measured", j["input_i"], j["input_tp"])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", W + r"\mix2_raw.wav", "-af", f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true", "-ar", str(SR), W + r"\audio2.wav"], check=True)
print("audio2 ready")
