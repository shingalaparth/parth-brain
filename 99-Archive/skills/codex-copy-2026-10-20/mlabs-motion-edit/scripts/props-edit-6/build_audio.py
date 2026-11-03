"""Sound effects + voice for Motion Edit of MLabs 6 (no music). Run: python analysis/build_audio.py 35.1"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sfxlib import *  # noqa: F401,F403

DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 35.1
m = Mix(Path(__file__).resolve().parent.parent, DUR)
A = m.add

# hook: checklist, boxes, Shopify bee, SALES slam
A(whoosh(0.35, 400, 4000, 0.4), 0.0, 0.12)
for t in (0.32, 1.14, 2.9):
    A(pop(760, 320, 0.1), t, 0.26)
    A(tick(), t + 0.1, 0.2)
for i in range(5):
    A(thud(95 + i * 6), 1.0 + i * 0.07 + 0.35, 0.22)
A(buzz_by(1.0, 220), 1.85, 0.22)
A(riser(0.5), 3.25, 0.12)
A(boom(1.2), 3.94, 0.42)
A(thud(80), 3.94, 0.3)
A(sting(), 3.96, 0.2)
A(buzz_by(0.6, 260), 4.2, 0.16)
A(whoosh(0.3, 600, 5000, 0.5), 4.45, 0.18)

# questions
for t in (4.66, 6.2, 7.36):
    A(notif(1568), t, 0.16)
A(whoosh(0.5, 300, 3500, 0.55), 4.55, 0.22)
A(buzz_by(0.9, 200), 4.7, 0.14)
A(clink(2600, 0.3), 6.3, 0.2)
A(clink(3100, 0.3), 6.45, 0.12)
A(thud(110), 7.75, 0.28)
A(whoosh(0.8, 120, 900, 0.7), 8.6, 0.3)
A(thud(70, 0.3), 9.3, 0.18)
for k in range(4):
    A(tick(), 10.5 + k * 0.14, 0.12)
A(whoosh(0.4, 200, 1600, 0.4), 11.1, 0.2)
A(rev(whoosh(0.4, 400, 3000, 0.5)), 11.3, 0.16)

# clear nahi?
A(whoosh(0.5, 300, 3500, 0.55), 11.46, 0.2)
A(thud(90), 12.05, 0.3)
A(swish(0.25), 12.5, 0.2)
A(buzz_by(0.6, 190, 0.2), 12.88, 0.34)
A(whoosh(0.5, 300, 4000, 0.5), 12.9, 0.24)

# infrastructure gaps -> six systems -> growth
A(pop(520, 200, 0.14), 13.32, 0.3)
for k in range(6):
    A(tick(), 13.5 + k * 0.06, 0.14)
A(sting(), 15.0, 0.22)
A(blip(520, 0.12), 15.0, 0.16)
A(blip(520, 0.12), 15.28, 0.16)
for t in (16.12, 16.76, 17.44, 18.28, 18.98, 19.9):
    A(whoosh(0.32, 500, 4500, 0.6), t - 0.08, 0.14)
    A(thud(120), t + 0.3, 0.26)
    A(pop(820, 380, 0.08), t + 0.32, 0.12)
A(buzz_hover(2.4, 230), 20.6, 0.1)
A(buzz_by(0.8, 250), 20.6, 0.12)
A(chime(784, 1.2), 21.6, 0.16)
A(chime(1175, 1.0), 22.3, 0.08)

# MLabs finds the gaps
A(chime(988, 1.0), 23.28, 0.12)
A(rev(pop(600, 300, 0.12)), 23.36, 0.2)
A(buzz_by(1.0, 210), 23.35, 0.18)
A(buzz_hover(2.8, 220), 24.0, 0.07)
A(blip(1320), 24.95, 0.2)
A(sting(0.5), 24.98, 0.14)
A(blip(1320), 25.7, 0.2)
A(thud(110), 26.68, 0.28)
A(thud(120), 26.8, 0.22)
A(pop(820, 380), 26.78, 0.2)
A(pop(860, 400), 26.92, 0.2)
A(chime(1047, 1.0), 26.9, 0.12)

# end card
A(whoosh(0.45, 300, 3500, 0.5), 28.2, 0.22)
A(boom(1.0), 28.5, 0.22)
A(chime(784, 1.6), 28.52, 0.14)
A(buzz_by(1.0, 240), 28.75, 0.12)
A(pop(760, 320), 29.66, 0.24)
A(swish(0.3), 30.2, 0.1)
A(tick(), 30.36, 0.16)
A(tick(), 31.36, 0.16)
A(chime(1175, 1.2), 31.9, 0.08)
A(tick(), 32.6, 0.14)
A(swish(0.3), 33.4, 0.1)
m.write()
