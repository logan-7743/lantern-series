# Code touch-ups of the drawn keys so the Lantern module matches ep04/ref/lantern_glasses.png: ONE gold module, on the wearer's RIGHT temple arm
# (front view: viewer's LEFT).  Stray gold on the other arm is painted frame-dark; a missing nub is drawn.  Originals are kept in gen/raw/.
import os, shutil, numpy as np
from PIL import Image
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep04/scene5/gen/'
os.makedirs(G + 'raw', exist_ok=True)
DARK = {'logan_arms': [(807, 150, 822, 157)], 'logan_on': [(1008, 362, 1024, 388)], 'siyu_holds': [(256, 516, 284, 529)]}
NUB = {'logan_arms': (632, 183, 639, 193), 'dodge': (430, 231, 436, 241)}      # x0 y0 x1 y1 of the small ribbed gold nub
for k in sorted(set(DARK) | set(NUB)):
    if not os.path.exists(G + f'raw/{k}.png'): shutil.copy(G + k + '.png', G + f'raw/{k}.png')
    a = np.array(Image.open(G + f'raw/{k}.png').convert('RGB')).astype(np.float32) / 255
    for x0, y0, x1, y1 in DARK.get(k, []):
        r = a[y0:y1, x0:x1]; gold = (r[..., 0] - r[..., 2] > 0.16) & (r[..., 0] > 0.42)
        lum = r.mean(2, keepdims=True)
        r[gold] = (np.array([0.21, 0.2, 0.19], np.float32) * (0.75 + lum * 0.5))[gold]
    if k in NUB:
        x0, y0, x1, y1 = NUB[k]
        for y in range(y0, y1):
            rib = 0.78 if (y - y0) % 3 == 2 else 1.0
            for x in range(x0, x1):
                sh = 1.0 - 0.25 * abs((x - x0) / max(1, x1 - x0 - 1) - 0.35)
                a[y, x] = np.array([0.86, 0.66, 0.24], np.float32) * rib * sh
        a[y0 - 1, x0:x1] = a[y0 - 1, x0:x1] * 0.45; a[y1, x0:x1] = a[y1, x0:x1] * 0.45; a[y0:y1, x0 - 1] = a[y0:y1, x0 - 1] * 0.55
    Image.fromarray((a * 255 + 0.5).astype(np.uint8)).save(G + k + '.png'); print('fixed', k)
