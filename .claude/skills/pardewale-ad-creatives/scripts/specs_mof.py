"""The four middle of funnel videos, 2026-12-29. Times are the voice's word times divided by the tempo."""
from mof import *
SIZE = (51, 897, 1068, 154)      # size box on the d_s* and d_l_* captures
LINE = (51, 1476, 1068, 154)     # lining box
TOP = {"y": 300}
SZ2, LN2 = (51, 804, 1068, 154), (51, 1383, 1068, 154)  # same boxes on the e_* (Pink Small Flower) and t_* (Triangle Geometric) captures


@lru_cache(maxsize=4)
def pic_cache(n): return pic(n).im


class Guide:
    """the store's own width guide: whole picture first, then a zoom on the eyelet column"""
    is_ai = False
    nologo = True

    def frame(self, i, k, t):
        p = pic_cache("width"); im = p.resize((W, H), Image.BICUBIC, box=(224, 0, 800, 1024)).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * .42))
        u = ease((t - .75) / .6); x0, y0, x1 = 250 * u, 392 * u, 1024 - 180 * u; w = x1 - x0
        c = p.resize((1000, 1000), Image.LANCZOS, box=(x0, y0, x1, y0 + w)); m = Image.new("L", (1000, 1000), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, 999, 999), 44, fill=255)
        im.paste(c, (40, 440 + int((1 - ease(min(1, t / .3))) * 80)), m)
        if t > 1.35:
            f = 1000 / w; a = [(302 - x0) * f + 40, (795 - y0) * f + 440, (520 - x0) * f + 40, (905 - y0) * f + 440]; g = (1 - ease((t - 1.35) / .25)) * 24
            ImageDraw.Draw(im).rounded_rectangle((a[0] - g, a[1] - g, a[2] + g, a[3] + g), 26, outline=(222, 24, 52), width=10)
        return im


def m7():
    T = 1.04; t = lambda x: round(x / T, 3); y = 45
    s = t(1.70); r = lambda x: t(x) - s; q = lambda x: t(x) - t(25.38)
    ev = dict(two=r(4.26), v0=r(6.05), w0=r(6.80), h_zoom=r(7.60), h_run=r(8.75), h_end=r(10.85), pick=r(11.30), six=r(12.72), still=r(13.86), short=r(15.18),
              w_zoom=r(17.46), w_run=r(18.60), w_end=r(20.55), one=r(20.98), end=r(22.98))
    shots = [
        (0.0, Shot(ai("b32_bare-rod", 0.3), (0.5, 0.42, 1.02, 0.5, 0.40, 1.12), True)),
        (s, Measure(ev)),
        (t(22.98), Guide()),
        (t(25.38), Flip([(0, "e_s5"), (q(25.98), "e_s6"), (q(26.35), "e_s7"), (q(26.80), "e_s8"), (q(27.10), "e_s9")], y, SZ2)),
        (t(27.94), Flip([(0, "e_s7")], y, SZ2)),
        (t(29.80), EndCard(pic("b0_2"), "Two numbers. One size.", "Choose yours today")),
    ]
    caps = [(0.05, t(1.70), "Which *size?*", {"px": 104, "y": 1330}),
            (t(23.0), t(25.38), "See the *width guide*", TOP),
            (t(25.38), t(27.94), "Sizes: *5 to 9 feet*", TOP),
            (t(27.94), t(29.80), "Wrong size *cannot be returned*", {"y": 300, "px": 50})]
    return dict(name="PW-MOF-V7-which-size-EN", voice="M7", tempo=T, end=t(31.62) + 1.1, shots=shots, captions=caps, music=("mixkit-1142-gummies", 0.0),
                whoosh=[s, t(7.6), t(12.72), t(17.46), t(22.98), t(29.80)])


def m8():
    T = 1.03; t = lambda x: round(x / T, 3)
    shots = [
        (0.0, Shot(ai("b52_sun-in-bed", 4.6), (0.5, 0.52, 1.04, 0.45, 0.56, 1.14), True)),
        (t(2.98), Shot(pic("bed"), (0.40, 0.42, 1.0, 0.36, 0.42, 1.12))),
        (t(6.25), Shot(pic("lining"), (0.38, 0.5, 1.0, 0.36, 0.56, 1.22))),
        (t(8.10), Rows(pic("green"), (0.42, 0.42, 1.0, 0.42, 0.46, 1.08), 0, True)),
        (t(11.50), Rows(pic("lining"), (0.40, 0.56, 1.0, 0.40, 0.60, 1.12), 1)),
        (t(15.78), Shot(ai("b53_dark-sleep", 4.2), (0.45, 0.62, 1.10, 0.42, 0.64, 1.18), True)),
        (t(17.26), Rows(pic("bed"), (0.42, 0.36, 1.06, 0.42, 0.40, 1.0), 2)),
        (t(19.66), Rows(pic("cloth"), (0.5, 0.5, 1.12, 0.5, 0.5, 1.0), 3)),
        (t(22.46), EndCard(pic("bed"), "Dusty Floral", "Choose your lining")),
    ]
    caps = [(0.05, t(2.98), "Thick does not mean *dark*", {"px": 82, "y": 500}),
            (t(3.04), t(6.25), "Dusty Floral, *300 GSM*", {"y": 1390, "px": 70}),
            (t(6.30), t(8.10), "Only the *lining* changes", {"y": 1390, "px": 70}),
            (t(15.80), t(17.26), "Blackout, for *sleeping*", {"px": 74, "y": 480})]
    return dict(name="PW-MOF-V8-thick-is-not-dark-EN", voice="M8", tempo=T, end=t(24.9) + 1.2, shots=shots, captions=caps, music=("mixkit-640-smooth-jazz", 6.0),
                whoosh=[t(2.98), t(8.10), t(15.78), t(19.66), t(22.46)])


def m13():
    T = 1.04; t = lambda x: round(x / T, 3); y = 45
    L = lambda a, b: t(b) - t(a)
    shots = [
        (0.0, Shot(ai("b50_opened-parcel", 0.0), (0.5, 0.46, 1.02, 0.45, 0.46, 1.12), True)),
        (t(2.88), Panel(pic("b1_2"), (0.38, 0.5, 1.0, 0.42, 0.52, 1.10), False, [(0, "1", W / 2, 470, 190, "red")])),
        (t(5.42), Web(web("d_long"), 4330, 4390, ring=(108, 4885, 1014, 168))),
        (t(9.10), Shot(pic("lamp"), (0.42, 0.45, 1.12, 0.40, 0.42, 1.0))),
        (t(11.34), Panel(ai("b51_short-curtain", 0.2), (0.5, 0.5, 1.0, 0.56, 0.56, 1.08), True, [(0, "2", 200, 420, 150, "red")])),
        (t(13.90), Shot(ai("b32_bare-rod", 3.6), (0.45, 0.5, 1.25, 0.45, 0.48, 1.32), True)),
        (t(15.30), Flip([(0, "t_s5"), (L(15.30, 16.58), "t_s6"), (L(15.30, 16.86), "t_s7"), (L(15.30, 17.12), "t_s8"), (L(15.30, 17.34), "t_s9")], y, SZ2)),
        (t(18.10), Panel(ai("b52_sun-in-bed", 0.0), (0.5, 0.52, 1.02, 0.45, 0.55, 1.12), True, [(0, "3", W / 2, 420, 150, "red")])),
        (t(20.55), Flip([(0, "t_l_none"), (L(20.55, 21.86), "t_l_semi"), (L(20.55, 22.95), "t_l_black")], y, LN2)),
        (t(23.95), Shot(pic("green"), (0.42, 0.5, 1.0, 0.42, 0.5, 1.08))),
        (t(26.20), EndCard(pic("b3_0"), "Cloth. Size. Light.", "All on one page")),
    ]
    caps = [(0.05, t(2.88), "3 *problems* when you buy curtains online", {"px": 74, "y": 1330}),
            (t(3.0), t(5.42), "You can't *touch* it", {"px": 82, "y": 1330}),
            (t(5.46), t(9.10), "Read the *GSM*", TOP),
            (t(11.40), t(13.90), "Too *short*", {"px": 100, "y": 1395}),
            (t(13.94), t(15.30), "Do not *guess*", {"px": 90, "y": 1395}),
            (t(15.34), t(18.10), "Choose *5 to 9 feet*", TOP),
            (t(18.2), t(20.55), "Still *bright*", {"px": 92, "y": 640}),
            (t(20.6), t(21.86), "Choose a *lining*", TOP), (t(21.86), t(22.95), "*Semi blackout*", TOP), (t(22.95), t(23.95), "or *Blackout*", TOP),
            (t(24.0), t(26.20), "All on *one page*", {"px": 80, "y": 420})]
    return dict(name="PW-MOF-V13-3-problems-online-EN", voice="M13", tempo=T, end=t(29.25) + 1.1, shots=shots, captions=caps,
                prices=[(t(9.2), t(11.34), ("Dusty Floral", "300 GSM", None), 1290)],
                chips=[(t(24.1), t(26.20), [("Cloth: 300 GSM", True), ("Size: 5 to 9 ft", True), ("Light: 3 choices", True)], 900)],
                music=("mixkit-371-cat-walk", 31.0), whoosh=[t(2.88), t(5.42), t(11.34), t(15.30), t(18.10), t(20.55), t(26.20)])


def m14():
    T = 1.06; t = lambda x: round(x / T, 3)
    a = t(4.30); b = t(11.80); c = t(18.78); d = t(25.96); e = t(31.24); f = t(32.95); q = lambda x: t(x) - a
    many = [(0, "b7_0", .32), (q(9.40), "b5_1", .30), (q(9.76), "b3_0", .30), (q(10.12), "b1_0", .72), (q(10.48), "b8_1", .36), (q(10.80), "b0_2", .32), (q(11.12), "green", .32), (q(11.44), "b6_0", .30)]
    shots = [
        (0.0, Full("Local market or online?", side(ai("b46_curtain-shop", 0.0), (0.66, 0.5, 1.0, 0.64, 0.5, 1.04), 1.5), side(ai("b54_phone-sofa", 0.4), (0.40, 0.5, 1.0, 0.42, 0.5, 1.04)))),
        (a, Full("1. Colour", side(ai("b56_curtain-shop-2", 0.0), (0.62, 0.5, 1.0, 0.60, 0.5, 1.05)), cycle(many), (t(6.5) - a, "Perfect\ncolour?"), (t(9.9) - a, "Many colours\nand prints"), t(8.32) - a)),
        (b, Full("2. Price", bills([(t(12.9) - b, "Cloth"), (t(14.9) - b, "+ Stitching")], INK, ai("b46_curtain-shop", 0.0), (0.4, 0.5, 1.05, 0.4, 0.5, 1.1)), bills([(t(16.45) - b, "1 price")], RED, pic("b8_1"), (0.36, 0.5, 1.0, 0.36, 0.5, 1.05)),
                 (t(15.0) - b, "Price can\ngo up"), (t(17.3) - b, "Stitching\nincluded"), t(15.95) - b)),
        (c, Full("3. Material", side(ai("b48_hands-fabric", 0.0), (0.50, 0.5, 1.0, 0.50, 0.5, 1.05), 1.25), side(pic("b3_3"), (0.42, 0.5, 1.0, 0.50, 0.5, 1.22)), (t(20.7) - c, "Check before\nyou pay"), (t(23.6) - c, "Better material\nin this price"), t(22.85) - c, 700)),
        (d, Shot(pic("b3_0"), (0.27, 0.36, 1.30, 0.27, 0.33, 1.42))),
        (e, Full("Same budget?", side(ai("b49_heavy-bag", 0.6), (0.55, 0.5, 1.0, 0.55, 0.5, 1.05)), side(ai("b55_parcel-door", 0.6), (0.62, 0.5, 1.0, 0.64, 0.5, 1.05)))),
        (f, EndCard(pic("b3_0"), "Compare.", "Then order at Pardewale")),
    ]
    caps = [(t(2.16), a, "See this *before you buy*", {"px": 72, "y": 1420}), (t(26.05), t(27.5), "*Triangle Geometric*", {"px": 72, "y": 1390})]
    prices = [(t(27.5), e, ("1 curtain, 4 ft x 5 ft, no lining", "₹629", None), 1290)]
    return dict(name="PW-MOF-V14-local-market-or-online-EN", voice="M14b", tempo=T, end=t(35.4) + 1.1, shots=shots, captions=caps, prices=prices, music=("mixkit-729-pop-track-03", 5.0),
                whoosh=[a, b, c, d, e, f])


SPECS = {"m7": m7, "m8": m8, "m13": m13, "m14": m14}
