"""Sound effects + voice for Motion Edit of MLabs 5 (no music). Run: python analysis/build_audio.py 28.8"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sfxlib import *  # noqa: F401,F403

DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 28.8
m = Mix(Path(__file__).resolve().parent.parent, DUR)
A = m.add

# hook: phone rises from the pocket, queen bee flies in, greeting
A(whoosh(0.6, 200, 2500, 0.5), 0.0, 0.18)
A(buzz_by(1.6, 230, 0.15), 0.0, 0.2)
A(buzz_hover(1.8, 240), 1.6, 0.06)
A(typing(0.6), 0.05, 0.08)
A(notif(1760), 0.7, 0.16)
A(chime(1175, 1.0), 1.76, 0.1)
A(whoosh(0.25, 300, 2000, 0.5), 3.25, 0.18)
A(thud(90), 3.42, 0.28)
A(pop(700, 300, 0.1), 3.7, 0.16)
A(whoosh(0.45, 300, 3500, 0.5), 3.98, 0.22)
A(buzz_by(0.6, 250), 4.0, 0.14)

# the three questions + answers
for tq, ta, ty in ((4.3, 5.05, 4.62), (5.75, 6.55, 6.12), (7.15, 7.95, 7.55)):
    A(swish(0.2), tq - 0.05, 0.1)
    A(blip(1320, 0.08), tq, 0.2)
    A(typing(ta - ty), ty, 0.12)
    A(notif(1568), ta, 0.2)
for i in range(6):
    A(pop(600 + i * 60, 300, 0.07), 5.05 + i * 0.06, 0.08)
for i in range(5):
    A(tick(), 6.55 + i * 0.1, 0.12)
A(sting(0.5), 7.97, 0.12)

# connected data, in seconds
A(whoosh(0.45, 300, 3500, 0.5), 8.3, 0.22)
A(thud(100), 8.75, 0.2)
for i in range(6):
    A(pop(560 + i * 50, 240, 0.12), 9.35 + i * 0.12, 0.2)
A(sweep(1.2, 300, 1200) if 'sweep' in globals() else riser(1.0), 9.5, 0.06)
A(chime(880, 1.0), 11.4, 0.1)
A(rev(pop(600, 300, 0.12)), 11.85, 0.18)
for k in range(10):
    A(tick(0.03), 12.05 + k * 0.07, 0.12)
A(typing(0.45), 11.9, 0.1)
A(notif(1976), 12.35, 0.22)
A(chime(1319, 1.2), 12.4, 0.1)
A(whoosh(0.35, 400, 4000, 0.5), 12.95, 0.18)

# no more
for t, tx in ((13.3, 13.75), (14.46, 15.2), (16.18, 16.85)):
    A(pop(640, 260), t, 0.2)
    A(stampfx(), tx, 0.3)
A(whoosh(0.35, 300, 4000, 0.5), 17.28, 0.22)

# your data, your AI, your pocket
A(pop(700, 300), 17.68, 0.22)
A(buzz_by(0.9, 220), 18.45, 0.2)
A(chime(988, 1.0), 18.82, 0.1)
A(whoosh(0.4, 200, 2600, 0.6), 19.85, 0.22)
A(buzz_by(0.5, 280), 19.8, 0.14)
A(thud(80), 20.32, 0.36)
A(boom(0.8), 20.32, 0.22)
A(chime(1175, 1.0), 20.36, 0.12)

# end
A(whoosh(0.45, 300, 3500, 0.5), 20.8, 0.2)
A(chime(784, 1.6), 21.02, 0.14)
A(buzz_by(1.0, 240), 21.3, 0.12)
A(pop(760, 320), 23.2, 0.24)
A(swish(0.3), 23.8, 0.1)
A(tick(), 23.96, 0.16)
A(tick(), 24.96, 0.16)
A(chime(1175, 1.2), 25.7, 0.08)
A(tick(), 26.3, 0.14)
A(swish(0.3), 27.0, 0.1)
m.write()
