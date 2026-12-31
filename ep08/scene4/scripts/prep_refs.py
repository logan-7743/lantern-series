# Packed reference sheets for the image orders (one attached picture instead of two or three saves money): ref/ sheets cut and laid side by side -> gen/refs/cast*.png
# castN = Logan WITHOUT glasses + Siyu + the roof;  castG = Logan WITH glasses + Lu Ye + the roof;  castW = four people for the wide.   The sheet's slap mark and bump are painted out and the sunburn painted in, so that the model copies the right face.
import os, sys
import numpy as np, cv2
_R = os.environ.get('LANTERN_ROOT') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
REF = _R + '/ep08/ref/'; O = _R + '/ep08/scene4/gen/refs/'
def rd(n): return cv2.imread(REF + n + '.png')
def fit(im, w, h, bg=(196, 192, 190)):
    k = min(w / im.shape[1], h / im.shape[0]); r = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); c = np.full((h, w, 3), bg, np.uint8); y, x = (h - r.shape[0]) // 2, (w - r.shape[1]) // 2; c[y:y + r.shape[0], x:x + r.shape[1]] = r; return c
def heal(im, x0, y0, x1, y1, grow=5):
    p = 16; s = im[y0 - p:y1 + p, x0 - p:x1 + p].copy(); lab = cv2.cvtColor(s, cv2.COLOR_BGR2LAB).astype(np.float32); a = lab[..., 1]; b = np.median(np.r_[a[:p].ravel(), a[-p:].ravel()]); m = (a > b + 4).astype(np.uint8); m[:p] = m[-p:] = 0; m[:, :p] = m[:, -p:] = 0
    im[y0 - p:y1 + p, x0 - p:x1 + p] = cv2.inpaint(s, cv2.dilate(m, np.ones((grow, grow), np.uint8)), 5, cv2.INPAINT_TELEA)
def burn(im, blobs):
    """an even warm pink-red over nose, cheekbones and forehead; only skin pixels."""
    m = np.zeros(im.shape[:2], np.float32)
    for cx, cy, rx, ry, a in blobs: q = np.zeros_like(m); cv2.ellipse(q, (cx, cy), (rx, ry), 0, 0, 360, a, -1); m = np.maximum(m, cv2.GaussianBlur(q, (0, 0), min(rx, ry) * .35))
    f = im.astype(np.float32) / 255; skin = ((f[..., 2] - f[..., 0] > .10) & (f[..., 2] > .62)).astype(np.float32); m = (m * cv2.GaussianBlur(skin, (0, 0), 1))[..., None]; im[:] = np.clip((f * (1 - m) + f * np.float32([.66, .60, 1.0]) * m) * 255, 0, 255).astype(np.uint8)
if __name__ == '__main__':
    os.makedirs(O, exist_ok=True); roof = rd('set_roof_day')
    n = rd('logan_ep06_noglasses'); heal(n, 1165, 215, 1240, 275, 9); heal(n, 1275, 375, 1335, 470, 9); heal(n, 262, 70, 300, 100); heal(n, 300, 110, 330, 150); heal(n, 605, 80, 645, 114); heal(n, 655, 120, 690, 160)
    B = [(1190, 270, 120, 45, .42), (1185, 400, 44, 60, .52), (1100, 410, 60, 30, .42), (1290, 410, 62, 30, .42)]; burn(n, B)
    g = rd('logan_ep05'); burn(g, B)
    cv2.imwrite(O + 'logan_n.png', n); cv2.imwrite(O + 'logan_g.png', g)
    siyu = rd('siyu_phone')[0:1024, 500:1260]; ly = rd('luye'); dm = rd('dama')
    def cast(lg, right, name):
        c = np.full((1024, 1536, 3), (196, 192, 190), np.uint8); c[:640, :960] = fit(lg, 960, 640); c[:640, 960:] = fit(right, 576, 640); c[640:, :576 * 1] = 60; c[640:, 0:576] = fit(roof, 576, 384); c[640:, 576:1536] = fit(roof[250:850, 850:1536], 960, 384); cv2.imwrite(O + name + '.png', c)
    cast(n, siyu, 'castN'); cast(g, ly[:, 60:1536], 'castG')
    c = np.full((1024, 1536, 3), (196, 192, 190), np.uint8); c[:512, :768] = fit(g, 768, 512); c[:512, 768:] = fit(ly, 768, 512); c[512:, :420] = fit(siyu, 420, 512); c[512:, 420:850] = fit(dm[:, :480], 430, 512); c[512:, 850:] = fit(roof, 686, 512); cv2.imwrite(O + 'castW.png', c)
