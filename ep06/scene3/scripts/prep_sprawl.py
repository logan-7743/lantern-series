# Row 13 key from the owner's chosen candidate ep06/cand/sprawl_C.png.  Only the cheek (streaks -> a flat, soft-edged print of four short fingers) and the eye (squint) change; every other pixel is untouched.
import numpy as np, cv2
from PIL import Image
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/'
a = np.array(Image.open(E + 'cand/sprawl_C.png').convert('RGB')); src = a.copy()
x0, y0, x1, y1, Z = 300, 310, 500, 480, 6
c = cv2.resize(a[y0:y1, x0:x1], None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC)
# 1 streaks out: the cheek patch is filled from its own smooth skin
m = np.zeros(c.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([(425, 610), (560, 522), (585, 560), (590, 668), (490, 735), (430, 650)])], 255)
c = cv2.inpaint(c, m, 9, cv2.INPAINT_TELEA); sk = cv2.GaussianBlur(c, (0, 0), 12); mf = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 5)[..., None]; c = (c * (1 - mf) + sk * mf).astype(np.uint8)
# 2 the print: four short fingers side by side, pointing at the nose, flat red, soft edge
k = np.zeros(c.shape[:2], np.float32)
for i, ln in enumerate((52, 66, 62, 46)):
    cx, cy = 520 + 3 * i, 545 + i * 40; th = np.radians(-14 + 3 * i); d = np.array([np.cos(th), np.sin(th)]) * ln
    cv2.line(k, (int(cx - d[0]), int(cy - d[1])), (int(cx + d[0]), int(cy + d[1])), 1.0, 29, cv2.LINE_AA)
halo = cv2.GaussianBlur(k, (0, 0), 24) * 0.35; k = np.clip(cv2.GaussianBlur(k, (0, 0), 6.5) * 0.54 + halo * 0.5, 0, 0.66)[..., None]
c = c * (1 - k) + np.array([206, 66, 56]) * k
# 3 squint: the lower lid comes up over the lower half of the eye
skin = c[480:492, 400:420].reshape(-1, 3).mean(0); lid = np.zeros(c.shape[:2], np.float32)
cv2.fillPoly(lid, [np.int32([(322, 434), (345, 431), (375, 430), (405, 429), (436, 426), (432, 446), (395, 462), (345, 458), (322, 448)])], 1.0, cv2.LINE_AA); lid = cv2.GaussianBlur(lid, (0, 0), 1.5)[..., None]
c = c * (1 - lid) + skin * lid
c = np.ascontiguousarray(c.astype(np.uint8)); cv2.polylines(c, [np.int32([(326, 435), (350, 432), (380, 431), (410, 430), (438, 425)])], False, (58, 32, 26), 4, cv2.LINE_AA)
for p in ([(446, 424), (466, 416)], [(446, 434), (468, 436)], [(340, 470), (372, 476), (404, 468)]): cv2.polylines(c, [np.int32(p)], False, (140, 88, 62), 3, cv2.LINE_AA)
small = cv2.resize(c, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
mm = np.zeros(a.shape[:2], np.uint8)                                          # paste back only the cheek and the eye
cv2.fillPoly(mm, [np.int32([(x0 + p[0] / Z, y0 + p[1] / Z) for p in ((410, 500), (600, 480), (625, 700), (500, 752), (410, 700))])], 1); cv2.fillPoly(mm, [np.int32([(x0 + p[0] / Z, y0 + p[1] / Z) for p in ((312, 405), (475, 400), (480, 490), (312, 490))])], 1)
a[y0:y1, x0:x1] = np.where(mm[y0:y1, x0:x1, None] == 1, small, a[y0:y1, x0:x1])
Image.fromarray(a).save(E + 'scene3/gen/sprawl.png'); d = np.abs(a.astype(int) - src).max(2); ys, xs = np.where(d > 0); print('changed box', xs.min(), ys.min(), xs.max(), ys.max(), 'px', len(xs))
Image.fromarray(np.hstack([src[320:470, 310:490], a[320:470, 310:490]])).resize((1440, 600), Image.LANCZOS).save(E + 'scene3/qc/sprawl_face.jpg')
