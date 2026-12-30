# Ep06 scene 6: cards, HUD, phone pages and one S_<shot>(t, t0) per shot of times.py.   exec'd by render.py
def shift_down(a, k): b = np.zeros_like(a); b[k:] = a[:-k]; return b                   # np.roll would wrap a shadow round to the top edge
OPEN = {'turn': 'turn_open', 'baiface': 'baiface_open', 'handshake3': 'handshake2_open', 'pick': 'pick_open', 'logan7': 'logan7_open', 'spies8': 'spies8_open', 'tuft': 'tuft_open', 'tl_in': 'tl_in_open',
        'siyu14': 'siyu14_open', 'read15': 'read15_open', 'logan16': 'logan16_open', 'face20': 'face20_open'}
for _k, _p in OPEN.items(): IM[_k + '_o'] = patch_on(IM[_k], _p)
GOLD16 = (1124, 430); GOLD19 = (511, 388); TUFT = (830, 60)
# ------------------------------------------------------------------ repairs and sprites made in code
def _ash(im):
    """胖哥 is grey with incense ash: a fixed, blotchy pale dusting on the navy trouser leg (and a little on the boot) of the chosen insert."""
    r = np.random.default_rng(5); h, w = im.shape[:2]; m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.int32([(1105, 0), (1536, 0), (1536, 60), (1400, 330), (1290, 460), (1270, 580), (1130, 560), (920, 450), (990, 330), (1035, 230)])], 1)
    navy = ((im[..., 2] - im[..., 0] > 0.055) & (im[..., 2] < 0.62)).astype(np.uint8) * m; navy = cv2.morphologyEx(navy, cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8)) * m; a = cv2.GaussianBlur(cv2.erode(navy, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 1.4)
    N_ = lambda q: cv2.GaussianBlur(cv2.resize(r.normal(0, 1, q).astype(np.float32), (w, h), interpolation=cv2.INTER_LINEAR), (0, 0), w / q[1] * 0.45) ; big, mid, fine = [x / x.std() for x in (N_((14, 21)), N_((60, 90)), N_((260, 390)))]
    n = 0.45 * big + 0.55 * mid + 0.55 * fine; lum = cv2.GaussianBlur(im, (0, 0), 1.0).mean(2, keepdims=True); d = np.clip(0.34 + 0.20 * n, 0.12, 0.74) * a; grey = np.array([0.60, 0.595, 0.61], np.float32) * (0.62 + 0.9 * lum); im = im * (1 - d[..., None]) + grey * d[..., None]
    b = np.zeros((h, w), np.uint8); cv2.fillPoly(b, [np.int32([(520, 430), (600, 420), (760, 470), (950, 440), (1130, 560), (1100, 780), (900, 760), (700, 690), (560, 560)])], 1); br = ((im[..., 0] - im[..., 2] > 0.09)).astype(np.float32) * b; e = 0.30 * np.clip((n - 0.45) / 0.4, 0, 1) * cv2.GaussianBlur(br, (0, 0), 1.0)
    return np.clip(im * (1 - e[..., None]) + np.array([0.60, 0.59, 0.58], np.float32) * e[..., None], 0, 1).astype(np.float32)
IM['sweep'] = _ash(IM['sweep'])
def _bun():
    x0, y0, x1, y1 = 680, 620, 990, 900; reg = PROPS[y0:y1, x0:x1].copy(); m = np.zeros(reg.shape[:2], np.uint8); cv2.ellipse(m, (148, 138), (139, 118), 0, 0, 360, 1, -1); gm = np.where(m > 0, cv2.GC_PR_FGD, cv2.GC_BGD).astype(np.uint8); core = np.zeros_like(m); cv2.ellipse(core, (148, 135), (120, 98), 0, 0, 360, 1, -1); gm[core > 0] = cv2.GC_FGD
    m2 = np.zeros_like(m); cv2.ellipse(m2, (148, 138), (150, 128), 0, 0, 360, 1, -1); gm[(m2 > 0) & (m == 0)] = cv2.GC_PR_BGD; cv2.grabCut((reg[..., ::-1] * 255).astype(np.uint8), gm, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK)
    a = ((gm == 1) | (gm == 3)).astype(np.uint8); a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); ol = cv2.dilate(a, np.ones((7, 7), np.uint8)); rgb = np.where(a[..., None] > 0, reg, np.array([0.16, 0.12, 0.10], np.float32)); return rgb.astype(np.float32), cv2.GaussianBlur(ol.astype(np.float32), (0, 0), 1.2)
BUN_RGB, BUN_A = _bun()
_f = IM['hand']; _g = np.clip((_f[..., 1] - np.maximum(_f[..., 0], _f[..., 2]) - 0.04) / 0.30, 0, 1); HA = cv2.erode(1 - _g, np.ones((3, 3), np.uint8)); HA = cv2.GaussianBlur(HA, (0, 0), 0.7); HRGB = _f.copy(); HRGB[..., 1] = np.minimum(HRGB[..., 1], np.maximum(HRGB[..., 0], HRGB[..., 2])); HRGB *= np.array([0.86, 0.87, 0.92], np.float32); del _f, _g
def _eyes():
    """白师父's irises as rigid discs behind the drawn lids: only they move (row 12)."""
    im = IM['face20'].copy(); out = []
    for cx, cy, poly in ((661, 446, [(616, 450), (625, 445), (640, 442), (661, 440), (680, 442), (693, 449), (700, 457), (690, 460), (661, 464), (640, 462.5), (625, 457)]), (870, 446, [(914, 450), (905, 445), (890, 442), (870, 440), (850, 442), (838, 449), (831, 457), (842, 460), (870, 464), (892, 462.5), (906, 457)])):
        ap = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(ap, [np.int32(np.array(poly) * 8)], 1, cv2.LINE_8, 3); ap = cv2.GaussianBlur(ap.astype(np.float32), (0, 0), 0.6); yy, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]].astype(np.float32); disc = np.clip(20.5 - np.hypot(xx - cx, yy - cy), 0, 1)
        out.append((IM['face20'].copy(), ap, disc)); a = (ap * np.clip(22 - np.hypot(xx - cx, yy - cy), 0, 1))[..., None]; k = np.clip((yy - 449.5) / 2.0, 0, 1)[..., None]; scl = np.array([0.53, 0.50, 0.51], np.float32) * (1 - k) + np.array([0.86, 0.80, 0.77], np.float32) * k; im = im * (1 - a) + scl * a
    return im.astype(np.float32), out
EYE_BARE, IRIS = _eyes()
def face_eyes(dx):
    im = EYE_BARE.copy(); T = np.float32([[1, 0, dx], [0, 1, 0]])
    for src, ap, disc in IRIS:
        y0, y1, x0, x1 = 425, 480, 590, 940; s_ = cv2.warpAffine(src[y0:y1, x0:x1], T, (x1 - x0, y1 - y0), borderMode=cv2.BORDER_REPLICATE); a = (cv2.warpAffine(disc[y0:y1, x0:x1], T, (x1 - x0, y1 - y0)) * ap[y0:y1, x0:x1])[..., None]; im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - a) + s_ * a
    return im
LENS_L = [(401, 326), (508, 322), (512, 352), (506, 380), (494, 391), (435, 398), (412, 388), (402, 365)]; LENS_R = [(563, 325), (676, 316), (678, 345), (666, 380), (650, 388), (588, 389), (572, 378), (564, 355)]
def goldlens(src, a):
    """the module is awake: a thin gold sheen in both lenses, eyes still clear."""
    m = np.zeros(src.shape[:2], np.uint8); s_ = np.zeros(src.shape[:2], np.float32)
    for p in (LENS_L, LENS_R): cv2.fillPoly(m, [np.int32(p)], 1); x = p[0][0]; cv2.fillPoly(s_, [np.int32([(x + 66, 300), (x + 84, 300), (x + 44, 410), (x + 26, 410)])], 1.0); cv2.fillPoly(s_, [np.int32([(x + 92, 300), (x + 98, 300), (x + 58, 410), (x + 52, 410)])], 1.0)
    mm = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 0.8); w = (mm * (0.10 + 0.24 * cv2.GaussianBlur(s_, (0, 0), 1.0)) * a)[..., None]; return src * (1 - w) + GOLDC * w
def add2(*s): return (sum(v[0] for v in s), sum(v[1] for v in s))
def go(src, a, b, u, sh=(0, 0), rot=0.0): return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), rot=rot, sh=sh)
def path(src, pts, t, sh=(0, 0), rot=0.0):
    """pts: [(time, cx, cy, zoom)] -> smoothed camera through them (whips inside one drawing)."""
    p = pts[0]
    for a, b in zip(pts, pts[1:]):
        if t >= a[0]: u = smooth((t - a[0]) / max(1e-3, b[0] - a[0])); p = (0,) + tuple(lerp(a[i], b[i], u) for i in (1, 2, 3))
    return view(src, p[1], p[2], p[3], rot=rot, sh=sh)
def wind(img, t, a, seed, n=26, ymax=0.12):
    r = np.random.default_rng(seed * 31 + fr(twos(t))); m = np.zeros((H, W), np.float32)          # thin air lines, only in the sky band, never across the figures' bodies
    for _ in range(max(4, n // 2)): y = r.uniform(0, ymax * H); x0 = r.uniform(-200, W); cv2.line(m, (int(x0), int(y)), (int(x0 + r.uniform(200, 900)), int(y)), 1.0, int(r.uniform(1, 4)), cv2.LINE_AA)
    return over(img, np.ones(3, np.float32), cv2.GaussianBlur(m, (0, 0), 0.8) * a)
def heavyblur(img, s=28):
    p = cv2.copyMakeBorder(img, 120, 120, 120, 120, cv2.BORDER_REFLECT); return cv2.GaussianBlur(p, (0, 0), s)[120:-120, 120:-120]
def fl(img, t, a, seed, inner=(0.72, 0.64), cx=960, cy=480):
    if a <= 0: return img
    m_, c_ = focus_lines(t, alpha=a, seed=seed, inner=inner, cx=cx, cy=cy); return over(img, c_, m_)
def dust(img, M, t, t0, ox, oy, n=26, seed=6, rad=120, a=0.6, spread=1.0):
    """a ring of grey ash pushed out along the ground."""
    u = t - t0
    if u < 0: return img
    r = np.random.default_rng(seed); m = np.zeros((H // 4, W // 4), np.float32); k = M[0, 0]
    for i in range(n):
        an = r.uniform(0, 2 * math.pi); rr = r.uniform(0.35, 1.0) * rad * (0.45 + 0.75 * ease_out(u / 0.9)); d_ = r.uniform(140, 420) * spread * ease_out(u / 0.7); x, y = pt(M, ox + math.cos(an) * d_ * 1.3, oy + math.sin(an) * d_ * 0.22 - 30 * u); g = np.zeros_like(m); cv2.circle(g, (int(x / 4), int(y / 4)), max(2, int(rr * k / 4)), 1.0, -1); m = np.maximum(m, g * r.uniform(0.3, 0.9))
    m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 9), (W, H)); return over(img, np.array([0.72, 0.70, 0.68], np.float32), m * a * (1 - 0.7 * clamp01((u - 0.15) / 0.9)))
def _live():
    def dr(im, d):
        x, y, w, h = 1652, 54, 212, 84; d.rounded_rectangle([x, y, x + w, y + h], 42, fill=(215, 40, 45, 235)); dot(d, x + 44, y + h / 2, 17, (255, 255, 255, 255)); d.text((x + 78, y + h / 2), '直播', font=font('heavy', 50), fill=(255, 255, 255, 255), anchor='lm')
    return rgba_layer(dr)
LIVE = _live()
def live(img): return comp(img, LIVE, 1.0)                                   # shots that are HER picture (same corner mark as scene 2)
def crackfx(img, t, t0, x, y, r0=60):
    """a joint going: short jagged white strokes round one point."""
    v = (t - t0) / 0.26
    if not 0 <= v < 1: return img
    m = np.zeros((H, W), np.float32)
    for i in range(9):
        a = i * 0.7 + 0.2; r1, r2 = r0 + 90 * v, r0 + 150 + 150 * v; mid = ((r1 + r2) / 2, a + 0.10); p = [(x + math.cos(b) * q, y + math.sin(b) * q) for q, b in ((r1, a), mid, (r2, a - 0.02))]; cv2.polylines(m, [np.int32(p)], False, 1.0, 8, cv2.LINE_AA)
    img = over(img, np.array([0.10, 0.05, 0.05], np.float32), cv2.dilate(m, np.ones((7, 7), np.uint8)) * (1 - v)); return over(img, np.ones(3, np.float32), m * (1 - v) ** 0.5)
# ------------------------------------------------------------------ cards
def base_card(x, y, w, h, fn):
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110)); d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5); fn(d, x, y)
    return rgba_layer(dr)
def tall_card(x, y, w, han, py, en, hz=116, en2=None):
    """hanzi on top, pinyin and gloss under it (for narrow strips of sky)."""
    def f(d, x, y):
        d.text((x + 30, y + 84), han, font=font('heavy', hz), fill=GOLDT, anchor='lm'); d.text((x + 34, y + 178), py, font=font('song', 50), fill=DARK, anchor='lm'); d.text((x + 34, y + 234), en, font=font('song', 36), fill=MID, anchor='lm')
        if en2: d.text((x + 34, y + 280), en2, font=font('song', 34), fill=MID, anchor='lm')
    return base_card(x, y, w, 318 if en2 else 270, f)
CARD_7 = tall_card(1330, 96, 520, '没听懂', 'méi tīng dǒng', "didn't understand", hz=124)
CARD_YAO = word_card(1360, 24, 510, '腰', 'yāo', 'lower back', hsz=120, h=180)
CARD_GUI = tall_card(44, 60, 520, '龟儿子', 'guī érzi', '"son of a bitch"', hz=124, en2='(Sichuan, rude)')
CARD_TI = tall_card(1430, 150, 440, '替', 'tì', 'in place of, for', hz=130)
def _cbai(d, x, y):
    f = font('heavy', 92); d.text((x + 30, y + 70), '白师父', font=f, fill=GOLDT, anchor='lm'); d.text((x + 34, y + 142), 'Bái shīfu', font=font('song', 44), fill=DARK, anchor='lm'); d.line([(x + 28, y + 178), (x + 492, y + 178)], fill=(225, 215, 200, 255), width=3)
    for i, (z, e_) in enumerate((('八十年代功夫明星', "a kung-fu star of the 1980s"), ('《峨眉飞腿》', "'Flying Legs of Emei'"), ('从不用替身', 'never used a stunt double'))):
        yy = y + 214 + i * 88; d.text((x + 32, yy), z, font=font('heavy', 46), fill=DARK, anchor='lm'); d.text((x + 34, yy + 40), e_, font=font('song', 28), fill=MID, anchor='lm')
    d.line([(x + 28, y + 456), (x + 492, y + 456)], fill=(225, 215, 200, 255), width=3); g = font('heavy', 62); d.text((x + 32, y + 506), '替身', font=g, fill=GOLDT, anchor='lm'); tx = x + 32 + d.textlength('替身', font=g) + 20; d.text((tx, y + 488), 'tìshēn', font=font('song', 38), fill=DARK, anchor='lm'); d.text((tx, y + 528), 'a stunt double', font=font('song', 28), fill=MID, anchor='lm')
CARD_BAI = base_card(1364, 40, 520, 564, _cbai)
def _count():
    x, y, w, h = 1330, 640, 520, 128
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 18, fill=(14, 12, 16, 232), outline=(235, 230, 220, 255), width=3); f = font('heavy', 60); cy = y + 48; cx = x + 28; d.text((cx, cy), '假装听懂', font=f, fill=TXT, anchor='lm'); cx += d.textlength('假装听懂', font=f)
        dot(d, cx + 18, cy - 14, 6, TXT); dot(d, cx + 18, cy + 16, 6, TXT); d.text((cx + 56, cy), '6', font=f, fill=GOLD, anchor='lm'); d.text((x + 30, y + 102), 'pretended to understand', font=font('song', 28), fill=(200, 192, 180, 255), anchor='lm')
    return rgba_layer(dr)
COUNT = _count()
# ------------------------------------------------------------------ status corner, HUD
def _status():
    segs = ['钱够', 'colon', '3', '天', 'dot', '签证', 'colon', '43', '天']; x, y, hgt = 64, 742, 76; f = font('heavy', 46)
    def dr(im, d):
        wtot = 84
        for s_ in segs: wtot += 30 if s_ == 'colon' else (48 if s_ == 'dot' else d.textlength(s_, font=f) + 2)
        d.rounded_rectangle([x, y, x + wtot + 26, y + hgt], 12, fill=(20, 14, 8, 215), outline=GOLD, width=3); draw_lantern(d, x + 44, y + hgt / 2 - 3, 40, GOLD, 3); cx = x + 84
        for s_ in segs:
            if s_ == 'colon': dot(d, cx + 12, y + hgt / 2 - 11, 5, HTXT); dot(d, cx + 12, y + hgt / 2 + 13, 5, HTXT); cx += 30
            elif s_ == 'dot': dot(d, cx + 24, y + hgt / 2 + 1, 6, GOLD); cx += 48
            else: d.text((cx, y + hgt / 2), s_, font=f, fill=GOLD if s_.isdigit() else HTXT, anchor='lm'); cx += d.textlength(s_, font=f) + 2
    return rgba_layer(dr)
STATUS = _status()
def pov(img, a=1.0, status=1.0): img = comp(img * (1 - LENSV * a), POVLAY, a); return comp(img, STATUS, status)
HUD_BOOT = P(560, 430, 800, [['灯', ('dot',), '重新启动', ('ell',)]], 'Lantern · restarting', sz=76, rh=100, icon=True)
HUD_A = P(300, 476, 1320, [['上一位用户', ('colon',), ('pct', '猴子'), ('dot',), '2小时14分', ('dot',), '听建议', ('colon',), ('pct', '96%')]], 'last user: monkey · 2 h 14 min · took advice 96% of the time', sz=54, rh=72)
HUD_B = P(690, 632, 930, [['你', ('dot',), '听建议', ('colon',), ('c', '12%', RED)]], 'you · took advice 12% of the time', sz=54, rh=72)
TAG_BAI = P(1420, 60, 440, [['白师父', ('dot',), '68岁'], ['预测', ('colon',), ('c', '？？？', RED)]], 'age 68 · prediction: ???', sz=46, rh=62)
TAG_TL = P(56, 150, 400, [['铁兰'], ['建议', ('colon',), ('c', '别惹她', RED)]], "advice: don't mess with her", sz=46, rh=62)
WORDS20 = [('眼镜', 'yǎnjìng', 0, 0), ('替', 'tì', 1, 0), ('你', 'nǐ', 1, 1), ('听。', 'tīng', 1, 2), ('你自己，', 'nǐ zìjǐ', 2, 0), ('不', 'bù', 3, 0), ('听。', 'tīng', 3, 1)]
T20 = [L['20'] + x - 0.04 for x in (wt('20', '眼镜'), wt('20', '替'), wt('20', '你'), wt('20', '听'), wt('20', '你', 1), wt('20', '不'), wt('20', '听', 1))]
def hud20(n):
    """the HUD writes his sentence as he says it, one word at a time, pinyin under every word."""
    x, y, w, h = 56, 150, 500, 560
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 14, fill=(20, 14, 8, 224), outline=GOLD, width=3); f = font('heavy', 84); cur = {}
        for (sx, sy) in ((x - 8, y - 8), (x + w + 8, y - 8), (x - 8, y + h + 8), (x + w + 8, y + h + 8)): dx = 30 if sx < x else -30; dy = 30 if sy < y else -30; d.line([(sx, sy), (sx + dx, sy)], fill=GOLD, width=4); d.line([(sx, sy), (sx, sy + dy)], fill=GOLD, width=4)
        for i, (z, py, r_, _) in enumerate(WORDS20[:n]):
            cx = cur.get(r_, x + 34); yy = y + 62 + r_ * 136; core = z.rstrip('。，'); wz = d.textlength(core, font=f); wp = d.textlength(py, font=font('song', 36)); wd = max(wz, wp); d.text((cx + wd / 2, yy), core, font=f, fill=GOLD if core == '替' else TXT, anchor='mm'); d.text((cx + wd / 2, yy + 64), py, font=font('song', 36), fill=(225, 212, 184, 255), anchor='mm'); e = cx + wd
            if z[-1] == '。': d.ellipse([e + 8, yy + 20, e + 26, yy + 38], outline=TXT, width=4); e += 30
            elif z[-1] == '，': dot(d, e + 14, yy + 26, 7, TXT); d.line([(e + 18, yy + 28), (e + 9, yy + 44)], fill=TXT, width=5); e += 26
            cur[r_] = e + 22
    return rgba_layer(dr)
HUD20 = [hud20(n) for n in range(len(WORDS20) + 1)]
# ------------------------------------------------------------------ phone pages
def _plane(d, x, y, s, col):
    """a small airliner seen from above, nose to the right."""
    P_ = lambda pts: [(x + a * s, y + b * s) for a, b in pts]; d.polygon(P_([(1.0, 0), (0.82, -0.10), (-0.85, -0.10), (-0.95, 0), (-0.85, 0.10), (0.82, 0.10)]), fill=col); d.polygon(P_([(0.28, 0), (-0.28, -0.85), (-0.48, -0.85), (-0.16, 0), (-0.48, 0.85), (-0.28, 0.85)]), fill=col); d.polygon(P_([(-0.66, 0), (-0.92, -0.38), (-1.04, -0.38), (-0.90, 0), (-1.04, 0.38), (-0.92, 0.38)]), fill=col)
def ui_wet(blink):
    """the page scene 5 left open (请输入护照号码), with the fare it belongs to above the box."""
    im = Image.new('RGB', (UW, UH), (238, 242, 248)); d = ImageDraw.Draw(im); blue = (38, 96, 190); gr = (120, 124, 134); d.rectangle([0, 0, UW, 130], fill=blue); d.line([(74, 42), (48, 68), (74, 94)], fill=(255, 255, 255), width=9, joint='curve')
    d.rounded_rectangle([36, 160, UW - 36, 800], 36, fill=(255, 255, 255), outline=(212, 218, 228), width=3); f = font('heavy', 112); d.text((72, 270), '新海', font=f, fill=(34, 38, 48), anchor='lm'); d.text((UW - 72, 270), '爱荷华', font=f, fill=(34, 38, 48), anchor='rm')
    a, b = 72 + d.textlength('新海', font=f) + 26, UW - 72 - d.textlength('爱荷华', font=f) - 26; d.line([(a, 274), (b, 274)], fill=(170, 192, 226), width=8); _plane(d, (a + b) / 2, 274, 62, blue)
    d.text((74, 356), 'Xinhai', font=font('song', 42), fill=gr, anchor='lm'); d.text((UW - 74, 356), 'Iowa', font=font('song', 42), fill=gr, anchor='rm'); d.rounded_rectangle([72, 408, 272, 500], 46, fill=(226, 236, 252)); d.text((172, 453), '单程', font=font('heavy', 62), fill=blue, anchor='mm'); d.text((76, 542), 'one way', font=font('song', 42), fill=gr, anchor='lm')
    d.text((UW - 72, 500), '$900', font=font('hira', 176), fill=(214, 84, 32), anchor='rm'); d.line([(72, 620), (UW - 72, 620)], fill=(222, 226, 234), width=3); g = font('heavy', 74); h_ = font('hira', 74); red = (200, 48, 40); s1, s3 = '今天', '截止'; w1, w3, m_ = d.textlength(s1, font=g), d.textlength(s3, font=g), d.textlength('23:59', font=h_); x = UW / 2 - (w1 + w3 + m_ + 40) / 2
    d.text((x, 682), s1, font=g, fill=red, anchor='lm'); d.text((x + w1 + 20, 682), '23:59', font=h_, fill=red, anchor='lm'); d.text((x + w1 + m_ + 40, 682), s3, font=g, fill=red, anchor='lm'); d.text((UW / 2, 754), 'offer ends today, 23:59', font=font('song', 40), fill=(150, 90, 84), anchor='mm')
    d.rounded_rectangle([36, 836, UW - 36, 1210], 36, fill=(255, 255, 255), outline=(212, 218, 228), width=3); d.text((UW / 2, 920), '请输入护照号码', font=font('heavy', 100), fill=(34, 38, 48), anchor='mm'); d.text((UW / 2, 1002), 'enter your passport number', font=font('song', 44), fill=gr, anchor='mm'); d.rounded_rectangle([80, 1052, UW - 80, 1174], 22, fill=(248, 250, 254), outline=blue, width=6)
    if blink: d.line([(116, 1076), (116, 1150)], fill=blue, width=8)
    for i, c in enumerate('123456'): x_, y_ = 60 + (i % 3) * 265, 1240 + (i // 3) * 140; d.rounded_rectangle([x_, y_, x_ + 250, y_ + 124], 20, fill=(255, 255, 255), outline=(206, 210, 220), width=3); d.text((x_ + 125, y_ + 60), c, font=font('hira', 66), fill=(40, 44, 54), anchor='mm')
    return im
UIW = (ui_wet(0), ui_wet(1))
def _oil(ui):
    """red-oil drops and one smear on the glass, each with a rim and a highlight; between the text blocks."""
    im = ui.convert('RGBA'); lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for x, y, r in ((310, 566, 28), (372, 594, 12), (820, 398, 19), (858, 590, 18), (842, 1230, 24), (56, 818, 17), (610, 818, 14)): d.ellipse([x - r, y - r * 1.1, x + r, y + r * 1.1], fill=(206, 62, 18, 214), outline=(140, 32, 10, 255), width=4); d.ellipse([x - r * 0.5, y - r * 0.6, x - r * 0.1, y - r * 0.2], fill=(255, 226, 190, 240))
    return Image.alpha_composite(im, lay).convert('RGB')
UIWET = tuple(_oil(u) for u in UIW)
def _screen(src):
    """the page mapped onto the blank white screen of the drawn phone; noodle and chopstick stay in front (only white pixels are replaced)."""
    q = np.float32([(642.5, 202), (864, 202), (860, 640), (641, 639)]); ui = np.array(UIW[1]).astype(np.float32) / 255; M_ = cv2.getPerspectiveTransform(np.float32([(0, 0), (UW, 0), (UW, UH), (0, UH)]), q)
    small = cv2.warpPerspective(cv2.GaussianBlur(ui, (0, 0), 1.6), M_, (src.shape[1], src.shape[0]), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); m = np.zeros(src.shape[:2], np.uint8); cv2.fillConvexPoly(m, np.int32(q), 1); m = cv2.dilate(m, np.ones((3, 3), np.uint8)); sat = src.max(2) - src.min(2); w = np.clip((src.min(2) - 0.62) / 0.22, 0, 1) * np.clip((0.16 - sat) / 0.08, 0, 1) * m
    n, lab, st, _ = cv2.connectedComponentsWithStats((w > 0.1).astype(np.uint8)); keep = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 60]); w = (w * keep)[..., None]; shade = np.clip(src.mean(2, keepdims=True) / 0.955, 0, 1.02); return src * (1 - w) + small * shade * w
IM['phone21'] = _screen(IM['phone21'])
CHATS = (('卧槽！白师父！！', 'holy shit! Master Bai!!', (120, 200, 255)), ('我爸的偶像！', "my dad's idol!", (255, 190, 120)), ('他还活着？？', "he's still alive??", (170, 230, 170)), ('《峨眉飞腿》我看了二十遍', "I've seen 'Flying Legs' 20 times", (230, 170, 230)), ('主播居然不认识？', "the host doesn't know him?!", (250, 220, 110)))
def _chatbg():
    s = IM['upright'][0:1024, 600:1214]; return Image.fromarray((np.clip(cv2.resize(s, (UW, UH), interpolation=cv2.INTER_CUBIC) * 0.80, 0, 1) * 255).astype(np.uint8))
CHATBG = _chatbg()
def ui_chat(t):
    """her live screen: the old man in the picture, the comments pushing each other up."""
    im = CHATBG.copy().convert('RGBA'); lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); d.rounded_rectangle([36, 40, 250, 122], 41, fill=(214, 44, 52, 255)); dot(d, 80, 81, 13 if int(twos(t) * 2) % 2 else 9, (255, 255, 255, 255)); d.text((106, 80), '直播', font=font('heavy', 56), fill=(255, 255, 255, 255), anchor='lm')
    d.rounded_rectangle([516, 40, UW - 36, 122], 41, fill=(10, 10, 14, 190)); d.text((544, 80), '在线', font=font('heavy', 50), fill=(255, 255, 255, 255), anchor='lm'); d.text((UW - 62, 80), '11.8万', font=font('heavy', 54), fill=(255, 214, 110, 255), anchor='rm')
    rh = 129; y1 = 1106; off = sum(ease_out((t - c) / 0.16) for c in CHAT if t >= c)
    for i, (zh, en, c) in enumerate(CHATS):
        if t < CHAT[i]: continue
        y = y1 - (off - i) * rh; k = clamp01((t - CHAT[i]) / 0.1); fz_ = 62 if len(zh) < 10 else 53; w_ = max(d.textlength(zh, font=font('heavy', fz_)), d.textlength(en, font=font('song', 36))) + 126; d.rounded_rectangle([30, y, 30 + w_, y + rh - 14], 32, fill=(14, 14, 20, int(214 * k))); d.ellipse([48, y + 32, 116, y + 100], fill=c + (255,)); d.ellipse([68, y + 44, 96, y + 72], fill=(30, 30, 38, 255)); d.pieslice([58, y + 72, 106, y + 118], 180, 360, fill=(30, 30, 38, 255))
        d.text((132, y + 44), zh, font=font('heavy', fz_), fill=(255, 255, 255, 255), anchor='lm'); d.text((134, y + 96), en, font=font('song', 36), fill=(206, 208, 218, 255), anchor='lm')
    return Image.alpha_composite(im, lay).convert('RGB')
def phone_pink(bg, ui, cx, top, wpx, rot=0.0):
    bw, bh = UW + 60, UH + 60; body = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(body); d.rounded_rectangle([0, 0, bw - 1, bh - 1], 92, fill=(232, 138, 150, 255), outline=(120, 56, 68, 255), width=5); d.rounded_rectangle([18, 18, bw - 19, bh - 19], 78, fill=(14, 12, 16, 255))
    m = Image.new('L', (UW, UH), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, UW - 1, UH - 1], 60, fill=255); body.paste(ui, (30, 30), m); b = np.array(body).astype(np.float32) / 255; k = wpx / bw
    Mx = cv2.getRotationMatrix2D((bw / 2, 0), rot, k); Mx[0, 2] += cx - bw / 2; Mx[1, 2] += top; lay = cv2.warpAffine(b, Mx, (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); lay = np.clip(lay, 0, 1); a = lay[..., 3]; shd = cv2.GaussianBlur(np.roll(shift_down(a, 18), 14, 1), (0, 0), 16)[..., None] * 0.6
    return bg * (1 - shd) * (1 - a[..., None]) + lay[..., :3] * a[..., None], Mx
# ------------------------------------------------------------------ shots
def S_turn(t, t0):
    p = [(0, 352, 862, 2.45), (EYES, 356, 858, 2.62), (EYES + 0.24, 668, 236, 3.1), (WIDE, 668, 238, 3.4), (WIDE + 0.45, 768, 512, 1.0), (BAI1, 768, 488, 1.0)]
    img, M = path(lids('turn', t, '01'), p, t, sh=shake(t, EYES + 0.24, 14, 0.3, 2)); q_ = (t - 0.16) / 0.5
    if 0 < q_ < 1: gx, gy = pt(M, 502, 846); m = np.zeros((H, W), np.float32); star(m, gx, gy, 80 * math.sin(math.pi * q_) + 1, 0.0); img = np.clip(img + cv2.GaussianBlur(m, (0, 0), 12)[..., None] * GOLDC * 1.4, 0, 1); img = over(img, np.array([1, 0.96, 0.78], np.float32), m)
    if EYES + 0.2 < t < WIDE: img = fl(img, t, 0.45 * (1 - smooth((t - EYES - 0.5) / 0.5)), 4, (0.92, 0.8), 960, 520)
    return img
def S_bai1(t, t0): return go(lids('baiface', t, '01'), (860, 470, 1.10), (870, 462, 1.20), (t - t0) / (HAND0 - t0))[0]
def S_hand(t, t0):
    k = smooth((t - L['02'] - 0.72) / 0.3); u = (t - t0) / (LAND0 - t0); j = 5 * math.sin(2 * math.pi * (t - t0) * 2.3) * (1 - clamp01((t - t0 - 1.4) / 0.6)); return view(lids('handshake3', t, '02'), lerp(768, 520, k) - 14 * u, lerp(470, 400, k), lerp(1.02 + 0.05 * u, 1.50 + 0.08 * u, k), sh=(0, j))[0]
def S_land(t, t0):
    u = t - t0; img, M = path(IM['land'], [(t0, 640, 470, 1.55), (t0 + 0.28, 700, 480, 1.10), (BAI4, 730, 470, 1.22)], t, sh=add2(shake(t, t0, 46, 0.5, 3), (0, 5 * math.sin(u * 31) * math.exp(-u * 2)))); return fl(img, t, 0.7 * (1 - clamp01((u - 0.2) / 0.5)), 3, (0.78, 0.7), 900, 520)
def S_bai4(t, t0):
    k = smooth((t - L['04b'] + 0.05) / 0.09); u = (t - t0) / (SIT0 - t0); return view(lids('baiface', t, '04a', '04b'), 870, lerp(486, 508, k), lerp(1.04 + 0.05 * u, 1.22 + 0.06 * u, k), sh=shake(t, L['04b'], 10, 0.22, 5))[0]
def S_sit(t, t0): u = (t - t0) / 1.2; return go(IM['sit'], (690, 440, 1.36), (720, 450, 1.24), ease_io(u))[0]
def S_bunup(t, t0):
    u = (t - t0) / 1.15; img, M = go(IM['bunup'], (700, 432, 1.16), (650, 432, 1.24), u); v = 0.10 + 0.86 * u; x = lerp(850, 512, v); y = 372 - 4 * 145 * v * (1 - v) - 110 * v; sx, sy = pt(M, x, y); return paste(img, BUN_RGB, BUN_A, sx, sy, 0.34 * M[0, 0] / 1.45, 160 * twos(t - t0))
def S_pocket(t, t0): u = (t - t0) / 1.45; return go(IM['pocket'], (690, 470, 1.04), (800, 500, 1.24), ease_io(u))[0]
def S_bunned(t, t0): u = (t - t0) / 1.9; return go(IM['bunned'], (590, 470, 1.44), (690, 460, 1.16), ease_io(u), sh=(0, 2.5 * math.sin(2 * math.pi * (t - t0) / 0.38)))[0]
def S_pick(t, t0): u = (t - t0) / (LG7A - t0); return go(lids('pick', t, '06'), (970, 440, 1.16), (1010, 385, 1.40), 0.5 * u + 0.5 * ease_io(u))[0]
def S_lg7a(t, t0): u = (t - t0) / (LG7B - t0); return go(lids('logan7', t, '07'), (660, 440, 1.10), (650, 425, 1.24), u)[0]
def S_lg7b(t, t0):
    u = (t - t0) / (SP8 - t0); img = go(lids('logan7', t, '07'), (800, 412, 1.62), (800, 404, 1.80), u)[0]; img = card_in(img, CARD_7, t, CARD7, (1590, 231))
    if COUNT7 <= t < COUNT7B: img = card_in(img, COUNT, t, COUNT7, (1590, 704))
    return img
def S_spies(t, t0):
    p = [(t0, 768, 448, 1.0), (end('08') - 0.10, 775, 436, 1.05), (SWEEP0, 862, 450, 1.22)]; return live(path(lids('spies8', t, '08'), p, t)[0])
def S_sweep(t, t0):
    u = (t - t0) / 0.42; img, M = view(IM['sweep'], lerp(960, 760, ease_out(u)), 520, lerp(1.34, 1.14, ease_out(u)), rot=lerp(-1.6, 0.8, u), sh=shake(t, t0 + 0.10, 26, 0.3, 4)); m, c = speed_lines_h(t, 40, 0.42 * (1 - 0.5 * u), 5); m[int(0.80 * H):] = 0; m = m * (np.abs(np.arange(H)[:, None] - 560) > 330); return over(img, c, m)
def S_white(t, t0): img = invert_impact(view(IM['sweep'], 760, 520, 1.2)[0]); return 1 - (1 - img) * 0.9
def S_air(t, t0):
    u = (t - t0) / 0.80; img = view(IM['air3'], lerp(900, 800, ease_out(u)), lerp(470, 530, u * u), lerp(1.24, 1.0, ease_out(u)), rot=lerp(-3.0, 0.6, u), sh=shake(t, t0, 26, 0.3, 6))[0]; return live(fl(img, t, 0.55, 9, (0.80, 0.74), 1240, 420))
def S_landed(t, t0):
    u = t - t0; img, M = path(IM['landed'], [(t0, 800, 560, 1.03), (t0 + 0.3, 830, 572, 1.07), (SOUP0, 960, 592, 1.21)], t, sh=shake(t, t0, 48, 0.5, 3)); return live(dust(img, M, t, t0, 1180, 850))
def S_soup(t, t0): u = (t - t0) / 1.3; return go(IM['soup'], (768, 455, 1.04), (720, 440, 1.24), u)[0]
def S_tuft(t, t0): return path(IM['tuft'], [(t0, 815, 520, 1.95), (t0 + 0.35, 815, 505, 1.90), (t0 + 0.62, 800, 190, 2.0), (TUFTB, 810, 170, 2.2)], t, sh=(2.5 * math.sin(t * 9), 0))[0]
def S_tuftb(t, t0): u = (t - t0) / (POSE0 - t0); return go(lids('tuft', t, '10'), (930, 372, 1.24), (1010, 372, 1.46), u)[0]
def S_pose(t, t0):
    p = [(t0, 745, 300, 2.5), (t0 + 0.16, 745, 300, 2.4), (t0 + 0.38, 800, 520, 1.03), (FLEE0, 800, 505, 1.11)]; img = path(IM['pose'], p, t, sh=shake(t, t0 + 0.36, 20, 0.35, 4))[0]; return live(wind(fl(img, t, 0.5 * (1 - clamp01((t - t0 - 0.7) / 0.4)), 7, (0.8, 0.74), 960, 520), t, 0.12, 3, 12))
def S_flee(t, t0): u = (t - t0) / (POSE12 - t0); b = abs(math.sin(2 * math.pi * (t - t0) / 0.72)); return view(IM['flee'], lerp(860, 640, u), 570 + 14 * b, 1.13, rot=0.5 * math.sin(2 * math.pi * (t - t0) / 0.72), sh=(0, 6 * b))[0]
def S_pose12(t, t0):
    u = t - t0; k = smooth((t - CRACK1) / 0.07); img, M = view(IM['pose'], lerp(800, 760, k), lerp(505, 440, k), lerp(1.12 + 0.05 * u, 1.62, k), sh=shake(t, CRACK1, 22, 0.28, 3)); img = wind(img, t, 0.14, 3, 12, 0.08); x, y = pt(M, 775, 600); return crackfx(img, t, CRACK1, x, y)
DART = [(0, 0), (0.30, -12), (0.62, 12), (0.95, -12), (1.18, 9), (1.45, 0)]
def S_eyes12(t, t0):
    u = t - t0; dx = 0
    for (a, v0), (b, v1) in zip([(-1, 0)] + DART, DART + [(9, 0)]):
        if a <= u: dx = v0
    for (a, v0), (b, v1) in zip(DART, DART[1:]):
        if b <= u < b + 0.07: dx = lerp(v0, v1, smooth((u - b) / 0.07))
    return view(face_eyes(dx), 765, 452, 2.30 + 0.16 * u, sh=(1.4 * math.sin(t * 47), 0))[0]
def S_poseb(t, t0):
    u = (t - t0) / (TLIN0 - t0); img = go(IM['pose'], (800, 470, 1.10), (810, 462, 1.20), u, sh=(1.6 * math.sin(t * 41), 0))[0]; return card_in(img, CARD_YAO, t, CARD12, (1615, 114))
def S_tlin(t, t0):
    u = (t - t0) / (KNEE0 - t0); img = go(lids('tl_in', t, '13'), (768, 432, 1.0), (700, 432, 1.10), ease_io(u) * 0.5 + 0.5 * u, sh=(1.2 * math.sin(t * 41), 0))[0]; return comp(img, CARD_YAO, 1.0) if t < t0 + 1.0 else live(img)
def S_knee(t, t0):
    k = smooth((t - CRACK2) / 0.06); u = (t - t0) / (UP0 - t0); img, M = view(IM['knee'], 745, lerp(430, 400, k), lerp(1.18 + 0.12 * u, 1.55, k), sh=shake(t, CRACK2, 26, 0.25, 6)); x, y = pt(M, 735, 400); return crackfx(img, t, CRACK2, x, y)
def S_up(t, t0): u = (t - t0) / (UPB - t0); img = go(IM['upright'], (905, 396, 1.24), (908, 390, 1.33), u, sh=shake(t, t0, 10, 0.2, 2))[0]; return card_in(img, CARD_BAI, t, CARD13, (1624, 322))
def S_upb(t, t0): u = (t - t0) / (SIYU14 - t0); return comp(go(IM['upright'], (1066, 330, 1.80), (1066, 316, 1.96), u)[0], CARD_BAI, 1.0)
def siyu(t, t0, drop, lid=None, dur_=1.6, a=(850, 400, 1.42), b=(860, 392, 1.54)):
    u = (t - t0) / dur_; img, M = go(lids('siyu14', t, lid) if lid else IM['siyu14'], a, b, u); s_ = 0.86 * (1 + 0.05 * u); return paste(img, HRGB, HA, 560 + 3 * math.sin(t * 1.9), 748 + drop + 3 * math.sin(t * 2.3), s_, 3.0)
def S_siyu14(t, t0): return siyu(t, t0, 0, '14', CHAT0 - SIYU14)
def S_chat(t, t0):
    u = t - t0; bg = view(blurred('siyu14', (850, 400, 1.5), 24, 0.35), 960 + 30 * math.sin(t * 1.3), 540, 1.06)[0]; k = back_out(clamp01(u / 0.2), 1.2); return phone_over(bg, ui_chat(t), 960 + 8 * math.sin(t * 1.7), 6 + 5 * math.sin(t * 2.3) + (1 - k) * 300, 812 * (1 + 0.012 * u), 0.8 * math.sin(t * 1.4))
def S_read(t, t0): u = (t - t0) / (HAND16 - t0); img = go(lids('read15', t, '15'), (760, 470, 1.08), (700, 432, 1.24), 0.6 * u + 0.4 * ease_io(u))[0]; return card_in(img, CARD_GUI, t, CARD15, (304, 219))
def S_hand16(t, t0): u = (t - t0) / 2.1; img, M = go(IM['hand16'], (768, 460, 1.06), (830, 440, 1.24), ease_io(u) * 0.6 + 0.4 * u); x, y = pt(M, *GOLD16); return sparkle_glint(img, x, y, t, t0 + 1.0, 90)
def S_lg16(t, t0): return path(goldlens(IM['logan16'], 0.6 * clamp01((t - t0 - 0.7) / 0.4)), [(t0, 545, 330, 2.7), (t0 + 0.45, 545, 332, 2.6), (POV16, 555, 385, 1.62)], t)[0]
_PB = []
def S_pov16(t, t0):
    u = t - t0; cam = (768 + 5 * math.sin(t * 1.1), 486, 1.02 + 0.055 * u / 5.35); img = view(IM['upright'], *cam, rot=0.35 * math.sin(t * 0.9))[0]
    if t < SNAP: b = 30 * (1 - smooth((t - SNAP + 0.14) / 0.14)); img = heavyblur(img, max(b, 0.8))
    img = pov(img, 1.0, clamp01((t - SNAP - 0.05) / 0.12)); v = (t - SNAP) / 0.35
    if t0 + 0.18 <= t < SNAP: img = comp(img, HUD_BOOT, clamp01((t - t0 - 0.18) / 0.08))
    if 0 <= v < 1: img = np.clip(img + 0.30 * (1 - v) ** 2 * GOLDC, 0, 1)
    img = card_in(img, HUD_A, t, HUD1, (960, 540)); img = card_in(img, TAG_BAI, t, TAGS, (1640, 145)); img = card_in(img, TAG_TL, t, TAGS + 0.35, (256, 235)); return card_in(img, HUD_B, t, HUD2, (1155, 703))
def S_lg17(t, t0): u = (t - t0) / (BAI18 - t0); g = 0.8 + 0.2 * math.sin(t * 5); return go(goldlens(lids('logan16', t, '17'), g), (560, 400, 1.55), (552, 392, 1.74), u, sh=shake(t, L['17'] + 0.76, 7, 0.25, 3))[0]
def S_bai18(t, t0): u = (t - t0) / (TAP18 - t0); return go(lids('baiface', t, '18'), (850, 480, 1.14), (866, 468, 1.28), u)[0]
def S_tap18(t, t0):
    s_ = (0, 0)
    for x in TAPS: s_ = add2(s_, shake(t, x, 13, 0.16, 5), (0, 9 * math.exp(-(t - x) * 16) if t >= x else 0))
    u = (t - t0) / (TAP19 - t0); return go(goldlens2(IM['tap18b']), (800, 420, 1.22), (775, 424, 1.36), u, sh=s_)[0]
def goldlens2(src): return src
def S_tap19(t, t0):
    p = [(t0, 660, 436, 1.19), (TAPG - 0.28, 650, 432, 1.27), (TAPG - 0.02, 560, 395, 2.15), (POV20, 555, 392, 2.40)]; img, M = path(IM['tap19'], p, t, sh=add2(shake(t, TAPG, 13, 0.18, 3), shake(t, TAPG + 0.55, 9, 0.16, 4))); x, y = pt(M, *GOLD19); return sparkle_glint(img, x, y, t, TAPG + 0.03, 120)
def S_pov20(t, t0):
    u = (t - t0) / (LG20 - t0); img = view(lids('face20', t, '20'), 763, 512, 1.0 + 0.07 * u, rot=0.25 * math.sin(t * 0.8))[0]; img = pov(img); n = sum(t >= x for x in T20)
    if t >= T20[0] - 0.25: img = comp(img, HUD20[n], clamp01((t - T20[0] + 0.25) / 0.1))
    return card_in(img, CARD_TI, t, CARD20, (1650, 285))
def S_lg20(t, t0): u = (t - t0) / (PH21 - t0); img = go(IM['logan20'], (700, 420, 1.16), (640, 392, 1.42), 0.65 * u + 0.35 * ease_io(u))[0]; return comp(img, CARD_TI, 1.0) if t < t0 + 1.3 else img
def S_ph21(t, t0):
    u = (t - t0) / (SCR22 - t0); img, M = go(IM['phone21'], (820, 440, 1.02), (790, 446, 1.10), u, sh=(0, 3 * math.sin(t * 2.2))); v = ((t - t0) / 0.8) % 1.0; x, y = pt(M, 796, 712 + 60 * v * v); m = np.zeros((H, W), np.float32); cv2.ellipse(m, (int(x), int(y)), (6, 9), 0, 0, 360, 1.0, -1, cv2.LINE_AA); return over(img, np.array([0.72, 0.20, 0.05], np.float32), m * (1 if v < 0.9 else 0))
def S_scr22(t, t0):
    u = t - t0; bg = view(blurred('phone21', (300, 440, 1.6), 24, 0.35), 960 + 30 * math.sin(t * 1.2), 540, 1.06)[0]; k = back_out(clamp01(u / 0.2), 1.2); return phone_pink(bg, UIWET[int(twos(t) * 3) % 2], 960 + 7 * math.sin(t * 1.9), lerp(4, -56, ease_io(u / 3.0)) + (1 - k) * 260, 760 * (1 + 0.035 * u), 1.6 + 0.8 * math.sin(t * 1.3))[0]
def S_bai22(t, t0): u = (t - t0) / (LG23 - t0); return go(lids('baiface', t, '22'), (858, 480, 1.24), (868, 470, 1.38), u)[0]
def S_lg23(t, t0): u = (t - t0) / 2.0; return wind(go(IM['logan23'], (790, 474, 1.02), (800, 484, 1.12), u)[0], t, 0.10, 14, 10, 0.08)
def S_tl23(t, t0): u = (t - t0) / 1.8; return wind(go(IM['tl23'], (800, 440, 1.12), (840, 425, 1.24), u)[0], t, 0.10, 15, 10, 0.08)
def S_si23(t, t0): return wind(siyu(t, t0, 74 * smooth((t - PHDOWN) / 0.55), None, 2.4, (840, 404, 1.44), (862, 392, 1.58)), t, 0.10, 16, 10, 0.08)
