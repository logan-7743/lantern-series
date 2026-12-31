# key_hard: the two ring lamps cut by the mirrored widening are redrawn round. Run after prep_keys.py hard.
import cv2, numpy as np
def lamps(k, L, R, w, col, soft, m0, m1):
    p = f'../gen/layers/key_{k}.png'; i = cv2.imread(p).astype(np.float32); y, x = np.mgrid[0:i.shape[0], 0:i.shape[1]].astype(np.float32)
    for cx, cy in L:
        r = np.hypot(x - cx, y - cy); ring = (r > m1) & (r < m1 + 8); g = np.median(i[ring], 0)
        glow = g + np.array(col) * .55 * np.clip(np.exp(-((r - R) / 26) ** 2) - np.exp(-((m1 - R) / 26) ** 2), 0, 1)[..., None]
        core = cv2.GaussianBlur(np.clip((w - np.abs(r - R)) / 3 + .5, 0, 1).astype(np.float32), (0, 0), soft)[..., None]
        new = glow * (1 - core) + np.array([col[0] + 100, col[1] + 105, 254.]) * core; m = np.clip((m1 - r) / (m1 - m0), 0, 1)[..., None]
        i = i * (1 - m) + new * m
    cv2.imwrite(p, i.clip(0, 255).astype(np.uint8))
import sys
if 'hard' in sys.argv: lamps('hard', ((142, 868), (1678, 868)), 62, 9, (150, 146, 144), 1.5, 94, 116)
if 'ankle' in sys.argv: lamps('ankle', ((142, 669), (1678, 716)), 58, 13, (132, 142, 150), 4, 96, 124)
