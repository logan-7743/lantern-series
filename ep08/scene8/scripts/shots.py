# ------------------------------------------------------------------ measured on the drawings (source px)
sys.path.insert(0, _R + '/ep08/ref/scripts')
import ui8
# the contract, in code
CONTR = ui8.contract_paper('star')
def _creases(p):
    """two soft folds, as on the paper by her suitcase."""
    h, w = p.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); g = np.ones((h, w), np.float32)
    for v, ax in ((h / 2, yy), (w / 2, xx)): d = ax - v; g *= 1 - 0.10 * np.exp(-np.abs(d + 5) / 5) * (d < 0) + 0.03 * np.exp(-np.abs(d - 5) / 7) * (d > 0); g *= 1 - 0.025 * (d > 0)
    return p * g[..., None]
CONTR = _creases(CONTR)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'plates.py')).read())
C = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cams.json')))             # camera moves: (centre x, centre y, zoom) at the start and the end of each shot
def hold(t):
    """a camera held by hand on a still roof: a slow drift, nothing else moves."""
    return 0.09 * math.sin(2 * math.pi * t / 7.3), (3.0 * math.sin(2 * math.pi * t / 5.1), 2.2 * math.sin(2 * math.pi * t / 3.7 + 0.6))
def cam(src, name, u, t, sh=(0, 0)):
    a, b = C[name]; r, s = hold(t); return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), rot=r, sh=(s[0] + sh[0], s[1] + sh[1]))
def shot(name, key, t, *ids, u=None, sh=(0, 0)): return cam(lids(key, t, *ids), name, U(name, t) if u is None else u, t, sh)
def cardc(row, x, y): return ui8.card_layer(**ui8.CARDS[row], x=x, y=y)
CARD_P = cardc('8.7', 520, 70); CARD_Z = cardc('8.11', 36, 70)
COUNTER = ui8.counter_layer(at=(64, 60)); COUNT0 = ui8.counter_layer(at=(64, 60))
# ------------------------------------------------------------------ rows 1-4
def S_sweep(t, t0):
    q = sum(3.0 * math.exp(-(t - k) * 7) * math.sin((t - k) * 22) for k in STROKES if t > k)
    return shot('sweep', 'sweep', t, u=ease_io((t - t0) / (BAG0 - t0)), sh=(q, 0))[0]
def S_bag(t, t0): return shot('bag', 'bag', t)[0]
# the contract, in code, on a paper lit by the drawing of his hand on paper (its light and grain)
def S_page(t, t0):
    k = ease_io((t - t0 - 0.9) / 1.9); r, s = hold(t); z = 0.815 + 0.03 * (t - t0) / 3.1; dr = 26 * (1 - ease_out((t - t0) / 0.35))
    bg = view(IM['bag_b'], W / 2, H / 2 + 60 * k, 1.12, rot=r)[0]; x0 = W / 2 - 500 * z; y0 = 14 + dr                # everything down to her name stays above the captions
    a_ = math.radians(-0.7 + r * 2); M = np.float32([[z * math.cos(a_), -z * math.sin(a_), x0 + s[0]], [z * math.sin(a_), z * math.cos(a_), y0 + s[1]]])
    p = cv2.warpAffine(CONTR, M, (W, H), flags=cv2.INTER_LINEAR); a = cv2.warpAffine(np.ones(CONTR.shape[:2], np.float32), M, (W, H)); sd = cv2.GaussianBlur(np.roll(np.roll(a, 16, 0), 14, 1), (0, 0), 14)[..., None] * 0.6
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); lamp = 0.97 - 0.10 * np.clip((xx / W - 0.3) ** 2 + (yy / H - 0.2) ** 2, 0, 1)
    return bg * (1 - sd) * (1 - a[..., None]) + p * lamp[..., None] * np.float32([1.0, 0.965, 0.89]) * a[..., None]
FZ = 2.02                                                       # the contract line 只签一人 at reading size on the big sheet
def S_fing(t, t0):
    r, s = hold(t); z = FZ * (1 + 0.02 * (t - t0) / 3.2); cx, cy = 500, 842
    M = np.float32([[z, 0, W / 2 - cx * z + s[0]], [0, z, H / 2 - cy * z + s[1]]]); p = cv2.warpAffine(CONTR, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) * LAMP
    # where his fingertip rests: under each character while he reads it, on the contract's own coordinates
    f = ui8.F(130); w = [f.getlength('只签一人'[:i + 1]) for i in range(4)]; ctr = [80 + (a + b) / 2 for a, b in zip([0] + w[:3], w)]; ly = 800
    kt = [(L['03'] - 0.30, ctr[0]), (L['03'] + wt('03', '签') + 0.38, ctr[1]), (L['03'] + wt('03', '一') - 0.05, ctr[2]), (L['03'] + wt('03', '人') - 0.02, ctr[3])]
    fx_, u = ctr[0], 1.0
    for i, (k, x) in enumerate(kt):
        if t >= k: q = ease_io((t - k) / 0.17); fx_ = lerp(kt[i - 1][1] if i else ctr[0], x, q); u = q
    lift = 10 * math.sin(math.pi * u) if t >= kt[0][0] else 0; en = ease_out((t - t0 - 0.05) / 0.32); X, Y = pt(M, fx_, ly); return put_hand(p, X, Y + (1 - en) * 620 - lift)
def S_read(t, t0):
    img = shot('read', 'read', t, '04')[0]
    return counter(img, t)
def counter(img, t):
    if t < COUNT: return img
    return comp(img, COUNTER, min(1, (t - COUNT) / 0.12)) if t > COUNT + 0.12 else comp(img, COUNTER, (t - COUNT) / 0.12)
# ------------------------------------------------------------------ rows 5-9
def S_door(t, t0):
    img = shot('door', 'door', t, '05')[0]; return counter(img, t) if t < COUNT + 2.7 else img
def S_pock(t, t0): return shot('pock', 'pocket', t)[0]
def S_afr(t, t0): return shot('afr', 'lafraid', t, '06')[0]
def S_safr(t, t0): return card_in(shot('safr', 'safraid', t, '07')[0], CARD_P, t, CARD_PA, (760, 157))
def S_lisn(t, t0): return shot('lisn', 'lafraid', t)[0]
def S_give(t, t0): return shot('give', 'lgive', t, '08')[0]
def S_sgiv(t, t0): return shot('sgiv', 'sgive', t, '09')[0]
def S_hold(t, t0): return shot('hold', 'hold', t)[0]
def tw(img, M, t):
    """a few of the city's windows are not quite steady."""
    r = np.random.default_rng(8); m = np.zeros((H, W), np.float32)
    for i in range(26):
        x, y = pt(M, r.uniform(0, 1536), r.uniform(690, 860)); a = max(0.0, math.sin(t * r.uniform(1.5, 3.5) + r.uniform(0, 6)) - 0.4)
        if 0 <= x < W and 0 <= y < H: cv2.circle(m, (int(x), int(y)), 3, float(a), -1, cv2.LINE_AA)
    return np.clip(img + cv2.GaussianBlur(m, (0, 0), 2.2)[..., None] * np.float32([1, .8, .45]) * 0.9, 0, 1)
def S_city(t, t0): img, M = shot('city', 'city', t); return tw(img, M, t)
# ------------------------------------------------------------------ rows 11-14
def S_fold(t, t0):
    q = 5 * math.exp(-(t - CREASE) * 8) if t > CREASE else 0
    return card_in(shot('fold', 'foldh', t, sh=(0, q))[0], CARD_Z, t, CARD_ZHE, (200, 157))
def S_eng(t, t0): return shot('eng', 'engin', t, '12')[0]
def S_lstay(t, t0):
    img, M = shot('lstay', 'lstay', t, '13')
    for i, (x, y, s) in enumerate(SPK_AT): img = gold_glint(img, *pt(M, x, y), t, SPARK + 0.13 * i, s)
    return img
def gold_glint(img, x, y, t, t0, s):
    u = (t - t0) / 0.75
    if u < 0 or u > 1: return img
    m = np.zeros((H, W), np.float32); star(m, x, y, s * math.sin(math.pi * u), 0.0); return over(over(img, np.float32([1, .78, .3]), np.clip(cv2.GaussianBlur(m, (0, 0), 8), 0, 1)), np.float32([1, .93, .68]), m)
def S_sstay(t, t0): return shot('sstay', 'sstay', t, '14')[0]
# ------------------------------------------------------------------ row 15: two paper planes, folded in code from the two printed papers
def plane(img, x, y, s, yaw, pitch, roll, kind, light=1.0, bent=0.0):
    """a paper plane as flat, opaque folded facets.  kind: 'star' = hers (contract: a blue corner, one wing bent), 'tick' = his (gold edges, flaps, rudder)."""
    P3 = {'n': (1.15, 0, 0), 'l': (-.85, .62, .10), 'r': (-.85, -.62, .10 + .22 * bent), 'cl': (-.85, .07, .03), 'cr': (-.85, -.07, .03), 'k': (-.80, 0, -.34), 'kn': (.1, 0, -.20)}
    if kind == 'tick': P3.update({'l': (-.85, .58, .04), 'r': (-.85, -.58, .04), 'fl': (-1.02, .55, .16), 'fr': (-1.02, -.55, .16), 'cfl': (-1.02, .10, .14), 'cfr': (-1.02, -.10, .14), 'rt': (-1.02, 0, .30), 'rb': (-.55, 0, .02)})
    cy_, sy_, cp, sp, cr, sr = math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch), math.cos(roll), math.sin(roll)
    Rm = np.array([[cy_, -sy_, 0], [sy_, cy_, 0], [0, 0, 1]]) @ np.array([[cp, 0, -sp], [0, 1, 0], [sp, 0, cp]]) @ np.array([[1, 0, 0], [0, cr, -sr], [0, sr, cr]])
    Q = {k: Rm @ np.array(v, float) for k, v in P3.items()}; tilt = math.radians(20); pr = lambda q: (x + s * q[0], y - s * (q[2] * math.cos(tilt) + q[1] * math.sin(tilt)))         # seen from a little above
    cream = np.array([.97, .93, .83]); F3 = [(('n', 'k', 'kn'), cream * .72), (('n', 'cl', 'k'), cream * .74), (('n', 'cr', 'k'), cream * .80), (('n', 'l', 'cl'), cream), (('n', 'r', 'cr'), cream)]
    if kind == 'tick': F3 += [(('l', 'fl', 'cfl', 'cl'), cream * .86), (('r', 'fr', 'cfr', 'cr'), cream * .86), (('rb', 'cl', 'rt'), cream * .8)]
    dep = lambda q: q[1] * math.cos(tilt) - q[2] * math.sin(tilt); F3.sort(key=lambda f: -np.mean([dep(Q[k]) for k in f[0]])); Z = 3; bx = int(s * 1.7) + 8; ox, oy = int(x) - bx, int(y) - bx; n = 2 * bx * Z
    im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); lt = np.array([-.35, .3, .89]); T_ = lambda p: ((p[0] - ox) * Z, (p[1] - oy) * Z); lw = max(3, int(Z * s * .018)); ink = (70, 52, 44, 255)
    for ks, c in F3:
        a, b, e = (Q[k] for k in ks[:3]); nn = np.cross(b - a, e - a); nn = nn / (np.linalg.norm(nn) + 1e-9); sh = .74 + .26 * abs(float(nn @ lt)); col = tuple(int(255 * v) for v in np.clip(c * sh * light * np.array([1, .97, .93]), 0, 1)) + (255,)
        pts = [T_(pr(Q[k])) for k in ks]; d.polygon(pts, fill=col); d.line(pts + [pts[0]], fill=ink, width=lw, joint='curve')
        if kind == 'star' and ks in (('n', 'l', 'cl'), ('n', 'r', 'cr')): wg = lambda f, v: T_(pr(Q['n'] * (1 - f) + f * (Q[ks[1]] * (1 - v) + Q[ks[2]] * v))); d.polygon([wg(.80, 0), wg(1, 0), wg(1, 1), wg(.80, 1)], fill=tuple(int(v * light) for v in (74, 82, 160)) + (255,))
        if kind == 'tick' and ks in (('n', 'l', 'cl'), ('n', 'r', 'cr')):        # the red stamp of the ticket, as a frame with three strokes
            wg = lambda f, v: T_(pr(Q['n'] * (1 - f) + f * (Q[ks[1]] * (1 - v) + Q[ks[2]] * v))); red = tuple(int(v * light) for v in (196, 34, 30)) + (255,); b4 = [wg(.64, .2), wg(.94, .2), wg(.94, .8), wg(.64, .8)]; d.line(b4 + [b4[0]], fill=red, width=lw, joint='curve')
            for f_ in (.72, .79, .86): d.line([wg(f_, .34), wg(f_, .66)], fill=red, width=int(lw * 1.5))
        if kind == 'tick' and ks in (('n', 'l', 'cl'), ('n', 'r', 'cr')): d.line([T_(pr(Q['n'] * .97 + Q[ks[1]] * .03)), T_(pr(Q[ks[1]]))], fill=tuple(int(v * light) for v in (190, 134, 28)) + (255,), width=int(lw * 3))
    A = np.array(im.resize((2 * bx, 2 * bx), Image.LANCZOS)).astype(np.float32) / 255; x0, y0 = max(0, ox), max(0, oy); x1, y1 = min(W, ox + 2 * bx), min(H, oy + 2 * bx)
    if x1 <= x0 or y1 <= y0: return img
    A = A[y0 - oy:y1 - oy, x0 - ox:x1 - ox]; out = img.copy(); out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - A[..., 3:]) + A[..., :3] * A[..., 3:]; return out
def bez(p, u): a, b, c, d = map(np.array, p); return (1 - u) ** 3 * a + 3 * (1 - u) ** 2 * u * b + 3 * (1 - u) * u * u * c + u ** 3 * d
def S_throw(t, t0):
    base = IM['throw']; img, M = cam(base, 'throw', U('throw', t), t); clean = img; v = t - REL
    if v < 0: v = 0.0
    # his: a little hop forward, then straight down behind the parapet
    hx, hy = THR['his']; py = THR['wall']; T1 = 0.34
    if v <= T1: x, y, pit = hx + 26 * v / T1, hy - 26 * math.sin(math.pi * 0.5 * v / T1), 0.35
    else: w = v - T1; x, y, pit = hx + 26 + 4 * w, hy - 26 + 1500 * w * w * 0.62, 0.35 - min(1.85, w * 9)
    if y < py + 40: X, Y = pt(M, x, y); img = plane(img, X, Y, 74 * (1 - 0.18 * min(1, v)), math.radians(62) if pit > 0 else math.radians(80), pit, 0.0, 'tick', 0.92)
    # hers: crooked, wobbling, out and away to the right
    u = clamp01(v / 2.5); u1 = u ** 0.8; q = bez(THR['hers'], u1); wob = math.sin(v * 7.5) * (0.35 + 0.2 * u); X, Y = pt(M, q[0] + 10 * math.sin(v * 7.5), q[1] + 7 * math.sin(v * 9)); img = plane(img, X, Y, 78 * (1 - 0.52 * u1), math.radians(60 - 95 * u1), 0.25 - 0.3 * u + 0.1 * math.sin(v * 6), wob, 'star', 0.95, 1.0)
    m = cv2.warpAffine(FRONT, M, (W, H), flags=cv2.INTER_LINEAR)[..., None]; return img * (1 - m) + clean * m                       # both of them, and the wall, stay in front of the planes
def S_fly(t, t0):
    img, M = shot('fly', 'city', t); img = tw(img, M, t); u = clamp01((t - t0) / (EDGE0 - t0)); q = bez([(-140, 560), (520, 60), (1000, 640), (2010, 250)], 0.04 + 0.90 * u); v = t - t0
    return plane(img, q[0], q[1] + 16 * math.sin(v * 5.2), 205 * (1 - 0.42 * u), math.radians(-6 + 14 * math.sin(v * 1.7)), 0.12 * math.cos(v * 2.4) - 0.05, 0.42 * math.sin(v * 3.3) - 0.12, 'star', 0.98, 1.0)
def S_edge(t, t0): return shot('edge', 'edge', t, '16')[0]
def S_laugh(t, t0): j = 3.2 * abs(math.sin((t - t0) * 2 * math.pi * 2.1)) * math.exp(-(t - t0) * 0.5); return shot('laugh', 'laugh', t, sh=(0, -j))[0]
def S_van(t, t0): v = t - t0; return shot('van', 'van', t, u=0.93 * ease_io((v - 0.45) / 1.45) + 0.07 * v / 3.3)[0]        # he looks up, then the camera goes in to what is under his wiper
