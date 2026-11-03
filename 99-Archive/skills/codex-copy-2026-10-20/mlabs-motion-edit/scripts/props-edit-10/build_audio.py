"""Sound effects + voice for Motion Edit of MLabs 10 (no music). Run: python analysis/build_audio.py 44.7"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sfxlib import *  # noqa: F401,F403

DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 44.7
m = Mix(Path(__file__).resolve().parent.parent, DUR)
A = m.add

# hook: gift hops, 2 slots, burst on 5 lakh, FREE stamp
A(whoosh(0.5, 300, 4000, 0.4), 0.0, 0.18)
for k in range(5):
    A(thud(130, 0.15), 0.3 + k * 0.6, 0.12)
A(pop(600, 260), 1.0, 0.2)
A(pop(640, 280), 1.2, 0.2)
A(pop(680, 300), 1.36, 0.2)
A(riser(0.7), 2.25, 0.14)
A(boom(1.2), 2.95, 0.4)
A(cash(), 2.97, 0.3)
for k in range(24):
    A(clink(1800 + (k * 377) % 2400, 0.25), 3.0 + k * 0.045, 0.07)
A(chime(1175, 1.2), 3.0, 0.12)
A(stampfx(), 4.2, 0.42)
A(sting(), 4.22, 0.14)
A(whoosh(0.4, 300, 4500, 0.6), 5.06, 0.24)

# agency / meta ads / orders?
A(pop(600, 260), 6.1, 0.22)
A(whoosh(0.5, 300, 3500, 0.55), 7.24, 0.2)
A(thud(110), 9.45, 0.24)
A(thud(80), 9.84, 0.3)
A(sting(0.5), 9.86, 0.16)
A(swish(0.5), 9.9, 0.1)
A(typing(0.8), 11.6, 0.08)

# the line (said again and again)
for t in (12.96, 13.36, 13.72):
    A(notif(1318), t, 0.18)
A(stampfx(), 13.98, 0.3)

# our own brand, the bulb, not always ads
A(whoosh(0.45, 300, 3500, 0.55), 15.9, 0.2)
for k in range(5):
    A(blip(1600, 0.03), 16.5 + k * 0.025, 0.06)
A(chime(1319, 1.4), 16.62, 0.16)
A(swish(0.25), 18.6, 0.2)
A(thud(90), 17.9, 0.2)

# three causes
A(buzz_by(0.9, 220), 19.4, 0.18)
for t in (19.5, 21.84, 23.86):
    A(whoosh(0.3, 400, 3500, 0.6), t, 0.14)
for t in (21.0, 23.2, 25.0):
    A(blip(520, 0.1), t, 0.18)
A(buzz_hover(2.0, 220), 20.4, 0.05)

# our hive (yellow)
A(whoosh(0.4, 300, 4500, 0.6), 25.94, 0.24)
A(chime(784, 1.4), 26.5, 0.14)
A(buzz_hover(3.6, 230), 26.6, 0.07)
A(pop(700, 300), 27.9, 0.2)
A(chime(1175, 1.0), 29.06, 0.1)

# Surat: problem -> solution
A(whoosh(0.3, 800, 5000, 0.7), 30.6, 0.12)
A(thud(130), 30.92, 0.3)
A(thud(100), 30.7, 0.18)
A(rev(pop(600, 300, 0.12)), 32.1, 0.14)
A(whoosh(0.32, 500, 4500, 0.6), 32.3, 0.12)
A(thud(120), 32.7, 0.24)
A(pop(600, 260), 33.6, 0.2)
A(whoosh(0.32, 500, 4500, 0.6), 34.2, 0.12)
A(thud(120), 34.6, 0.24)
A(chime(1319, 1.2), 34.62, 0.12)

# end
A(whoosh(0.45, 300, 3500, 0.5), 35.4, 0.2)
A(pop(760, 320), 35.66, 0.24)
A(chime(784, 1.6), 35.7, 0.14)
A(pop(700, 300), 36.2, 0.18)
A(pop(760, 320), 37.7, 0.22)
A(swish(0.3), 38.2, 0.1)
A(tick(), 38.42, 0.16)
A(tick(), 39.66, 0.16)
A(chime(1175, 1.2), 41.8, 0.1)
A(tick(), 42.6, 0.14)
A(swish(0.3), 43.4, 0.1)
m.write()
