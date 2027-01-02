# ------------------------------------------------------------------ Ep09 scene 5 shots.  Cameras (cams.py): (centre x, centre y, zoom) in source px, start -> end
C = {}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cams.py')).read())
def sway(t):
    """a hand-held camera: every shot drifts a little, always."""
    return 0.14 * math.sin(2 * math.pi * t / 5.1), (6.0 * math.sin(2 * math.pi * t / 3.7 + 0.6), 4.0 * math.sin(2 * math.pi * t / 2.9))
def cam(src, name, u, t, sh=(0, 0), k=1.0):
    q = 2 if src.shape[1] > 2000 or src.shape[0] > 1100 else 1                  # printed plates are kept at twice the drawing's size, so the letters stay sharp
    a, b = C[name]; r, s = sway(t); return view(src, q * lerp(a[0], b[0], u), q * lerp(a[1], b[1], u), lerp(a[2], b[2], u) * 1.012, rot=r * k, sh=(s[0] * k + sh[0], s[1] * k + sh[1]))
def up2(a): return np.clip(cv2.resize(a, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC), 0, 1)
def q2(quad): return tuple((2 * x, 2 * y) for x, y in quad)
def V(name, t): return 0.35 * U(name, t) + 0.65 * clamp01((t - shot_start(name)) / (shot_end(name) - shot_start(name)))      # mostly linear: the push never stops at the ends
def VF(name, t): u = clamp01((t - shot_start(name)) / (shot_end(name) - shot_start(name))); return 0.62 * ease_out(u * 3.2) + 0.38 * u      # a fast lurch in, then a slow drift
def gold_spark(img, x, y, t, t0, s=70):
    u = (t - t0) / 0.7
    if u < 0 or u > 1: return img
    k = math.sin(math.pi * u) ** 0.7; m = np.zeros((H, W), np.float32); star(m, x, y, s * k, 0.0); star(m, x + s * 0.7, y - s * 0.45, s * 0.35 * k, 0.0)
    img = np.clip(img + cv2.GaussianBlur(m, (0, 0), 10)[..., None] * GOLDC * 1.6, 0, 1); img = over(img, np.array([0.95, 0.66, 0.12], np.float32), cv2.dilate(m, np.ones((5, 5), np.uint8)))
    return over(img, np.array([1.0, 0.95, 0.70], np.float32), m)
def fl(img, t, a, seed, inner=(0.86, 0.8), cx=960, cy=480):
    if a <= 0: return img
    m_, c_ = focus_lines(t, alpha=a, seed=seed, inner=inner, cx=cx, cy=cy); return over(img, c_, m_)
_L = {}
def lay(key, fn):
    if key not in _L: _L[key] = fn()
    return _L[key]
CUES = [(c['start'], c['end']) for c in json.load(open(S3 + 'scene5.subs.json'))['cues']]
def note(img, en, a=1.0):
    """English for a paper or a screen, at the height of the caption's English line; only while nobody speaks."""
    def mk():
        def dr(im, d): d.text((W / 2, H - 66), en, font=font('song', 38), fill=(255, 252, 245, 255), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, 215))
        return rgba_layer(dr)
    return comp(img, lay(('note', en), mk), a)
def card(img, key, t, t0, t1, xy):
    if t < t0 or t >= t1: return img
    L_ = lay(('card', key, xy), lambda: ui9.card_layer(**ui9.CARDS[key], x=xy[0], y=xy[1])); ys, xs = lay(('cardbox', key, xy), lambda: np.where(L_[..., 3] > 0.5)); return card_in(img, L_, t, t0, ((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2))
def N(key, name, t, lid=None, sh=(0, 0), v=V): return cam(lids(key, t, lid) if lid else IM[key], name, v(name, t), t, sh)[0]
# ------------------------------------------------------------------ printed plates (made once)
_SRC = {}
def src(key):
    if key not in _SRC: _SRC[key] = MK[key]()
    return _SRC[key]
def keep(plate, key):
    """the finger on the paper stays in front of the print: mask made by prep_keys.py"""
    p = G + f'layers/{key}_hand.png'
    if not os.path.exists(p): return plate
    m = cv2.GaussianBlur(up2(rd(p)[..., 0]), (0, 0), 1.2)[..., None]; return plate * (1 - m) + up2(IM[key]) * m
def form(key, q, **k): return keep(ui9.on_paper(up2(IM[key]), ui9.address_paper(**k), q2(Q[q])), key)
def belt_day():
    """scene 1 drew the belt at night; this is a Tuesday morning: cooler and a little lighter, the gold stays gold"""
    a = IM['belt']; l = (a @ np.float32([.3, .59, .11]))[..., None]; w = np.clip((a[..., :1] - a[..., 2:]) * 2.2 - .35, 0, 1) * np.clip(l * 2.2, 0, 1)
    d = np.clip((a * .72 + l * .28) ** .84 * np.float32([1.02, 1.06, 1.16]), 0, 1); return d * (1 - w * .8) + np.clip(a * 1.10, 0, 1) * w * .8
def curtain():
    """the doorway behind him is the way to the yard: the shop's indigo half-curtain hangs in it (the model drew a street there).  Soft, like the rest of the background"""
    a = IM['lg_live'].copy(); h, w = a.shape[:2]; poly = np.float32([(686, 228), (880, 223), (880, 395), (877, 420), (876, 560), (688, 585)]); m = np.zeros((h, w), np.float32); cv2.fillPoly(m, [np.int32(poly * 16)], 1.0, cv2.LINE_AA, 4)
    x = np.arange(w, dtype=np.float32)[None]; y = np.arange(h, dtype=np.float32)[:, None]; f = .80 + .20 * np.sin((x - 688) / 13.5 + .6 * np.sin(y / 90)) + .06 * np.sin(x / 5.1); f = f * (1.06 - .22 * np.clip((y - 230) / 340, 0, 1)) * (1 - .55 * np.exp(-((x - 782) / 3.5) ** 2))
    c = f[..., None] * np.float32([.17, .18, .30]); c = cv2.GaussianBlur(c, (0, 0), 2.2); m = cv2.GaussianBlur(m, (0, 0), 1.6)[..., None]
    low = np.zeros((h, w), np.float32); cv2.fillPoly(low, [np.int32([(688, 560), (876, 540), (876, 800), (688, 800)])], 1.0); low = cv2.GaussianBlur(low, (0, 0), 2)[..., None]; a = a * (1 - low * .45)
    o = a * (1 - m) + c * m; fg = rd(G + 'layers/lg_live_fg.png')[..., :1] if os.path.exists(G + 'layers/lg_live_fg.png') else 0; return o * (1 - fg) + IM['lg_live'] * fg
def mk_wide(): a = ui9.letters_on(up2(IM['wide']), '铁家豆腐', q2(Q['sign'])); return ui9.belt_on(a, q2(Q['belt']))
MK = {'wide': mk_wide, 'finger': lambda: form('form_top', 'finger', stamp=0, signed=False), 'form1': lambda: form('form_bot', 'stamp', stamp=1, signed=True), 'belt': belt_day,
      'all_blur': lambda: np.clip(cv2.GaussianBlur(IM['all'], (0, 0), 14) * .34, 0, 1)}
def phone_panel(row, n, w, x, y, cut):
    """the message in his view: the phone screen, its first n bubbles, as a rounded panel.  cut = rows of the 1000 px wide screen that are shown"""
    def mk():
        nm, b = ui9.MSG[row]; p = ui9.phone(nm, b[:n])[:cut]; h = round(cut * w / 1000); p = cv2.resize(p, (w, h), interpolation=cv2.INTER_AREA); o = np.zeros((H, W, 4), np.float32); im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im); d.rounded_rectangle([x, y, x + w, y + h], 30, fill=255)
        e = Image.new('L', (W, H), 0); ImageDraw.Draw(e).rounded_rectangle([x - 5, y - 5, x + w + 5, y + h + 5], 34, fill=255); o[y:y + h, x:x + w, :3] = p; a = np.array(im).astype(np.float32) / 255; z = np.array(e).astype(np.float32) / 255; o[..., :3] = o[..., :3] * a[..., None] + GOLDC * (1 - a[..., None]); o[..., 3] = z; return o
    return lay(('phone', row, n, w, x, y, cut), mk)
# ------------------------------------------------------------------ shots, in order
def S_wide(t, t0): return cam(src('wide'), 'wide', V('wide', t), t)[0]
def S_stack(t, t0): return card(N('si_stacks', 'stack', t, '01'), '5.1', t, CARD1, 99, POS['5.1'])
def S_form(t, t0):
    """the paper under her hands first, then a quick tilt up to her face, which is there before she speaks"""
    a, b = C['form']; u = V('form', t); k = 1 - ease_io((t - t0 - 0.22) / 0.46); r, s = sway(t); return view(lids('tl_form', t, '02'), lerp(a[0], b[0], u), lerp(a[1], b[1], u) + 205 * k, lerp(a[2], b[2], u) * 1.012, rot=r, sh=s)[0]
def S_finger(t, t0):
    img, M = cam(src('finger'), 'finger', V('finger', t), t, shake(t, t0 + 0.04, 7, 0.2, 3)); return img if any(a - .02 <= t <= b + .02 for a, b in CUES) else note(img, 'Company address: ________')
def S_warn(t, t0): return N('si_warn', 'warn', t, '03')
def S_notice(t, t0):
    def mk(): p = ui9.notice_screen('ban')[:1190]; w = 650; h = round(1190 * w / 1000); bg = np.full((H, W, 3), (.055, .058, .075), np.float32); bg[12:12 + h, 635:635 + w] = cv2.resize(p, (w, h), interpolation=cv2.INTER_AREA); return bg
    u = (t - t0) / 0.54; return view(lay('notice', mk), 960, 540 - 20 * u, 1.0 + 0.05 * u, sh=shake(t, t0, 10, .25, 5))[0]
def S_warn2(t, t0): return card(N('si_warn', 'warn2', t, '03'), '5.3', t, CARD3, 99, POS['5.3'])
def S_sign(t, t0): return N('tl_sign', 'sign', t, '04')
def S_cut(t, t0):
    sh = (0, 0)
    for c in CHOPS:
        if 0 <= t - c < 0.10: sh = (0, 7.0 * (1 - (t - c) / 0.10))
    return N('tl_cut', 'cut', t, None, sh)
def S_stamp(t, t0):
    img, M = cam(src('form1'), 'stamp', V('stamp', t), t, shake(t, STAMPHIT, 18, 0.20, 8))            # we cut in on the blow: the print is there, the block is already leaving
    return note(img, "Company address: Tie Family Tofu")
def rec(img, t):
    """the live stream's own corner: a red dot and 直播中"""
    def mk():
        def dr(im, d): w = d.textlength('直播中', font=ui9.F(44)) + 96; d.rounded_rectangle([64, 48, 64 + w, 120], 16, fill=(16, 18, 24, 225)); d.ellipse([88, 71, 114, 97], fill=(255, 70, 60, 255)); d.text((130, 84), '直播中', font=ui9.F(44), fill=(255, 255, 255, 255), anchor='lm')
        return rgba_layer(dr)
    return comp(img, lay('rec', mk))
def S_live(t, t0): return rec(cam(lids('live', t, '06'), 'live', V('live', t), t)[0], t)
def S_jia(t, t0):
    img, M = cam(lids('lg_jia', t, '06'), 'jia', VF('jia', t), t); x, y = pt(M, *SPARK); return gold_spark(img, x, y, t, SPARK6, 105)
COMM_EN = {False: ('One character away from jail', 'Is the tofu firm?', 'Ordering!'), True: ('One character away from disaster', 'Is it tasty?', 'Ordering!')}
def S_comm(t, t0):
    img = rec(cam(IM['live'], 'comm', V('comm', t), t)[0], t); n = sum(t >= x for x in CT)
    return note(comp(img, lay(('comm', n), lambda: ui9.comments_layer(ui9.COMMENTS_BILI if BILI else ui9.COMMENTS, n, at=(70, 290), s=66, step=134))), COMM_EN[BILI][n - 1]) if n else img
def corner(img, t, at_=(64, 742)):
    if t < COUNT: return img
    u = t - COUNT; spin = u < SPIN; v = 365 if not spin else int(round(lerp(95, 365, ease_io(math.floor(u * 12) / 12 / SPIN)))); lit = 1.0 if u < SPIN + 0.35 else 0.0
    return comp(img, lay(('st', v, lit, at_), lambda: ui9.status_layer(v, 6, money_from=95, lit=lit, at=at_)))
def S_nine(t, t0): return corner(N('si_nine', 'nine', t, '07'), t, NINE_AT)
def S_year(t, t0): return fl(N('lg_year', 'year', t, '08', v=VF), t, 0.5 * clamp01(1.3 - (t - t0)), 4)
def S_all(t, t0): return cam(IM['all'], 'all', VF('all', t), t, shake(t, t0, 9, 0.3, 8))[0]
def status(img): return comp(img, lay('st6', lambda: ui9.status_layer(365, 6, at=(64, 742))))
def S_ping(t, t0):
    img = cam(IM['all'], 'ping', V('ping', t), t)[0]; n = sum(t >= x for x in MT); img = status(img)
    if n: L_ = phone_panel('5.9', n, *PANEL); img = comp(img, L_, min(1, (t - MT[0]) / .1), dx=60 * (1 - ease_out((t - MT[0]) / .22)))
    return note(img, 'Visa agent: Address received.' if n < 2 else 'Visa agent: Address received. The check takes 15 days.') if n else img
def S_count(t, t0): return card(N('lg_count', 'count', t, '10'), '5.10', t, CARD10, 99, POS['5.10'])
def S_time(t, t0): return card(N('si_time', 'time', t, '11'), '5.10', t, CARD10, CARD10_END, POS['5.10'])
def S_msg(t, t0):
    img = status(cam(src('all_blur'), 'msg', V('msg', t), t)[0]); n = 3 if t >= MT11 else 2; u = V('msg', t); L_ = phone_panel('5.11', n, *PANEL11); img = comp(img, L_, 1.0, scale=1 + .03 * u, cy=400)
    return note(img, "Big-company contracts can be rushed: 1 day.") if n == 3 else img
def S_which(t, t0): return N('lg_which', 'which', t, '12')
def S_turn(t, t0): return N('turn', 'turn', t)
def S_belt(t, t0): return vig(cam(src('belt'), 'belt', VF('belt', t), t)[0], 0.35)
IM['live'] = curtain()
IM['live_o'] = patch_on(IM['live'], 'lg_live_open')
NINE_AT = (64, 742); PANEL = (610, 1262, 70, 1000); PANEL11 = (740, 760, 30, 1060)
