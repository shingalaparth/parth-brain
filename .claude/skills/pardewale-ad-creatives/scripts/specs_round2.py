"""One spec per video. Times are seconds in the finished video; voice times are divided by the tempo."""
from engine import *

WA44, WA19, WA21, WA23 = "VID-20261216-WA0044", "VID-20261218-WA0019", "VID-20261218-WA0021", "VID-20261218-WA0023"
TOP = {"y": 290}
PRICE = (48, 806, 396, 38)      # price line on the product page captures (viewport)
PRICE_TOP = (48, 2156, 396, 38)  # same line on the full-page capture
SIZE = (50, 1302, 1070, 150)     # size box
HOOK = {"px": 80, "y": 1300}
SLEEP = {"y": 760}  # above the sleeping face
SLEEP_HOOK = {"px": 80, "y": 744}
LOW = {"px": 80, "y": 1390}


def panels(*items):
    return Stack(items)


def a2_1():
    cap = [
        (0.0, 2.2, "Ghar ka look *badalna* hai?", HOOK),
        (2.2, 4.1, "Poora ghar badalne ki *zarurat nahi*", HOOK),
        (4.1, 5.9, "Sirf *curtains* hi kaafi hain"),
        (5.9, 8.7, "Pardewale par har curtain"),
        (8.7, 10.3, "aapki *window* ke"),
        (10.3, 12.0, "*exact size* mein", TOP),
        (12.0, 14.1, "Koi bhi *width*, koi bhi *height*"),
        (14.1, 18.0, "Har size, aapke ghar ko *suit* kare"),
        (18.1, 21.0, "Price bhi *affordable*", TOP),
        (21.0, 23.6, "Apne window size ke hisaab se", TOP),
        (23.6, 26.7, "price *dekhiye*", TOP),
    ]
    shots = [
        (0.0, Shot(ai("b01_dull-room-old-curtains", 0.0), (0.5, 0.45, 1.02, 0.5, 0.42, 1.14), True)),
        (2.2, Shot(ai("b02_same-room-new-curtains", 0.6), (0.5, 0.42, 1.16, 0.5, 0.45, 1.04), True)),
        (4.1, Shot(ai("b10_happy-with-new-look", 5.2), ZIN, True)),
        (5.9, Shot(photo(12), (0.5, 0.5, 1.0, 0.5, 0.42, 1.14))),
        (7.3, Shot(photo(4), ZOUT)),
        (8.7, Shot(ai("b03_measuring-window", 0.0), ZIN, True)),
        (10.3, Web(web("p_size0"), 300, 420, ring=SIZE)),
        (12.0, panels((real(WA44, 1.0), (0.45, 0.5, 1.0, 0.55, 0.5, 1.06)), (real(WA19, 1.0), (0.5, 0.5, 1.08, 0.5, 0.5, 1.0)),
                      (real(WA21, 1.0), (0.45, 0.5, 1.0, 0.55, 0.5, 1.05)))),
        (14.1, Shot(photo(10), (0.28, 0.5, 1.0, 0.70, 0.5, 1.04))),
        (16.2, Shot(photo(15), (0.5, 0.62, 1.12, 0.5, 0.40, 1.04))),
        (18.1, Web(web("g_long"), 1000, 2100, z=(1.0, 1.0))),
        (19.6, Web(web("p_top"), 1250, 1500, ring=PRICE_TOP)),
        (21.0, Shot(ai("b05_checking-on-phone", 5.0), ZIN, True)),
        (23.0, Web(web("p_size2"), 320, 450, ring=PRICE)),
        (24.6, EndCard(photo(12))),
    ]
    prices = []
    return dict(name="PW-A2-V1-naya-look", voice="A2-1", tempo=1.0, end=28.4, shots=shots, captions=cap, prices=prices,
                music=("mixkit-1142-gummies", 0.0), whoosh=[2.2, 5.9, 12.0, 18.1, 24.6])


def a2_2():
    t = lambda x: x / 1.08
    cap = [
        (0.0, t(2.0), "Curtain ke liye", {"px": 80, "y": 690}),
        (t(2.0), t(6.1), "itna kharch karne ki *zarurat nahi!*", {"px": 68, "y": 685}),
        (t(6.1), t(9.5), "Pardewale par *khoobsurat* curtains", TOP),
        (t(9.5), t(12.5), "surprisingly *affordable* prices", TOP),
        (t(12.5), t(14.0), "Aur sabse achhi baat?"),
        (t(14.0), t(15.3), "Ye *ready-made* nahi"),
        (t(15.3), t(18.2), "aapke *exact size* mein bante hain", TOP),
        (t(18.2), t(20.4), "Koi bhi *width*, koi bhi *height*"),
        (t(20.4), t(22.9), "Dekhiye hamare *customers* ke ghar"),
        (t(22.9), t(25.3), "*premium look*, kam paison mein"),
        (t(25.3), t(30.0), "Budget *bigaadne* ki zarurat nahi"),
        (t(30.0), t(32.4), "Apni window ka *size* chuniye", TOP),
        (t(32.4), t(35.4), "aur *price* dekhiye", TOP),
    ]
    shots = [
        (0.0, Shot(ai("b07_shocked-by-price", 0.0), (0.45, 0.4, 1.02, 0.45, 0.38, 1.14), True)),
        (t(2.0), Shot(ai("b07_shocked-by-price", 4.0), (0.45, 0.38, 1.18, 0.45, 0.4, 1.06), True)),
        (t(4.0), Shot(photo(11), (0.3, 0.5, 1.02, 0.62, 0.5, 1.02))),
        (t(6.1), Shot(photo(12), (0.5, 0.45, 1.14, 0.5, 0.5, 1.0))),
        (t(8.0), Web(web("g_long"), 1200, 2900, z=(1.0, 1.0))),
        (t(10.5), Web(web("p_top"), 1500, 1250, ring=PRICE_TOP)),
        (t(12.5), Shot(ai("b05_checking-on-phone", 5.2), ZIN, True)),
        (t(14.0), Shot(ai("b03_measuring-window", 4.4), ZOUT, True)),
        (t(15.3), Web(web("p_size1"), 320, 400, ring=SIZE)),
        (t(16.8), Web(web("p_size2"), 400, 320, ring=SIZE)),
        (t(18.2), Stack([(photo(23), (0.5, 0.5, 1.0, 0.5, 0.45, 1.07)), (photo(19), (0.5, 0.5, 1.07, 0.5, 0.55, 1.0))], side=True)),
        (t(20.4), panels((real(WA44, 8.0), ZIN), (real(WA19, 3.0), ZOUT), (real(WA23, 16.0), ZIN))),
        (t(22.9), Shot(photo(6), (0.76, 0.5, 1.0, 0.62, 0.5, 1.04))),
        (t(25.3), Shot(photo(4), (0.5, 0.55, 1.14, 0.5, 0.5, 1.0))),
        (t(27.6), Shot(ai("b10_happy-with-new-look", 5.6), ZIN, True)),
        (t(30.0), Web(web("p_size0"), 300, 420, ring=SIZE)),
        (t(32.4), Web(web("p_top"), 600, 1600, ring=PRICE_TOP)),
        (t(35.3), EndCard(photo(10), "Apne poore window ka", "price dekhiye")),
    ]
    prices = [(0.15, t(6.0), ("Per curtain", "₹2,000–3,000?", t(3.0) - 0.15), 480)]
    return dict(name="PW-A2-V2-budget", voice="A2-2", tempo=1.08, end=36.0, shots=shots, captions=cap, prices=prices,
                music=("mixkit-371-cat-walk", 31.0), whoosh=[t(4.0), t(8.0), t(20.4), t(30.0), t(35.3)])


def a3_1():
    cap = [
        (0.0, 2.6, "Sunday ki subah, *chhutti* hai", SLEEP_HOOK),
        (2.6, 4.8, "jaldi uthna hi *nahi* hai", SLEEP_HOOK),
        (4.8, 8.5, "lekin *dhoop* aapko utha deti hai!", {"px": 74, "y": 760}),
        (8.5, 11.4, "Sunlight seedha *bed* par?", SLEEP),
        (11.4, 14.5, "achhi neend lena *mushkil*", SLEEP),
        (14.5, 17.0, "Pardewale ke *blackout curtains*"),
        (17.0, 20.9, "bahar ki roshni *block* karne mein madad", TOP),
        (20.9, 25.0, "aapki window ke *exact size* mein"),
        (25.0, 27.5, "Blackout curtains dekhiye", TOP),
        (27.5, 29.4, "*pardewale.in* par", TOP),
    ]
    shots = [
        (0.0, Shot(ai("b15_sleeping-peacefully", 0.0), (0.45, 0.6, 1.06, 0.45, 0.62, 1.18), True)),
        (2.6, Shot(ai("b11_wake-up", 0.0), (0.4, 0.68, 1.3, 0.4, 0.68, 1.42), True)),
        (4.8, Shot(ai("b11_wake-up", 3.2), (0.45, 0.66, 1.3, 0.45, 0.62, 1.12), True)),
        (8.5, Shot(ai("b12_sun-on-bed", 0.0), (0.5, 0.5, 1.0, 0.42, 0.66, 1.3), True)),
        (11.4, Shot(ai("b11_wake-up", 5.0), ZIN, True)),
        (12.9, Shot(ai("b12_sun-on-bed", 4.5), (0.42, 0.62, 1.5, 0.45, 0.66, 1.3), True)),
        (14.5, Shot(photo(23), (0.5, 0.6, 1.14, 0.5, 0.45, 1.02))),
        (17.0, Web(web("p_top"), 550, 1500, z=(1.0, 1.0))),
        (19.0, Web(web("blackout_long"), 2900, 3080, ring=(104, 4105, 604, 52))),
        (20.9, Shot(photo(17), (0.5, 0.45, 1.0, 0.5, 0.55, 1.1))),
        (23.0, Shot(photo(25), (0.5, 0.6, 1.12, 0.5, 0.42, 1.02))),
        (25.0, Shot(ai("b15_sleeping-peacefully", 4.0), ZOUT, True)),
        (27.0, Web(web("p_top"), 1500, 1300, ring=PRICE_TOP)),
        (29.0, EndCard(photo(17), "Apne bedroom ke liye blackout", "curtains dekhiye")),
    ]
    prices = []
    return dict(name="PW-A3-V1-sunday-dhoop", voice="A3-1", tempo=1.0, end=31.6, shots=shots, captions=cap, prices=prices,
                music=("mixkit-640-smooth-jazz", 6.0), whoosh=[8.5, 14.5, 29.0])


def a3_2():
    t = lambda x: x / 1.04
    z = lambda x: x
    cap = [
        (0.0, t(1.85), "Kabhi *dhoop* chahiye", LOW),
        (t(1.85), t(3.6), "kabhi *halki* roshni", LOW),
        (t(3.6), t(5.65), "aur kabhi *privacy!*", HOOK),
        (t(5.65), t(9.8), "Har baar curtain kholna *zaroori nahi*"),
        (t(9.8), t(14.3), "*Zebra blinds*: do layers ki strips", TOP),
        (t(14.3), t(18.95), "Bas *chain* adjust kijiye", TOP),
        (t(18.95), t(20.95), "Ye dekhiye, *poori light*", TOP),
        (t(20.95), t(22.4), "ab *half light*", TOP),
        (t(22.4), t(25.0), "aur ab *privacy*", TOP),
        (t(25.0), t(28.3), "Ek blind, poora *control*", TOP),
        (t(28.3), t(30.3), "Apne *window size* mein banwayein", TOP),
        (t(30.3), t(32.4), "*pardewale.in* par dekhiye", TOP),
    ]
    shots = [
        (0.0, Shot(ai("b21_relaxing-in-soft-light", 3.0), (0.55, 0.45, 1.05, 0.5, 0.55, 1.2), True)),
        (t(1.85), Shot(ai("b21_relaxing-in-soft-light", 5.6), (0.4, 0.65, 1.5, 0.4, 0.62, 1.34), True)),
        (t(3.6), Shot(ai("b20_wants-privacy", 0.2), ZIN, True)),
        (t(5.65), Shot(ai("b14_hand-draws-curtain", 0.6), ZIN, True)),
        (t(7.7), panels((real(WA44, 2.0), ZIN), (real(WA23, 30.0), ZOUT), (real(WA21, 4.0), ZIN))),
        (t(9.8), Zebra(0.0, on=None, zoom=(1.0, 1.1))),
        (t(12.1), Zebra(1.0, on=None, zoom=(1.45, 1.6), at=(0.46, 0.42))),
        (t(14.3), Zebra(3.0, on=None, zoom=(1.12, 1.02))),
        (t(16.6), Zebra(5.3, on=None, zoom=(1.4, 1.5), at=(0.66, 0.5))),
        (t(18.95), Zebra(10.0, on=0)),
        (t(20.95), Zebra(20.3, on=1)),
        (t(22.4), Zebra(23.4, on=2)),
        (t(25.0), Zebra(14.2, on=None, zoom=(1.0, 1.08))),
        (t(28.3), Zebra(0.6, on=None, zoom=(1.14, 1.04))),
        (t(30.3), EndCard(photo(26), "Apni window ke size mein", "banwayein")),
    ]
    return dict(name="PW-A3-V2-zebra-light", voice="A3-2", tempo=1.04, end=32.8, shots=shots, captions=cap, prices=[],
                music=("mixkit-729-pop-track-03", 5.0), whoosh=[t(3.6), t(9.8), t(18.95), t(30.3)])


SPECS = {"a21": a2_1, "a22": a2_2, "a31": a3_1, "a32": a3_2}
