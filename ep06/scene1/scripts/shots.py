# Ep06 scene 1 renderer (猴子, the gate: script rows 1-17).  Pipeline copied from ep05/scene3/scripts/render.py.
# Held key drawings + camera moves, mouth flaps on twos from aligned masked-edit patches, code-drawn cards / HUD / noticeboard / phone screens / title.
# Rules from ep01/qc-lessons.md: no warps of drawings, gestures are separate keys joined by hard cuts, overlays are opaque, small punctuation drawn as
# shapes, on-screen text drawn in code, every monkey is painted into its shot.   usage: render.py OUT_clean.mp4 [--preview t1,t2,...]
#====HEAD====
KEYS = ['bus', 'siyu', 'logan_sign', 'board', 'popo_call', 'logan_crouch', 'popo_shoe', 'corn', 'hostage', 'luye_wall', 'luye_eyes', 'luye_turn', 'logan_frame',
        'troop_a', 'troop_b', 'liu', 'spies']
IM = {k: rd(G + k + '.png') for k in KEYS if os.path.exists(G + k + '.png')}
IM['set'] = rd(E + 'ref/set_gate.png')
MEAS = {}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'meas.py')).read())
# ------------------------------------------------------------------ the noticeboard, lettered in perspective in code wherever its face is seen
def board_face(underline=0.0):
    w, h = 960, 1166
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    ink = (62, 38, 28, 255); red = (168, 42, 32, 255)
    f0 = font('heavy', 150); a, b = '猴区', '三不'; wa, wb = d.textlength(a, font=f0), d.textlength(b, font=f0); x = w / 2 - (wa + wb + 90) / 2
    d.text((x, 150), a, font=f0, fill=red, anchor='lm'); d.ellipse([x + wa + 33, 144, x + wa + 57, 168], fill=red); d.text((x + wa + 90, 150), b, font=f0, fill=red, anchor='lm')
    d.line([(90, 268), (w - 90, 268)], fill=ink, width=9)
    for i, (t_, y) in enumerate((('不喂', 420), ('不摸', 640))): d.text((w / 2, y), t_, font=font('heavy', 176), fill=ink, anchor='mm')
    f3 = font('heavy', 142); tw = d.textlength('不看它的眼睛', font=f3); d.text((w / 2, 880), '不看它的眼睛', font=f3, fill=ink, anchor='mm')
    return np.array(lay).astype(np.float32) / 255
def letter_board(img, q, up=1):
    """map the face into the panel's four measured corners (TL, TR, BR, BL in source px), shaded by the panel's own light."""
    f = board_face(); h, w = f.shape[:2]; q = np.float32(q); c = q.mean(0); q = c + (q - c) * 0.94
    Hm = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), q)
    k = max(1, int(w / max(20, np.linalg.norm(q[1] - q[0])) / 2)); f = cv2.GaussianBlur(f, (0, 0), 0.45 * k + 0.01)
    lay = cv2.warpPerspective(f, Hm, (img.shape[1], img.shape[0]), flags=cv2.INTER_LINEAR); a = lay[..., 3:4]
    return img * (1 - a * 0.93) + lay[..., :3] * a * 0.93 / np.maximum(1, 1)
for _k, _q in BOARDS.items():
    if _k in IM: IM[_k] = letter_board(IM[_k], _q)
def nub(img, x, y, s, ang=0):
    """the gold barrel on HIS RIGHT temple arm where a front-view drawing lost it: a ribbed nub, drawn at 8x and set just outside the frame corner."""
    n = 64; m = Image.new('RGBA', (n * 2, n * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(m)
    d.rounded_rectangle([20, 34, 108, 94], 16, fill=(196, 146, 52, 255), outline=(70, 48, 20, 255), width=7)
    for xx in (42, 62, 82): d.line([(xx, 40), (xx, 88)], fill=(120, 84, 30, 255), width=6)
    d.line([(28, 48), (100, 48)], fill=(240, 205, 120, 255), width=6)
    a = np.array(m).astype(np.float32) / 255; Mx = cv2.getRotationMatrix2D((n, n), ang, s / (n * 2)); Mx[0, 2] += x - n; Mx[1, 2] += y - n
    a = cv2.warpAffine(cv2.GaussianBlur(a, (0, 0), 3), Mx, (img.shape[1], img.shape[0]), flags=cv2.INTER_AREA)
    return img * (1 - a[..., 3:4]) + a[..., :3] * a[..., 3:4]
for _k, _v in NUBS.items():
    if _k in IM: IM[_k] = nub(IM[_k], *_v)
for _k, _rs in PAINT.items():                                                # tiny scribbles that look like a maker's name: filled with the dark next to them
    for (x0, y0, x1, y1) in _rs:
        if _k in IM: IM[_k] = cv2.inpaint((IM[_k] * 255).astype(np.uint8), cv2.rectangle(np.zeros(IM[_k].shape[:2], np.uint8), (x0, y0), (x1, y1), 255, -1), 4, cv2.INPAINT_TELEA).astype(np.float32) / 255
OPEN = {'siyu': ['siyu_open'], 'logan_sign': ['sign_open'], 'popo_call': ['call_open'], 'logan_crouch': ['crouch_open'], 'popo_shoe': ['shoe_open'], 'luye_wall': ['wall_open'],
        'luye_eyes': ['eyes_open'], 'logan_frame': ['frame_open'], 'spies': ['shou_open', 'pang_open']}
for _k, _ps in OPEN.items():
    if _k in IM:
        for _i, _p in enumerate(_ps): IM[_k + '_o' + (str(_i) if _i else '')] = patch_on(IM[_k], _p)
#====HUD====
# ------------------------------------------------------------------ cards (script rows 5, 7, 10, 13, 16)
CARD_GEN = word_card(50, 90, 600, '一根', 'yì gēn', 'one (stick)', hsz=100, h=176)
CARD_HOU = word_card(50, 300, 600, '后悔', 'hòuhuǐ', 'to regret', hsz=100, h=176)
CARD_HOUZI = pair_card(*XY['houzi'], 600, '猴子', 'hóuzi', 'monkey', '孩子', 'háizi', 'child', gsz=112, bsz=84)
CARD_DAN = word_card(*XY['dan'], 455, '胆子', 'dǎnzi', 'nerve, guts', hsz=112)
CARD_YAN = pair_card(*XY['yan'], 720, '眼睛', 'yǎnjing', 'eyes', '眼镜', 'yǎnjìng', 'glasses', gsz=112, bsz=84, foot=[('h', '算了'), ('e', 'suàn le = forget it')])
CARD_ZHAI = word_card(*XY['zhai'], 670, '摘', 'zhāi', 'to take off (glasses, hats, ears)', hsz=124)
# ------------------------------------------------------------------ status corner: 钱够：N天 · 签证：43天  (x=64, y=742, h=76)
_ST = {}
def status(n, frm=None, lit=0.0, at=(64, 742)):
    key = (n, frm, round(lit, 1), at)
    if key in _ST: return _ST[key]
    segs = ['钱够', 'colon'] + ([('old', frm), '天', 'arrow'] if frm else []) + [('new', n), '天', 'dot', '签证', 'colon', ('new', '43'), '天']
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
ST_TOP = (1230, 64)                                                          # rows 14 and 17: the corner readout sits top right, clear of the monkey on the wall
def pov(img, st=None, a=1.0):
    img = img * (1 - LENSV); img = comp(img, POVLAY, a)
    return glow_layer(img, st if st is not None else status('3'), a, 0.5)
# ------------------------------------------------------------------ HUD panels
P3 = P(1180, 612, 708, [['不看眼睛', ' = ', ('pct', 'no eye contact')]], None, sz=46, rh=88)
P11 = P(*XY['tag11'], 720, [['陆野', ('dot',), '见过', ('colon',), '熊猫基地'], ['欠他', ('colon',), ('pct', '￥6,800')]], 'Lu Ye · met: panda base · you owe him ¥6,800', sz=52, rh=78)
P14A = P(560, 566, 800, [['藏酋猴', ('pct', ' ×17')], ['正在扫描', ('colon',), '眼睛', ('ell',)]], 'Tibetan macaque ×17 · scanning: EYES', sz=54, rh=74)
P14B = P(560, 566, 800, [['藏酋猴', ('pct', ' ×17')], ['正在扫描', ('colon',), '眼睛', ('ell',)], ['预测', ('colon',), ('c', '？？？', RED)]], 'Tibetan macaque ×17 · scanning: EYES · prediction: ???', sz=54, rh=74)
P17 = P(530, 566, 860, [['它们在看你']], None, sz=66, rh=92)
P17B = P(530, 566, 860, [['它们在看你'], ['原因', ('colon',), ('pct', '你在看它们')]], "they're looking at you · reason: you're looking at them", sz=62, rh=88)
# ------------------------------------------------------------------ phone screens (rows 4 and 8), drawn in code
UW, UH = 900, 1500
def phone_over(bg, ui, cx, top, wpx, rot=0.0):
    bw, bh = UW + 44, UH + 44
    body = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(body); d.rounded_rectangle([0, 0, bw - 1, bh - 1], 84, fill=(12, 12, 14, 255), outline=(70, 72, 80, 255), width=5)
    m = Image.new('L', (UW, UH), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, UW - 1, UH - 1], 64, fill=255); body.paste(ui, (22, 22), m)
    b = np.array(body).astype(np.float32) / 255; k = wpx / bw
    Mx = cv2.getRotationMatrix2D((bw / 2, 0), rot, k); Mx[0, 2] += cx - bw / 2; Mx[1, 2] += top
    lay = cv2.warpAffine(cv2.GaussianBlur(b, (0, 0), 0.5 / k), Mx, (W, H), flags=cv2.INTER_LINEAR); a = lay[..., 3]
    shd = cv2.GaussianBlur(np.roll(np.roll(a, 18, 0), 14, 1), (0, 0), 16)[..., None] * 0.6
    return bg * (1 - shd) * (1 - a[..., None]) + lay[..., :3] * a[..., None]
_BL = {}
def blurred(k, cam, s, dim):
    if k not in _BL: _BL[k] = cv2.GaussianBlur(view(IM[k], *cam)[0], (0, 0), s) * (1 - dim)
    return _BL[k]
GREEN = (38, 160, 90)
def ui_order(t):
    im = Image.new('RGB', (UW, UH), (246, 246, 248)); d = ImageDraw.Draw(im)
    ts = [L['04'] + wt('04', w) - 0.08 for w in ('门票', '大', '缆车')]
    rows = [('门票', '￥160 ×2', 'entry'), ('一日游', '￥98 ×2', 'day tour, by bus'), ('缆车', '￥87 ×2', 'cable car')]
    for i, (a, b, c) in enumerate(rows):
        y = 70 + i * 190
        if t < ts[i]: continue
        d.rounded_rectangle([40, y, UW - 40, y + 168], 26, fill=(255, 255, 255), outline=(222, 222, 228), width=3)
        d.text((80, y + 66), a, font=font('heavy', 78), fill=(40, 40, 46), anchor='lm'); d.text((82, y + 134), c, font=font('song', 36), fill=(130, 130, 138), anchor='lm')
        d.text((UW - 80, y + 78), b, font=font('heavy', 74), fill=(40, 40, 46), anchor='rm')
    if t >= PAID4:
        d.line([(60, 664), (UW - 60, 664)], fill=(205, 205, 212), width=4)
        d.text((80, 766), '合计', font=font('heavy', 82), fill=(40, 40, 46), anchor='lm'); d.text((UW - 80, 766), '￥690', font=font('heavy', 142), fill=(205, 60, 44), anchor='rm')
    if t >= PAID4 + 0.55:
        d.rounded_rectangle([170, 880, UW - 170, 1040], 80, fill=GREEN); d.line([(240, 962), (274, 996), (332, 924)], fill=(255, 255, 255), width=15, joint='curve')
        d.text((372, 960), '已支付', font=font('heavy', 94), fill=(255, 255, 255), anchor='lm')
    d.rectangle([0, 1075, UW, UH], fill=(34, 36, 42)); d.rounded_rectangle([UW / 2 - 60, 1420, UW / 2 + 60, 1430], 5, fill=(90, 92, 100))      # a dark app footer: the captions sit on it
    return im
def ui_pay(t):
    im = Image.new('RGB', (UW, UH), (246, 246, 248)); d = ImageDraw.Draw(im)
    if t < PAID8:                                                            # the scanner: a corner frame, a sweep line, a made-up block pattern (not a working code)
        d.rectangle([0, 0, UW, UH], fill=(34, 36, 42)); r = np.random.default_rng(8); x0, y0, s = 200, 190, 500
        d.rounded_rectangle([x0 - 40, y0 - 40, x0 + s + 40, y0 + s + 40], 24, fill=(250, 250, 250)); n = 19; c = s / n
        for i in range(n):
            for j_ in range(n):
                if r.uniform() < 0.46: d.rectangle([x0 + i * c, y0 + j_ * c, x0 + i * c + c, y0 + j_ * c + c], fill=(30, 30, 34))
        for (cx, cy) in ((0, 0), (n - 6, 0), (0, n - 6)): d.rectangle([x0 + cx * c, y0 + cy * c, x0 + (cx + 6) * c, y0 + (cy + 6) * c], fill=(30, 30, 34)); d.rectangle([x0 + (cx + 1) * c, y0 + (cy + 1) * c, x0 + (cx + 5) * c, y0 + (cy + 5) * c], fill=(250, 250, 250)); d.rectangle([x0 + (cx + 2) * c, y0 + (cy + 2) * c, x0 + (cx + 4) * c, y0 + (cy + 4) * c], fill=(30, 30, 34))
        y = y0 + s * ((twos(t) * 1.3) % 1.0); d.line([(x0 - 70, y), (x0 + s + 70, y)], fill=(70, 220, 130), width=12)
        for (x, y, a, b) in ((110, 100, 1, 1), (790, 100, -1, 1), (110, 780, 1, -1), (790, 780, -1, -1)): d.line([(x, y), (x + 90 * a, y)], fill=(70, 220, 130), width=14); d.line([(x, y), (x, y + 90 * b)], fill=(70, 220, 130), width=14)
    else:
        d.ellipse([UW / 2 - 130, 110, UW / 2 + 130, 370], fill=GREEN); d.line([(UW / 2 - 66, 242), (UW / 2 - 16, 294), (UW / 2 + 72, 184)], fill=(255, 255, 255), width=30, joint='curve')
        d.text((UW / 2, 550), '￥5', font=font('heavy', 230), fill=(40, 40, 46), anchor='mm'); d.text((UW / 2, 760), '已支付', font=font('heavy', 120), fill=GREEN, anchor='mm')
    d.rectangle([0, 1075, UW, UH], fill=(34, 36, 42)); d.rounded_rectangle([UW / 2 - 60, 1420, UW / 2 + 60, 1430], 5, fill=(90, 92, 100))      # a dark app footer: the captions sit on it
    return im
# ------------------------------------------------------------------ reticles on measured eyes
def reticle(img, x, y, r, t, t0, col=GOLDC, spin=True):
    """a small targeting ring that snaps onto one pair of eyes: closes in from 2.4x over 0.16 s, then holds."""
    u = clamp01((t - t0) / 0.16)
    if t < t0: return img
    R_ = r * (2.4 - 1.4 * ease_out(u)); m = np.zeros((H, W), np.float32); a0 = (twos(t) * 90) % 360 if spin else 0
    for k in range(4): cv2.ellipse(m, (int(x), int(y)), (int(R_), int(R_)), a0, k * 90 + 14, k * 90 + 76, 1.0, 4, cv2.LINE_AA)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): cv2.line(m, (int(x + dx * R_ * 0.72), int(y + dy * R_ * 0.72)), (int(x + dx * R_ * 1.28), int(y + dy * R_ * 1.28)), 1.0, 3, cv2.LINE_AA)
    img = np.clip(img + cv2.GaussianBlur(m, (0, 0), 6)[..., None] * col * 0.8, 0, 1)
    img = over(img, np.array([0.10, 0.06, 0.02], np.float32), cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5), np.uint8)), (0, 0), 1) * 0.55)
    return over(img, np.clip(col * 1.05 + 0.05, 0, 1), m)
def trace(k):
    p = G + f'layers/{k}_mask.png'
    return None if not os.path.exists(p) else [(np.array(Image.open(p)) == i + 1).astype(np.float32) for i in range(6)]
MASKS = {'a': trace('troop_a'), 'b': trace('troop_b')}
def tag_monkeys(img, M, which, t, times, extra=None):
    s = M[0, 0]
    if MASKS[which]:
        for i, t0 in enumerate(times):
            if t >= t0: img = gold_outline(img, MASKS[which][i], M, wipe=clamp01((t - t0) / 0.2))
    for i, t0 in enumerate(times):
        x, y, r = EYES[which][i]; sx, sy = pt(M, x, y); img = reticle(img, sx, sy, r * s, t, t0 + 0.08)
    for j_, (x, y, r) in enumerate(EYES[which + '_far']):
        t0 = (extra if extra is not None else times[-1]) + 0.08 * (j_ + 1); sx, sy = pt(M, x, y)
        if t >= t0: img = brackets(img, sx - r * s, sy - r * s, sx + r * s, sy + r * s, 0.9, max(6, r * s * 0.6), th=3)
    return img

# ------------------------------------------------------------------ shots.  Cameras: (centre x, centre y, zoom) in source px.
def day_card(img, t, t0):
    a = smooth((t - t0 - 0.25) / 0.3) * (1 - smooth((t - (BUS0 - 0.15)) / 0.12))
    if a <= 0: return img
    def dr(im, d):
        f = font('kai', 112); parts = ['星期天', '早上', '峨眉山']; ws = [d.textlength(p, font=f) for p in parts]; gap = 84
        tot = sum(ws) + gap * 2; y = 610; cx = 750 - tot / 2
        for i, (p, w_) in enumerate(zip(parts, ws)):
            d.text((cx, y), p, font=f, fill=CREAM, anchor='lm'); cx += w_
            if i < 2: dot(d, cx + gap / 2, y + 6, 10, GOLD); cx += gap
        d.text((750, y + 96), 'Sunday  ·  morning  ·  Mount Emei', font=font('song', 44), fill=(235, 228, 215, 255), anchor='mm')
    lay = rgba_layer(dr); sh = cv2.GaussianBlur(lay[..., 3], (0, 0), 8)
    return comp(img * (1 - np.clip(sh * 0.9, 0, 1)[..., None] * a), lay, a)
def S_est(t, t0):
    img, M = mv(IM['set'], *C['est'], U('est', t)); return day_card(img, t, t0)
def simple(key, name, lid=None, sfx='_o', cam=None):
    def f(t, t0):
        img, M = mv(lids(key, t, lid, sfx=sfx) if lid else IM[key], *C[cam or name], U(name, t)); return img
    return f
S_bus = simple('bus', 'bus')
def S_si2(t, t0):
    img, M = mv(lids('siyu', t, '02'), *C['si2'], U('si2', t)); return rec_led(img, M, LED, t)
S_sign = simple('logan_sign', 'sign', '03')
def S_board(t, t0):
    img, M = mv(IM['board'], *C['board'], U('board', t))
    img = pov(img, status('4'))
    if t >= UNDER3:                                                          # the HUD underlines the last line, in the board's own space
        u = smooth((t - UNDER3) / 0.35); (x0, y0), (x1, y1) = pt(M, *UL[0]), pt(M, *UL[1]); m = np.zeros((H, W), np.float32)
        cv2.line(m, (int(x0), int(y0)), (int(lerp(x0, x1, u)), int(y1)), 1.0, 10, cv2.LINE_AA)
        img = np.clip(img + cv2.GaussianBlur(m, (0, 0), 7)[..., None] * GOLDC * 0.8, 0, 1); img = over(img, np.array([0.95, 0.66, 0.12], np.float32), m)
    return card_in(img, P3, t, HUD3, (1540, 670))
def S_phone(t, t0):
    k = back_out(clamp01((t - t0) / 0.25), 1.2)
    return phone_over(blurred('siyu', (768, 480, 1.15), 16, 0.4), ui_order(t), 960, 36 + (1 - k) * 500, 690 * (1 + 0.008 * (t - t0)), 0.0)
def S_tick(t, t0):
    img, M = mv(IM['siyu'], *C['tick'], U('tick', t)); img = rec_led(img, M, LED, t)
    lit = 1.0 if TICK4 <= t < TICK4 + 0.7 else 0.0
    img = pov(img, status('4') if t < TICK4 else status('3', '4', lit))
    return flash(img, 0.12 * (1 - (t - TICK4) / 0.25), (1.0, 0.45, 0.3)) if 0 <= t - TICK4 < 0.25 else img
def S_popo(t, t0):
    img, M = mv(lids('popo_call', t, '05'), *C['popo'], U('popo', t), sh=shake(t, t0, 10, 0.3, 4))
    img = card_in(img, CARD_GEN, t, CARD5A, (350, 178)); return card_in(img, CARD_HOU, t, CARD5B, (350, 388))
S_crouch = simple('logan_crouch', 'crouch', '06')
def S_shoe(t, t0):
    img, M = mv(lids('popo_shoe', t, '07'), *C['shoe'], U('shoe', t), sh=shake(t, t0, 14, 0.3, 5))
    if t - t0 < 0.5: img = emph_marks(img, *pt(M, *SHOE_FX), 80, t, 0.9, col=(1, 1, 1))
    return card_in(img, CARD_HOUZI, t, CARD7, (XY['houzi'][0] + 300, XY['houzi'][1] + 170))
def S_pay(t, t0):
    k = back_out(clamp01((t - t0) / 0.25), 1.2)
    img = phone_over(blurred('popo_call', (1200, 560, 1.5), 14, 0.35), ui_pay(t), 960, 40 + (1 - k) * 500, 690 * (1 + 0.008 * (t - t0)), -2.0)
    return flash(img, 0.12 * (1 - (t - PAID8) / 0.2)) if 0 <= t - PAID8 < 0.2 else img
S_corn = simple('corn', 'corn')
def S_si9(t, t0):
    img, M = mv(lids('siyu', t, '09'), *C['si9'], U('si9', t)); return rec_led(img, M, LED, t)
def S_host(t, t0):
    img, M = mv(IM['hostage'], *C['host'], U('host', t)); m = np.zeros((H, W), np.float32)
    for (x, y, a, b) in ((36, 34, 1, 1), (W - 36, 34, -1, 1), (36, H - 34, 1, -1), (W - 36, H - 34, -1, -1)): cv2.line(m, (x, y), (x + 90 * a, y), 1.0, 5, cv2.LINE_AA); cv2.line(m, (x, y), (x, y + 90 * b), 1.0, 5, cv2.LINE_AA)
    return rec_pill(over(img, np.ones(3, np.float32), m * 0.9), t)
def S_wall(t, t0):
    a, b, c, d = C['wall']
    if t < PUNCH10: img, M = mv(lids('luye_wall', t, '10'), a, b, ease_io((t - t0) / (PUNCH10 - t0)))
    else:                                                                    # not a cut: a snap push-in on the stare
        u = smooth((t - PUNCH10) / 0.16)
        img, M = mv(lids('luye_wall', t, '10'), [lerp(b[i], c[i], u) for i in range(3)], d, clamp01((t - PUNCH10 - 0.16) / 2.6) if u >= 1 else 0)
        if t - PUNCH10 < 0.5: m_, c_ = focus_lines(t, alpha=0.4 * (1 - (t - PUNCH10) / 0.5), seed=5, inner=(0.75, 0.7)); img = over(img, c_, m_)
        if t > PUNCH10 + 0.16:                                               # the line between two pairs of eyes
            (x0, y0), (x1, y1) = pt(M, *STARE[0]), pt(M, *STARE[1]); m = np.zeros((H, W), np.float32); r = np.random.default_rng(fr(twos(t))); xs = np.linspace(x0, x1, 9)
            ys = np.linspace(y0, y1, 9) + np.r_[0, r.uniform(-11, 11, 7), 0]; cv2.polylines(m, [np.stack([xs, ys], 1).astype(np.int32)], False, 1.0, 4, cv2.LINE_AA)
            img = np.clip(img + cv2.GaussianBlur(m, (0, 0), 7)[..., None] * np.array([1.0, 0.9, 0.5], np.float32) * 0.9, 0, 1); img = over(img, np.ones(3, np.float32), m)
    return card_in(img, CARD_DAN, t, CARD10, (XY['dan'][0] + 235, XY['dan'][1] + 95))
def S_eyes(t, t0):
    img, M = mv(lids('luye_eyes', t, '11'), *C['eyes'], U('eyes', t))
    return card_in(pov(img), P11, t, TAG11, (XY['tag11'][0] + 390, XY['tag11'][1] + 110))
S_frame = simple('logan_frame', 'frame', '12')
def S_eyes2(t, t0):
    img, M = mv(lids('luye_eyes', t, '13a', '13b'), *C['eyes2'], ease_out((t - t0) / 1.2), sh=shake(t, L['13b'], 12, 0.3, 3)); return img
def S_turn(t, t0):
    img, M = mv(IM['luye_turn'], *C['turn'], U('turn', t))
    return card_in(img, CARD_YAN, t, CARD13, (XY['yan'][0] + 360, XY['yan'][1] + 200))
def S_scan(t, t0):
    img, M = mv(IM['troop_a'], *C['scan'], U('scan', t))
    if 0 <= t - t0 - 0.1 < 0.5:
        y = int((t - t0 - 0.1) / 0.5 * H); m = np.zeros((H, W), np.float32); m[max(0, y - 3):y + 3] = 1; img = over(img, GOLDC, cv2.GaussianBlur(m, (0, 0), 7) * 0.5)
    img = tag_monkeys(pov(img, status('3', at=ST_TOP)), M, 'a', t, POP14)
    return card_in(img, P14A, t, HUD14, (960, 660)) if t < PRED14 else comp(img, P14B, 1.0)
def S_liu(t, t0):
    img, M = mv(IM['liu'], *C['liu'], ease_io((t - t0) / 2.6)); tt = t - t0
    for (x, y) in GLINT:                                                     # two tiny gold points of scan light, on his measured pupils
        sx, sy = pt(M, x, y); m = np.zeros((H, W), np.float32); r = max(2, int(3.0 * M[0, 0])); cv2.circle(m, (int(sx), int(sy)), r, 1.0, -1, cv2.LINE_AA)
        k = smooth((tt - 0.15) / 0.2) * (0.85 + 0.15 * math.sin(twos(t) * 22)); g = np.zeros((H, W), np.float32)
        if tt > 0.5: star(g, sx, sy, 34 * k * M[0, 0] / 2, 0.0)
        img = np.clip(img + (cv2.GaussianBlur(m, (0, 0), 9) * 2.6 + cv2.GaussianBlur(g, (0, 0), 2) * 0.8)[..., None] * GOLDC * k, 0, 1); img = over(img, np.array([1.0, 0.93, 0.6], np.float32), m * k)
    return img
S_spies = simple('spies', 'spies', '15'); S_ears = simple('spies', 'ears', '15')
def S_pang(t, t0):
    img, M = mv(lids('spies', t, '16', sfx='_o1'), *C['pang'], U('pang', t)); return card_in(img, CARD_ZHAI, t, CARD16, (XY['zhai'][0] + 335, XY['zhai'][1] + 95))
S_ask = simple('logan_frame', 'ask', '17')
def look_plate(t, t0):
    u = ease_io((t - LOOK0) / (T_END - LOOK0)); img, M = mv(IM['troop_b'], *C['look'], u, sh=shake(t, LOOK0, 16, 0.35, 8)); return img, M
def S_look(t, t0):
    img, M = look_plate(t, t0); img = pov(img, status('3', at=ST_TOP))
    for i, (x, y, r_) in enumerate(EYES['b']): sx, sy = pt(M, x, y); img = reticle(img, sx, sy, r_ * 1.5 * M[0, 0], t, HUD17 + 0.05 * i, spin=False)
    if t - t0 < 0.45: m_, c_ = focus_lines(t, alpha=0.5 * (1 - (t - t0) / 0.45), seed=9, inner=(0.8, 0.74)); img = over(img, c_, m_)
    if t >= HUD17 + 0.75: return comp(img, P17B, 1.0)
    return card_in(img, P17, t, HUD17, (960, 625))
def _title_layer():
    def dr(im, d):
        d.text((W / 2, 420), '第6集：《四川》（下）', font=font('heavy', 150), fill=(255, 205, 90, 255), anchor='mm', stroke_width=12, stroke_fill=(40, 18, 10, 255))
        d.text((W / 2, 560), 'Episode 6 · "Sichuan" (Part 2)', font=font('song', 54), fill=(255, 248, 235, 255), anchor='mm', stroke_width=5, stroke_fill=(30, 15, 10, 255))
    return rgba_layer(dr)
TITLE = _title_layer()
def S_title(t, t0):
    img, M = look_plate(t, t0); tt = t - t0; k = clamp01(tt / 0.16)
    img = img * (1 - 0.6 * smooth(tt / 0.25)); (dx, dy) = shake(t, t0 + 0.12, 26, 0.4, 6)
    img = comp(img, TITLE, min(1, k * 2), scale=2.2 - 1.2 * ease_out(k), dx=dx, dy=dy, cx=W / 2, cy=460)
    return flash(img, 0.5 * (1 - tt / 0.2), (1, 0.95, 0.8)) if tt < 0.2 else img
FN = {n: globals()['S_' + n] for n, _ in SHOTS}
