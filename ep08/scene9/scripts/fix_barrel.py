# The ONE gold barrel of the glasses belongs on HIS RIGHT temple arm (viewer's left).  WIPE: recolour gold drawn on the wrong side to the frame's own dark grey.  ADD: paint the small ribbed barrel where the drawing forgot it.
# The untouched drawing is kept in gen/raw/.   usage: fix_barrel.py [key ...]
import os, sys, shutil, numpy as np, cv2
from PIL import Image
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../gen/')
WIPE = {'logan_read': [((890, 470.5), (900, 466.8), (900.8, 473), (893.5, 479.5))]}
ADD = {'logan_wave': [((853.6, 314.5), (858.8, 314.0), (858.2, 321.5), (854.4, 321.0))], 'logan_plane': [((495.5, 398), (508.5, 386), (512.5, 391), (499.5, 403.5))], 'logan_happy': [((987.2, 410.8), (995.6, 402.2), (999.6, 405.6), (991, 415.6))], 'logan_yes': [((665.2, 271.5), (670.2, 270), (667.2, 280.5), (662.6, 281))]}
def run(k):
    src = G + 'raw/' + k + '.png'
    if not os.path.exists(src): shutil.copy(G + k + '.png', src)
    a = np.array(Image.open(src).convert('RGB')).astype(np.float32); S = 8
    def poly(p): m = np.zeros((a.shape[0], a.shape[1]), np.uint8); x0, y0 = [int(min(q[i] for q in p)) - 4 for i in (0, 1)]; w, h = [int(max(q[i] for q in p)) + 5 - v for i, v in ((0, x0), (1, y0))]; t = np.zeros((h * S, w * S), np.uint8); cv2.fillPoly(t, [np.int32([((x - x0) * S, (y - y0) * S) for x, y in p])], 255); return x0, y0, w, h, cv2.resize(t, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
    for p in WIPE.get(k, []):
        x0, y0, w, h, m = poly(p); r = a[y0:y0 + h, x0:x0 + w]; gold = np.clip((r[..., 0] - r[..., 2] - 38) / 22, 0, 1); skin = np.clip((r[..., 2] - 72) / 20, 0, 1) * (r[..., 0] > 165); g = (cv2.dilate(gold * (1 - skin), np.ones((2, 2))) * m[..., 0])[..., None]; lum = r.mean(2, keepdims=True) / 255; r[:] = r * (1 - g) + np.float32([34, 33, 40]) * (0.75 + 0.5 * lum) * g
    for p in ADD.get(k, []):
        x0, y0, w, h, m = poly(p); r = a[y0:y0 + h, x0:x0 + w]; yy = np.mgrid[y0:y0 + h, x0:x0 + w][0]; rib = np.where(yy % 3 == 0, 0.62, 1.0)[..., None]; r[:] = r * (1 - m) + np.float32([214, 160, 62]) * rib * m
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(G + k + '.png')
for k in sys.argv[1:] or sorted(set(WIPE) | set(ADD)): run(k); print(k)
