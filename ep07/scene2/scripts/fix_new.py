# Free repairs on new drawings (always from gen/raw, so it can be re-run): gold off the wearer's LEFT temple, grey-blue eyes, and the sofa man in ring_wide who came out as 白师父.
import numpy as np, cv2, os
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../gen/'); rd = lambda k: cv2.imread(G + 'raw/' + k + '.png').astype(np.float32)
def goldmask(im, box):
    x0, y0, x1, y1 = box; r = im[y0:y1, x0:x1]; h = cv2.cvtColor(r / 255, cv2.COLOR_BGR2HSV); return ((h[..., 0] > 32) & (h[..., 0] < 60) & (h[..., 1] > 0.5)).astype(np.float32)
im = rd('logan_excuse'); poly = np.int32([(682, 244), (722, 237), (724, 243), (684, 253)]); m = np.zeros(im.shape[:2], np.float32); cv2.fillPoly(m, [poly], 1, cv2.LINE_AA); m = cv2.GaussianBlur(m, (0, 0), 0.6)[..., None]
g = im.mean(2, keepdims=True); im = im * (1 - m) + (g * 0.30 + np.float32([14, 8, 8])) * m; cv2.imwrite(G + 'logan_excuse.png', im.clip(0, 255).astype(np.uint8))
im = rd('logan_sign')
for cx, cy in ((473, 239), (564, 221)):
    r = im[cy - 12:cy + 13, cx - 13:cx + 14]; lum = r.mean(2, keepdims=True); sat = (r.max(2, keepdims=True) - r.min(2, keepdims=True)) / (r.max(2, keepdims=True) + 1); yy, xx = np.mgrid[-12:13, -13:14]
    a = np.clip(1.6 - np.hypot(xx, yy - 1) / 7.5, 0, 1)[..., None] * np.clip((200 - lum) / 60, 0, 1) * np.clip((0.42 - sat) / 0.10, 0, 1) * (yy > -8)[..., None]; im[cy - 12:cy + 13, cx - 13:cx + 14] = r * (1 - a) + np.clip(lum * np.float32([1.17, 1.03, 0.84]), 0, 255) * a
cv2.imwrite(G + 'logan_sign.png', im.clip(0, 255).astype(np.uint8))
im = rd('ring_wide')
def pm(pts, b=0.5):
    m = np.zeros(im.shape[:2], np.float32); cv2.fillPoly(m, [np.int32(pts)], 1); return cv2.GaussianBlur(m, (0, 0), b)[..., None]
lum = im.mean(2, keepdims=True); sat = im.max(2, keepdims=True) - im.min(2, keepdims=True); green = (im[..., 1:2] - im[..., 2:3] > 6)
hair = pm([(76, 450), (76, 424), (84, 416), (94, 414), (108, 416), (118, 426), (119, 440), (112, 432), (100, 424), (92, 430), (88, 446)]) * (sat < 34) * ~green
im = im * (1 - hair) + (lum * 0.34 + 4) * hair
beard = pm([(102, 457), (111, 457), (112, 469), (102, 469)]) * (sat < 40) * ~green; im = im * (1 - beard) + (lum * 0.36) * beard
jac = pm([(96, 484), (134, 484), (134, 548), (100, 548)]); brown = jac * np.clip((im[..., 2:3] - im[..., 0:1] - 4) / 10, 0, 1); im = im * (1 - brown) + np.float32([52, 48, 47]) * brown
bun = pm([(66, 404), (100, 404), (100, 416), (92, 417), (85, 420), (80, 425), (66, 427)]); wall = cv2.GaussianBlur(np.tile(im[404:430, 50:64].mean((0, 1)), (1, 1, 1)), (1, 1), 0); im = im * (1 - bun) + np.float32(wall).reshape(1, 1, 3) * bun
for x0, y0, x1, y1 in ((114, 642, 125, 656), (184, 636, 200, 649), (288, 626, 300, 638), (212, 630, 222, 640)):
    r = im[y0:y1, x0:x1]; g = r.mean(2); med = np.median(r[g < np.percentile(g, 60)], 0); a = np.clip((g - np.percentile(g, 45)) / 18, 0, 1)[..., None]; im[y0:y1, x0:x1] = r * (1 - a) + med * a
cv2.imwrite(G + 'ring_wide.png', im.clip(0, 255).astype(np.uint8))
