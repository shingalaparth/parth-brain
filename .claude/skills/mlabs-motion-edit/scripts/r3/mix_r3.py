import json, re, subprocess, wave
import numpy as np
W = r"D:\Exported video from capcut\1 Mehul_labs\Ai edits\2 MLabs\Content reels\R3\work"
SR = 48000; TOTAL = 56.7; VO0 = 5.5
def rd(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    return a.reshape(-1, w.getnchannels()).mean(1)
def wr(p, a):
    w = wave.open(p, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
out = np.zeros((int(TOTAL * SR), 2), np.float32)
hk = rd(W + r"\voice\hook_fit.wav"); vo = rd(W + r"\voice\vo_clean.wav")
out[:len(hk), 0] += hk; out[:len(hk), 1] += hk
i = int(VO0 * SR); n = min(len(vo), len(out) - i); out[i:i + n, 0] += vo[:n]; out[i:i + n, 1] += vo[:n]
fo = int(0.5 * SR); out[-fo:] *= np.linspace(1, 0, fo)[:, None]
out *= min(1.0, 0.98 / np.abs(out).max())
raw = W + r"\mix_raw.wav"; wr(raw, out)
m = subprocess.run(["ffmpeg", "-v", "info", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
j = json.loads(re.findall(r"\{[^{}]*\}", m)[-1]); print("measured", j["input_i"], j["input_tp"])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true", "-ar", str(SR), W + r"\audio.wav"], check=True)
print("audio ready", len(out) / SR, "s")
