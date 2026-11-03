"""Sound effects + voice for Motion Edit of MLabs 7 (no music). Run: python analysis/build_audio.py 30.4"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sfxlib import *  # noqa: F401,F403

DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 30.4
m = Mix(Path(__file__).resolve().parent.parent, DUR)
A = m.add

# hook: map zoom, cup lands, ping rings, neighbours with "?", PATA HI NAHI
A(rev(whoosh(0.6, 300, 4000, 0.5)), 0.0, 0.2)
A(thud(100), 0.03, 0.32)
A(clink(2400, 0.3), 0.05, 0.12)
A(pop(700, 300), 0.34, 0.18)
for t in (0.32, 0.77, 1.22):
    A(ping(1400, 0.5), t, 0.08)
A(pop(760, 320), 1.1, 0.2)
for i in range(8):
    A(pop(500 + i * 40, 220, 0.1), 2.3 + i * 0.07, 0.14)
for i in range(8):
    A(blip(900 + i * 60, 0.07), 3.2 + i * 0.07, 0.12)
A(boom(1.1), 4.16, 0.38)
A(thud(80), 4.16, 0.3)
A(sting(), 4.18, 0.2)
A(whoosh(0.35, 400, 4000, 0.5), 4.55, 0.2)

# we are open post
A(whoosh(0.4, 300, 3000, 0.6), 4.9, 0.2)
A(notif(1568), 5.3, 0.16)
A(thud(90), 6.55, 0.18)
A(stampfx(), 7.25, 0.36)
A(whoosh(0.35, 400, 4000, 0.5), 7.84, 0.18)

# show them: four story cards + marketing bee
A(buzz_by(0.9, 220), 8.05, 0.2)
for t in (8.98, 9.88, 11.38, 12.56):
    A(whoosh(0.3, 400, 3500, 0.6), t - 0.1, 0.12)
    A(pop(660, 280), t + 0.12, 0.24)
A(whoosh(0.35, 300, 3000, 0.5), 13.22, 0.2)
A(buzz_by(0.6, 250), 13.2, 0.12)

# areas: pins drop
for t in (13.5, 14.28, 15.06, 15.6):
    A(whoosh(0.25, 800, 5000, 0.7), t, 0.1)
    A(thud(130), t + 0.3, 0.3)
    A(pop(900, 400, 0.08), t + 0.34, 0.14)
A(rev(pop(600, 300, 0.12)), 16.1, 0.14)
A(whoosh(0.4, 300, 3000, 0.6), 16.4, 0.2)
A(chime(988, 1.0), 17.6, 0.12)
A(whoosh(0.35, 400, 4000, 0.5), 18.4, 0.16)

# aap unke paas hain
A(thud(120), 18.92, 0.3)
A(pop(600, 260), 18.9, 0.16)
A(riser(1.0), 19.1, 0.08)
for i in range(7):
    A(blip(1200 + i * 80, 0.07), 20.3 + i * 0.07, 0.12)
A(chime(1175, 1.2), 21.22, 0.14)

# end
A(whoosh(0.45, 300, 3500, 0.5), 21.6, 0.2)
A(pop(700, 300), 21.82, 0.24)
A(chime(784, 1.6), 21.84, 0.14)
A(buzz_by(1.0, 240), 21.9, 0.14)
for t in (22.0, 22.45, 22.9):
    A(ping(1400, 0.5), t, 0.06)
A(pop(760, 320), 23.92, 0.24)
A(swish(0.3), 24.5, 0.1)
A(tick(), 24.66, 0.16)
A(chime(1175, 1.2), 26.4, 0.1)
A(tick(), 27.0, 0.14)
A(tick(), 27.7, 0.14)
A(swish(0.3), 28.6, 0.1)
m.write()
