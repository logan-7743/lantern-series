# ------------------------------------------------------------------ measured on the drawings (source px)
C = {   # camera moves: (centre x, centre y, zoom) at the start and the end of the shot
 'lock': ((768, 488, 1.06), (768, 458, 1.16)), 'wide': ((720, 560, 1.22), (712, 556, 1.32)), 'lug': ((1104, 772, 1.86), (1116, 744, 1.93)), 'read': ((752, 376, 1.42), (758, 374, 1.46)),
 'bai': ((768, 450, 1.05), (768, 430, 1.13)), 'sit': ((1070, 690, 1.66), (1070, 440, 1.66)), 'chair': ((1056, 372, 1.61), (1054, 366, 1.68)), 'lis': ((790, 412, 1.33), (795, 404, 1.42)),
 'door': ((768, 440, 1.02), (985, 590, 1.62)), 'open': ((768, 480, 1.03), (775, 500, 1.12)), 'react': ((480, 380, 1.70), (490, 372, 1.80)), 'tick': ((782, 505, 1.10), (782, 498, 1.22)), 'tpov': ((782, 498, 1.00), (782, 496, 1.05)),
 'face': ((760, 412, 1.34), (752, 408, 1.46)), 'ask': ((800, 440, 1.24), (806, 436, 1.31)), 'mine': ((768, 460, 1.04), (775, 455, 1.08)), 'mine1': ((806, 436, 1.32), (812, 432, 1.38)), 'mine2': ((775, 455, 1.12), (780, 452, 1.17)),
 'stair': ((768, 434, 1.02), (900, 372, 1.25)), 'stair1': ((1080, 252, 1.76), (1085, 246, 1.84)), 'hat': ((768, 500, 1.04), (768, 510, 1.12)), 'pock': ((770, 470, 1.55), (775, 500, 1.78)),
 'saw': ((768, 440, 1.03), (860, 345, 1.38)), 'last': ((638, 370, 1.33), (644, 350, 1.43))}
PAPER = {'last': ((800, 306), (880, 306), (880, 420), (800, 420)), 'siyu_lock': ((905, 350), (1005, 334), (1005, 474), (905, 480)), 'door': ((388, 93), (639, 95), (635, 429), (387, 427)), 'siyu_read': ((1158, 268), (1283, 214), (1285, 620), (1160, 590)), 'bai_face': ((358, 323), (478, 323), (478, 485), (358, 485)), 'phone_face': ((902, 283), (1005, 283), (1005, 420), (902, 420)), 'phone_face_call': ((902, 283), (1005, 283), (1005, 420), (902, 420)), 'logan_ask': ((450, 349), (541, 341), (541, 488), (450, 485)), 'siyu_saw': ((338, 362), (430, 358), (430, 519), (338, 519)), 'bai_stairs': ((283, 407), (385, 407), (385, 545), (283, 545)), 'pocket': ((298, 497), (383, 497), (383, 610), (298, 610)), 'wide': ((518, 332), (588, 332), (588, 433), (518, 433))}          # the blank sheet taped to the door
TIS = {'last': (566, 334, 12), 'logan_chair': (769, 428, 15), 'phone_face': (737, 474, 20), 'phone_face_call': (737, 474, 20), 'logan_ask': (852, 422, 18)}                                                                                 # the twist of tissue in HIS LEFT nostril: (x, y, radius) where it leaves the nostril
def tissue(img, k):
    """the full cut only: the root of the white tissue is a little red.  BILI leaves the drawing clean."""
    if BILI or k not in TIS: return img
    x, y, r = TIS[k]; yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]].astype(np.float32); d = np.sqrt((xx - x) ** 2 + (yy - y) ** 2) / r
    w = np.clip((img.min(2) - 0.46) / 0.12, 0, 1) * np.clip((img.max(2) - img.min(2) < 0.20).astype(np.float32), 0, 1); a = cv2.GaussianBlur(w, (0, 0), 0.6) * np.clip(1.5 - d, 0, 1) * 0.85
    return img * (1 - a[..., None]) + img * np.array([0.80, 0.16, 0.14], np.float32) * a[..., None]
for _k in list(IM): IM[_k] = tissue(IM[_k], _k)
for _k, _p in OPENS.items(): IM[_k + '_o'] = patch_on(IM[_k], _p)
def hold(t):
    """a camera held by hand in a still corridor: a slow drift, nothing else moves."""
    return 0.10 * math.sin(2 * math.pi * t / 7.3), (3.2 * math.sin(2 * math.pi * t / 5.1), 2.4 * math.sin(2 * math.pi * t / 3.7 + 0.6))
def bulb(t):
    """the bare bulb is not quite steady (it goes out in row 14)."""
    k = 1 + 0.010 * math.sin(2 * math.pi * 1.7 * t) + 0.008 * math.sin(2 * math.pi * 4.3 * t + 1)
    for a, d in ((3.35, 0.35), (17.2, 0.4), (54.6, 0.3), (71.0, 0.25)):
        if a <= t < a + d: k *= 0.90 + 0.10 * abs(math.cos((t - a) * 40))
    return k
def cam(src, name, u, t, sh=(0, 0)):
    a, b = C[name]; r, s = hold(t); return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), rot=r, sh=(s[0] + sh[0], s[1] + sh[1]))
def shot(name, key, t, *ids, u=None): img, M = cam(lids(key, t, *ids), name, U(name, t) if u is None else u, t); return img * bulb(t), M
# ------------------------------------------------------------------ cards
def day_card(x, y, w, h=132):
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110)); d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        f = font('heavy', 74); cx = x + 36; cy = y + h / 2
        d.text((cx, cy), '星期二', font=f, fill=GOLDT, anchor='lm'); cx += d.textlength('星期二', font=f) + 34; dot(d, cx, cy + 2, 8, GOLDT); d.text((cx + 34, cy), '夜里 11:40', font=f, fill=GOLDT, anchor='lm')
    return rgba_layer(dr)
CARD_DAY = day_card(64, 60, 740)
CARD_LOCK = word_card(1130, 86, 730, '换锁', 'huàn suǒ', 'to change the lock', hsz=112)
def two_card(x, y, w, h=206):
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110)); d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        m = x + w * 0.455; d.line([(m, y + 28), (m, y + h - 28)], fill=(225, 215, 200, 255), width=3)
        for x0, zh, py, en in ((x + 34, '单程', 'dānchéng', 'one way'), (m + 32, '头等舱', 'tóuděngcāng', 'first class')):
            f = font('heavy', 96); d.text((x0, y + h / 2 - 4), zh, font=f, fill=GOLDT, anchor='lm'); tx = x0 + d.textlength(zh, font=f) + 24
            d.text((tx, y + h / 2 - 32), py, font=font('song', 46), fill=DARK, anchor='lm'); d.text((tx, y + h / 2 + 34), en, font=font('song', 40), fill=MID, anchor='lm')
    return rgba_layer(dr)
CARD_TICKET = two_card(690, 838, 1180)
# ------------------------------------------------------------------ status corner: 钱够：0天 · 签证：41天
_ST = {}
def status(n, frm=None, lit=0.0, at=(64, 742)):
    key = (n, frm, round(lit, 1), at)
    if key in _ST: return _ST[key]
    segs = ['钱够', 'colon'] + ([('old', frm), '天', 'arrow'] if frm else []) + [('new', n), '天', 'dot', '签证', 'colon', ('new', '41'), '天']
    x, y, hgt = at[0], at[1], 76; f = font('heavy', 46)
    def dr(im, d):
        wtot = 84
        for s_ in segs: wtot += {'colon': 30, 'dot': 48, 'arrow': 64}.get(s_) if isinstance(s_, str) and s_ in ('colon', 'dot', 'arrow') else d.textlength(s_ if isinstance(s_, str) else s_[1], font=f) + 2
        d.rounded_rectangle([x, y, x + wtot + 26, y + hgt], 12, fill=(20, 14, 8, 225), outline=GOLD if lit < 0.5 else (255, 120, 90, 255), width=3 if lit < 0.5 else 6)
        draw_lantern(d, x + 44, y + hgt / 2 - 3, 40, GOLD, 3); cx = x + 84; cy = y + hgt / 2; first = True
        for s_ in segs:
            if s_ == 'colon': dot(d, cx + 12, cy - 11, 5, HTXT); dot(d, cx + 12, cy + 13, 5, HTXT); cx += 30
            elif s_ == 'dot': dot(d, cx + 24, cy + 1, 6, GOLD); cx += 48
            elif s_ == 'arrow':
                d.line([(cx + 10, cy), (cx + 48, cy)], fill=(255, 120, 90, 255), width=6); d.line([(cx + 34, cy - 13), (cx + 50, cy), (cx + 34, cy + 13)], fill=(255, 120, 90, 255), width=6, joint='curve'); cx += 64
            elif isinstance(s_, tuple):
                col = (165, 145, 110, 255) if s_[0] == 'old' else GOLD
                if s_[0] == 'new' and first and frm: col = (255, 120, 90, 255)
                if s_[0] == 'new': first = False
                d.text((cx, cy), s_[1], font=f, fill=col, anchor='lm'); cx += d.textlength(s_[1], font=f) + 2
            else: d.text((cx, cy), s_, font=f, fill=HTXT, anchor='lm'); cx += d.textlength(s_, font=f) + 2
    _ST[key] = rgba_layer(dr); return _ST[key]
def pov(img, st): return glow_layer(comp(img * (1 - LENSV), POVLAY), st, 1.0, 0.5)
HUD_3 = P(1440, 34, 380, [['还有', ('c', '3', RED), '天']], '3 days left', sz=62, rh=84)
# ------------------------------------------------------------------ the notice on the door (paper, 1100 x 1560)
NW_, NH_ = 1100, 1560
def mk_notice(pencil=True):
    im = Image.new('RGB', (NW_, NH_), (240, 236, 226)); d = ImageDraw.Draw(im); ink = (34, 36, 44); g = (112, 110, 112); en = font('song', 40)
    d.rectangle([0, 0, NW_, 178], fill=(44, 50, 66)); d.text((NW_ / 2, 74), '【R.C.物业】', font=font('heavy', 84), fill=(246, 236, 206), anchor='mm'); d.text((NW_ / 2, 144), 'R.C. Property Management', font=font('song', 38), fill=(214, 206, 184), anchor='mm')
    def row(y, zh, e, sz=88, col=ink): d.text((60, y), zh, font=font('heavy', sz), fill=col, anchor='lm'); d.text((64, y + sz * 0.5 + 32), e, font=en, fill=g, anchor='lm')
    f = font('heavy', 80); x = 60; y = 262; d.text((x, y), '租约第9条', font=f, fill=ink, anchor='lm'); x += d.textlength('租约第9条', font=f); dot(d, x + 18, y - 16, 7, ink); dot(d, x + 18, y + 18, 7, ink); x += 40; d.text((x, y), '只能住一个人', font=f, fill=(190, 40, 34), anchor='lm')
    d.text((64, 336), 'Lease, clause 9: one occupant only', font=en, fill=g, anchor='lm')
    f = font('heavy', 76); x = 60; y = 446; d.text((x, y), '实住', font=f, fill=ink, anchor='lm'); x += d.textlength('实住', font=f); dot(d, x + 18, y - 16, 7, ink); dot(d, x + 18, y + 18, 7, ink); d.text((x + 40, y), '两人（一人站着睡）', font=f, fill=ink, anchor='lm')
    d.text((64, 518), 'Living here: two (one sleeps standing up)', font=en, fill=g, anchor='lm')
    row(640, '已换锁', 'lock changed', 104, (190, 40, 34)); d.line([(60, 762), (NW_ - 60, 762)], fill=(190, 186, 178), width=4); row(826, '祝您生活愉快', 'Have a pleasant life.', 70)
    if pencil:
        lay = Image.new('L', (NW_, 420), 0); q = ImageDraw.Draw(lay); q.text((70, 110), '椅子太响，修好了。', font=font('kai', 104), fill=225, anchor='lm'); q.line([(470, 262), (640, 256)], fill=225, width=6); q.text((668, 254), '瘦哥', font=font('kai', 104), fill=225, anchor='lm'); q.text((74, 352), 'The chair squeaked. Fixed it.  Skinny', font=font('kai', 46), fill=170, anchor='lm')
        lay = lay.rotate(2.4, resample=Image.BICUBIC, expand=False); a = np.array(lay).astype(np.float32) / 255; r = np.random.default_rng(5); a *= 0.70 + 0.30 * r.uniform(0, 1, a.shape).astype(np.float32); im.paste(Image.new('RGB', (NW_, 420), (74, 74, 82)), (0, 1010), Image.fromarray((a * 255).astype(np.uint8)))
    p = np.array(im).astype(np.float32) / 255; yy, xx = np.mgrid[0:NH_, 0:NW_].astype(np.float32); sh = 1.0 - 0.10 * (yy / NH_) - 0.05 * (xx / NW_); return p * sh[..., None] * np.array([1.0, 0.955, 0.86], np.float32)
NOTICE = mk_notice()
def stick(plate, quad, k=1.0):
    """the same notice, small, on the blank sheet in a drawing: printed onto the drawn paper, so its light stays."""
    h, w = plate.shape[:2]; n = cv2.GaussianBlur(NOTICE[:int(NH_)], (0, 0), 1.6); M = cv2.getPerspectiveTransform(np.float32([[0, 0], [NW_, 0], [NW_, NH_], [0, NH_]]), np.float32(quad))
    c = cv2.warpPerspective(n, M, (w, h), flags=cv2.INTER_AREA, borderValue=(1, 1, 1)); m = cv2.GaussianBlur((cv2.warpPerspective(np.ones((NH_, NW_), np.float32), M, (w, h)) > 0.99).astype(np.float32), (0, 0), 0.6)[..., None]
    x0, y0 = np.int32(np.min(quad, 0)) + 4; x1, y1 = np.int32(np.max(quad, 0)) - 4; md = np.median(plate[y0:y1, x0:x1], (0, 1))
    if md.mean() < 0.34:       # this drawing left the door bare there: lay a sheet first, lit by the light that falls on the door around it, with a thin shadow
        g = cv2.GaussianBlur(plate, (0, 0), 14).mean(2, keepdims=True); lit = np.clip(g * 3.3, 0.16, 0.74) * np.array([1.0, 0.88, 0.70], np.float32)
        sd = cv2.GaussianBlur(np.roll(m[..., 0], (4, 3), (0, 1)), (0, 0), 2.5)[..., None] * 0.45; plate = plate * (1 - sd); plate = plate * (1 - m) + lit * m
    return plate * (1 - m) + plate * np.clip(c / np.array([0.94, 0.88, 0.76], np.float32), 0, 1) * k * m
for _k, _q in PAPER.items():
    if _q: IM[_k] = stick(IM[_k], _q); IM[_k + '_o'] = stick(IM[_k + '_o'], _q) if _k + '_o' in IM else None
def _gfc():
    lay = Image.new('L', (1536 * 3, 1024 * 3), 0); q = Image.new('L', (420, 200), 0); ImageDraw.Draw(q).text((210, 100), 'GFC', font=font('hira', 82), fill=255, anchor='mm'); q = q.rotate(-18.5, resample=Image.BICUBIC, expand=True)
    lay.paste(q, (int(1094 * 3 - q.width / 2), int(592 * 3 - q.height / 2))); a = cv2.GaussianBlur(np.array(lay.resize((1536, 1024), Image.LANCZOS)).astype(np.float32) / 255, (0, 0), 0.35)[..., None]
    IM['door'] = IM['door'] * (1 - a * 0.96) + np.array([0.10, 0.04, 0.01], np.float32) * a * 0.96
_gfc()
_bg = cv2.GaussianBlur(view(rd(G + 'door.png'), 500, 660, 3.0)[0], (0, 0), 6) * 1.15
# ------------------------------------------------------------------ the ticket: printed in code on the blank paper in his hands (at 3x, so it stays sharp under the camera)
TK = (294, 257, 1272, 656)
def mk_ticket():
    Z = 3; w, h = (TK[2] - TK[0]) * Z, (TK[3] - TK[1]) * Z; lay = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); ink = (38, 34, 44, 255); gold = (176, 122, 20, 255); g = (112, 98, 84, 255); z = lambda v: int(v * Z); F_ = lambda k, s: font(k, int(s * Z)); T_ = lambda x, y, s, f, c, a='lm': d.text((z(x), z(y)), s, font=f, fill=c, anchor=a); LN = lambda s, f: d.textlength(s, font=f) / Z
    f = F_('heavy', 92); T_(34, 84, '新海', f, ink); x = 34 + LN('新海', f) + 16; d.line([(z(x), z(86)), (z(x + 72), z(86))], fill=gold, width=z(8)); d.line([(z(x + 48), z(64)), (z(x + 73), z(86)), (z(x + 48), z(108))], fill=gold, width=z(8), joint='curve'); x += 90; T_(x, 84, '爱荷华', f, ink)
    e = F_('song', 27); T_(38, 146, 'Xinhai', e, g); T_(x + 4, 146, 'Iowa', e, g)
    d.rounded_rectangle([z(668), z(34), z(944), z(162)], z(12), fill=(176, 122, 20, 255)); T_(806, 80, '头等舱', F_('heavy', 78), (255, 248, 230, 255), 'mm'); T_(806, 138, 'FIRST CLASS', F_('hira', 28), (255, 244, 214, 255), 'mm')
    f = F_('heavy', 74); x = 142; T_(x, 222, '单程', f, (196, 40, 34, 255)); x2 = x + LN('单程', f) + 30; d.ellipse([z(x2 - 7), z(217), z(x2 + 7), z(231)], fill=ink); x3 = x2 + 30; T_(x3, 222, '星期五', f, ink); T_(x + 4, 276, 'ONE WAY', F_('hira', 27), (196, 40, 34, 255)); T_(x3 + 4, 276, 'FRIDAY', F_('hira', 27), g)
    f = F_('heavy', 50); x = 142; T_(x, 336, '乘客', f, g); x += LN('乘客', f); [d.ellipse([z(x + 15 - 4), z(yy - 4), z(x + 15 + 4), z(yy + 4)], fill=g) for yy in (326, 347)]; T_(x + 30, 336, '安守仁', f, ink); T_(144, 377, 'passenger', F_('song', 24), g)
    return np.array(lay).astype(np.float32) / 255
TICKET = mk_ticket()
def mk_paid():
    Z = 3; im = Image.new('RGBA', (330 * Z, 200 * Z), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = (196, 34, 30, 255); d.rounded_rectangle([14 * Z, 14 * Z, 316 * Z, 186 * Z], 16 * Z, outline=r, width=9 * Z); d.text((165 * Z, 80 * Z), '已付款', font=font('heavy', 84 * Z), fill=r, anchor='mm'); d.text((165 * Z, 152 * Z), 'PAID', font=font('hira', 40 * Z), fill=r, anchor='mm')
    return np.array(im.resize((260 * Z, int(200 * 260 / 330) * Z), Image.LANCZOS).rotate(7, resample=Image.BICUBIC, expand=True)).astype(np.float32) / 255
PAIDL = mk_paid(); _TH = None
def ticket_shot(name, t, paid=1.0):
    global _TH
    src = IM['ticket']
    if _TH is None:                                                                                    # the paper itself (thumbs excluded): the print never crosses a thumb
        lab = src.max(2) - src.min(2); m = np.zeros(src.shape[:2], np.float32); m[TK[1] + 2:TK[3] - 2, TK[0] + 2:TK[2] - 2] = 1; th = ((lab > 0.27) | (src.min(2) < 0.45)).astype(np.uint8); th[:420] = 0; _TH = cv2.GaussianBlur(m * (1 - cv2.dilate(cv2.morphologyEx(th, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), np.ones((3, 3), np.uint8))), (0, 0), 0.7)
    img, M = cam(src, name, U(name, t), t); lay = TICKET.copy()
    if paid > 0:
        k = 1 + 0.5 * (1 - paid); p = cv2.resize(PAIDL, None, fx=k, fy=k) if k > 1.001 else PAIDL; h, w = p.shape[:2]; cx, cy = 705 * 3, 306 * 3; x0, y0 = int(cx - w / 2), int(cy - h / 2); y1 = min(lay.shape[0], y0 + h); r = lay[y0:y1, x0:x0 + w]; p = p[:y1 - y0]; a = p[..., 3:4] * min(1, paid * 1.6) * 0.92
        r[..., :3] = r[..., :3] * (1 - a) + p[..., :3] * a; r[..., 3:4] = np.maximum(r[..., 3:4], a)
    S_ = np.array([[1 / 3, 0, TK[0]], [0, 1 / 3, TK[1]], [0, 0, 1]], np.float32); Mu = (np.vstack([M, [0, 0, 1]]) @ S_)[:2].astype(np.float32); s_ = 0.38 / float(np.hypot(Mu[0, 0], Mu[0, 1]))
    pm = lay.copy(); pm[..., :3] *= pm[..., 3:4]; L_ = cv2.warpAffine(cv2.GaussianBlur(pm, (0, 0), s_), Mu, (W, H), flags=cv2.INTER_LINEAR); mk = cv2.warpAffine(_TH, M, (W, H), flags=cv2.INTER_LINEAR)[..., None]; a = L_[..., 3:4] * mk
    return (img * (1 - a) + L_[..., :3] * mk * np.array([1.0, 0.97, 0.90], np.float32)) * bulb(t), M
# ------------------------------------------------------------------ his phone
TW = lambda d, s, f: d.textlength(s, font=f)
def wave_(d, cx, y, t, talk):
    r = np.random.default_rng(int(twos(t) * 24))
    for i in range(21): hh = (10 + 70 * r.uniform() * math.sin(math.pi * (i + 0.5) / 21)) if talk else 6; d.rounded_rectangle([cx - 250 + i * 24, y - hh, cx - 250 + i * 24 + 12, y + hh], 6, fill=(255, 205, 90))
def ui_call(t, state):
    """state: ring = 来电 · 老板, talk = 通话中, over = 通话结束 (same screen as ep05 / ep06)."""
    im = Image.new('RGB', (UW, 1240), (16, 18, 24)); d = ImageDraw.Draw(im); cx = UW / 2; f = font('heavy', 76); g = (190, 196, 210)
    d.ellipse([cx - 120, 150, cx + 120, 390], fill=(52, 56, 68)); d.ellipse([cx - 44, 196, cx + 44, 284], fill=(110, 116, 132)); d.pieslice([cx - 86, 290, cx + 86, 460], 180, 360, fill=(110, 116, 132)); d.text((cx, 490), '老板', font=font('heavy', 130), fill=(245, 245, 250), anchor='mm')
    def hook(x, y, col, down):
        d.ellipse([x - 84, y - 84, x + 84, y + 84], fill=col); d.arc([x - 48, y - (22 if down else 60), x + 48, y + (74 if down else 36)], 200 if down else 20, 340 if down else 160, fill=(255, 255, 255), width=22)
    if state == 'ring': d.text((cx, 640), '来电', font=f, fill=(120, 220, 140), anchor='mm'); d.text((cx, 714), 'incoming call: the boss', font=font('song', 44), fill=g, anchor='mm'); hook(cx - 210, 990, (228, 60, 56), True); hook(cx + 210, 990, (62, 190, 96), False)
    elif state == 'over': d.text((cx, 650), '通话结束', font=f, fill=(235, 90, 80), anchor='mm'); d.text((cx, 724), 'call ended', font=font('song', 44), fill=g, anchor='mm'); hook(cx, 990, (90, 92, 100), True)
    else: d.text((cx - 100, 640), '通话中', font=font('heavy', 60), fill=(120, 220, 140), anchor='mm'); d.text((cx + 20, 641), f'00:{1 + int(max(0, t - CALL0)):02d}', font=font('hira', 56), fill=g, anchor='lm'); wave_(d, cx, 790, t, flap('05', t) or flap('05', t - 0.09) or flap('06', t) or flap('06', t - 0.09)); hook(cx, 990, (228, 60, 56), True)
    return im
def ui_chat(new=0.0, typed=None, sent=0.0, caret=False):
    im = Image.new('RGB', (UW, 1500), (226, 226, 232)); d = ImageDraw.Draw(im, 'RGBA'); f = font('hiral', 66); y = 214
    def bub(lines, y, me=False, f=f, dim=False):
        w = max(TW(d, s, f) for s in lines) + 80; h = 84 * len(lines) + 40; x = UW - 40 - w if me else 170; d.rounded_rectangle([x, y, x + w, y + h], 38, fill=(150, 226, 130) if me else (255, 255, 255), outline=(130, 206, 112) if me else (210, 210, 218), width=3)
        for i, s in enumerate(lines): d.text((x + 40, y + 62 + i * 84), s, font=f, fill=(30, 34, 34), anchor='lm')
        return y + h
    def face(y): d.ellipse([40, y, 140, y + 100], fill=(232, 150, 140)); d.text((90, y + 49), '妈', font=font('heavy', 56), fill=(255, 255, 255), anchor='mm')
    d.text((UW / 2, y + 26), '星期二  23:46', font=font('hei', 40), fill=(140, 140, 150), anchor='mm')
    if new > 0: y0 = int(276 + 60 * (1 - back_out(new, 1.2))); face(y0); bub(["How's the horse?", 'Did you eat?'], y0)
    if sent > 0: bub(["He's good. I'm good."], int(526 + 430 * (1 - ease_out(sent))), True)
    if typed is not None:
        d.rectangle([0, 860, UW, 1500], fill=(240, 240, 244)); d.line([(0, 860), (UW, 860)], fill=(208, 208, 214), width=3); d.rounded_rectangle([34, 890, UW - 160, 1030], 40, fill=(255, 255, 255), outline=(206, 208, 216), width=3); d.text((72, 960), typed, font=f, fill=(30, 30, 36), anchor='lm')
        if caret: x = 78 + TW(d, typed, f); d.line([(x, 926), (x, 994)], fill=(50, 120, 230), width=6)
        d.ellipse([UW - 138, 908, UW - 34, 1012], fill=(70, 190, 100)); d.line([(UW - 86, 990), (UW - 86, 934)], fill=(255, 255, 255), width=10); d.line([(UW - 110, 958), (UW - 86, 932), (UW - 62, 958)], fill=(255, 255, 255), width=10, joint='curve')
        for r_ in range(3):
            for c_ in range(10 - r_): d.rounded_rectangle([20 + r_ * 44 + c_ * 88, 1066 + r_ * 104, 96 + r_ * 44 + c_ * 88, 1156 + r_ * 104], 12, fill=(255, 255, 255), outline=(214, 214, 220), width=2)
    d.rectangle([0, 0, UW, 170], fill=(244, 244, 248)); d.line([(0, 170), (UW, 170)], fill=(214, 214, 220), width=3); d.text((UW / 2, 100), '妈妈', font=font('heavy', 76), fill=(40, 40, 46), anchor='mm'); d.line([(74, 72), (46, 100), (74, 128)], fill=(60, 120, 220), width=9, joint='curve')
    return im
def short(ui, wpx, bottom=822, top=20): return ui.crop((0, 0, UW, min(ui.height, int((bottom - top) * (UW + 44) / wpx) - 44)))
def phone_shot(t, t0, ui, bgk, bgcam, w=590, cx=960, top=22, rot=-1.0, rise=True, z=0.012, jit=0.0):
    r, s = hold(t); bg = blurred(bgk, bgcam, 18, 0.35); bg = view(bg, W / 2 + 22 * math.sin(t * 0.9), H / 2, 1.07, rot=r)[0] * bulb(t); k = back_out(clamp01((t - t0) / 0.22), 1.2) if rise else 1.0; j = jit * math.sin(t * 150)
    return phone_over(bg, ui, cx + s[0] * 1.8 + j, top + s[1] * 1.8 + (1 - k) * 500, w * (1 + z * (t - t0)), rot + r * 3 + j * 0.05)
# ------------------------------------------------------------------ shots
def S_lock(t, t0):
    sx = sy = 0.0
    for i, k in enumerate(KEYT): q = shake(t, k, 13 if i < 2 else 17, 0.16, 3 + i); sx += q[0]; sy += q[1] * 0.4
    img, M = cam(IM['lock'], 'lock', U('lock', t), t, (sx, sy)); return card_in(img * bulb(t), CARD_DAY, t, CARD1, (434, 126))
def _day(img, t): return comp(img, CARD_DAY, 1.0) if t < CARD1E else img
def S_wide(t, t0): return _day(shot('wide', 'wide', t)[0], t)
def S_lug(t, t0): return shot('lug', 'set', t, u=ease_io(U('lug', t)))[0] * 1.12
def S_read(t, t0): return shot('read', 'siyu_read', t, '02')[0]
def S_note(t, t0):
    k = ease_io((t - PENC + 0.25) / 0.7); r, s = hold(t); z = 1.0 + 0.022 * (t - t0) / 2.5; w = NW_ * z * 0.93; x0 = 48 + s[0]; y0 = 44 + s[1] - 560 * k; q = np.float32([[z * 0.93, 0, x0], [0, z * 0.93, y0]])
    bg = view(_bg, W / 2, H / 2 + 130 * k, 1.16, rot=r)[0]; p = cv2.warpAffine(cv2.GaussianBlur(NOTICE, (0, 0), 0.5), q, (W, H), flags=cv2.INTER_LINEAR); a = cv2.warpAffine(np.ones((NH_, NW_), np.float32), q, (W, H), flags=cv2.INTER_LINEAR); sh = cv2.GaussianBlur(np.roll(np.roll(a, 14, 0), 10, 1), (0, 0), 12)[..., None] * 0.55
    img = (bg * (1 - sh) * (1 - a[..., None]) + p * 0.93 * a[..., None]) * bulb(t); tp = np.zeros((H, W), np.float32); cx = int(x0 + w / 2); cv2.fillPoly(tp, [np.int32([(cx - 74, y0 - 30), (cx + 78, y0 - 36), (cx + 74, y0 + 22), (cx - 78, y0 + 26)])], 1.0, cv2.LINE_AA)
    img = img * (1 - tp[..., None] * 0.55) + np.array([0.80, 0.74, 0.60], np.float32) * tp[..., None] * 0.55
    return card_in(img, CARD_LOCK, t, CARD_HS, (1495, 181))
def S_bai(t, t0): return shot('bai', 'bai_face', t, '03')[0]
def S_sit(t, t0):
    k = ease_io((t - t0 - 0.35) / 1.0); a, b = C['sit']; r, s = hold(t); dip = 10 * math.exp(-(t - t0) * 9); return view(IM['sit'], lerp(a[0], b[0], k), lerp(a[1], b[1], k), a[2] + 0.02 * U('sit', t), rot=r, sh=(s[0], s[1] - dip))[0] * bulb(t) * 1.08
def S_chair(t, t0): return shot('chair', 'logan_chair', t, '4a')[0]
def S_ring(t, t0): return phone_shot(t, t0, ui_call(t, 'ring'), 'logan_chair', (768, 700, 1.3), jit=2.6 if (t - t0) % 0.75 < 0.45 else 0.0)
def S_call(t, t0): return phone_shot(t, t0, ui_call(t, 'talk'), 'logan_chair', (768, 700, 1.3), rise=False, w=604, z=0.02)
def S_lis(t, t0): return shot('lis', 'phone_face_call', t)[0]
def S_call2(t, t0): return phone_shot(t, t0, ui_call(t, 'talk'), 'phone_face', (768, 700, 1.3), rise=False, w=620, z=0.03)
def S_door(t, t0):
    u = ease_io((t - t0 - 0.75) / 1.9); a, b = C['door']; r, s = hold(t); q = shake(t, t0, 10, 0.25, 2); img, M = view(IM['door'], lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) + 0.012 * (t - t0), rot=r, sh=(s[0] + q[0], s[1] + q[1])); return sparkle_glint(img * bulb(t), *pt(M, 1137, 508), t, GLINT, 70)
def S_call3(t, t0): return phone_shot(t, t0, ui_call(t, 'talk'), 'phone_face', (768, 700, 1.3), rise=False, w=620, z=0.02)
def S_hang(t, t0): return phone_shot(t, t0, ui_call(t, 'over'), 'phone_face', (768, 700, 1.3), rise=False, w=646, z=0.012)
def S_open(t, t0): return shot('open', 'open', t)[0]
def S_tick(t, t0): return ticket_shot('tick', t, ease_out((t - PAID) / 0.14) if t >= PAID else 0.0)[0]
def S_react(t, t0): return shot('react', 'open', t)[0]
def S_tpov(t, t0):
    img, M = ticket_shot('tpov', t); img = pov(img, status('0', at=(64, 902)))
    if t >= HUD8:
        x0, y0 = pt(M, TK[0] + 336, TK[1] + 184); x1, y1 = pt(M, TK[0] + 582, TK[1] + 292); g = 50 * (1 - ease_out((t - HUD8) / 0.2)); img = brackets(img, x0 - g, y0 - g, x1 + g, y1 + g, 1.0, 30, th=5); img = card_in(img, HUD_3, t, HUD8, (1630, 111))
    return card_in(img, CARD_TICKET, t, CARD_T, (1280, 941))
def S_msg(t, t0):
    if t < SEND: n = int(len(SENTT) * clamp01((twos(t) - TYPE0 - 0.15) / (SEND - TYPE0 - 0.4))); ui = ui_chat(clamp01((t - MSGIN) / 0.25) if t >= MSGIN else 0.0, SENTT[:n], caret=int(t * 2.4) % 2 == 0)
    else: ui = ui_chat(1.0, '', clamp01((t - SEND) / 0.28))
    return phone_shot(t, t0, short(ui, 680 * 1.05), 'phone_face', (768, 700, 1.3), 680, 960, 20, 0.8, jit=2.2 if MSGIN < t < MSGIN + 0.35 else 0.0, z=0.009)
def S_face(t, t0): return shot('face', 'phone_face', t)[0]
def S_ask(t, t0): return shot('ask', 'logan_ask', t, '10')[0]
def S_mine(t, t0): return shot('mine', 'siyu_lock', t, '11')[0]
def S_mine1(t, t0): return shot('mine1', 'logan_ask', t)[0]
def S_mine2(t, t0): return shot('mine2', 'siyu_lock', t, '11')[0]
def S_stair(t, t0): return shot('stair', 'bai_stairs', t, '12')[0]
def S_stair1(t, t0): return shot('stair1', 'bai_stairs', t, '12')[0]
def S_hat(t, t0): q = 6 * math.exp(-(t - t0 - 0.25) * 6) * math.cos((t - t0) * 16) if t > t0 + 0.25 else 0; img, M = cam(IM['hat'], 'hat', U('hat', t), t, (0, q)); return img * bulb(t)
def S_pock(t, t0): return shot('pock', 'pocket', t)[0]
def S_saw(t, t0): return shot('saw', 'siyu_saw', t, '13')[0]
def S_last(t, t0):
    img = cam(IM['last_o'] if t >= PART0 else IM['last'], 'last', U('last', t), t)[0] * bulb(t); k = 0.0
    for a, d in ((FLICK, 0.07), (FLICK + 0.16, 0.05), (FLICK + 0.30, 0.10)):
        if a <= t < a + d: k = 0.72
    if t >= DARK0: k = 1.0
    dk = img * np.array([0.035, 0.045, 0.075], np.float32) * (1 - ease_out((t - DARK0) / 0.45)) if t >= DARK0 else img * np.array([0.10, 0.12, 0.18], np.float32); return img * (1 - k) + dk * k
# ------------------------------------------------------------------ end card: ep06's layout, two pages of four columns, one column per scene
BLACK = np.zeros((H, W, 3), np.float32)
TITLE = shadowed([('未完待续……', 'kai', 110, (W / 2, H * 0.4), CREAM), ('第8集：《天台》', 'heavy', 84, (W / 2, H * 0.58), (255, 205, 90, 255)), ('To be continued…  Episode 8: "The Rooftop"', 'song', 40, (W / 2, H * 0.69), (225, 225, 230, 255))])
WORDS = [[('起床', 'qǐchuáng', 'to get out of bed'), ('醒', 'xǐng', 'to wake up'), ('收', 'shōu', 'to pull in'), ('摘', 'zhāi', 'to take off'), ('赢', 'yíng', 'to win'), ('硬', 'yìng', 'hard'), ('站', 'zhàn', 'to stand'), ('战', 'zhàn', 'to fight'),
          ('提款', 'tíkuǎn', 'to withdraw cash'), ('银行', 'yínháng', 'bank'), ('取号', 'qǔ hào', 'to take a number'), ('白干', 'bái gàn', 'to work for nothing'), ('胳膊', 'gēbo', 'arm'), ('负责', 'fùzé', 'to be responsible'), ('表情', 'biǎoqíng', 'facial expression'), ('打断', 'dǎduàn', 'to interrupt; to break'),
          ('躺', 'tǎng', 'to lie down'), ('算', 'suàn', 'to count as'), ('输', 'shū', 'to lose'), ('一半', 'yíbàn', 'half'), ('扛', 'káng', 'to carry; take punishment'), ('朋友', 'péngyou', 'friend'), None, None,
          ('左腿', 'zuǒtuǐ', 'left leg'), ('听懂', 'tīng dǒng', 'to understand'), ('左边', 'zuǒbian', 'left side'), ('右边', 'yòubian', 'right side'), ('上面', 'shàngmian', 'above, on top'), ('肋骨', 'lèigǔ', 'rib'), ('毛巾', 'máojīn', 'towel'), ('扔', 'rēng', 'to throw')],
         [('地图', 'dìtú', 'map'), ('低头', 'dī tóu', 'duck! (lower your head)'), ('面', 'miàn', 'noodles (or: above)'), ('胸毛', 'xiōngmáo', 'chest hair'), ('退', 'tuì', 'to retreat'), ('抱腿', 'bào tuǐ', 'to grab the leg'), None, None,
          ('才', 'cái', 'only then'), ('又', 'yòu', 'again'), ('也', 'yě', 'too, either'), ('躲', 'duǒ', 'to dodge, to hide'), None, None, None, None,
          ('解约', 'jiěyuē', 'to cancel a contract'), ('签约', 'qiānyuē', 'to sign a contract'), ('没人要', 'méi rén yào', 'nobody wants it'), ('客户', 'kèhù', 'client, customer'), ('增长', 'zēngzhǎng', 'growth'), ('破防', 'pòfáng', 'it got to me'), ('坐', 'zuò', 'to sit'), None,
          ('锁', 'suǒ', 'lock'), ('换', 'huàn', 'to change, to swap'), ('租约', 'zūyuē', 'lease'), ('单程', 'dānchéng', 'one way'), ('头等舱', 'tóuděngcāng', 'first class'), ('沙发', 'shāfā', 'sofa'), ('还', 'huán', 'to give back'), ('票', 'piào', 'ticket')]]      # one column per scene, 1-4 then 5-8; a word that returns in a later scene is shown once, where it first appears (as in ep06)
assert [sum(w is not None for w in p) for p in WORDS] == [NW1, NW2], [sum(w is not None for w in p) for p in WORDS]
def mk_endcard(pg, k):
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im, 'RGBA')
    for y in range(H): d.line([(0, y), (W, y)], fill=(int(16 + 10 * y / H), int(18 + 12 * y / H), int(34 + 26 * y / H), 255))
    d.text((W / 2 - 40, 70), '第7集', font=font('heavy', 58), fill=(255, 205, 90, 255), anchor='rm'); d.ellipse([W / 2 - 8, 62, W / 2 + 8, 78], fill=(255, 205, 90, 255)); d.text((W / 2 + 40, 70), '金色词汇', font=font('heavy', 58), fill=(255, 205, 90, 255), anchor='lm')
    d.text((W / 2, 124), f'Episode 7 · gold words · {pg + 1} / 2', font=font('song', 32), fill=(210, 210, 225, 255), anchor='mm'); n = 0
    for i, w_ in enumerate(WORDS[pg]):
        if w_ is None: continue
        n += 1
        if n > k: break
        zh, py, en = w_; x = 42 + (i // 8) * 462; y = 166 + (i % 8) * 112; f = font('heavy', 52 if len(zh) < 4 else 44)
        d.rounded_rectangle([x, y, x + 446, y + 100], 16, fill=(255, 250, 242, 30), outline=(230, 180, 70, 160), width=2)
        if '…' in zh:                                                         # the dots are drawn, not typed
            a, b = zh.split('……'); d.text((x + 16, y + 50), a, font=f, fill=(255, 205, 90, 255), anchor='lm'); q = x + 16 + d.textlength(a, font=f)
            for j in range(3): dot(d, q + 12 + j * 14, y + 52, 4, (255, 205, 90, 255))
            d.text((q + 52, y + 50), b, font=f, fill=(255, 205, 90, 255), anchor='lm'); tw = d.textlength(a + b, font=f) + 52
        else: d.text((x + 16, y + 50), zh, font=f, fill=(255, 205, 90, 255), anchor='lm'); tw = d.textlength(zh, font=f)
        tx = x + 16 + max(110, tw) + 14; ps = 34
        while d.textlength(py, font=font('song', ps)) > x + 438 - tx: ps -= 1
        es = 25
        while d.textlength(en, font=font('song', es)) > x + 438 - tx: es -= 1
        d.text((tx, y + 31), py, font=font('song', ps), fill=(245, 245, 250, 255), anchor='lm'); d.text((tx, y + 71), en, font=font('song', es), fill=(200, 205, 225, 255), anchor='lm')
    return np.array(im).astype(np.float32) / 255
_EC = {}
def _endc(pg, t, t0, n):
    k = min(n, int((t - t0 - 0.2) / 0.05) + 1) if t - t0 > 0.2 else 0
    if (pg, k) not in _EC: _EC.clear(); _EC[(pg, k)] = mk_endcard(pg, k)
    img = _EC[(pg, k)]; return sparkles(img.copy(), t, 10, 41 + pg, (60, 200, 1860, 1040), 6, 16, (1, 0.85, 0.45)) if k == n else img
S_black = lambda t, t0: BLACK
def S_endc(t, t0): return _endc(0, t, t0, NW1)
def S_endc2(t, t0): return _endc(1, t, t0, NW2) * (1 - smooth((t - (TITLE0 - 0.3)) / 0.3))
def S_title(t, t0): return comp(BLACK.copy(), TITLE, smooth((t - t0 - 0.15) / 0.5))
