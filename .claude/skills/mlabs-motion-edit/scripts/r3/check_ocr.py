import json, re, subprocess, sys, glob, os
SP = r"C:\Users\parth\AppData\Local\Temp\claude\s\511911362224\scratchpad\r3"
VID = sys.argv[1]; FPSS = sys.argv[2] if len(sys.argv) > 2 else "4"
d = SP + r"\chk"; os.makedirs(d, exist_ok=True)
for f in glob.glob(d + r"\*"): os.remove(f)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", VID, "-vf", f"fps={FPSS}", "-q:v", "2", d + r"\c_%04d.jpg"], check=True)
fs = sorted(glob.glob(d + r"\c_*.jpg")); open(SP + r"\chk_list.txt", "w").write("\n".join(fs))
subprocess.run(["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", SP + r"\ocr.ps1", "-ListFile", SP + r"\chk_list.txt", "-Out", SP + r"\chk_ocr.jsonl"], check=True)
def val(x): return x["value"] if isinstance(x, dict) and "value" in x else x
OK = {"2026", "2027", "GPT-6.2", "6.2", "5.5", "9:16"}
bad = []; nframes = 0
for line in open(SP + r"\chk_ocr.jsonl", encoding="utf-8"):
    j = json.loads(line); img = str(val(j["img"])); idx = int(re.search(r"c_(\d+)", img).group(1)); t = (idx - 1) / float(FPSS)
    nframes += 1
    for w in val(j.get("words", [])):
        tk = w["t"]
        if tk in OK or any(o in tk for o in ("2026", "GPT-6.2")): continue
        flag = re.search(r"[₹$%]|\bRs\b", tk) or re.search(r"\d\.\d", tk) or re.search(r"\d{3,}", tk.replace(",", "")) or (re.search(r"[0-9a-f]{7,}", tk) and re.search(r"\d", tk))
        if flag: bad.append((round(t, 2), tk, int(w["x"]), int(w["y"])))
print("frames checked:", nframes, "| flagged tokens:", len(bad))
for b in bad: print("  ", b)
