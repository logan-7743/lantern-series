# counter_A: the model gave 石脸's far jab hand a BLACK glove, which reads as a third hand of Logan's. Recoloured to his light grey in code (no image call). Keeps rejected/counter_A_before_glove.png.
import os, sys, shutil
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../ref/scripts'))
from paths import CAND as C
import numpy as np, cv2
b = C + 'rejected/counter_A_before_glove.png'
if not os.path.exists(b): shutil.copy(C + 'counter_A.png', b)
im = cv2.imread(b).astype(np.float32); x0, y0, x1, y1 = 1028, 172, 1140, 222; c = im[y0:y1, x0:x1]; B, G, R = c[..., 0], c[..., 1], c[..., 2]; lum = c.mean(2)
P = [(296, 234), (330, 236), (430, 246), (500, 250), (556, 288), (556, 326), (524, 352), (516, 390), (440, 398), (350, 394), (304, 386)]      # the black part, measured on a 4x zoom of (960, 120)
S = 8; pm = np.zeros(((y1 - y0) * S, (x1 - x0) * S), np.uint8); cv2.fillPoly(pm, [np.int32([((960 + x / 4 - x0) * S, (120 + y / 4 - y0) * S) for x, y in P])], 255); pm = cv2.resize(pm, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
skin = np.clip((R - B - 26) / 16, 0, 1); a = (pm * (1 - skin))[..., None]; sm = cv2.bilateralFilter(lum.astype(np.float32), 5, 14, 1.6)
t = np.interp(sm, [8, 17, 24, 34, 60, 100, 160], [16, 40, 96, 112, 142, 168, 196])[..., None]; col = t * np.float32([1.0, .97, .98])
im[y0:y1, x0:x1] = c * (1 - a) + col * a; cv2.imwrite(C + 'counter_A.png', im.clip(0, 255).astype(np.uint8))
if len(sys.argv) > 1: cv2.imwrite(sys.argv[1], cv2.resize(np.hstack([cv2.imread(b)[120:270, 960:1160], im[120:270, 960:1160].astype(np.uint8)]), None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC))
