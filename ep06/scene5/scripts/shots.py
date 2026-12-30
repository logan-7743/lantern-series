def shift_down(a, k): b = np.zeros_like(a); b[k:] = a[:-k]; return b                   # np.roll would wrap a shadow round to the top edge
# ------------------------------------------------------------------ measured on the drawings (source px)
OPEN = {'fanying': 'fanying_open', 'tieclose': 'tieclose_open', 'siyu': 'siyu_open', 'palms': 'palms_open', 'champ': 'champ_open', 'point': 'point_open', 'tieup': 'tieup_open', 'phoneup': 'phoneup_open',
        'shout': 'shout_open', 'rail': 'rail_open', 'two_a': 'two_open', 'pass1': 'pass_open'}
for _k, _p in OPEN.items(): IM[_k + '_o'] = patch_on(IM[_k], _p)
FINGER_TIP = (607, 748); GOLD21 = (1262, 387); CLICK21 = (716, 392)
GF_BOX = (562, 268, 1052, 716)                                               # the glasses in gfly
def _sprite():
    """the falling glasses: lifted off a plain sky (a smooth left-to-right / top-to-bottom gradient), sky filled back in, so that they can tumble rigidly."""
    im = IM['gfly']; x0, y0, x1, y1 = GF_BOX; u = np.linspace(0, 1, x1 - x0, dtype=np.float32)[None, :, None]
    l = cv2.GaussianBlur(im[y0:y1, x0 - 16:x0 - 4].mean(1, keepdims=True), (1, 55), 0.1, sigmaY=9).reshape(-1, 1, 3); r = cv2.GaussianBlur(im[y0:y1, x1 + 4:x1 + 16].mean(1, keepdims=True), (1, 55), 0.1, sigmaY=9).reshape(-1, 1, 3)
    bg = l * (1 - u) + r * u; reg = im[y0:y1, x0:x1].copy(); d = np.abs(reg - bg).max(2); a = np.clip((d - 0.075) / 0.10, 0, 1)
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > 0.3).astype(np.uint8)); keep = np.zeros(n, bool); keep[1:] = st[1:, 4] > 120; a = a * cv2.dilate(keep[lab].astype(np.uint8), np.ones((3, 3), np.uint8))
    clean = im.copy(); f = cv2.GaussianBlur(np.pad(np.zeros((y1 - y0 - 12, x1 - x0 - 12), np.float32) + 1, 6), (0, 0), 2.5)[..., None]; r_ = np.random.default_rng(2).normal(0, 0.006, reg.shape).astype(np.float32); clean[y0:y1, x0:x1] = reg * (1 - f) + (bg + r_) * f
    rgb = np.where(a[..., None] > 0.02, np.clip((reg - bg * (1 - a[..., None])) / np.maximum(a[..., None], 0.05), 0, 1), reg); return clean, rgb.astype(np.float32), a.astype(np.float32)
GBG, GRGB, GA = _sprite()
def _brow():
    """one eyebrow (viewer's left) as a rigid patch, and the face without it: it lifts by a few pixels, nothing else in the face moves."""
    x0, y0, x1, y1 = 560, 236, 724, 290; im = IM['tieclose']; reg = im[y0:y1, x0:x1]; lum = reg.mean(2); m = (lum < np.median(lum) - 0.16).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(m); k = 1 + st[1:, 4].argmax()
    a = cv2.GaussianBlur((lab == k).astype(np.float32), (0, 0), 0.7); mm = np.zeros(im.shape[:2], np.uint8); mm[y0:y1, x0:x1] = cv2.dilate((lab == k).astype(np.uint8), np.ones((7, 7), np.uint8))
    bare = cv2.inpaint((im * 255).astype(np.uint8), mm, 5, cv2.INPAINT_TELEA).astype(np.float32) / 255; return bare, reg.copy(), a, (x0, y0)
BROW_BARE, BROW_RGB, BROW_A, BROW_XY = _brow()
def brow_up(src_key, t, px):
    """px = lift in source pixels."""
    src = IM[src_key].copy(); x0, y0 = BROW_XY; h, w = BROW_A.shape; pad = 14; Y0 = y0 - pad; reg0 = src[Y0:y0 + h, x0:x0 + w]; reg0[pad:] = BROW_BARE[y0:y0 + h, x0:x0 + w]
    M = np.float32([[1, 0, 0], [0, 1, pad - px]]); r = cv2.warpAffine(BROW_RGB, M, (w, h + pad), borderMode=cv2.BORDER_REPLICATE); a = cv2.warpAffine(BROW_A, M, (w, h + pad))[..., None]; src[Y0:y0 + h, x0:x0 + w] = reg0 * (1 - a) + r * a; return src

def add2(*s): return (sum(v[0] for v in s), sum(v[1] for v in s))
def go(src, a, b, u, sh=(0, 0), rot=0.0): return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), rot=rot, sh=sh)
def path(src, pts, t, sh=(0, 0), rot=0.0):
    """pts: [(time, cx, cy, zoom)] -> smoothed camera through them (whips inside one drawing)."""
    p = pts[0]
    for a, b in zip(pts, pts[1:]):
        if t >= a[0]: u = smooth((t - a[0]) / max(1e-3, b[0] - a[0])); p = (0,) + tuple(lerp(a[i], b[i], u) for i in (1, 2, 3))
    return view(src, p[1], p[2], p[3], rot=rot, sh=sh)
def breath(t, a=3.0): return (0.0, a * math.sin(2 * math.pi * t / 0.95))        # the camera is out of breath too: a small bob in his shots
def wind(img, t, a, seed, n=26, ymax=0.12):
    r = np.random.default_rng(seed * 31 + fr(twos(t))); m = np.zeros((H, W), np.float32)          # thin air lines, only in the sky band, never across the figures' bodies
    for _ in range(max(4, n // 2)): y = r.uniform(0, ymax * H); x0 = r.uniform(-200, W); cv2.line(m, (int(x0), int(y)), (int(x0 + r.uniform(200, 900)), int(y)), 1.0, int(r.uniform(1, 4)), cv2.LINE_AA)
    return over(img, np.ones(3, np.float32), cv2.GaussianBlur(m, (0, 0), 0.8) * a)
def label(img, s, x, y, t, t0, sz=92, col=(255, 246, 224, 255)):
    if t < t0: return img
    k = back_out(clamp01((t - t0) / 0.16)); return comp(img, _lab(s, sz, col), min(1, k * 1.4), dx=x - W / 2, dy=y - H / 2, scale=0.7 + 0.3 * k, cx=W / 2, cy=H / 2)
_LAB = {}
def _lab(s, sz, col):
    if (s, sz) not in _LAB: _LAB[(s, sz)] = rgba_layer(lambda im, d: d.text((W / 2, H / 2), s, font=font('heavy', sz), fill=col, anchor='mm', stroke_width=8, stroke_fill=(30, 18, 40, 255)))
    return _LAB[(s, sz)]
def heavyblur(img, s=28):
    p = cv2.copyMakeBorder(img, 120, 120, 120, 120, cv2.BORDER_REFLECT); return cv2.GaussianBlur(p, (0, 0), s)[120:-120, 120:-120]
# ------------------------------------------------------------------ cards
def base_card(x, y, w, h, fn):
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110)); d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5); fn(d, x, y)
    return rgba_layer(dr)
def two_card(x, y, w, a, b, hz=(100, 100)):
    """two words, one under the other: (han, pinyin, english)."""
    def f(d, x, y):
        for i, (han, py, en) in enumerate((a, b)):
            cy = y + 84 + i * 150; d.text((x + 32, cy), han, font=font('heavy', hz[i]), fill=GOLDT, anchor='lm'); tx = x + 32 + d.textlength(han, font=font('heavy', hz[i])) + 26
            d.text((tx, cy - 30), py, font=font('song', 46), fill=DARK, anchor='lm'); d.text((tx, cy + 30), en, font=font('song', 32), fill=MID, anchor='lm')
        d.line([(x + 30, y + 159), (x + w - 30, y + 159)], fill=(225, 215, 200, 255), width=3)
    return base_card(x, y, w, 318, f)
def _c1(d, x, y):
    f = font('heavy', 92); d.text((x + 34, y + 72), '山顶', font=f, fill=GOLDT, anchor='lm'); cx = x + 34 + d.textlength('山顶', font=f) + 34; dot(d, cx, y + 74, 8, GOLDT); g = font('heavy', 62); d.text((cx + 32, y + 74), '海拔3,000米', font=g, fill=DARK, anchor='lm')
    d.text((x + 36, y + 146), 'the summit', font=font('song', 34), fill=MID, anchor='lm'); q = x + 36 + d.textlength('the summit', font=font('song', 34)) + 18; dot(d, q, y + 148, 4, MID); d.text((q + 18, y + 146), '3,000 m above sea level', font=font('song', 34), fill=MID, anchor='lm')
CARD_TOP = base_card(1130, 60, 730, 190, _c1)
CARD_STEP = two_card(60, 60, 760, ('台阶', 'táijiē', 'steps'), ('级', 'jí', 'the measure word for steps'))
CARD_TANG = word_card(50, 56, 590, '趟', 'tàng', 'the measure word for trips', hsz=120)
def _ctie(d, x, y):
    f = font('heavy', 104); d.text((x + 32, y + 78), '铁兰', font=f, fill=GOLDT, anchor='lm'); d.text((x + 32 + d.textlength('铁兰', font=f) + 26, y + 84), 'Tiě Lán', font=font('song', 50), fill=DARK, anchor='lm'); d.line([(x + 30, y + 152), (x + 510, y + 152)], fill=(225, 215, 200, 255), width=3)
    d.text((x + 32, y + 192), 'GFC 女子草量级冠军', font=font('heavy', 46), fill=DARK, anchor='lm'); d.text((x + 32, y + 236), 'GFC women\'s strawweight champion', font=font('song', 30), fill=MID, anchor='lm')
    g = font('heavy', 46); d.text((x + 32, y + 290), '外号', font=g, fill=DARK, anchor='lm'); cx = x + 32 + d.textlength('外号', font=g) + 10; q = lambda cx, s=1: [d.line([(cx + 8 + k * 11, y + 270), (cx + 4 + k * 11, y + 282)], fill=GOLDT, width=5) for k in (0, 1)]; q(cx); d.text((cx + 30, y + 290), '铁兰花', font=g, fill=GOLDT, anchor='lm'); q(cx + 34 + d.textlength('铁兰花', font=g))
    d.text((x + 32, y + 332), 'nickname: the Iron Orchid', font=font('song', 30), fill=MID, anchor='lm')
CARD_TIE = base_card(40, 50, 540, 362, _ctie)
def _cgy(d, x, y):
    f = font('heavy', 92); d.text((x + 32, y + 72), '高原反应', font=f, fill=GOLDT, anchor='lm'); d.text((x + 34, y + 150), 'gāoyuán fǎnyìng', font=font('song', 44), fill=DARK, anchor='lm'); d.text((x + 34, y + 198), 'altitude sickness', font=font('song', 32), fill=MID, anchor='lm'); _check(d, x + 540, y + 44, 58)
    d.line([(x + 30, y + 232), (x + 610, y + 232)], fill=(225, 215, 200, 255), width=3); g = font('heavy', 76); d.text((x + 32, y + 288), '我有反应了', font=g, fill=GREY, anchor='lm'); d.line([(x + 26, y + 290), (x + 40 + d.textlength('我有反应了', font=g), y + 290)], fill=(215, 60, 50, 255), width=7); _cross(d, x + 546, y + 264, 48)
    d.text((x + 34, y + 356), "I'm getting turned on (rude)", font=font('song', 34), fill=MID, anchor='lm')
CARD_GY = base_card(1230, 50, 640, 392, _cgy)
CARD_CH = word_card(1330, 596, 540, '冠军', 'guànjūn', 'champion', hsz=112)
def _cxl(d, x, y):
    f = font('heavy', 100); d.text((x + 32, y + 78), '训练', font=f, fill=GOLDT, anchor='lm'); tx = x + 32 + d.textlength('训练', font=f) + 26; d.text((tx, y + 48), 'xùnliàn', font=font('song', 46), fill=DARK, anchor='lm'); d.text((tx, y + 108), 'to train', font=font('song', 32), fill=MID, anchor='lm')
    d.line([(x + 30, y + 156), (x + 550, y + 156)], fill=(225, 215, 200, 255), width=3); g = font('heavy', 58); d.text((x + 32, y + 208), '高原', font=g, fill=DARK, anchor='lm'); d.text((x + 32 + d.textlength('高原', font=g), y + 208), '训练', font=g, fill=GOLDT, anchor='lm'); d.text((x + 34, y + 266), 'altitude training', font=font('song', 34), fill=MID, anchor='lm')
CARD_XL = base_card(1270, 300, 580, 306, _cxl)
CARD_YT = two_card(1190, 46, 690, ('牙套', 'yátào', 'mouthguard'), ('追不上', 'zhuī bu shàng', "can't catch up"), hz=(100, 88))
CARD_AN = word_card(50, 300, 470, '按', 'àn', 'to press', hsz=124)
HUD_L = P(56, 742, 560, [['香蕉', ('dot',), '1根', ('dot',), '1.2米']], '1 banana · 1.2 m', sz=52, rh=68)
HUD_R = P(1190, 846, 660, [['安守仁', ('dot',), ('c', '没有吃的', RED)]], 'An Shouren · has no food', sz=52, rh=68)
HUD_B = P(330, 906, 760, [['建议', ('colon',), ('pct', '换香蕉')]], 'advice: take the banana', sz=72, rh=88, icon=True)
# ------------------------------------------------------------------ code pictures
def sign_img(stage=0):
    """the wooden sign, as close as his nose gets: planks, grain, painted letters."""
    r = np.random.default_rng(12); h, w = 700, 1500; g = cv2.resize(r.normal(0, 1, (h, 40)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); g = cv2.GaussianBlur(g, (0, 0), sigmaX=60, sigmaY=1.6); g /= np.abs(g).max(); y = np.arange(h)[:, None] / h
    wave = np.sin((y * 38 + 1.4 * cv2.GaussianBlur(cv2.resize(r.normal(0, 1, (6, 9)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC), (0, 0), 20)) * 2.2) * 0.10; L_ = (0.88 + 0.22 * g + wave)[..., None]
    im = np.clip(np.array([0.60, 0.41, 0.24], np.float32) * L_, 0, 1); im = Image.fromarray((im * 255).astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(im)
    for yy in (235, 470): d.line([(0, yy), (w, yy)], fill=(44, 26, 14, 255), width=9); d.line([(0, yy + 7), (w, yy + 7)], fill=(190, 142, 92, 255), width=3)
    d.rectangle([4, 4, w - 5, h - 5], outline=(44, 26, 14, 255), width=14)
    for x_ in (70, w - 70):
        for yy in (117, 585): dot(d, x_, yy, 15, (52, 44, 40, 255)); dot(d, x_ - 4, yy - 5, 5, (150, 142, 134, 255))
    f = font('heavy', 232); s1, s2 = '台阶', '108级'; w1, w2 = d.textlength(s1, font=f), d.textlength(s2, font=f); x_ = w / 2 - (w1 + w2 + 130) / 2
    for dx, dy, c in ((6, 7, (240, 200, 150, 120)), (0, 0, (120, 26, 20, 255))):
        d.text((x_ + dx, 352 + dy), s1, font=f, fill=c, anchor='lm', stroke_width=3, stroke_fill=c); dot(d, x_ + w1 + 65 + dx, 356 + dy, 20, c); d.text((x_ + w1 + 130 + dx, 352 + dy), s2, font=f, fill=c, anchor='lm', stroke_width=3, stroke_fill=c)
    return np.array(im).astype(np.float32) / 255
SIGN = sign_img()
def phone_pink(bg, ui, cx, top, wpx, rot=0.0):
    bw, bh = UW + 60, UH + 60; body = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(body); d.rounded_rectangle([0, 0, bw - 1, bh - 1], 92, fill=(232, 138, 150, 255), outline=(120, 56, 68, 255), width=5); d.rounded_rectangle([18, 18, bw - 19, bh - 19], 78, fill=(14, 12, 16, 255))
    m = Image.new('L', (UW, UH), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, UW - 1, UH - 1], 60, fill=255); body.paste(ui, (30, 30), m); b = np.array(body).astype(np.float32) / 255; k = wpx / bw
    Mx = cv2.getRotationMatrix2D((bw / 2, 0), rot, k); Mx[0, 2] += cx - bw / 2; Mx[1, 2] += top; lay = cv2.warpAffine(b, Mx, (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); lay = np.clip(lay, 0, 1); a = lay[..., 3]; shd = cv2.GaussianBlur(np.roll(shift_down(a, 18), 14, 1), (0, 0), 16)[..., None] * 0.6
    return bg * (1 - shd) * (1 - a[..., None]) + lay[..., :3] * a[..., None], Mx
BTN = (90, 1120, UW - 90, 1300)
def ui_fare(pressed=False):
    im = Image.new('RGB', (UW, UH), (238, 242, 248)); d = ImageDraw.Draw(im); blue = (38, 96, 190)
    d.rectangle([0, 0, UW, 150], fill=blue); d.line([(74, 52), (48, 78), (74, 104)], fill=(255, 255, 255), width=9, joint='curve')
    d.rounded_rectangle([44, 200, UW - 44, 1030], 36, fill=(255, 255, 255), outline=(212, 218, 228), width=3)
    f = font('heavy', 104); d.text((90, 316), '新海', font=f, fill=(34, 38, 48), anchor='lm'); d.text((UW - 90, 316), '爱荷华', font=f, fill=(34, 38, 48), anchor='rm')
    a, b = 90 + d.textlength('新海', font=f) + 34, UW - 90 - d.textlength('爱荷华', font=f) - 34; d.line([(a, 320), (b, 320)], fill=blue, width=11); d.line([(b - 32, 290), (b, 320), (b - 32, 350)], fill=blue, width=11, joint='curve')
    d.text((92, 404), 'Xinhai', font=font('song', 40), fill=(120, 124, 134), anchor='lm'); d.text((UW - 92, 404), 'Iowa', font=font('song', 40), fill=(120, 124, 134), anchor='rm')
    d.rounded_rectangle([90, 470, 280, 556], 43, fill=(226, 236, 252)); d.text((185, 512), '单程', font=font('heavy', 56), fill=blue, anchor='mm'); d.text((306, 514), 'one way', font=font('song', 40), fill=(120, 124, 134), anchor='lm')
    d.text((UW / 2, 700), '$900', font=font('hira', 210), fill=(214, 84, 32), anchor='mm')
    d.line([(90, 836), (UW - 90, 836)], fill=(222, 226, 234), width=3); g = font('heavy', 66); s1, s3 = '今天', '截止'; w1, w3 = d.textlength(s1, font=g), d.textlength(s3, font=g); m_ = d.textlength('23:59', font=font('hira', 66)); x = UW / 2 - (w1 + w3 + m_ + 40) / 2; red = (200, 48, 40)
    d.text((x, 908), s1, font=g, fill=red, anchor='lm'); d.text((x + w1 + 20, 908), '23:59', font=font('hira', 66), fill=red, anchor='lm'); d.text((x + w1 + m_ + 40, 908), s3, font=g, fill=red, anchor='lm'); d.text((UW / 2, 976), 'offer ends today, 23:59', font=font('song', 40), fill=(150, 90, 84), anchor='mm')
    o = 8 if pressed else 0; x0, y0, x1, y1 = BTN
    if not pressed: d.rounded_rectangle([x0, y0 + 12, x1, y1 + 12], 90, fill=(172, 112, 16))
    d.rounded_rectangle([x0, y0 + o, x1, y1 + o], 90, fill=(206, 146, 34) if pressed else (246, 186, 52), outline=(150, 96, 12), width=5); d.text((UW / 2, (y0 + y1) / 2 - 16 + o), '预订', font=font('heavy', 96), fill=(66, 38, 4), anchor='mm'); d.text((UW / 2, y1 - 32 + o), 'book', font=font('song', 38), fill=(96, 58, 8), anchor='mm'); return im
def ui_pass(blink):
    im = Image.new('RGB', (UW, UH), (238, 242, 248)); d = ImageDraw.Draw(im); blue = (38, 96, 190)
    d.rectangle([0, 0, UW, 150], fill=blue); d.line([(74, 52), (48, 78), (74, 104)], fill=(255, 255, 255), width=9, joint='curve'); d.rounded_rectangle([44, 200, UW - 44, 690], 36, fill=(255, 255, 255), outline=(212, 218, 228), width=3)
    d.text((UW / 2, 318), '请输入护照号码', font=font('heavy', 100), fill=(34, 38, 48), anchor='mm'); d.text((UW / 2, 408), 'enter your passport number', font=font('song', 46), fill=(120, 124, 134), anchor='mm')
    d.rounded_rectangle([96, 480, UW - 96, 620], 22, fill=(248, 250, 254), outline=blue, width=6)
    if blink: d.line([(136, 506), (136, 594)], fill=blue, width=8)
    for i, c in enumerate('123456789'):
        x_, y_ = 60 + (i % 3) * 265, 760 + (i // 3) * 170; d.rounded_rectangle([x_, y_, x_ + 250, y_ + 150], 20, fill=(255, 255, 255), outline=(206, 210, 220), width=3); d.text((x_ + 125, y_ + 74), c, font=font('hira', 72), fill=(40, 44, 54), anchor='mm')
    return im
def ui_chat(n, pulse):
    im = Image.new('RGB', (UW, UH), (6, 6, 8)); d = ImageDraw.Draw(im); d.rounded_rectangle([44, 52, 270, 134], 41, fill=(214, 44, 52)); dot(d, 88, 93, 13 if pulse else 9, (255, 255, 255)); d.text((116, 92), '直播', font=font('heavy', 58), fill=(255, 255, 255), anchor='lm')
    rows = (('画面呢？？', 'where did the picture go??', (120, 200, 255)), ('是铁兰的手！', "that's Tie Lan's hand!", (255, 190, 120)), ('这手我认识', 'I know that hand', (170, 230, 170)))
    for i, (zh, en, c) in enumerate(rows[:n]):
        y = 420 + i * 200; d.rounded_rectangle([44, y, UW - 60, y + 172], 34, fill=(40, 40, 48)); d.ellipse([70, y + 34, 164, y + 128], fill=c); d.ellipse([99, y + 52, 135, y + 88], fill=(40, 40, 48)); d.pieslice([85, y + 88, 149, y + 150], 180, 360, fill=(40, 40, 48))
        d.text((192, y + 62), zh, font=font('heavy', 76), fill=(255, 255, 255), anchor='lm'); d.text((194, y + 132), en, font=font('song', 40), fill=(186, 188, 198), anchor='lm')
    return im
UIF, UIFP, UIP, UIC = ui_fare(), ui_fare(True), (ui_pass(0), ui_pass(1)), {(n, p): ui_chat(n, p) for n in range(4) for p in (0, 1)}
def _screen(src):
    """the fare page mapped onto the blank white screen of the drawn phone (corners fitted to its edges); only pixels that are white in the drawing are replaced, so fingers and rim stay in front."""
    q = np.float32([(976.5, 96.0), (1303.0, 119.5), (1249.8, 799.0), (929.8, 768.5)]); ui = np.array(UIF).astype(np.float32) / 255; M_ = cv2.getPerspectiveTransform(np.float32([(0, 0), (UW, 0), (UW, UH), (0, UH)]), q)
    small = cv2.warpPerspective(cv2.GaussianBlur(ui, (0, 0), 0.9), M_, (src.shape[1], src.shape[0]), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); m = np.zeros(src.shape[:2], np.uint8); cv2.fillConvexPoly(m, np.int32(q), 1); m = cv2.dilate(m, np.ones((3, 3), np.uint8)); w = np.clip((src.min(2) - 0.55) / 0.35, 0, 1) * m
    n, lab, st, _ = cv2.connectedComponentsWithStats((w > 0.1).astype(np.uint8)); k = 1 + st[1:, 4].argmax(); w = (w * (lab == k))[..., None]; return src * (1 - w) + small * w
IM['phoneup'] = _screen(IM['phoneup']); IM['phoneup_o'] = _screen(IM['phoneup_o'])
_f = IM['finger']; _g = np.clip((_f[..., 1] - np.maximum(_f[..., 0], _f[..., 2]) - 0.04) / 0.30, 0, 1); FA = cv2.erode(1 - _g, np.ones((3, 3), np.uint8)); FA = cv2.GaussianBlur(FA, (0, 0), 0.6); FRGB = _f.copy(); FRGB[..., 1] = np.minimum(FRGB[..., 1], np.maximum(FRGB[..., 0], FRGB[..., 2])); del _f, _g
def leaf(img, x, y, s, ang, flip):
    m = np.zeros((H, W), np.float32); v = np.zeros((H, W), np.float32); c, n = math.cos(ang), math.sin(ang); P_ = lambda a, b: (x + c * a - n * b, y + n * a + c * b); th = np.linspace(0, math.pi, 14)
    p = [P_(-s * math.cos(a), s * 0.42 * flip * math.sin(a)) for a in th] + [P_(s * math.cos(a), -s * 0.42 * flip * math.sin(a)) for a in th]
    cv2.fillPoly(m, [np.int32(np.array(p) * 8)], 1.0, cv2.LINE_AA, 3); a_, b_ = P_(-s * 1.35, 0), P_(s * 0.9, 0); cv2.line(v, (int(a_[0]), int(a_[1])), (int(b_[0]), int(b_[1])), 1.0, 3, cv2.LINE_AA)
    img = over(img, np.array([0.17, 0.10, 0.05], np.float32), cv2.dilate(m, np.ones((5, 5), np.uint8))); img = over(img, np.array([0.70, 0.42, 0.16], np.float32), m); return over(img, np.array([0.30, 0.17, 0.07], np.float32), v)
def cloudash(img, M, t, t0, ox, oy, n=26, seed=6, rad=150, a=0.62):
    """soft grey ash puffs rolling up and out of the burner."""
    u = t - t0
    if u < 0: return img
    r = np.random.default_rng(seed); m = np.zeros((H // 4, W // 4), np.float32); k = M[0, 0]
    for i in range(n):
        an = r.uniform(-math.pi, 0); sp = r.uniform(60, 330); rr = r.uniform(0.35, 1.0) * rad * (0.45 + 0.75 * ease_out(u / 1.1)); d_ = sp * ease_out(u / 0.9) + 30 * u; x, y = pt(M, ox + math.cos(an) * d_ * 1.25, oy + math.sin(an) * d_ * 0.8 - 34 * u); g = np.zeros_like(m); cv2.circle(g, (int(x / 4), int(y / 4)), max(2, int(rr * k / 4)), 1.0, -1); m = np.maximum(m, g * r.uniform(0.35, 0.9))
    m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 9), (W, H)); return over(img, np.array([0.70, 0.68, 0.66], np.float32), m * a * (1 - 0.55 * clamp01((u - 0.5) / 1.3)))
# ------------------------------------------------------------------ shots
def S_summit(t, t0):
    p = [(0, 300, 130, 2.3), (1.15, 420, 145, 2.25), (2.5, 900, 520, 1.25), (4.7, 905, 545, 1.14)]; img, M = path(IM['summit'], p, t, sh=breath(t, 2.5 * clamp01((t - 2) / 0.5))); img = wind(img, t, 0.28 if t < 2 else 0.14, 4, 18); return card_in(img, CARD_TOP, t, CARD1, (1495, 155))
def S_pov1(t, t0):
    u = (t - t0) / 1.2; v_ = 0.5 * math.floor(u * 3) / 3 + 0.5 * u; z = 2.95 + 2.2 * v_ + 0.06 * math.sin(t * 9); return heavyblur(view(IM['summit'], 690 + 120 * v_ + 5 * math.sin(t * 5), 700 + 8 * math.sin(t * 7), z, rot=2.0 * math.sin(t * 4))[0], 30)
_SBG = []
def S_sign(t, t0):
    if not _SBG: _SBG.append(heavyblur(view(IM['summit'], 690, 640, 3.0)[0], 26) * 0.92)
    u = t - t0; k = 1.30 - 0.24 * ease_out(u / 0.35) + 0.030 * u; bg = view(_SBG[0], 960, 540, 1.08 + 0.02 * u)[0]; b = breath(t, 5); h, w = SIGN.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h / 2), -1.6 + 0.3 * math.sin(t * 2), k * 0.98); M[0, 2] += 1010 - w / 2; M[1, 2] += 690 - h / 2 + b[1]
    px = 960 - 90; bg[640:, px:px + 180] = np.array([0.27, 0.18, 0.11], np.float32); lay = np.clip(cv2.warpAffine(SIGN, M, (W, H), flags=cv2.INTER_CUBIC), 0, 1); a = lay[..., 3:4]; shd = cv2.GaussianBlur(shift_down(a[..., 0], 24), (0, 0), 20)[..., None] * 0.5
    return card_in(bg * (1 - shd) * (1 - a) + lay[..., :3] * a, CARD_STEP, t, CARD2, (440, 220))
def S_pass1(t, t0):
    u = (t - t0) / (PASS2 - t0); img, M = go(lids('pass1', t, '03'), (760, 440, 1.04), (800, 420, 1.12), u, sh=add2(breath(t, 3), shake(t, t0, 8, 0.2, 1))); img = card_in(img, CARD_TANG, t, CARD3, (345, 151)); return label(img, '第六趟', *pt(M, 700, 262), t, t0 + 0.2)
def S_pass2(t, t0):
    u = (t - t0) / 1.4; img, M = go(IM['pass2b'], (790, 440, 1.05), (745, 455, 1.12), u, sh=add2(breath(t, 3), shake(t, t0, 8, 0.2, 2))); img = comp(img, CARD_TANG, 1.0); return label(img, '第七趟', *pt(M, 722, 250), t, t0 + 0.1)
def S_pass3(t, t0):
    u = (t - t0) / 1.6; img, M = go(IM['pass3b'], (755, 440, 1.05), (800, 430, 1.12), u, sh=add2(breath(t, 4), shake(t, t0, 8, 0.2, 3))); img = comp(img, CARD_TANG, 1.0); return label(img, '第八趟', *pt(M, 842, 230), t, t0 + 0.1)
def S_crawl(t, t0):
    u = (t - t0) / 1.9; y = 660 - 120 * ease_out(u / 0.5); return view(IM['crawl'], lerp(700, 780, u), y, lerp(1.16, 1.10, u), sh=breath(t, 6))[0]
def S_shadow(t, t0):
    s = (0, 0); amp = 0
    for p in PUNCH: s = add2(s, shake(t, p, 13, 0.16, 7)); amp = max(amp, 1 - (t - p) / 0.16 if 0 <= t - p < 0.16 else 0)
    img, M = path(IM['shadow'], [(t0, 800, 640, 1.75), (t0 + 0.25, 800, 640, 1.75), (t0 + 0.8, 770, 470, 1.10), (TWO1, 770, 440, 1.18)], t, sh=s); img = wind(img, t, 0.10, 8, 10)
    if amp > 0:                                                              # the punch: two air lines ahead of the fist, on the beat of the swish
        m = np.zeros((H, W), np.float32); x, y = pt(M, 562, 268); [cv2.ellipse(m, (int(x) + 30, int(y)), (int(60 + 46 * j), int(60 + 46 * j)), 0, 150, 210, 1.0, 5, cv2.LINE_AA) for j in (0, 1)]; img = over(img, np.ones(3, np.float32), m * 0.8 * amp)
    return card_in(img, CARD_TIE, t, CARD4, (310, 230))
def S_two1(t, t0): return go(lids('two_a', t, '05'), (768, 470, 1.03), (720, 452, 1.11), ease_io((t - t0) / (FAN0 - t0)), sh=breath(t, 3))[0]
def S_fan(t, t0): return go(lids('fanying', t, '05'), (790, 330, 1.60), (790, 338, 1.72), (t - t0) / (SIL0 - t0), sh=breath(t, 3))[0]
def S_silence(t, t0):
    u = (t - t0) / (TIE6 - t0); img, M = go(IM['two_a'], (768, 455, 1.02), (768, 470, 1.10), u, sh=breath(t, 2)); v = u * 1.1; x, y = pt(M, lerp(330, 1240, v), 890 - 95 * abs(math.sin(v * 8.0)) * (1 - 0.35 * v)); s_ = twos(t); img = leaf(img, x, y, 19, s_ * 9, 0.35 + 0.65 * abs(math.sin(s_ * 7))); return wind(img, t, 0.22, 6, 16)
def S_tie6(t, t0): return go(lids('tieclose', t, '06'), (768, 400, 1.12), (768, 395, 1.24), (t - t0) / (TWO2 - t0))[0]
def S_two2(t, t0):
    u = (t - t0) / (SIYU7 - t0); img, M = go(IM['two_b'], (800, 470, 1.10), (830, 480, 1.20), ease_out(u), sh=shake(t, t0 + 0.05, 7, 0.25, 5)); v = clamp01((t - t0) / 0.6)
    m = np.zeros((H, W), np.float32); r = np.random.default_rng(3)          # a little dust off the paving where her back foot has slid
    for i in range(14): x, y = pt(M, 1405 + r.uniform(-70, 60) - 46 * v, 905 - r.uniform(0, 26) * v); cv2.circle(m, (int(x), int(y)), int(r.uniform(10, 26) * (0.6 + v)), 1.0, -1)
    return over(img, np.array([0.78, 0.74, 0.68], np.float32), cv2.GaussianBlur(m, (0, 0), 13) * 0.55 * (1 - v))
def S_siyu7(t, t0):
    u = (t - t0) / (PALMS0 - t0); img = go(lids('siyu', t, '07'), (800, 420, 1.24), (830, 410, 1.34), ease_out(u), sh=add2(breath(t, 6 * (1 - u)), shake(t, t0, 12, 0.3, 4)))[0]; return card_in(img, CARD_GY, t, CARD7, (1550, 246))
def S_palms(t, t0):
    k = smooth((t - PALMS1) / 0.16); a = (768, 430 + 0 * t, lerp(1.03, 1.10, (t - t0) / (PALMS1 - t0) if t < PALMS1 else 1)); b = (790, 330, 1.52 + 0.06 * clamp01((t - PALMS1) / (TIE9 - PALMS1))); return view(lids('palms', t, '08'), *[lerp(p, q_, k) for p, q_ in zip(a, b)], sh=add2(breath(t, 3), shake(t, PALMS1 + 0.12, 9, 0.2, 2)))[0]
def S_tie9(t, t0):
    px = 5.5 * smooth((t - BROW) / 0.12); key = 'tieclose_o' if flap('09', t) else 'tieclose'; return go(brow_up(key, t, px), (768, 372, 1.26), (768, 372, 1.40), (t - t0) / (CHAMP0 - t0))[0]
def S_champ(t, t0):
    k = ease_out((t - t0) / 0.3); u = (t - t0) / (LENS0 - t0); img = view(lids('champ', t, '10'), lerp(560, 800, k), 432, 1.05 + 0.10 * u, sh=shake(t, t0, 10, 0.3, 6))[0]; return card_in(img, CARD_CH, t, CARD10, (1600, 691))
def S_lens(t, t0):
    u = t - t0; img = view(IM['lens'], 780, 440, 1.24 - 0.16 * ease_out(u / 0.18) + 0.05 * u, sh=shake(t, t0, 34, 0.35, 9))[0]
    if u < 0.14: m, c = focus_lines(t, alpha=0.6, seed=3, inner=(0.5, 0.5), cx=930, cy=420); img = over(img, c, m)
    return card_in(img, CARD_CH, t, CARD10, (1600, 691))
def S_chat(t, t0):
    u = t - t0; n = 1 + (u > 0.75) + (u > 1.4); bg = view(blurred('lens', (780, 440, 1.3), 24, 0.45), 960 + 18 * math.sin(t * 1.3), 540, 1.06)[0]; k = back_out(clamp01(u / 0.2), 1.2); img = phone_over(bg, UIC[(n, int(twos(t) * 2) % 2)], 850 + 8 * math.sin(t * 1.7), 12 + 5 * math.sin(t * 2.3) + (1 - k) * 300, 622 * (1 + 0.012 * u), 0.8 * math.sin(t * 1.4)); return card_in(img, CARD_XL, t, CARD11, (1560, 453))
def S_point(t, t0):
    u = t - t0; k = back_out(clamp01(u / 0.25), 1.4); return view(lids('point', t, '12'), lerp(700, 790, k), 400, 1.045 + 0.022 * u, sh=add2((0, 3 + 2 * math.sin(2 * math.pi * t / 0.95)), shake(t, t0 + 0.05, 6, 0.25, 2)))[0]
def S_pov12(t, t0):
    u = t - t0; return heavyblur(view(IM['eave'], 760 + 60 * math.sin(u * 2.4), 440 + 22 * math.sin(u * 3.1), 1.02 + 0.10 * u, rot=2 * math.sin(u * 2))[0], 30)
def S_tieup(t, t0): return go(lids('tieup', t, '13'), (860, 400, 1.24), (880, 370, 1.34), (t - t0) / (EAVE0 - t0))[0]
def S_eave(t, t0):
    a, b = CARD13, SIYU14; k = smooth((t - a) / 0.16); p = (790, lerp(500, 440, clamp01((t - t0) / (a - t0))), lerp(1.02, 1.14, clamp01((t - t0) / (a - t0)))); q_ = (865, 392, 1.46 + 0.06 * clamp01((t - a) / (b - a)))
    j = 5 * max(0, math.sin(2 * math.pi * (t - t0) / 0.5)) ** 3; img = view(IM['eave'], *[lerp(m, n, k) for m, n in zip(p, q_)], sh=(0, j if t > t0 + 0.2 else 0))[0]; img = wind(img, t, 0.14, 5, 12); return card_in(img, CARD_YT, t, CARD13, (1535, 205))
def S_siyu14(t, t0):
    u = (t - t0) / 1.25; img = go(lids('siyu', t, '14'), (850, 400, 1.36), (850, 385, 1.52), ease_out(u), sh=shake(t, t0, 10, 0.25, 3))[0]; return card_in(img, CARD_YT, t, CARD13, (1535, 205))
def S_three(t, t0):
    T_ = lambda x: t0 + x; w = (768, 432, 1.0); s = (330, 300, 1.85); b = (520, 500, 2.5); m = (830, 130, 2.5); l = (1130, 540, 1.9)
    p = [(T_(0),) + w, (T_(0.45), 768, 440, 1.04), (T_(0.6),) + s, (T_(0.95), 335, 330, 1.95), (T_(1.1),) + b, (T_(1.45), 530, 495, 2.62), (T_(1.6),) + m, (T_(1.95), 835, 128, 2.62), (T_(2.1),) + l, (T_(2.45), 1120, 530, 2.0), (T_(2.62), 768, 432, 1.02), (T_(3.0), 768, 440, 1.07)]; return path(IM['threeway2'], p, t)[0]
def S_mpov(t, t0):
    a = 1.6 * math.sin(2 * math.pi * t / 3.1); img, M = view(IM['mpov2'], 768, 432, 1.01 + 0.05 * (t - t0) / 3.5, rot=a, sh=(a * 10, 5 * math.sin(t * 3.4))); img = comp(img * (1 - LENSV), POVLAY, 1.0)
    for box, t1 in (((292, 108, 588, 700), HUD15 - 0.2), ((876, 48, 1346, 680), HUD15B - 0.2)):
        if t >= t1: u = ease_out((t - t1) / 0.18); (x0, y0), (x1, y1) = pt(M, box[0], box[1]), pt(M, box[2], box[3]); g = 90 * (1 - u); img = brackets(img, x0 - g, y0 - g, x1 + g, y1 + g, 1.0, 60, th=6)
    img = card_in(img, HUD_L, t, HUD15, (336, 811)); img = card_in(img, HUD_R, t, HUD15B, (1520, 915)); return card_in(img, HUD_B, t, HUD15C, (710, 985))
def S_phoneup(t, t0):
    u = t - t0; k = back_out(clamp01(u / 0.22), 1.5); return view(lids('phoneup', t, '16'), lerp(640, 800, k), 380, 1.10 + 0.05 * u, sh=add2(breath(t, 3), shake(t, t0, 12, 0.25, 7)))[0]
def S_grab(t, t0):
    u = t - t0; img = view(IM['grab'], 768 - 40 * math.sin(u * 5), lerp(580, 478, ease_out(u / 0.35)), 1.16 - 0.10 * ease_out(u / 0.3) + 0.08 * u, rot=3.2 * math.sin(u * 6.0) * math.exp(-u), sh=shake(t, t0, 26, 0.35, 5))[0]
    if u < 0.25: m, c = focus_lines(t, alpha=0.6 * (1 - u / 0.25), seed=7, inner=(0.7, 0.62)); img = over(img, c, m)
    return img
def S_press(t, t0):
    u = t - t0; hit = t >= TAP; z = 1180 * (1 + 0.05 * u); kk = z / (UW + 60); top = 600 - (30 + 1210) * kk; bg = blurred('bite', (768, 700, 1.6), 24, 0.35); s = shake(t, TAP, 12, 0.25, 4); img, M = phone_pink(bg, UIFP if hit else UIF, 960 + s[0], top + s[1], z, 0.5 * math.sin(t * 3))
    d_ = 1 - ease_io((t - t0) / (TAP - t0)); hov = -230 * d_ - (10 * math.sin(u * 26) if not hit else 0); tx, ty = 960 + s[0] + 300 * d_, 604 + s[1] + hov * 1.6; sc = 1.35; h, w = FA.shape
    shd = paste(np.zeros((H, W, 3), np.float32), np.ones_like(FRGB), FA, tx - (FINGER_TIP[0] - w / 2) * sc + 16 + 70 * d_, ty - (FINGER_TIP[1] - h / 2) * sc + 18 + 90 * d_, sc)[..., 0]; img = img * (1 - 0.38 * cv2.GaussianBlur(shd, (0, 0), 14 + 16 * d_)[..., None]); img = paste(img, FRGB, FA, tx - (FINGER_TIP[0] - w / 2) * sc, ty - (FINGER_TIP[1] - h / 2) * sc, sc)
    v = (t - TAP) / 0.3
    if 0 <= v < 1: m = np.zeros((H, W), np.float32); cv2.ellipse(m, (960, 604), (int(120 + 420 * v), int(50 + 170 * v)), 0, 0, 360, 1.0, 8, cv2.LINE_AA); img = over(img, np.array([1, 0.93, 0.6], np.float32), m * (1 - v))
    return img
def S_shout(t, t0): u = t - t0; return view(lids('shout', t, '18'), 790, 495, 1.36 - 0.16 * ease_out(u / 0.2) + 0.08 * u, sh=shake(t, L['18'] + 0.1, 16, 0.35, 8))[0]
def S_passp(t, t0):
    u = t - t0; bg = view(blurred('bite', (768, 700, 1.6), 24, 0.35), 960 + 30 * math.sin(t * 2), 540, 1.06)[0]; k = back_out(clamp01(u / 0.18), 1.3); z = 1010 * (0.92 + 0.08 * k + 0.035 * u); img = phone_pink(bg, UIP[int(twos(t) * 3) % 2], 1180 + 7 * math.sin(t * 5), -70 + 6 * math.sin(t * 6.3), z, 1.1 * math.sin(t * 2.6))[0]; return card_in(img, CARD_AN, t, CARD18, (285, 395))
def S_bite(t, t0):
    u = t - t0; img = view(IM['bite'], 830, lerp(420, 370, ease_out(u / 0.3)), 1.28 + 0.10 * u, sh=shake(t, CRUNCH, 22, 0.35, 6))[0]; return comp(img, CARD_AN, 1.0)
def S_net(t, t0):
    u = t - t0; k = ease_out(u / 0.6) ; img = view(IM['netdown'], 768, lerp(300, 470, k), lerp(1.24, 1.06, k), rot=-2 * (1 - k), sh=shake(t, t0 + 0.38, 24, 0.25, 6))[0]; m, c = focus_lines(t, alpha=0.4, seed=12, inner=(0.66, 0.6)); return over(img, c, m)
def S_white(t, t0): img = invert_impact(view(IM['burst'], 760, 400, 1.35)[0]); return 1 - (1 - img) * 0.86
def S_burst(t, t0):
    u = t - t0; img = view(IM['burst'], 768, lerp(500, 440, ease_out(u / 0.4)), 1.24 - 0.21 * ease_out(u / 0.3) - 0.01 * u, rot=1.6 * math.sin(u * 7) * (1 - u), sh=shake(t, t0, 40, 0.5, 3))[0]; m, c = focus_lines(t, alpha=0.75 * (1 - 0.6 * u), seed=9, inner=(0.86, 0.80)); return over(img, c, m)
def S_burner(t, t0):
    u = t - t0; img, M = path(IM['burner'], [(t0, 560, 300, 1.75), (t0 + 0.55, 560, 300, 1.80), (t0 + 0.75, 640, 742, 1.52), (RAIL0, 640, 728, 1.62)], t, rot=0.8 * math.sin(u * 7) * math.exp(-u), sh=shake(t, THUD, 30, 0.5, 2)); return cloudash(img, M, t, t0, 620, 800)
def S_rail(t, t0):
    u = t - t0; x = 700 + 60 * math.sin(u * 17) * math.exp(-u * 1.2); return view(lids('rail', t, '20'), x, 360, 1.46 + 0.12 * u, sh=shake(t, t0, 10, 0.3, 3))[0]
def S_pov20(t, t0):
    u = t - t0; k = smooth((u - 0.45) / 0.2); return heavyblur(view(GBG, lerp(980, 640, k) + 90 * math.sin(u * 6), lerp(400, 640, smooth((u - 0.8) / 0.2)), 1.25, rot=4 * math.sin(u * 5))[0], 32)
def S_gfly(t, t0):
    u = (t - t0) / 1.9; img, M = view(GBG, lerp(640, 800, ease_io(u)), lerp(360, 560, ease_io(u)), lerp(1.22, 1.06, u)); v = u * 1.05; x, y = pt(M, lerp(30, 1010, v), 150 + 130 * v + 560 * v * v); s = lerp(1.55, 0.62, v) * M[0, 0] / 1.25; img = paste(img, GRGB, GA, x, y, s, -40 - 400 * v)
    if v < 0.55:                                                             # it passes in front of the post at first; then away from us over the clouds
        pass
    return img
def S_chop(t, t0):
    u = (t - t0) / 3.1; j = 9 * math.exp(-(t - CLICK) * 9) * math.cos((t - CLICK) * 40) if t > CLICK else 0; img, M = view(IM['chop'], lerp(800, 830, u), lerp(440, 400, u), lerp(1.04, 1.34, ease_io(u)), sh=(0, j)); x, y = pt(M, *CLICK21); m = np.zeros((H, W), np.float32); v = (t - CLICK) / 0.22
    if 0 <= v < 1: [cv2.line(m, (int(x + math.cos(a) * (60 + 60 * v)), int(y + math.sin(a) * (60 + 60 * v))), (int(x + math.cos(a) * (96 + 90 * v)), int(y + math.sin(a) * (96 + 90 * v))), 1.0, 6, cv2.LINE_AA) for a in (-2.2, -1.57, -0.94)]; img = over(img, np.ones(3, np.float32), m * (1 - v))
    q_ = (t - t0 - 1.15) / 0.8
    if 0 < q_ < 1: gx, gy = pt(M, *GOLD21); m = np.zeros((H, W), np.float32); star(m, gx, gy, 95 * math.sin(math.pi * q_) + 1, 0.0); img = np.clip(img + cv2.GaussianBlur(m, (0, 0), 14)[..., None] * GOLDC * 1.6, 0, 1); img = over(img, np.array([1, 0.96, 0.78], np.float32), m)
    return img
def S_splash(t, t0): u = t - t0; return view(IM['splash'], 768, 440, 1.20 - 0.12 * ease_out(u / 0.25) + 0.03 * u, sh=shake(t, t0, 22, 0.45, 5))[0]
def S_settled(t, t0):
    u = (t - t0) / 2.35; img, M = go(IM['settled'], (768, 420, 1.09), (850, 515, 1.13), ease_io(u) * 0.6 + u * 0.4); m = np.zeros((H, W), np.float32); x, y = pt(M, 742, 588)
    for i in range(3):
        v = (t - t0) / 1.5 - 0.22 * i
        if 0 < v < 1: g = np.zeros_like(m); k = M[0, 0]; cv2.ellipse(g, (int(x), int(y)), (int((120 + 150 * v) * k), int((34 + 50 * v) * k)), 3, 8, 172, 1.0, 3, cv2.LINE_AA); m = np.maximum(m, g * (1 - v))
    return over(img, np.array([1.0, 0.72, 0.42], np.float32), m * 0.55)
def S_bai(t, t0):
    p = [(t0, 1175, 485, 2.5), (t0 + 0.55, 1160, 478, 2.42), (t0 + 1.75, 800, 470, 1.10), (T_END, 800, 465, 1.21)]; u = t - t0
    img = path(IM['bai'], p, t)[0]; return wind(img, t, 0.16, 14, 12, 0.10)
