"""R4: pick the voice take, shorten long pauses, speed slightly, and time every script word.
Writes out/<r>/vo.wav (48 kHz mono, dry) and out/<r>/timing.json"""
import json, re, subprocess, os, sys
import numpy as np

SP = os.path.dirname(os.path.abspath(__file__))
SR = 48000
TAKE = {1: ("1a", "hi", 1.05), 2: ("2b", "words", 1.05), 3: ("3b", "words", 1.08), 4: ("4b", "words", 1.10)}

BEATS = {
1: [("hook", "In 2027, if you are a D2C brand owner,"), ("one", "then you only need one AI Business Brain"),
    ("teams", "connecting your Social Media, Meta Ads, SEO, and Creative teams."),
    ("store", "Is Brain mein aapke brand ke offers, guidelines, customer insights aur business ki saari important information stored hogi,"),
    ("update", "and time to time update bhee hoti rahti hai."), ("seo", "SEO agent blogs likhega,"),
    ("creative", "Creative agent content ideas research karega,"), ("social", "Social Media agent posts plan karega"),
    ("ads", "aur Ads agent campaign drafts banayega."), ("same", "Aur sabhi agents ek hi Business Brain se information lekar kaam karenge."),
    ("any", "Matlab, ab farak nahi padta ki aap Claude use karte ho ya fir ChatGPT,"), ("know", "sabhi AI ko already sab kuch pata hoga."),
    ("cta", "For more info, visit MlabsGrowth and book your 30-minute free call.")],
2: [("hook", "Do you know how much money your D2C brand is losing,"), ("web", "because your website,"), ("mkt", "marketing"),
    ("ops", "and order operations"), ("auto", "aren't working with AI automations?"), ("see", "See, getting orders is one thing,"),
    ("behind", "but managing everything behind those orders is another."), ("ads", "Your ad creatives are created."),
    ("meta", "Meta is starting to run"), ("visit", "and website gets visitors,"), ("convert", "but are they converting into customers,"),
    ("save", "or where this all things save and working without you?"),
    ("brain", "That's why here is the AI Business Brain to come and do all the automations."),
    ("connect", "It's connecting all the things in one brain and working together simultaneously."),
    ("cta", "Now if you want to build this type of AI automation and the business brand, you have to visit the MlabsGrowth and book your free 30-minute call.")],
3: [("hook", "Most D2C brand owners don't realize that businesses can build"), ("brain", "one central AI Business Brain"),
    ("use", "and use it across Meta ads, creatives, SEO, social media and many more."),
    ("uses", "Most businesses use AI,"), ("know", "but AI doesn't know how your business actually works."),
    ("three", "So here is the 3 things."), ("p1", "First, repeating your business context."),
    ("p1b", "Every new AI chat or team member needs the same explanation."), ("p2", "Second, generic AI responses."),
    ("p2b", "AI gives better-contextualized answers when it has access to your actual business information and rules."),
    ("p3", "Third, owner dependency."), ("p3b", "Your team keeps asking you about offers, policies and small decisions."),
    ("p3c", "A shared Business Brain gives them one place to find approved information."),
    ("cta", "If you want to automate your business, then visit mlabsgrowth.com to book your free 30-minute call.")],
4: [("hook", "Give me 30 minutes, and I will show you how to automate your entire business."),
    ("research", "This is my Research Agent."), ("research2", "It identifies what's trending, what's working in the market, and what my competitors are doing."),
    ("strategy", "Now, all this research goes directly to my Strategy Agent,"), ("strategy2", "which turns these insights into an actionable marketing strategy."),
    ("creative", "Based on that strategy, my Creative Agent"), ("creative2", "generates creative ideas, hooks, scripts and detailed reports for my upcoming ads."),
    ("seo", "Meanwhile, my SEO Agent"), ("seo2", "identifies trending topics and writes SEO-optimized blogs with a proper structure."),
    ("meta", "And then comes my Meta Agent."), ("meta2", "From analysing ad performance and identifying winning creatives to actually launching ads, it handles everything."),
    ("talk", "But the most interesting part?"), ("talk2", "All these agents communicate with each other, share information, and work towards the same business goals."),
    ("brain", "And everything is controlled by this one AI Brain."), ("only", "What you just saw was only the digital marketing part."),
    ("imagine", "Imagine what this AI Brain could do for your entire business.")],
}

DEV = dict(zip("अआइईउऊएऐओऔऋ", "a aa i ii u uu e ai o au ri".split()))
CON = dict(zip("कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसह",
               "k kh g gh n ch chh j jh n t th d dh n t th d dh n p ph b bh m y r l v sh sh s h".split()))
MAT = {"ा": "a", "ि": "i", "ी": "i", "ु": "u", "ू": "u", "े": "e", "ै": "ai", "ो": "o", "ौ": "au", "ृ": "ri", "ॉ": "o", "ॅ": "e", "ं": "n", "ँ": "n", "ः": "h"}

def roman(s):
    out = []
    for i, ch in enumerate(s):
        if ch in CON:
            out.append(CON[ch])
            nxt = s[i + 1] if i + 1 < len(s) else ""
            if nxt not in MAT and nxt != "्" and nxt and ("ऀ" <= nxt <= "ॿ"):
                out.append("a")
        elif ch in DEV:
            out.append(DEV[ch])
        elif ch in MAT:
            out.append(MAT[ch])
        elif "ऀ" <= ch <= "ॿ":
            pass
        else:
            out.append(ch)
    return "".join(out)

def norm(w):
    w = roman(w).lower()
    w = w.replace("2027", "twentytwentyseven").replace("d2c", "dtwoc").replace("30", "thirty")
    if w.strip(".,") == "3":
        w = "three"
    return re.sub(r"[^a-z]", "", w)

def align(a, b):
    """char-level global alignment, returns for each index of a the matched index of b (or -1)"""
    n, m = len(a), len(b)
    S = np.zeros((n + 1, m + 1), np.float32)
    S[:, 0] = -np.arange(n + 1); S[0, :] = -np.arange(m + 1)
    bb = np.frombuffer(b.encode(), np.uint8)
    for i in range(1, n + 1):
        diag = S[i - 1, :-1] + np.where(bb == ord(a[i - 1]), 2.0, -1.0)
        up = S[i - 1, 1:] - 1.0
        best = np.maximum(diag, up)
        row = S[i]
        for j in range(1, m + 1):
            row[j] = max(best[j - 1], row[j - 1] - 1.0)
    res = [-1] * n
    i, j = n, m
    while i > 0 and j > 0:
        sc = 2.0 if a[i - 1] == b[j - 1] else -1.0
        if S[i, j] == S[i - 1, j - 1] + sc:
            if sc > 0:
                res[i - 1] = j - 1
            i -= 1; j -= 1
        elif S[i, j] == S[i - 1, j] - 1.0:
            i -= 1
        else:
            j -= 1
    return res

def load(path, af=None):
    cmd = ["ffmpeg", "-v", "error", "-i", path] + (["-af", af] if af else []) + ["-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()

def save(path, a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s16le", path],
                   input=a.astype(np.float32).tobytes(), check=True)

def tighten(a, keep=0.17, minlen=0.27, thr=-43.0):
    """cut the middle of pauses; returns audio and a time map old->new (piecewise)"""
    h = int(SR * 0.01)
    n = len(a) // h
    db = 10 * np.log10(np.mean(a[:n * h].reshape(n, h) ** 2, axis=1) + 1e-12)
    peak = np.percentile(db, 95)
    quiet = db < max(thr, peak - 30)
    cuts, i = [], 0
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]:
                j += 1
            length = (j - i) * 0.01
            if i == 0 and length > 0.03:
                cuts.append((0.0, j * 0.01 - 0.02))
            elif j == n:
                cuts.append((i * 0.01 + 0.15, n * 0.01))
            elif length > minlen:
                extra = length - keep
                c = i * 0.01 + keep * 0.55
                cuts.append((c, c + extra))
            i = j
        else:
            i += 1
    pieces, last, fade = [], 0.0, int(SR * 0.006)
    for s, e in cuts:
        pieces.append((last, s)); last = e
    pieces.append((last, len(a) / SR))
    out, tmap, t = [], [], 0.0
    for s, e in pieces:
        x = a[int(s * SR):int(e * SR)].copy()
        if len(x) > 2 * fade:
            x[:fade] *= np.linspace(0, 1, fade); x[-fade:] *= np.linspace(1, 0, fade)
        out.append(x); tmap.append((s, e, t)); t += len(x) / SR
    removed = max([float(np.abs(a[int(s * SR):int(e * SR)]).max()) for s, e in cuts if e > s] or [0])
    return np.concatenate(out), tmap, 20 * np.log10(removed + 1e-9)

def remap(t, tmap):
    for s, e, ns in tmap:
        if t < s:
            return ns
        if t <= e:
            return ns + (t - s)
    s, e, ns = tmap[-1]
    return ns + (e - s)

for r in [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4]:
    take, kind, tempo = TAKE[r]
    wj = json.load(open(f"{SP}/vo/{take}.{'hi' if kind == 'hi' else 'words'}.json", encoding="utf-8"))
    words = wj["words"]
    # display words
    disp = []
    for beat, text in BEATS[r]:
        for w in text.split():
            disp.append({"t": w, "beat": beat})
    A = "".join(norm(d["t"]) for d in disp)
    spans, k = [], 0
    for d in disp:
        L = len(norm(d["t"])); spans.append((k, k + L)); k += L
    B, owner = "", []
    for wi, w in enumerate(words):
        x = norm(w[2]); B += x; owner += [(wi, c, len(x)) for c in range(len(x))]
    res = align(A, B)

    def tchar(j, end=False):
        wi, c, L = owner[j]
        s, e = words[wi][0], words[wi][1]
        return s + (e - s) * ((c + (1 if end else 0)) / max(L, 1))

    matched = 0
    for d, (s, e) in zip(disp, spans):
        hit = [res[i] for i in range(s, e) if res[i] >= 0]
        if len(hit) >= max(1, (e - s) * 0.34):
            d["s"], d["e"] = tchar(hit[0]), tchar(hit[-1], True); matched += 1
    # fill gaps by interpolation
    for i, d in enumerate(disp):
        if "s" not in d:
            j = i
            while j < len(disp) and "s" not in disp[j]:
                j += 1
            a0 = disp[i - 1]["e"] if i else 0.0
            a1 = disp[j]["s"] if j < len(disp) else wj["dur"]
            tot = sum(len(norm(x["t"])) + 1 for x in disp[i:j]); c = a0
            for x in disp[i:j]:
                step = (a1 - a0) * (len(norm(x["t"])) + 1) / tot
                x["s"], x["e"] = c, c + step; c += step
    # audio
    raw = load(f"{SP}/vo/{take}.mp3")
    tight, tmap, loud_removed = tighten(raw)
    os.makedirs(f"{SP}/out/{r}", exist_ok=True)
    save(f"{SP}/out/{r}/tight.wav", tight)
    final = load(f"{SP}/out/{r}/tight.wav", f"atempo={tempo},highpass=f=70,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=1:g=1.5,acompressor=threshold=-18dB:ratio=2:attack=8:release=120:makeup=1.5")
    LEAD = 0.06
    final = np.concatenate([np.zeros(int(SR * LEAD), np.float32), final])
    save(f"{SP}/out/{r}/vo.wav", final)
    for d in disp:
        d["s"] = round(remap(d["s"], tmap) / tempo + LEAD, 3)
        d["e"] = round(remap(d["e"], tmap) / tempo + LEAD, 3)
    for i in range(1, len(disp)):
        disp[i]["s"] = max(disp[i]["s"], disp[i - 1]["s"] + 0.02)
        disp[i]["e"] = max(disp[i]["e"], disp[i]["s"] + 0.05)
    beats = {}
    for d in disp:
        b = beats.setdefault(d["beat"], [d["s"], d["e"]]); b[1] = d["e"]
    dur = len(final) / SR
    json.dump({"dur": round(dur, 3), "words": disp, "beats": beats}, open(f"{SP}/out/{r}/timing.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(f"reel {r}: take {take} voice {dur:.2f}s, words matched {matched}/{len(disp)}, loudest removed {loud_removed:.0f} dB")
    print("   " + " | ".join(f"{k} {v[0]:.2f}" for k, v in beats.items()))
