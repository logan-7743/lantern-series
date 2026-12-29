# Code touch-ups of the drawn keys so the Lantern module matches ep05/ref/lantern_glasses.png: ONE gold module, on the wearer's RIGHT temple arm
# (front view: viewer's LEFT).  Stray gold on the other arm is painted frame-grey (a measured polygon, filled with the frame colour sampled next
# to it); a missing nub is drawn.  Originals are kept in gen/raw/.
import os, shutil, numpy as np, cv2
from PIL import Image
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep05/scene2/gen/'
os.makedirs(G + 'raw', exist_ok=True)
# key: [(polygon in source px, (x, y) of a frame pixel to copy the colour from)]
DARK = {'logan_pinch': [([(813, 341.5), (823, 341), (823, 350.5), (813, 351)], (830, 346))],
        'logan_eat': [([(942, 319), (954, 320.5), (954, 331), (942, 329.5)], (937, 324))],
        'logan_blank': [([(769, 221), (792, 225), (792, 231.5), (769, 227.5)], (764, 222))],
        'logan_lump': [([(954, 324), (959, 324), (959, 330), (954, 330)], (966, 323))]}
NUB = {'logan_pinch': (434, 390, 440, 398)}      # x0 y0 x1 y1 of the small ribbed gold nub
for k in sorted(set(DARK) | set(NUB)):
    if not os.path.exists(G + f'raw/{k}.png'): shutil.copy(G + k + '.png', G + f'raw/{k}.png')
    a = np.array(Image.open(G + f'raw/{k}.png').convert('RGB')).astype(np.float32) / 255
    for poly, (sx, sy) in DARK.get(k, []):
        col = np.median(a[sy - 1:sy + 2, sx - 2:sx + 3].reshape(-1, 3), 0)
        m = np.zeros(a.shape[:2], np.float32); cv2.fillPoly(m, [np.int32(np.array(poly) * 16)], 1.0, cv2.LINE_AA, 4)
        a = a * (1 - m[..., None]) + col * m[..., None]
    if k in NUB:
        x0, y0, x1, y1 = NUB[k]
        for y in range(y0, y1):
            rib = 0.78 if (y - y0) % 3 == 2 else 1.0
            for x in range(x0, x1):
                sh = 1.0 - 0.25 * abs((x - x0) / max(1, x1 - x0 - 1) - 0.35)
                a[y, x] = np.array([0.86, 0.66, 0.24], np.float32) * rib * sh
        a[y0 - 1, x0:x1] = a[y0 - 1, x0:x1] * 0.45; a[y1, x0:x1] = a[y1, x0:x1] * 0.45; a[y0:y1, x0 - 1] = a[y0:y1, x0 - 1] * 0.55
    Image.fromarray((a * 255 + 0.5).astype(np.uint8)).save(G + k + '.png'); print('fixed', k)
