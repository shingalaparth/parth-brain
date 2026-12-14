"""Cinematic film colour measured from Parth's reference (instagram DdWeVl1tn9m, 2026-12-12): warm cream highlights, teal-green
shadows, richer mids, deeper greens; skin and the gold kept natural. `python a4_grade.py` writes _work/cine.cube and a before/after."""
import subprocess
import numpy as np
from pathlib import Path
A4 = Path(__file__).resolve().parent.parent


def _ramp(x, a, b):
    return np.clip((x - a) / (b - a), 0, 1)


def skin_mask(rgb):
    """1 where the pixel looks like skin (hue 0-40 degrees, moderate colour, not dark): those keep their own colour"""
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    mx, mn = rgb.max(-1), rgb.min(-1); d = mx - mn + 1e-6
    hue = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    hue = np.where(hue > 180, hue - 360, hue)
    sat = d / (mx + 1e-6)
    return (_ramp(hue, -18, -4) * (1 - _ramp(hue, 34, 50)) * _ramp(sat, .17, .30) * (1 - _ramp(sat, .78, .9)) * _ramp(mx, .18, .36))[..., None]


def grade(rgb):                                   # rgb 0..1, shape (..., 3)
    """Parth 2026-12-12: first version was too dark and made her brown. Now: light correction for everything, the film tint only
    outside skin, faces stay their own colour."""
    x0 = np.clip(rgb.astype(float), 0, 1)
    s = x0 * x0 * (3 - 2 * x0)
    base = x0 + (s - x0) * .13                    # colour correction: a little contrast, black point kept open
    base = base * np.array([1.006, 1.000, .985])
    base = np.where(base > .80, .80 + (base - .80) * .80, base)                          # keep the white walls from clipping
    x = base ** 1.10                              # background a little deeper than the faces
    L = (x @ np.array([.2126, .7152, .0722]))[..., None]
    sh = np.clip(1 - L / .40, 0, 1) ** 1.2        # shadows: a touch of teal-green
    hi = np.clip((L - .45) / .42, 0, 1)           # highlights: soft cream
    x = x + sh * np.array([-.026, .016, .000])
    x = x * (1 + hi * (np.array([1.014, .968, .862]) - 1))
    L = (x @ np.array([.2126, .7152, .0722]))[..., None]
    r, g, b = x[..., 0:1], x[..., 1:2], x[..., 2:3]
    green = np.clip((g - np.maximum(r, b)) * 6, 0, 1)
    blue = np.clip((b - np.maximum(r, g)) * 6, 0, 1)
    x = L + (x - L) * (1.0 + .16 * green - .22 * blue)
    x = x * (1 - .07 * green)
    m = skin_mask(x0) * .9
    skin = base ** .97                            # faces: corrected and slightly open, no tint
    x = x * (1 - m) + skin * m
    return np.clip(x * .975 + .010, 0, 1)


def cube(path, n=33):
    g = np.linspace(0, 1, n)
    B, G, R = np.meshgrid(g, g, g, indexing="ij")
    out = grade(np.stack([R, G, B], -1)).reshape(-1, 3)
    path.write_text("LUT_3D_SIZE %d\n" % n + "\n".join("%.5f %.5f %.5f" % tuple(v) for v in out) + "\n")


if __name__ == "__main__":
    import sys, cv2
    cube(A4 / "_work/cine.cube")
    c = cv2.VideoCapture(str(A4 / "Raw/friend grp.mp4")); rows = []
    for t in (1.0, 5.0, 9.0, 16.0, 31.5):
        c.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = c.read()
        f = cv2.resize(f, (270, 480)); rgb = f[..., ::-1] / 255
        g = (grade(rgb)[..., ::-1] * 255).astype(np.uint8); rows.append(np.vstack([f, g]))
    cv2.imwrite(sys.argv[1], np.hstack(rows))
