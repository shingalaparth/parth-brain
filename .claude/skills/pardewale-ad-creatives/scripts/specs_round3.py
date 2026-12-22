"""Round 3: one A2 video, Parth's "direct from the manufacturer" script, 2026-12-19.
Times are voice times divided by the tempo."""
from engine import *

REF = os.path.join(JOB, "2 References", "pdf photos")
WA12_FULL = "IMG-20261218-WA0015"  # full-height closed curtain, vertical
HOOK = {"px": 80, "y": 1330}
TOP = {"y": 290}
HIGH = {"y": 430}  # top captions on AI and photo shots: below the tag and logo
SIZE = (51, 1210, 1068, 150)  # size box on the price-free capture
TEMPO = 1.06


class AIStack(Stack):
    is_ai = True  # one panel is AI: keep the tag


def pdf(n):
    return Still(os.path.join(REF, f"pdf{n:02d}.jpg"))


def t(x):
    return round(x / TEMPO, 3)


def a2_3():
    cap = [
        (0.0, t(3.45), "Curtain kharidne mein *size* ka issue?", {"px": 80, "y": 1150}),
        (t(3.45), t(6.68), "Direct *manufacturer* se order ho"),
        (t(6.68), t(8.6), "toh na *size* ka issue"),
        (t(8.6), t(12.45), "na retailer ya showroom ki *price* ki jhanjhat", {"y": 424}),
        (t(12.45), t(15.55), "Pardewale *khud* curtains banata hai"),
        (t(15.55), t(17.1), "Apni pasand ka *design*"),
        (t(17.1), t(18.62), "aur *fabric* chuniye"),
        (t(18.62), t(19.65), "Window ka *size*"),
        (t(19.65), t(21.5), "apna *size* dijiye", TOP),
        (t(21.5), t(23.2), "aapke *measurements* ke hisaab se"),
        (t(23.2), t(25.42), "banakar *ghar deliver*"),
        (t(25.42), t(27.35), "Ready-made size ka *compromise* nahi", HIGH),
        (t(27.35), t(28.95), "Showroom ke *chakkar* nahi!", HIGH),
        (t(28.95), t(30.9), "Direct *manufacturer* se"),
        (t(30.9), t(32.65), "apne *custom curtains* order kijiye", TOP),
    ]
    shots = [
        (0.0, Shot(ai("b22_short-curtain", 3.2), (0.45, 0.6, 1.24, 0.45, 0.6, 1.28), True)),
        (t(3.45), Shot(ai("b25_tailor-stitching", 0.2), ZIN, True)),
        (t(6.68), Shot(photo(WA12_FULL), (0.5, 0.6, 1.14, 0.5, 0.45, 1.02))),
        (t(8.6), Shot(ai("b07_shocked-by-price", 0.0), (0.45, 0.42, 1.02, 0.45, 0.4, 1.12), True)),
        (t(10.45), Shot(ai("b07_shocked-by-price", 4.0), (0.45, 0.4, 1.14, 0.45, 0.42, 1.04), True)),
        (t(12.45), Shot(ai("b24_tailor-cutting", 0.5), ZIN, True)),
        (t(15.55), Stack([(pdf(36), ZIN), (pdf(41), ZOUT), (pdf(23), ZIN)], side=True)),
        (t(17.1), Shot(ai("b23_fabric-swatches", 0.0), ZIN, True)),
        (t(18.62), Shot(ai("b03_measuring-window", 0.0), ZIN, True)),
        (t(19.65), Web(web("p_custom_noprice"), 620, 760, ring=SIZE)),
        (t(21.5), Shot(ai("b25_tailor-stitching", 4.5), (0.45, 0.62, 1.3, 0.45, 0.66, 1.45), True)),
        (t(23.2), Shot(ai("b26_packing", 0.0), ZIN, True)),
        (t(24.3), Shot(ai("b27_delivery", 0.4), ZIN, True)),
        (t(25.42), AIStack([(ai("b22_short-curtain", 3.5), (0.3, 0.55, 1.05, 0.3, 0.58, 1.12)),
                          (photo(WA12_FULL), (0.5, 0.5, 1.0, 0.5, 0.5, 1.06))], side=True)),
        (t(27.35), Shot(ai("b07_shocked-by-price", 5.6), ZOUT, True)),
        (t(28.95), Stack([(pdf(15), ZIN), (pdf(20), ZOUT), (pdf(45), ZIN)], side=True)),
        (t(30.9), Web(web("g_long"), 1200, 2300, z=(1.0, 1.0))),
        (t(32.65), EndCard(pdf(20), "Direct manufacturer se apne", "custom curtains order kijiye")),
    ]
    prices = [(t(13.1), t(15.55), ("Curtain manufacturers", "Since 2004", None), 470)]
    chips = [
        (t(9.0), t(12.45), [("Retailer", False), ("Showroom", False)], 575),
        (t(25.6), t(27.35), [("Ready-made size", False), ("Aapka size", True)], 1300),
        (t(27.5), t(28.95), [("Showroom ke chakkar", False)], 1350),
    ]
    marks = [(0.8, t(3.45), 505, 1360, 1665, "*Chhota!*")]
    return dict(name="PW-A2-V3-direct-manufacturer", voice="A2-3", tempo=TEMPO, end=34.0, shots=shots, captions=cap,
                prices=prices, chips=chips, marks=marks, music=("mixkit-729-pop-track-03", 5.0),
                whoosh=[t(3.45), t(8.6), t(15.55), t(25.42), t(32.65)])


SPECS = {"a23": a2_3}
