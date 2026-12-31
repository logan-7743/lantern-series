# Logan's shouting mouth came back taller than the patch ellipse: scale it about its own centre so its whole outline fits. Run after tiles.py split sheet1, before prep_patches.py.
import cv2, os, shutil
from prep_crops import CROPS, A
p, raw = A + 'crops/fist_open.png', A + 'raw/fist_open.png'
if not os.path.exists(raw): shutil.copy(p, raw)
_, (x0, y0, s), e = CROPS['fist_open'][:3]; f = 1024 / s
im = cv2.imread(raw); ex, ey = (e[0] - x0) * f, (e[1] - y0) * f
mx, my, mw, mh = 513, 527, 280, 224                       # mouth in the edited crop, measured
kx, ky = min(1, 1.56 * e[2] * f / mw), min(1, 1.56 * e[3] * f / mh); print(kx, ky, ex, ey)
import numpy as np
cv2.imwrite(p, cv2.warpAffine(im, np.float32([[kx, 0, ex - kx * mx], [0, ky, ey - ky * my]]), (1024, 1024), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE))
