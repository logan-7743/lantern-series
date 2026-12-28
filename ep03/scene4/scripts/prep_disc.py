# v2: the opening insert reuses scene 3's crushed-disc drawing (ep03/scene3/gen/disc_palm.png) as a rigid opaque cutout on this scene's own concrete
# (a clean patch of gen/phone.png's floor, mirrored), so the flattened puck is one drawing across scenes 3 and 4.  -> gen/disc_v2.png (1920x1080)
import numpy as np, cv2
from PIL import Image
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep03/'
src = np.array(Image.open(E + 'scene3/gen/disc_palm.png').convert('RGB'))
x0, y0 = 640, 400; crop = src[y0:620, x0:900].copy()
mask = np.zeros(crop.shape[:2], np.uint8); bgd = np.zeros((1, 65), np.float64); fgd = np.zeros((1, 65), np.float64)
cv2.grabCut(cv2.cvtColor(crop, cv2.COLOR_RGB2BGR), mask, (70, 48, 136, 110), bgd, fgd, 8, cv2.GC_INIT_WITH_RECT)
m = ((mask == 1) | (mask == 3)).astype(np.uint8)
lum = crop.astype(np.float32).mean(2) / 255; sat = (crop.max(2).astype(np.float32) - crop.min(2)) / 255
cf = crop.astype(np.float32) / 255; R_, G_, B_ = cf[..., 0], cf[..., 1], cf[..., 2]
m &= ((lum < 0.24) | ((R_ - B_ > 0.13) & (G_ - B_ > 0.075))).astype(np.uint8)      # keep only gold or near-black: drops the palm skin and its shadow
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
cnt, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); m[:] = 0; cv2.drawContours(m, cnt, -1, 1, -1)
ys, xs = np.where(m); bx0, bx1, by0, by1 = xs.min() - 3, xs.max() + 4, ys.min() - 3, ys.max() + 4
cut = crop[by0:by1, bx0:bx1].astype(np.float32) / 255; a = m[by0:by1, bx0:bx1].astype(np.float32)
# the wisp of smoke that crosses the disc in scene 3 is pale grey: pull those pixels back toward the gold around them (the puck is cold now)
g = (cut.max(2) - cut.min(2) < 0.11) & (cut.mean(2) > 0.33) & (a > 0)
if g.any():
    fill = cv2.inpaint((cut * 255).astype(np.uint8), (cv2.dilate(g.astype(np.uint8), np.ones((3, 3), np.uint8)) * 255), 3, cv2.INPAINT_TELEA).astype(np.float32) / 255
    cut = np.where(g[..., None], fill, cut)
S = 2.3
cut = cv2.resize(cut, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC); a = cv2.resize(a, None, fx=S, fy=S, interpolation=cv2.INTER_LINEAR)
a = cv2.GaussianBlur((a > 0.5).astype(np.float32), (0, 0), 0.9)         # binary alpha, ~1 px edge
cut = cut * np.array([0.80, 0.86, 0.95], np.float32) * 0.92             # cold tube light instead of the warm palm
fl = np.array(Image.open(E + 'scene4/gen/phone.png').convert('RGB'))[0:428, 0:760][:, ::-1]
fl = cv2.resize(fl, (1920, 1080), interpolation=cv2.INTER_CUBIC).astype(np.float32) / 255
h, w = a.shape; cx, cy = 960, 600; X, Y = cx - w // 2, cy - h // 2
sh = np.zeros((1080, 1920), np.float32); sh[Y + 10:Y + 10 + h, X + 8:X + 8 + w] = a; sh = cv2.GaussianBlur(sh, (0, 0), 7) * 0.62     # a small hard-ish contact shadow
fl = fl * (1 - sh[..., None])
reg = fl[Y:Y + h, X:X + w]; fl[Y:Y + h, X:X + w] = reg * (1 - a[..., None]) + cut * a[..., None]
Image.fromarray((np.clip(fl, 0, 1) * 255).astype(np.uint8)).save(E + 'scene4/gen/disc_v2.png'); print('disc_v2', w, h)
