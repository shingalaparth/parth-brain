"""Sound effects + voice for Motion Edit of MLabs 9 (no music). Run: python analysis/build_audio.py 37.5"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sfxlib import *  # noqa: F401,F403

DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 37.5
m = Mix(Path(__file__).resolve().parent.parent, DUR)
A = m.add

# hook: phone rings and vibrates, missed calls pile up, BAAR-BAAR CALL?
for k in range(5):
    A(ring(0.42, 1250), k * 0.8, 0.11)
    A(vibrate(0.4), k * 0.8, 0.14)
A(rev(whoosh(0.6, 300, 4000, 0.5)), 0.0, 0.16)
for t in (0.55, 1.3, 2.1, 2.9, 3.5):
    A(blip(880, 0.1), t, 0.18)
A(boom(1.0), 3.14, 0.34)
A(thud(85), 3.14, 0.28)
A(sting(), 3.16, 0.18)
A(whoosh(0.35, 400, 4000, 0.5), 3.96, 0.2)

# reception questions
for t in (4.14, 5.4, 6.88):
    A(notif(1568), t, 0.18)
A(vibrate(0.3), 5.0, 0.08)
A(vibrate(0.3), 6.4, 0.08)
A(whoosh(0.35, 400, 3500, 0.5), 8.46, 0.18)

# doctor + team depend
A(pop(560, 240, 0.14), 8.8, 0.24)
for i in range(3):
    A(pop(700 + i * 60, 300), 10.2 + i * 0.1, 0.18)
for t in (10.82, 11.1, 11.38):
    A(blip(1100, 0.08), t, 0.16)
A(swish(0.4), 12.4, 0.12)
A(thud(90), 12.9, 0.26)
A(whoosh(0.3, 400, 3500, 0.5), 13.5, 0.15)

# late / confuse / focus breaks
A(pop(600, 260), 13.66, 0.2)
for k in range(12):
    A(tick(0.03), 13.8 + k * 0.1, 0.1)
A(thud(80), 13.95, 0.3)
A(whoosh(0.4, 300, 3000, 0.6), 15.1, 0.18)
A(thud(80), 15.36, 0.3)
A(sting(0.5), 15.6, 0.14)
A(pop(600, 260), 16.62, 0.2)
A(stampfx(), 17.28, 0.3)
A(clink(3200, 0.25), 17.3, 0.16)
A(whoosh(0.3, 1500, 7000, 0.5), 17.44, 0.14)
A(whoosh(0.3, 400, 3500, 0.5), 17.9, 0.15)

# the audit: enquiry -> confirmed
A(chime(988, 1.2), 18.12, 0.14)
A(buzz_by(0.9, 220), 20.7, 0.18)
for t in (21.0, 21.6, 22.1, 22.62):
    A(pop(640, 280), t, 0.22)
A(buzz_hover(2.0, 230), 21.4, 0.06)
A(chime(1319, 1.2), 23.3, 0.14)
A(whoosh(0.3, 400, 3500, 0.5), 24.28, 0.15)

# rules / automate / identify
A(pop(600, 260), 25.2, 0.24)
A(pop(700, 300), 27.0, 0.24)
for k in range(6):
    A(tick(0.04), 27.1 + k * 0.4, 0.08)
A(buzz_by(0.9, 220), 28.5, 0.18)
A(chime(1175, 1.0), 29.2, 0.1)

# end
A(whoosh(0.45, 300, 3500, 0.5), 29.8, 0.2)
A(pop(760, 320), 29.96, 0.24)
A(chime(784, 1.6), 30.0, 0.14)
A(pop(760, 320), 30.86, 0.22)
A(swish(0.3), 31.4, 0.1)
A(tick(), 31.5, 0.16)
A(tick(), 33.06, 0.16)
A(chime(1175, 1.2), 33.9, 0.1)
A(swish(0.3), 35.0, 0.1)
m.write()
