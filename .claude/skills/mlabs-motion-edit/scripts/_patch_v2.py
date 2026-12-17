s = open("r3_build.py", encoding="utf-8").read()

# ---- captions: hook shifted by the 0.5 s cut, voiceover times through the pause map
s = s.replace('hook = [(0.85, 2.40, "Ye hai mera Business Brain."), (2.55, 3.95, "Aaj main aapko batane wala hoon,"), (3.95, 5.3, "ye kya kar sakta hai.")]',
              'hook = [(0.85 - HOOK_CUT, 2.40 - HOOK_CUT, "Ye hai mera Business Brain."), (2.55 - HOOK_CUT, 3.95 - HOOK_CUT, "Aaj main aapko batane wala hoon,"), (3.95 - HOOK_CUT, 5.3 - HOOK_CUT, "ye kya kar sakta hai.")]')
s = s.replace("tot = sum(len(c) for c in chunks); t0 = VO0 + a", "tot = sum(len(c) for c in chunks); t0 = VO0 + mapv(a)")
s = s.replace("d = (b - a) * len(c) / tot;", "d = (mapv(b) - mapv(a)) * len(c) / tot;")

# ---- Stream: gentle push-in on the screen recording
a0 = s.index("class Stream:"); a1 = s.index("class Freeze:")
stream_new = '''class Stream:
    """screen-recording time-lapse segment: source window (src0,src1) shown over reel time T0..T1"""
    def __init__(self, T0, T1, src0, src1, crop, label, pw=None, hl=(), blur_until=None, zoom=(1.0, 1.045)):
        self.T0, self.T1, self.src0, self.src1, self.crop, self.label, self.hl, self.blur_until, self.zoom = T0, T1, src0, src1, crop, label, hl, blur_until, zoom
        self.pw = pw or (1000 if label == "dual" else SINGLE_PW)
        self.rd = None; self.cw, self.ch = crop[2] - crop[0], crop[3] - crop[1]
    def src_t(self, T): return self.src0 + (T - self.T0) / (self.T1 - self.T0) * (self.src1 - self.src0)
    def frame(self, T, rand=False):
        T = min(max(T, self.T0), self.T1 - 1 / FPS)
        if rand:
            img = still(SCREEN, self.src_t(T), f"crop={self.cw}:{self.ch}:{self.crop[0]}:{self.crop[1]}")
        else:
            if self.rd is None:
                k = (self.src1 - self.src0) / (self.T1 - self.T0)
                self.rd = FF(SCREEN, self.src0, self.src1 - self.src0 + 0.1, f"crop={self.cw}:{self.ch}:{self.crop[0]}:{self.crop[1]},setpts=PTS/{k:.5f},fps={FPS}", self.cw, self.ch)
            img = self.rd.get(int(round((T - self.T0) * FPS)))
        img = img.copy(); st = self.src_t(T)
        if self.blur_until and st < self.blur_until:
            blur_boxes(img, [(PICKER[0] - self.crop[0], PICKER[1] - self.crop[1], PICKER[2] - self.crop[0], PICKER[3] - self.crop[1])])
        u = min(max((T - self.T0) / (self.T1 - self.T0), 0), 1); e = u * u * (3 - 2 * u)
        z = self.zoom[0] + (self.zoom[1] - self.zoom[0]) * e
        wx, wy = self.cw / z, self.ch / z; x0, y0 = (self.cw - wx) / 2, (self.ch - wy) / 2
        v, sc, off = view_of(img, (x0, y0, x0 + wx, y0 + wy), self.pw)
        for (a, b, box) in self.hl:
            s_ = max(0.0, min(1.0, (T - self.T0 - a) / 0.15, (b - (T - self.T0)) / 0.15))
            draw_hl(v, (box[0] - self.crop[0], box[1] - self.crop[1], box[2] - self.crop[0], box[3] - self.crop[1]), sc, off, s_)
        return v

'''
s = s[:a0] + stream_new + s[a1:]
s = s.replace("zoom=(1.0, 1.06), focus=(0.5, 0.5), pw=1000):", "zoom=(1.0, 1.06), focus=(0.5, 0.5), pw=None):")
s = s.replace("self.T0, self.T1, self.label, self.hl, self.zoom, self.focus, self.pw, self.crop = T0, T1, label, hl, zoom, focus, pw, crop",
              "self.T0, self.T1, self.label, self.hl, self.zoom, self.focus, self.pw, self.crop = T0, T1, label, hl, zoom, focus, (pw or SINGLE_PW), crop")
s = s.replace('(1040, 320, 1900, 692), "brain", blur=BL233', '(1040, 320, 1900, 692), "brain", blur=BL233')

# ---- replace the Reel class and main with the v2 versions
r0 = s.index("class Reel:")
new_tail = open("_tail_v2.py", encoding="utf-8").read()
s = s[:r0] + new_tail
open("r3_build.py", "w", encoding="utf-8").write(s)
print("patched")
