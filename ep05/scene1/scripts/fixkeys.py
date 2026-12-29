# Code touch-ups of the drawn keys (ep05 scene 1): soften scribbled cup print, draw the ticket stub in the last wide, and make the Lantern module match ep05/ref/lantern_glasses.png: ONE gold module, on the wearer's RIGHT temple arm
# (front view: viewer's LEFT).  Stray gold on the other arm is painted frame-dark; a missing nub is drawn.  Originals are kept in gen/raw/.
import os, shutil, numpy as np
from PIL import Image
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep05/scene1/gen/'
os.makedirs(G + 'raw', exist_ok=True)
DARK = {}
SEG = {'cheek': [((935, 335), (959, 328), 8)]}     # stray gold bands on the WRONG temple arm (his left): painted over along the arm, frame-dark
NUB = {'cheek': (552, 385, 559, 395), 'logan_rest': (645, 207, 651, 217), 'logan_ticket': (517, 180, 523, 189)}      # x0 y0 x1 y1 of the small ribbed gold nub
BLUR = {'wide': [(118, 585, 270, 700)], 'wide_end': [(118, 675, 272, 775)], 'hop': [(118, 675, 272, 775)], 'seat5': [(0, 655, 105, 735)]}     # scribbled pseudo-print on the noodle cups: softened so nothing reads as text
STUB = {'wide_end': [(871, 590), (888, 594), (885, 612), (868, 608)]}                 # the ticket, still in his LEFT fist (the drawing left it out)
import cv2
for k in sorted(set(DARK) | set(NUB) | set(BLUR) | set(STUB) | set(SEG)):
    if not os.path.exists(G + f'raw/{k}.png'): shutil.copy(G + k + '.png', G + f'raw/{k}.png')
    a = np.array(Image.open(G + f'raw/{k}.png').convert('RGB')).astype(np.float32) / 255
    for x0, y0, x1, y1 in DARK.get(k, []):
        r = a[y0:y1, x0:x1]; gold = (r[..., 0] - r[..., 2] > 0.16) & (r[..., 0] > 0.42)
        lum = r.mean(2, keepdims=True)
        r[gold] = (np.array([0.21, 0.2, 0.19], np.float32) * (0.75 + lum * 0.5))[gold]
    for p0, p1, w_ in SEG.get(k, []):
        cv2.line(a, p0, p1, (0.13, 0.15, 0.18), w_, cv2.LINE_AA)
    if k in NUB:
        x0, y0, x1, y1 = NUB[k]
        for y in range(y0, y1):
            rib = 0.78 if (y - y0) % 3 == 2 else 1.0
            for x in range(x0, x1):
                sh = 1.0 - 0.25 * abs((x - x0) / max(1, x1 - x0 - 1) - 0.35)
                a[y, x] = np.array([0.86, 0.66, 0.24], np.float32) * rib * sh
        a[y0 - 1, x0:x1] = a[y0 - 1, x0:x1] * 0.45; a[y1, x0:x1] = a[y1, x0:x1] * 0.45; a[y0:y1, x0 - 1] = a[y0:y1, x0 - 1] * 0.55
    for x0, y0, x1, y1 in BLUR.get(k, []):
        m = np.zeros(a.shape[:2], np.float32); m[y0:y1, x0:x1] = 1; m = cv2.GaussianBlur(m, (0, 0), 6)[..., None]
        a = a * (1 - m) + cv2.GaussianBlur(a, (0, 0), 1.4) * m
    if k in STUB:
        q = np.array(STUB[k], np.float32); S_ = 4
        lay = np.zeros((a.shape[0] * 0 + 200 * S_, 200 * S_, 4), np.float32); o = q.min(0) - 20
        p = ((q - o) * S_).astype(np.int32)
        cv2.fillPoly(lay, [p], (0.86, 0.66, 0.68, 1.0))
        mid = ((p[0] + p[3]) // 2, (p[1] + p[2]) // 2)
        cv2.fillPoly(lay, [np.array([mid[0], mid[1], p[2], p[3]], np.int32)], (0.6, 0.7, 0.82, 1.0))
        cv2.polylines(lay, [p], True, (0.16, 0.12, 0.12, 1.0), 5, cv2.LINE_AA)
        lay = cv2.resize(lay, (200, 200), interpolation=cv2.INTER_AREA); ox, oy = int(o[0]), int(o[1])
        reg = a[oy:oy + 200, ox:ox + 200]; al = lay[..., 3:4]; reg[:] = reg * (1 - al) + lay[..., :3] * 0.72 * al
    Image.fromarray((a * 255 + 0.5).astype(np.uint8)).save(G + k + '.png'); print('fixed', k)
