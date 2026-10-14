"""Sound effects + voice for Motion Edit of MLabs 4 (no music). Run: python analysis/build_audio.py 31.9"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sfxlib import *  # noqa: F401,F403

DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 31.9
m = Mix(Path(__file__).resolve().parent.parent, DUR)
A = m.add

# hook: the AI bee team pops in, AI tags, empty seat, NAHI?
A(buzz_hover(1.6, 240), 0.0, 0.08)
for i, t in enumerate([-0.15, 0.3, 0.6, 0.9, 1.2]):
    A(pop(560 + i * 70, 240, 0.12), max(0, t + 0.05), 0.3)
    A(buzz_by(0.45, 230 + i * 15, 0.1), max(0, t), 0.1)
A(pop(400, 180, 0.14), 1.5, 0.22)
for i in range(5):
    A(blip(1320 + i * 110, 0.08), 1.96 + i * 0.07, 0.16)
A(chime(1175, 0.8), 2.0, 0.1)
A(riser(0.6), 3.3, 0.12)
A(boom(1.2), 4.14, 0.42)
A(thud(80), 4.14, 0.3)
A(sting(), 4.16, 0.22)
for k in range(4):
    A(blip(520, 0.08), 3.5 + k * 0.12, 0.1)
A(whoosh(0.4, 300, 4500, 0.6), 4.32, 0.24)

# sirf content nahi
A(pop(700, 300), 4.66, 0.2)
A(typing(1.5, 9), 4.8, 0.1)
A(swish(0.25), 6.36, 0.22)
A(whoosh(0.35, 500, 4000, 0.5), 6.38, 0.18)

# four jobs (cards) + faster
for t in (6.9, 7.78, 8.62, 9.66):
    A(whoosh(0.3, 400, 3500, 0.6), t - 0.1, 0.12)
    A(pop(640, 280), t + 0.12, 0.24)
A(whoosh(0.35, 300, 3000, 0.5), 10.85, 0.18)
for i in range(4):
    A(buzz_by(0.9, 200 + i * 20, 0.18), 11.55 + i * 0.12, 0.13)
A(whoosh(0.6, 600, 7000, 0.4), 11.6, 0.22)
A(thud(110), 11.7, 0.22)

# same resources
A(pop(600, 260), 13.56, 0.2)
A(pop(640, 280), 13.76, 0.2)
A(thud(100), 13.9, 0.22)
A(thud(100), 14.1, 0.22)
A(clink(2600), 14.5, 0.18)
A(clink(2900), 14.62, 0.16)
A(thud(70), 14.98, 0.3)
A(whoosh(0.3, 400, 3500, 0.5), 15.6, 0.15)

# the race + mushkil
A(pop(560, 240), 15.86, 0.18)
A(whoosh(0.6, 400, 6000, 0.3), 16.42, 0.2)
A(buzz_by(1.2, 240, 0.2), 16.3, 0.22)
A(sweep(1.0, 300, 1400) if 'sweep' in globals() else riser(0.9), 16.5, 0.08)
A(riser(0.8), 18.3, 0.12)
A(boom(1.0), 19.34, 0.36)
A(sting(), 19.34, 0.2)
A(swish(0.4), 18.9, 0.12)

# ignore mat karo + hive
A(whoosh(0.4, 300, 4500, 0.6), 19.84, 0.24)
A(thud(90), 20.66, 0.24)
A(swish(0.2), 21.02, 0.2)
A(stampfx(), 21.06, 0.36)
A(chime(784, 1.4), 21.75, 0.14)
A(buzz_hover(3.0, 230), 21.7, 0.08)
A(chime(1175, 1.0), 22.98, 0.1)

# end
A(pop(760, 320), 24.06, 0.24)
A(chime(988, 1.4), 24.1, 0.12)
A(pop(760, 320), 26.1, 0.24)
A(swish(0.3), 26.7, 0.1)
A(tick(), 26.84, 0.16)
A(tick(), 27.8, 0.16)
A(tick(), 28.9, 0.14)
A(buzz_hover(2.5, 220), 28.5, 0.06)
A(swish(0.3), 29.6, 0.1)
m.write()
