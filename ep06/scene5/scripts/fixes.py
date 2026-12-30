# exec'd by prep_keys.py: measured repairs (source px).
def gold(im, x, y, s, ang, w=0.42):
    a = np.zeros(im.shape[:2], np.float32); c, n = np.cos(np.radians(ang)), np.sin(np.radians(ang)); p = lambda d: tuple(int(v * 8) for v in (x + c * d, y + n * d))
    cv2.line(a, p(-s / 2), p(s / 2), 1.0, max(2, int(round(s * w))), cv2.LINE_AA, 3); a = cv2.GaussianBlur(a, (0, 0), 0.4)[..., None]; im[:] = (im * (1 - a) + np.array([60, 160, 214]) * a).astype(np.uint8)
def ungold(im, box):                                                         # a second gold hinge on the wrong side -> dark grey like the frame
    x0, y0, x1, y1 = box; sub = im[y0:y1, x0:x1]; h = cv2.cvtColor(sub, cv2.COLOR_BGR2HSV); m = ((h[..., 0] > 12) & (h[..., 0] < 32) & (h[..., 1] > 95) & (h[..., 2] > 90)).astype(np.uint8)
    m = cv2.GaussianBlur(cv2.dilate(m, np.ones((2, 2), np.uint8)).astype(np.float32), (0, 0), 0.6)[..., None]; g = sub.mean(2, keepdims=True) * 0.42 * np.array([1.12, 1.0, 0.95]); sub[:] = (sub * (1 - m) + g * m).astype(np.uint8)
def line(im, p, q, col, w):
    a = np.zeros(im.shape[:2], np.float32); cv2.line(a, tuple(int(v * 8) for v in p), tuple(int(v * 8) for v in q), 1.0, w, cv2.LINE_AA, 3); a = a[..., None] * 0.9; im[:] = (im * (1 - a) + np.array(col) * a).astype(np.uint8)
def clean(im, *boxes):
    m = np.zeros(im.shape[:2], np.uint8)
    for (x0, y0, x1, y1) in boxes: m[y0:y1, x0:x1] = 1
    im[:] = cv2.inpaint(im, m, 4, cv2.INPAINT_TELEA)
def ash(im):
    """the fat spy sits in ash: his own pixels pulled toward pale grey inside a hand-measured outline; face a little less, so the eyes stay readable."""
    m = np.zeros(im.shape[:2], np.float32); cv2.fillPoly(m, [np.int32([(590, 612), (720, 612), (718, 700), (800, 735), (840, 790), (836, 860), (806, 965), (770, 960), (768, 860), (735, 830), (728, 905), (690, 960), (630, 950), (610, 870), (560, 828), (470, 822), (430, 850), (385, 860), (345, 760), (350, 720), (440, 700), (470, 735), (590, 720)])], 1.0); cv2.fillPoly(m, [np.int32([(324, 834), (384, 834), (384, 925), (324, 925)]), np.int32([(745, 850), (815, 850), (815, 940), (745, 940)])], 1.0)
    gm = np.where(m > 0, cv2.GC_PR_FGD, cv2.GC_BGD).astype(np.uint8); core = cv2.erode((m > 0).astype(np.uint8), np.ones((41, 41), np.uint8)); gm[core > 0] = cv2.GC_FGD
    cv2.grabCut(im, gm, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK); g1 = ((gm == 1) | (gm == 3)).astype(np.uint8); g1 = cv2.morphologyEx(cv2.morphologyEx(g1, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); m = g1.astype(np.float32)
    m = cv2.GaussianBlur(m, (0, 0), 1.2); f = np.zeros_like(m); cv2.ellipse(f, (654, 688), (46, 58), 0, 0, 360, 1.0, -1); f = cv2.GaussianBlur(f, (0, 0), 6)
    r = np.random.default_rng(4); n = cv2.GaussianBlur(r.normal(0, 1, im.shape[:2]).astype(np.float32), (0, 0), 5); n = n / np.abs(n).max(); a = (m * (0.70 - 0.18 * f) * (0.88 + 0.3 * n))[..., None].clip(0, 0.92)
    I = im.astype(np.float32); g = (I.mean(2, keepdims=True) * 0.80 + 78) * np.array([1.0, 0.985, 0.975]); im[:] = np.clip(I * (1 - a) + g * a, 0, 255).astype(np.uint8)
S0 = FIX['summit']
FIX.update({
 'summit': lambda im: (S0(im), line(im, (326, 118.5), (335, 119.5), (30, 26, 26), 2)),
 'bai': lambda im: (gold(im, 1138, 486.5, 5, 10), clean(im, (454, 580, 467, 597))),
 'grab': lambda im: (ungold(im, (740, 280, 775, 330))),
 'bite': lambda im: (ungold(im, (948, 210, 975, 245))),
 'eave': lambda im: gold(im, 749.5, 529, 6, -55, 0.6),
 'burner': ash,
})
