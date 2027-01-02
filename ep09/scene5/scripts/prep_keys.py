# After the drawings arrive: split the two-panel drawing, mask the hands that lie on the paper, and repair small things in source pixels (gold barrel, pink ear).   usage: prep_keys.py
import os, json, numpy as np, cv2
_R = os.environ.get('LANTERN_ROOT') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); G = _R + '/ep09/scene5/gen/'
os.makedirs(G + 'layers', exist_ok=True); os.makedirs(G + 'raw', exist_ok=True); F = G + 'layers/keys_done.json'; done = json.load(open(F)) if os.path.exists(F) else []
rd = lambda k: cv2.imread(G + k + '.png')
def once(tag, key):
    """True the first time; keeps the model's own drawing in gen/raw"""
    if tag in done or not os.path.exists(G + key + '.png'): return False
    if not os.path.exists(G + f'raw/{key}.png'): cv2.imwrite(G + f'raw/{key}.png', rd(key))
    done.append(tag); return True
if once('split', 'form_pair'):
    im = rd('form_pair'); cv2.imwrite(G + 'form_top.png', im[2:764, 2:1022]); cv2.imwrite(G + 'form_bot.png', im[772:1534, 2:1022])
def cut(k, polys, rect):
    """a hand in front of the paper: GrabCut inside rect, seeded with polygons (1 = hand, 0 = not)"""
    im = rd(k); x0, y0, x1, y1 = rect; s = im[y0:y1, x0:x1]; m = np.full(s.shape[:2], cv2.GC_PR_BGD, np.uint8)
    for lab, p in polys: cv2.fillPoly(m, [np.int32(p) - (x0, y0)], cv2.GC_FGD if lab else cv2.GC_BGD)
    cv2.grabCut(s, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK); o = np.zeros(im.shape[:2], np.uint8); o[y0:y1, x0:x1] = ((m == 1) | (m == 3)); return cv2.morphologyEx(cv2.morphologyEx(o, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
def paint(k, poly, col, shade=True):
    im = rd(k).astype(np.float32); m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(np.array(poly) * 16)], 255, cv2.LINE_AA, 4); a = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), .5)[..., None]
    l = im.mean(2, keepdims=True); l = l / max(1, l[m > 127].mean()) if shade else 1; cv2.imwrite(G + k + '.png', np.clip(im * (1 - a) + np.float32(col) * np.clip(l, .6, 1.5) * a, 0, 255).astype(np.uint8))
def barrel(k, a, b, w, dim=1.0):
    """the small gold cylinder on his RIGHT temple arm where the model left it out: outline, gold, a light line on top, a shadow below, two rings (drawn at 8x)"""
    im = rd(k); a, b = np.float32(a), np.float32(b); x0, y0 = np.int32(np.minimum(a, b)) - 14; x1, y1 = np.int32(np.maximum(a, b)) + 14; Z = 8; s = cv2.resize(im[y0:y1, x0:x1], None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC); d = (b - a) / np.linalg.norm(b - a); n = np.float32([-d[1], d[0]])
    if n[1] < 0: n = -n
    P = lambda t, o: (a + d * t + n * o - (x0, y0)) * Z; Ln = float(np.linalg.norm(b - a)); C = lambda *c: tuple(float(v) * dim for v in c)
    def box(t0, t1, o0, o1, c): cv2.fillPoly(s, [np.int32([P(t0, o0), P(t1, o0), P(t1, o1), P(t0, o1)])], c, cv2.LINE_AA)
    h = w / 2; box(-.9, Ln + .9, -h - .9, h + .9, C(18, 26, 40)); box(0, Ln, -h, h, C(52, 160, 226)); box(0, Ln, h * .35, h, C(30, 104, 168)); box(0, Ln, -h * .72, -h * .3, C(160, 232, 255))
    for t in (Ln * .22, Ln * .78): box(t - .35, t + .35, -h, h, C(22, 60, 100))
    im[y0:y1, x0:x1] = cv2.resize(s, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); cv2.imwrite(G + k + '.png', im)
BARREL = {'all': ((599.5, 219), (605.5, 216.8), 3.4), 'lg_live': ((994.5, 190.3), (1002.5, 191.8), 4.6)}
if __name__ == '__main__':
    for k, (a, b, w) in BARREL.items():
        if once('b_' + k, k): barrel(k, a, b, w)
    if once('which', 'lg_which'): paint('lg_which', [(845.5, 210.5), (857.5, 215.5), (855.5, 223.5), (844.5, 218.5)], (50, 42, 40))      # gold on his LEFT temple arm: wrong side, back to grey
    if once('year', 'lg_year'): paint('lg_year', [(991.5, 389), (1012, 385), (1013.5, 396.5), (993, 403)], (56, 50, 46), shade=False)                 # the same, wrong side
    if once('ear', 'tl_cut'):                                                          # she has heard herself: the ear goes pink, nothing else does
        im = rd('tl_cut').astype(np.float32); m = np.zeros(im.shape[:2], np.float32); cv2.ellipse(m, (816, 236), (19, 36), -8, 0, 360, 1, -1, cv2.LINE_AA); m = cv2.GaussianBlur(m, (0, 0), 3) * (im.mean(2) > 70); m = cv2.GaussianBlur(m, (0, 0), 1)[..., None] * .62
        cv2.imwrite(G + 'tl_cut.png', np.clip(im * (1 - m) + im * np.float32([.80, .66, 1.10]) * m, 0, 255).astype(np.uint8))
    if os.path.exists(G + 'form_top.png'):
        h = cut('form_top', [(1, [(552, 4), (642, 4), (640, 200), (600, 240), (560, 270), (556, 370), (546, 360), (532, 260), (505, 230), (502, 170), (535, 90)]), (0, [(310, 90), (480, 90), (490, 300), (530, 420), (310, 420)]), (0, [(660, 100), (740, 100), (745, 420), (570, 420), (580, 300), (660, 220)])], (440, 0, 720, 440)); cv2.imwrite(G + 'layers/form_top_hand.png', h * 255); v = rd('form_top'); v[h > 0] = v[h > 0] // 3 + np.uint8([120, 40, 120])
        g = cut('form_bot', [(1, [(690, 335), (815, 335), (810, 455), (680, 445)]), (1, [(730, 290), (900, 290), (905, 410), (800, 420), (735, 400)]), (0, [(300, 90), (640, 90), (660, 690), (290, 690)]), (0, [(680, 475), (780, 490), (780, 690), (660, 690)]), (0, [(660, 90), (740, 90), (745, 235), (660, 300)])], (620, 200, 1000, 520)); cv2.imwrite(G + 'layers/form_bot_hand.png', g * 255); u = rd('form_bot'); u[g > 0] = u[g > 0] // 3 + np.uint8([120, 40, 120]); cv2.imwrite(_R + '/ep09/scene5/qc/m_hands.jpg', np.hstack([v, u]))
    json.dump(done, open(F, 'w'))
