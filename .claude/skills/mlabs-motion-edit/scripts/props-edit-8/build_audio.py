"""Sound effects + voice for Motion Edit of MLabs 8 (no music). Run: python analysis/build_audio.py 44.7"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sfxlib import *  # noqa: F401,F403

DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 44.7
m = Mix(Path(__file__).resolve().parent.parent, DUR)
A = m.add

# hook: traffic streams into the funnel, one lonely order, ORDERS?
A(rev(whoosh(0.6, 300, 4000, 0.5)), 0.0, 0.18)
A(buzz_by(1.0, 220), 0.0, 0.18)
for i in range(40):
    A(blip(900 + (i * 137) % 700, 0.05), 0.05 + i * 0.13, 0.05)
A(pop(700, 300), 0.5, 0.18)
A(whoosh(0.4, 400, 4000, 0.6), 2.25, 0.16)
A(thud(110), 2.9, 0.22)
A(chime(988, 0.8), 3.1, 0.08)
A(thud(100), 5.75, 0.3)
A(boom(1.0), 5.46, 0.36)
A(sting(), 5.48, 0.2)
A(pop(500, 220), 5.9, 0.2)
A(whoosh(0.35, 400, 4000, 0.5), 6.6, 0.18)

# right product, doubts
A(whoosh(0.5, 300, 3500, 0.55), 6.8, 0.2)
A(pop(820, 380), 7.6, 0.22)
A(chime(1175, 0.8), 7.62, 0.08)
for t in (9.7, 10.0, 10.3):
    A(notif(1568), t, 0.14)
A(whoosh(0.35, 400, 3500, 0.5), 11.0, 0.15)

# COD + delivery, manually
A(whoosh(0.8, 120, 900, 0.7), 11.2, 0.3)
A(ring(0.5), 12.3, 0.1)
A(pop(700, 300), 12.3, 0.2)
A(pop(760, 320), 13.06, 0.2)
A(whoosh(0.4, 200, 1600, 0.4), 14.4, 0.2)
for i in range(7):
    A(thud(140 + i * 8, 0.18), 15.1 + i * 0.17, 0.16)
A(boom(0.9), 16.32, 0.3)
A(sting(), 16.34, 0.18)
A(whoosh(0.35, 400, 4000, 0.5), 17.0, 0.16)

# MLabs: three zones, leaks found, fixed
A(chime(988, 1.2), 17.22, 0.14)
for t in (18.1, 19.42, 20.2):
    A(whoosh(0.3, 400, 3500, 0.6), t, 0.14)
    A(pop(600, 260), t + 0.2, 0.18)
for i in range(3):
    A(blip(520, 0.1), 21.4 + i * 0.14, 0.16)
A(buzz_by(1.0, 220), 21.3, 0.18)
A(buzz_hover(2.0, 230), 22.0, 0.06)
for i in range(3):
    A(pop(820, 380), 23.58 + i * 0.22, 0.2)
A(chime(1319, 1.2), 24.1, 0.12)
A(whoosh(0.35, 400, 3500, 0.5), 25.0, 0.15)

# better output, no extra repetitive work
A(pop(500, 220, 0.14), 26.0, 0.2)
A(riser(0.5), 27.2, 0.1)
A(pop(860, 400, 0.14), 27.7, 0.26)
A(chime(1175, 1.0), 27.9, 0.1)
A(swish(0.25), 30.0, 0.2)
A(whoosh(0.3, 400, 3500, 0.5), 30.6, 0.14)

# one problem at a time
A(thud(80), 32.4, 0.3)
A(sting(0.5), 32.42, 0.14)
for t in (33.28, 34.26, 35.06):
    A(whoosh(0.32, 500, 4500, 0.6), t - 0.06, 0.12)
    A(thud(120), t + 0.32, 0.24)
    A(pop(820, 380, 0.08), t + 0.36, 0.14)

# end
A(whoosh(0.45, 300, 3500, 0.5), 35.7, 0.2)
A(pop(760, 320), 35.92, 0.24)
A(chime(784, 1.6), 35.96, 0.14)
A(buzz_by(1.0, 240), 36.2, 0.12)
A(pop(760, 320), 37.96, 0.22)
A(swish(0.3), 38.5, 0.1)
A(tick(), 38.7, 0.16)
A(tick(), 39.9, 0.16)
A(chime(1175, 1.2), 41.4, 0.1)
A(tick(), 42.3, 0.14)
A(swish(0.3), 43.2, 0.1)
m.write()
