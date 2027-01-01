# Quiet lines: the edited open mouths came out as wide as a shout. Squeeze a mouth patch vertically about the closed mouth line (skin is flat there, so nothing else changes).
# usage: quiet.py   (run after prep_patches.py; it always starts from prep_patches' own output, kept as <key>.full.png)
import cv2, os, sys, shutil, numpy as np
from prep_crops import CROPS
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../gen/layers/')
SQ = {'nlogan_open': (0.62, 379), 'nbai_open': (0.70, 374), 'nwide_open': (0.72, 334), 'rabbit_open': (0.70, 328), 'tree_open': (0.80, 407)}      # key: (vertical scale, source y of the closed mouth line)
def lip(k, p, x, y):
    """where the open mouth runs into the lower edge of the edit ellipse the model had no room for the lip line: ink it along that edge."""
    src, _, e = CROPS[k][:3]; b = cv2.imread(G + '../' + src + '.png').astype(float); P = 3; p = cv2.copyMakeBorder(p, P, P, P, P, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)); x -= P; y -= P
    cx, cy, rx, ry = e[:4]; a = np.radians(e[4] if len(e) > 4 else 0); th = np.radians(np.arange(*ARC.get(k, (8, 173)), 1.0)); on = []; pts = []
    for t in th:
        q = lambda r: (cx + r * (rx * np.cos(t) * np.cos(a) - ry * np.sin(t) * np.sin(a)), cy + r * (rx * np.cos(t) * np.sin(a) + ry * np.sin(t) * np.cos(a)))
        u, v = q(0.88); c = p[int(round(v - y)), int(round(u - x)), :3].astype(float); g = b[int(round(cy + ry * 1.25)), int(round(cx))]; on.append(np.abs(c - g).max() > 60); pts.append(q(0.95))
    on = np.convolve(np.pad(np.array(on, float), 6, 'edge'), np.ones(13) / 13, 'valid'); Z = 8; h, w = p.shape[:2]; m = np.zeros((h * Z, w * Z), np.uint8)
    for i in range(len(pts) - 1):
        if on[i] > 0.8: cv2.line(m, *[(int((u - x + .5) * Z), int((v - y + .5) * Z)) for u, v in pts[i:i + 2]], 255, max(1, int(Z * max(1.3, rx * 0.045))), cv2.LINE_AA)
    m = cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA).astype(float)[..., None] / 255; o = p.astype(float); o[..., :3] = o[..., :3] * (1 - m) + np.array(INK) * m; o[..., 3:] = np.maximum(o[..., 3:], m * 255); return np.clip(o, 0, 255).astype(np.uint8), x, y
INK = (20, 24, 40)
ARC = {"nbai_open": (38, 142), "nwide_open": (42, 140), "pig_open": (38, 142), "ground_open": (12, 150)}
NOLIP = tuple(k for k in CROPS if k not in ARC)      # the other mouths have their own lip line
for k in sys.argv[1:] or [k for k in CROPS if k in SQ or k in ARC]:
    f, y0 = SQ.get(k, (1.0, 0))
    if not os.path.exists(G + k + '.png'): continue
    if not os.path.exists(G + k + '.full.png') or os.path.getmtime(G + k + '.full.png') < os.path.getmtime(G + k + '.txt'): shutil.copy2(G + k + '.png', G + k + '.full.png'); shutil.copy2(G + k + '.txt', G + k + '.full.txt')
    p = cv2.imread(G + k + '.full.png', -1); x, y = map(int, open(G + k + '.full.txt').read().split()); p, x, y = (p, x, y) if k in NOLIP else lip(k, p, x, y); h, w = p.shape[:2]
    cv2.imwrite(G + k + '.png', cv2.resize(p, (w, max(1, round(h * f))), interpolation=cv2.INTER_AREA)); open(G + k + '.txt', 'w').write(f'{x} {round(y0 + (y - y0) * f)}'); os.utime(G + k + '.full.png'); print('quiet', k)
