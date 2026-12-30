# exec'd by prep_keys.py: measured repairs (source px, BGR).
def raw(k): p = G + f'raw/{k}.png'; return cv2.imread(p if os.path.exists(p) else G + f'{k}.png')
def goldmask(sub): h = cv2.cvtColor(sub, cv2.COLOR_BGR2HSV); return ((h[..., 0] > 10) & (h[..., 0] < 32) & (h[..., 1] > 95) & (h[..., 2] > 90)).astype(np.uint8)
def ungold(im, box):                                                         # a second gold hinge on the wrong side -> dark grey like the frame
    x0, y0, x1, y1 = box; sub = im[y0:y1, x0:x1]; m = goldmask(sub)
    m = cv2.GaussianBlur(cv2.dilate(m, np.ones((2, 2), np.uint8)).astype(np.float32), (0, 0), 0.6)[..., None]; g = sub.mean(2, keepdims=True) * 0.42 * np.array([1.12, 1.0, 0.95]); sub[:] = (sub * (1 - m) + g * m).astype(np.uint8)
def stroke(im, pts, w, col, a=1.0):
    Z = 4; p = np.array(pts, np.float32); t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; from scipy.interpolate import PchipInterpolator as Pc; tt = np.linspace(0, t[-1], 80); q = np.stack([Pc(t, p[:, 0])(tt), Pc(t, p[:, 1])(tt)], 1)
    x0, y0 = np.floor(q.min(0) - 8).astype(int); x1, y1 = np.ceil(q.max(0) + 8).astype(int); m = np.zeros(((y1 - y0) * Z, (x1 - x0) * Z), np.float32); cv2.polylines(m, [np.int32((q - [x0, y0] + 0.5) * Z)], False, 1.0, int(round(w * Z)), cv2.LINE_AA)
    m = cv2.resize(m, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)[..., None] * a; im[y0:y1, x0:x1] = (im[y0:y1, x0:x1] * (1 - m) + np.array(col, np.float32) * m + 0.5).astype(np.uint8)
def barrel(im, p, q, w):
    """a small ribbed gold barrel between two points."""
    p, q = np.float32(p), np.float32(q); d = (q - p) / np.linalg.norm(q - p); n = np.float32([-d[1], d[0]]); stroke(im, [p - d * 0.6, q + d * 0.6], w + 2.2, (22, 30, 38)); stroke(im, [p, q], w, (52, 138, 192)); stroke(im, [p - n * w * 0.22, q - n * w * 0.22], w * 0.26, (130, 200, 236))
    for u in (0.33, 0.67): c = p + (q - p) * u; stroke(im, [c - n * w * 0.5, c + n * w * 0.5], 1.1, (30, 84, 128))
RIM = (46, 40, 38)
def f16(im):
    stroke(im, [(690, 318.5), (703, 319.5)], 13, (44, 38, 36))
    for l in ([(399, 340), (401, 365), (410, 385), (418, 395), (435, 400.5), (470, 399.5), (495, 393), (508, 378), (513, 350)], [(561, 338), (564, 360), (572, 380), (585, 391), (620, 393), (650, 390), (667, 383), (676, 365), (679, 340)]): stroke(im, l, 3.0, RIM)
def pmask(sh, poly, e=0.7): m = np.zeros(sh[:2], np.uint8); cv2.fillPoly(m, [np.int32(np.array(poly) * 8)], 1, cv2.LINE_8, 3); return cv2.GaussianBlur(m.astype(np.float32), (0, 0), e)[..., None]
def fhand(im):
    fl = im[:, ::-1].copy(); T = np.float32([[1, 0, 1540 - (im.shape[1] - 1)], [0, 1, -5]]); fl = cv2.warpAffine(fl, T, im.shape[1::-1])      # mirrored about the bridge: the barrel lands on the other hinge
    a = pmask(im.shape, [(1108, 409), (1112, 407), (1140, 408), (1141, 450), (1138, 453), (1110, 453), (1107, 449)])
    d = pmask(im.shape, [(388, 424), (396, 413), (408, 411), (441, 409), (441, 459), (404, 458), (392, 466)]); g = np.linspace(64, 36, im.shape[0] * 0 + 60); col = np.zeros((im.shape[0], 1, 3), np.float32); col[:] = np.array([44, 38, 36]); col[405:465] = g[:, None, None] * np.array([1.12, 0.98, 0.95])
    im[:] = (im * (1 - d) + col * d).astype(np.uint8); stroke(im, [(396, 415), (408, 413), (440, 411)], 1.6, (132, 122, 112)); im[:] = (im * (1 - a) + fl * a).astype(np.uint8)
    for (x, y, an) in ((388, 716, 18), (395, 727, 24), (384, 731, 12), (391, 741, 20)):                    # tooth marks, tip of the LEFT arm
        c, s_ = np.cos(np.radians(an)), np.sin(np.radians(an)); stroke(im, [(x - 4.5 * c, y - 4.5 * s_), (x + 4.5 * c, y + 4.5 * s_)], 3.4, (28, 24, 22)); stroke(im, [(x - 4 * c, y - 4 * s_ + 1.6), (x + 4 * c, y + 4 * s_ + 1.6)], 1.5, (214, 206, 200))
def f23(im):
    a = pmask(im.shape, [(804, 287), (827, 290), (835, 294), (836, 299), (840, 316), (800, 316), (802, 300)], 0.8); row = cv2.GaussianBlur(im[318:324].astype(np.float32).mean(0, keepdims=True), (5, 1), 0); im[:] = (im * (1 - a) + row * a).astype(np.uint8)
    stroke(im, [(835, 289), (836, 298), (839, 309)], 2.6, RIM); barrel(im, (722, 263), (728, 268), 4.5)
def f_landed(im):
    s_ = raw('air3'); m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([(808, 474), (841, 478), (835, 536), (797, 533), (803, 500)])], 1); reg = s_.astype(int); red = ((reg[..., 2] - reg[..., 1] > 22) | (reg.max(2) < 60) | (reg.min(2) > 120)) & (m > 0); phone = ((reg[..., 2] > 95) & (reg[..., 2] - reg[..., 1] > 25)) & (m > 0); phone = cv2.morphologyEx(phone.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); phone = cv2.dilate(phone, np.ones((3, 3), np.uint8)); phone[533:] = 0
    T = np.float32([[1, 0, -16], [0, 1, 7]]); a = cv2.GaussianBlur(cv2.warpAffine(phone, T, im.shape[1::-1]).astype(np.float32), (0, 0), 0.7)[..., None]; im[:] = (im * (1 - a) + cv2.warpAffine(s_, T, im.shape[1::-1]) * a).astype(np.uint8)
    brow(im)
def brow(im, a=(262, 122), b=(309, 116)):
    """the red line across the thin spy's forehead, only where skin shows between the hair."""
    m = np.zeros(im.shape[:2], np.float32); cv2.line(m, a, b, 1.0, 4, cv2.LINE_AA); I = im.astype(np.float32); skin = ((I[..., 2] > 120) & (I[..., 2] - I[..., 0] > 25)).astype(np.float32); m = cv2.GaussianBlur(m * skin, (0, 0), 0.7)[..., None] * 0.85; im[:] = (I * (1 - m) + np.array([48, 40, 176]) * m).astype(np.uint8)
def f8(im):
    brow(im); reg = im[120:170, 1094:1146].copy(); m = (reg.max(2) < 62).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = cv2.morphologyEx((lab == 1 + st[1:, 4].argmax()).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)); m[40:] = 0
    dst = im[112:162, 1122:1174]; sky = (dst[..., 0].astype(int) - dst[..., 2] > 60).astype(np.uint8); a = cv2.GaussianBlur((m * sky).astype(np.float32), (0, 0), 0.7)[..., None]; dst[:] = (dst * (1 - a) + reg * a).astype(np.uint8)
def noband(im):                                                              # the second gold hinge (HIS left arm) goes back to frame grey
    stroke(im, [(907, 355.5), (919, 356.5)], 7, (52, 54, 56)); a = pmask(im.shape, [(921.5, 345.5), (937, 351), (935.5, 368.5), (921, 362.5)], 0.7); im[:] = (im * (1 - a) + np.array([57, 54, 52]) * a).astype(np.uint8); stroke(im, [(921, 346), (937, 351.5)], 1.3, (128, 124, 120))
def f19(im): noband(im); barrel(im, (505, 395), (517, 381), 11)
def f14(im):                                                                 # a hard two-lobed highlight on the nose -> one soft one
    m = np.zeros(im.shape[:2], np.uint8); cv2.ellipse(m, (911, 335), (15, 14), 0, 0, 360, 1, -1); im[:] = cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA); stroke(im, [(911, 329), (911.5, 337)], 5, (206, 218, 240), 0.45)
FIX.update({'logan16': f16, 'logan20': lambda im: (stroke(im, [(687, 292), (694.5, 292)], 13, (44, 38, 36)), stroke(im, [(671, 279.5), (678, 281)], 4, (44, 38, 36))), 'hand16': fhand, 'logan23': f23, 'landed': f_landed, 'spies8': f8, 'air3': lambda im: brow(im), 'tap19': f19, 'tap18b': noband, 'siyu14': f14})

# handshake3: the redraw with HIS LEFT arm shaking the hand; the head stays from handshake2 (same place to 0.3 px) so its mouth patch still fits
def fh3(im):
    o = cv2.imread(G + 'handshake2.png'); m = np.zeros(im.shape[:2], np.float32); cv2.fillPoly(m, [np.int32([(405, 135), (548, 135), (556, 205), (546, 222), (532, 300), (520, 318), (470, 326), (405, 326)])], 1.0); m = cv2.GaussianBlur(m, (0, 0), 1.6)[..., None]; im[:] = (im * (1 - m) + o * m + 0.5).astype(np.uint8)
FIX['handshake3'] = fh3
# the plaster he always wears on his nose, missing from the two action drawings
def plaster(im, q, dots=2):
    Z = 8; q = np.float32(q); x0, y0 = np.floor(q.min(0) - 4).astype(int); x1, y1 = np.ceil(q.max(0) + 4).astype(int); f = lambda p: np.int32((np.float32(p) - [x0, y0] + 0.5) * Z)
    s_ = lambda m: cv2.resize(m, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)[..., None]; o = np.zeros(((y1 - y0) * Z, (x1 - x0) * Z), np.float32); b = o.copy()
    cv2.fillPoly(b, [f(q)], 1.0, cv2.LINE_AA); cv2.polylines(b, [f(q)], True, 1.0, 10, cv2.LINE_AA); cv2.polylines(o, [f(q)], True, 1.0, 15, cv2.LINE_AA); o = cv2.dilate(o, np.ones((5, 5))); sub = im[y0:y1, x0:x1].astype(np.float32)
    sub = sub * (1 - s_(o) * 0.75) + np.float32([52, 66, 92]) * s_(o) * 0.75; g = np.linspace(1.0, 0.86, y1 - y0, dtype=np.float32)[:, None, None]; sub = sub * (1 - s_(b)) + np.float32([214, 224, 232]) * g * s_(b); im[y0:y1, x0:x1] = np.clip(sub, 0, 255).astype(np.uint8)
_a, _l = FIX.get('air3', lambda im: None), FIX.get('landed', lambda im: None)
FIX['air3'] = lambda im: (_a(im), plaster(im, [(1411.5, 455.5), (1417.5, 453.8), (1427, 463), (1421.5, 466.5)]))[0]
FIX['landed'] = lambda im: (_l(im), plaster(im, [(1277.5, 711.5), (1283, 712.5), (1289.5, 720.5), (1285, 722.5)]))[0]
