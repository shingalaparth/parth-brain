"""R4 v2 picture: same reels as build.py with natural-speed openings, the brain clip on the first "Brain",
and new openings for reels 3 and 4. Writes out2/<r>/hf"""
import os, sys
V2 = os.path.dirname(os.path.abspath(__file__))
SP = os.path.dirname(V2)
s = open(os.path.join(SP, "build.py"), encoding="utf-8").read()

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:70], s.count(a)); s = s.replace(a, b)

def cut(start, end_marker, new):
    """replace the text from `start` up to (not including) `end_marker`"""
    global s
    i = s.index(start); j = s.index(end_marker, i)
    s = s[:i] + new + s[j:]

rep('SP = os.path.dirname(os.path.abspath(__file__))', f"SP = r'{SP}'")
rep('HOOK_END = {1: 3.45, 2: 3.60, 3: 3.45, 4: 3.78}', 'HOOK_END = {1: 3.15, 2: 2.61, 3: 3.50, 4: 4.09}')
s = s.replace('f"{SP}/out/{r}', 'f"{SP}/out2/{r}')
rep('shutil.copy(f"{SITE}/public/video/queen-brand-brain.mp4", f"{hf}/public/video/queen.mp4")',
    'shutil.copy(f"{SITE}/public/video/queen-brand-brain.mp4", f"{hf}/public/video/queen.mp4")\n    shutil.copy(f"{SP}/out2/{r}/brain.mp4", f"{hf}/public/video/brain.mp4")')
rep('def endcard(t, dur, extra=""):', '''def brainvid(a, b):
    return vid("brain", "public/video/brain.mp4", a, b - a, FULL, 5 if False else 4)

def plate(y, small, big, t):
    """white plate title, readable over the brain clip"""
    inner = (f'<div style="display:inline-block;background:rgba(255,255,255,.96);border-radius:34px;padding:24px 46px 30px;box-shadow:0 20px 50px rgba(0,0,0,.18)">'
             f'<div style="font-weight:600;font-size:52px;letter-spacing:-.03em">{small}</div><div style="font-weight:800;font-size:76px;letter-spacing:-.035em;line-height:1.05">{big}</div></div>')
    return box(40, y, 1000, None, "ctr", inner, "", t, "pop")

def endcard(t, dur, extra=""):''')

# ---- reel 1: brain clip on "one AI Business Brain"
cut('    t = hk; e = s("teams")\n', '    t = s("teams"); e = s("store")\n',
    '''    t = hk; e = s("teams")
    S.append(scene(t, e, plate(262, "you only need one", "<b>AI Business Brain</b>", t + 0.05), bg=False, cls="clear", cam=False))
''')
rep('video = vid("hook", "public/video/hook.mp4", 0, hk, FULL)\n    return video, S, caps\n\n# ------------------------------------------------------------------ reel 2',
    'video = vid("hook", "public/video/hook.mp4", 0, hk, FULL) + brainvid(hk, s("teams"))\n    return video, S, caps\n\n# ------------------------------------------------------------------ reel 2')

# ---- reel 2: brain clip on "AI Business Brain"
cut('    t = s("brain"); e = s("connect")\n', '    t = s("connect"); e = s("cta")\n',
    '''    t = s("brain"); e = s("connect")
    inner = plate(262, "That's why:", "<b>AI BUSINESS BRAIN</b>", W_("AI", "brain"))
    inner += pill(140, 1250, "does the automations", W_("automations", "brain"), 52, INK, Y, w=800)
    S.append(scene(t, e, inner, bg=False, cls="clear", cam=False))
''')
rep('video += vid("flow", "public/video/queen.mp4", s("connect") + 0.1,',
    'video += brainvid(s("brain"), s("connect"))\n    video += vid("flow", "public/video/queen.mp4", s("connect") + 0.1,')

# ---- reel 3: new opening, brain clip on "one central AI Business Brain"
cut('    serif = "font-family:Serif,Georgia,serif;letter-spacing:-.01em;"\n', '    t = s("uses"); e = s("three")\n',
    '''    serif = "font-family:Serif,Georgia,serif;letter-spacing:-.01em;"
    scrim = box(0, 960, 1080, 960, "", "", "background:linear-gradient(transparent,rgba(10,10,10,.78) 45%,rgba(10,10,10,.86));")
    over = (scrim + pill(290, 262, "3 problems", 0, 46, Y, INK, w=500)
            + txt(1185, "Most D2C owners", 82, 0, 800, "#fff", cls="shadowtxt")
            + txt(1290, "DON'T REALIZE", 112, W_("don't", "hook"), 800, Y, anim="big", cls="shadowtxt")
            + txt(1435, "one brain can run it all", 56, W_("build", "hook"), 700, "#fff", cls="shadowtxt"))
    S.append(scene(0, hk, over, bg=False, cls="clear", cam=False))
    t = hk; e = s("uses")
    inner = plate(262, "One central", "<b>AI Business Brain</b>", t + 0.05)
    chips = [("Meta Ads", "Meta", 90, 1150), ("Creatives", "creatives", 405, 1150), ("SEO", "SEO", 740, 1150), ("Social media", "social", 150, 1250), ("and many more", "many", 560, 1250)]
    for text_, key, x, y in chips:
        inner += box(x, y, 300 if key not in ("social", "many") else 380, None, "ctr", f'<span class="pill" style="font-size:42px;background:{INK};color:{Y}">{text_}</span>', "", W_(key, "use"), "pop")
    S.append(scene(t, e, inner, bg=False, cls="clear", cam=False))
''')
cut('    caps = captions(W, maxw=3, cls="serif", y=1400, only={"hook"})', '    return video, S, caps\n\n# ------------------------------------------------------------------ reel 4',
    '''    caps = captions([w for w in W if w["beat"] not in ("hook", "cta", "use", "p3b", "three") and w["s"] >= hk - 0.05], y=1410)
    video = vid("hook", "public/video/hook.mp4", 0, hk, FULL) + brainvid(hk, s("uses"))
''')

# ---- reel 4: new full-screen opening, brain clip on "one AI Brain"
cut('    top = box(0, 0, 1080, 800, "", "", "background:#fbfaf6;")', '    names = [("research", "Research")',
    '''    scrim = box(0, 960, 1080, 960, "", "", "background:linear-gradient(transparent,rgba(10,10,10,.78) 45%,rgba(10,10,10,.86));")
    top = (scrim + txt(1160, "Give me", 86, 0, 800, "#fff", cls="shadowtxt")
           + txt(1255, "30 MINUTES", 156, 0, 800, Y, cls="shadowtxt")
           + txt(1432, "I'll show you how to automate", 54, W_("show", "hook"), 700, "#fff", cls="shadowtxt")
           + txt(1500, "YOUR ENTIRE BUSINESS", 66, W_("entire", "hook"), 800, "#fff", anim="big", cls="shadowtxt"))
    S.append(scene(0, hk, top, bg=False, cls="clear", cam=False))
''')
rep('S.append(scene(t, e, inner, 7))\n    def hexcell', 'S.append(scene(t, e, inner, 7))\n    S[-1] = scene(t, e, plate(262, "Everything runs from", "<b>one AI Brain</b>", W_("controlled", "brain")), bg=False, cls="clear", cam=False)\n    def hexcell')
cut('    seam = captions(W, maxw=3, maxc=18, cls="seam", y=800, only={"hook"})', '    return video, S, caps\n\nREELS = {',
    '''    caps = captions([w for w in W if w["beat"] not in ("hook",)])
    video = vid("hook", "public/video/hook.mp4", 0, hk, FULL) + brainvid(s("brain"), s("only"))
''')

exec(compile(s, "build_v2", "exec"), {"__name__": "__main__", "__file__": os.path.join(SP, "build.py")})
