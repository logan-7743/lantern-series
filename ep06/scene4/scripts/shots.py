# ------------------------------------------------------------------ measured on the drawings (source px)
C = {   # camera moves: (centre x, centre y, zoom) at the start and the end of the shot
 'land': ((768, 560, 1.03), (768, 545, 1.12)), 'ahead': ((512, 330, 1.02), (520, 360, 1.10)), 'trio': ((768, 470, 1.03), (780, 440, 1.09)), 'spies': ((768, 440, 1.03), (740, 415, 1.10)),
 'ceil': ((768, 440, 1.02), (690, 420, 1.12)), 'lookup': ((768, 470, 1.03), (768, 480, 1.08)), 'btn_a': ((768, 420, 1.03), (775, 415, 1.05)), 'btn_b': ((560, 255, 1.75), (590, 245, 1.85)),
 'btn_c': ((1090, 565, 1.6), (1110, 570, 1.75)), 'ceil2': ((768, 432, 1.02), (768, 432, 1.04)), 'look2': ((1010, 340, 1.46), (1010, 350, 1.52)), 'dome': ((1215, 455, 2.1), (1205, 460, 2.75)),
 'grab': ((768, 470, 1.16), (768, 470, 1.18)), 'swing': ((512, 350, 1.14), (512, 350, 1.18)), 'turn': ((500, 330, 1.25), (450, 290, 1.85)), 'ask_a': ((768, 440, 1.03), (775, 440, 1.07)),
 'ask_b': ((880, 350, 1.42), (890, 345, 1.62)), 'teach_a': ((768, 440, 1.03), (720, 420, 1.12)), 'teach_b': ((650, 330, 1.32), (650, 322, 1.38)), 'shou': ((768, 440, 1.03), (780, 400, 1.12)),
 'point': ((768, 440, 1.03), (780, 420, 1.12)), 'mpov': ((768, 432, 1.0), (768, 432, 1.02)), 'whisper': ((768, 450, 1.03), (840, 430, 1.13)), 'up': ((768, 440, 1.02), (760, 440, 1.05)),
 'ceil3': ((768, 440, 1.02), (790, 440, 1.09)), 'phone': ((768, 470, 1.03), (750, 480, 1.08)), 'phone2': ((750, 480, 1.08), (700, 470, 1.24)), 'tilt': ((768, 480, 1.03), (775, 470, 1.09)),
 'doors': ((768, 432, 1.12), (790, 432, 1.03)), 'wedge': ((768, 440, 1.03), (768, 430, 1.09))}
FINGER = (1178, 322); FINGER11 = (1368, 98)                                 # his left index fingertip in teach / point
BOX = {'logan': (372, 212, 768, 590), 'spies': (782, 206, 1190, 590)}        # mpov2
LEDXY = (1175, 522)
OPEN = {'trio': 'trio_open', 'spies': 'spies_open', 'button2': 'button_open', 'ask': 'ask_open', 'teach': 'teach_open', 'shou': 'shou_open', 'point': 'point_open', 'up': 'up_open', 'phone': 'phone_open'}
for _k, _p in OPEN.items(): IM[_k + '_o'] = patch_on(IM[_k], _p)
IM['lookup'] = patch_on(IM['lookup'], 'lookup_open')                         # permanent: his eyes squint in this drawing
_a = IM.pop('ahead'); IM['ah_a'] = _a[0:764].copy(); IM['ah_b'] = _a[772:1536].copy(); del _a

def sway(t):
    """the cabin rides the cable: every inside shot drifts a little; still while it is stopped; a jolt when it starts again."""
    if GRAB0 <= t < MOVE0: return 0.0, (0.0, 0.0)
    r = 0.45 * math.sin(2 * math.pi * t / 4.3); s = (8.0 * math.sin(2 * math.pi * t / 4.3 + 0.6), 4.0 * math.sin(2 * math.pi * t / 2.3))
    return r, s
def snap(src, na, nb, t, t0, t1, t2):
    """one drawing, two framings, joined by a 0.18 s push instead of a cut."""
    k = smooth((t - t1) / 0.18); a, b = C[na], C[nb]; u, v = clamp01((t - t0) / (t1 - t0)), clamp01((t - t1) / (t2 - t1)); r, s = sway(t)
    return view(src, *[lerp(lerp(a[0][i], a[1][i], u), lerp(b[0][i], b[1][i], v), k) for i in range(3)], rot=r, sh=s)
def swing_ang(t, A=4.6):
    u = t - GRAB0; return A * math.sin(2 * math.pi * u / 1.25) * math.exp(-0.75 * u) if u > 0 else 0.0
def cam(src, name, u, t, sh=(0, 0), still=False):
    a, b = C[name]; r, s = (0, (0, 0)) if still else sway(t)
    return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), rot=r, sh=(s[0] + sh[0], s[1] + sh[1]))
def simple(key, name, lid=None):
    def f(t, t0): return cam(lids(key, t, lid) if lid else IM[key], name, U(name, t), t, sh=shake(t, t0, 6, 0.2, 1) if name == 'x' else (0, 0))[0]
    return f
def gold_spark(img, x, y, t, t0, s=70):
    """a tiny gold four-point sparkle at the fingertip, on the tone."""
    u = (t - t0) / 0.6
    if u < 0 or u > 1: return img
    k = math.sin(math.pi * min(1, u * 1.15 if u < 0.87 else 1)); k = math.sin(math.pi * u) ** 0.7; m = np.zeros((H, W), np.float32); star(m, x, y, s * k, 0.0); star(m, x + s * 0.7, y - s * 0.45, s * 0.35 * k, 0.0)
    img = np.clip(img + cv2.GaussianBlur(m, (0, 0), 10)[..., None] * GOLDC * 1.6, 0, 1); img = over(img, np.array([0.95, 0.66, 0.12], np.float32), cv2.dilate(m, np.ones((5, 5), np.uint8)))
    return over(img, np.array([1.0, 0.95, 0.70], np.float32), m)
def rattle(lid, t, amp):
    tl = twos(t) - L[lid]
    if not flap(lid, t): return (0, 0)
    r = np.random.default_rng(fr(twos(t)) + 5); return (float(r.uniform(-amp, amp)), float(r.uniform(-amp, amp)))
def led(img, M, t):
    """the camera's red light: on, off, on."""
    if (twos(t) * 1.6) % 1.0 > 0.55: return img
    x, y = pt(M, *LEDXY); m = np.zeros((H, W), np.float32); cv2.circle(m, (int(x), int(y)), max(2, int(5 * M[0, 0])), 1.0, -1, cv2.LINE_AA)
    img = np.clip(img + cv2.GaussianBlur(m, (0, 0), 9 * M[0, 0])[..., None] * np.array([2.2, 0.25, 0.15], np.float32), 0, 1); return over(img, np.array([1.0, 0.35, 0.28], np.float32), cv2.GaussianBlur(m, (0, 0), 1))
def voice_arcs(img, M, t, lid, a=0.8):
    """sound lines off the grille while he talks (redrawn on twos)."""
    if not flap(lid, t): return img
    m = np.zeros((H, W), np.float32); x, y = pt(M, 560, 368); R = 372 * M[0, 0]; j = 1 + 0.02 * ((fr(twos(t)) // 2) % 2)
    for k in (0, 1):
        for c_ in (200, 340): cv2.ellipse(m, (int(x), int(y)), (int(R * (1.0 + 0.09 * k) * j), int(R * (0.74 + 0.07 * k) * j)), 0, c_ - 13, c_ + 13, 1.0, 5, cv2.LINE_AA)
    return over(img, np.ones(3, np.float32), m * a)
# ------------------------------------------------------------------ cards
CARD_LAN = word_card(1310, 560, 550, '缆车', 'lǎnchē', 'cable car', hsz=112)
CARD_YOU = word_card(50, 636, 560, '游客', 'yóukè', 'tourist', hsz=112)
CARD_LAN2 = pair_card(1150, 40, 720, '缆车', 'lǎnchē', 'cable car', '烂车', 'làn chē', 'a piece-of-junk car', gsz=112, bsz=84)
CARD_XM = pair_card(50, 60, 650, '熊猫', 'xióngmāo', 'panda', '胸毛', 'xiōngmáo', 'chest hair', gsz=112, bsz=84)
CARD_SXT = word_card(50, 640, 800, '摄像头', 'shèxiàngtóu', 'security camera', hsz=112)
def bei_card(x, y, w, h=190):
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110)); d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        f = font('heavy', 96); cx = x + 32; cy = y + 66; d.text((cx, cy), '被', font=f, fill=GOLDT, anchor='lm'); cx += d.textlength('被', font=f) + 8
        for i in range(6): dot(d, cx + 10 + i * 19, cy + 4, 5, GOLDT)
        cx += 124; d.text((cx, cy), '抢了', font=f, fill=GOLDT, anchor='lm'); cx += d.textlength('抢了', font=f) + 24
        g = font('song', 44); d.text((cx, cy), 'bèi', font=g, fill=DARK, anchor='lm'); q = cx + d.textlength('bèi', font=g) + 10
        for i in range(3): dot(d, q + i * 12, cy + 14, 3, DARK)
        d.text((q + 42, cy), 'qiǎng le', font=g, fill=DARK, anchor='lm')
        d.text((x + 36, y + 148), 'got robbed by', font=font('song', 34), fill=MID, anchor='lm'); q = x + 36 + d.textlength('got robbed by', font=font('song', 34)) + 10
        for i in range(3): dot(d, q + i * 11, y + 158, 3, MID)
    return rgba_layer(dr)
CARD_BEI = bei_card(1090, 640, 770)
HUD_L = P(200, 742, 640, [['安守仁', ('dot',), '预测', ('colon',), ('c', '？？？', RED)]], 'An Shouren · prediction: ???', sz=48, rh=66)
HUD_S = P(880, 742, 900, [['胖哥', ('dot',), '瘦哥', ('dot',), '预测', ('colon',), '抢眼镜', ('dot',), ('pct', '100%')]], 'Pangge, Shouge · prediction: steal the glasses', sz=48, rh=66)
HUD_B = P(560, 900, 800, [['建议', ('colon',), ('c', '先咬胖的', RED)]], 'advice: bite the big one first', sz=68, rh=84, icon=True)
# ------------------------------------------------------------------ the clipboard, drawn in code; the writing goes on a character at a time
def write_line(items, sz, col):
    """items: str runs, 'colon', 'dot'.  -> list of (width, draw(d, x, y))"""
    f = font('kai', sz); g = font('song', int(sz * 0.98)); tmp = ImageDraw.Draw(Image.new('L', (8, 8))); out = []
    for it in items:
        if it == 'colon': out.append((sz * 0.5, lambda d, x, y: (dot(d, x + sz * 0.22, y - sz * 0.16, sz * 0.055, col), dot(d, x + sz * 0.22, y + sz * 0.22, sz * 0.055, col))))
        elif it == 'dot': out.append((sz * 0.62, lambda d, x, y: dot(d, x + sz * 0.31, y + sz * 0.02, sz * 0.065, col)))
        else:
            for ch in it:
                ff = g if ch in '$0123456789' else f
                out.append((tmp.textlength(ch, font=ff), lambda d, x, y, ch=ch, ff=ff: d.text((x, y), ch, font=ff, fill=col, anchor='lm', stroke_width=3, stroke_fill=col)))
    return out
def bgdrift(bg, t): return view(bg, W / 2 + 40 * math.sin(t * 1.3), H / 2, 1.06)[0]
def clipboard(t, tw, items, under, en, rot, bg, sz=190, per=0.13, k=1.0):
    bw, bh = 1500, 1150; im = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(im); ink = (28, 44, 96, 255)
    d.rounded_rectangle([20, 60, bw - 20, bh + 60], 40, fill=(24, 24, 28, 255), outline=(70, 70, 78, 255), width=6)
    d.rectangle([90, 150, bw - 90, bh], fill=(250, 247, 238, 255))
    for y in range(300, bh, 128): d.line([(90, y), (bw - 90, y)], fill=(196, 208, 226, 255), width=4)
    d.line([(210, 150), (210, bh)], fill=(232, 170, 165, 255), width=4)
    d.rounded_rectangle([bw / 2 - 250, 20, bw / 2 + 250, 150], 26, fill=(168, 172, 180, 255), outline=(60, 62, 70, 255), width=6); d.rounded_rectangle([bw / 2 - 90, 0, bw / 2 + 90, 70], 22, fill=(196, 200, 208, 255), outline=(60, 62, 70, 255), width=6)
    d.line([(bw / 2 - 230, 118), (bw / 2 + 230, 118)], fill=(120, 124, 132, 255), width=5)
    g = write_line(items, sz, ink); tot = sum(w for w, _ in g); x = bw / 2 + 40 - tot / 2; y = 470; x0 = x; n = int((twos(t) - tw) / per + 1e-6) if t >= tw else 0; bg = bgdrift(bg, t)
    for i, (w, fn) in enumerate(g):
        if i < n: fn(d, x, y)
        x += w
    if under:
        for j in (0, 1):
            u = clamp01((twos(t) - tw - per * len(g) - 0.10 - 0.24 * j) / 0.20)
            if u > 0: d.line([(x0 - 6, y + sz * 0.66 + 34 * j), (x0 - 6 + (tot + 14) * u, y + sz * 0.64 + 34 * j - 10 * u)], fill=(190, 50, 44, 255), width=11)
    if en and n >= len(g): d.text((bw / 2 + 40, y + sz * 1.42), en, font=font('song', 50), fill=(110, 104, 100, 255), anchor='mm')
    b = np.array(im).astype(np.float32) / 255; s = 0.98 * k; Mx = cv2.getRotationMatrix2D((bw / 2, bh / 2), rot + 0.9 * math.sin(t * 2.2), s); Mx[0, 2] += W / 2 - bw / 2 + 12 * math.sin(t * 1.7); Mx[1, 2] += 620 - bh / 2 + 8 * math.sin(t * 2.9)
    lay = cv2.warpAffine(b, Mx, (W, H), flags=cv2.INTER_AREA); a = lay[..., 3]; shd = cv2.GaussianBlur(np.roll(np.roll(a, 20, 0), 14, 1), (0, 0), 18)[..., None] * 0.55
    return bg * (1 - shd) * (1 - a[..., None]) + lay[..., :3] * a[..., None]
# ------------------------------------------------------------------ phone screens (row 16)
def wrap(d, s, f, w):
    out, cur = [], ''
    for wd in s.split(' '):
        if d.textlength((cur + ' ' + wd).strip(), font=f) > w: out.append(cur); cur = wd
        else: cur = (cur + ' ' + wd).strip()
    return out + [cur]
def ui_msg(stage=2, tick=0):
    im = Image.new('RGB', (UW, UH), (238, 238, 242)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, UW, 190], fill=(250, 250, 252)); d.line([(0, 190), (UW, 190)], fill=(214, 214, 220), width=3); d.text((UW / 2, 112), '妈妈', font=font('heavy', 70), fill=(40, 40, 46), anchor='mm'); d.line([(74, 84), (46, 112), (74, 140)], fill=(60, 120, 220), width=9, joint='curve')
    d.ellipse([40, 250, 140, 350], fill=(232, 150, 140)); d.text((90, 299), '妈', font=font('heavy', 56), fill=(255, 255, 255), anchor='mm')
    if stage == 1:                                                           # typing...
        d.rounded_rectangle([170, 250, 400, 350], 40, fill=(255, 255, 255), outline=(216, 216, 222), width=3)
        for i in range(3): dot(d, 235 + i * 50, 300 - (12 if i == tick else 0), 12, (150, 150, 158))
        d.rectangle([0, 1080, UW, UH], fill=(34, 36, 42)); return im
    f = font('hiral', 60); ls = wrap(d, 'Dad says the $900 fare ends at midnight your time. Just say the word.', f, 590); h = 86 * len(ls) + 70
    d.rounded_rectangle([170, 250, 846, 250 + h], 40, fill=(255, 255, 255), outline=(216, 216, 222), width=3)
    for i, s in enumerate(ls): d.text((210, 250 + 78 + i * 86), s, font=f, fill=(34, 34, 40), anchor='lm')
    d.rectangle([0, 1080, UW, UH], fill=(34, 36, 42)); return im
def ui_fare():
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
    d.rectangle([0, 1080, UW, UH], fill=(34, 36, 42)); return im
UI_A, UI_B, UI_T = ui_msg(), ui_fare(), [ui_msg(1, i) for i in range(3)]
# ------------------------------------------------------------------ shots
def S_land(t, t0):
    return cam(IM['land'], 'land', ease_out((t - t0) / 2.2), t, sh=shake(t, 0.12, 26, 0.45, 3))[0]
def S_ahead(t, t0):
    img = cam(IM['ah_a'], 'ahead', U('ahead', t), t)[0]; return card_in(img, CARD_LAN, t, CARD1, (1585, 655))
_BLUR = {}
def S_pov(t, t0):
    """what he sees: the whole opaque frame blurred, no HUD.  It drifts like a head that is trying to focus."""
    img = view(IM['spies'], 768 + 45 * math.sin((t - t0) * 2.6), 440 + 12 * math.sin(t * 3.3), 1.10 + 0.05 * U('pov', t), rot=sway(t)[0] * 2)[0]; s = 28
    p = cv2.copyMakeBorder(img, 120, 120, 120, 120, cv2.BORDER_REFLECT); return cv2.GaussianBlur(p, (0, 0), s)[120:-120, 120:-120]
S_trio = simple('trio', 'trio', '02')
def S_spies(t, t0):
    img = cam(lids('spies', t, '03'), 'spies', U('spies', t), t)[0]; return card_in(img, CARD_YOU, t, CARD3, (330, 731))
def S_ceil(t, t0):
    img, M = cam(IM['ceiling'], 'ceil', U('ceil', t), t, sh=rattle('04', t, 1.2)); return voice_arcs(img, M, t, '04', 0.55)
S_lookup = simple('lookup', 'lookup')
BT1 = L['05'] + wt('05', '这个') - 0.06; BT2 = L['05'] + wt('05', '能') - 0.06
def S_button(t, t0):
    src = lids('button2', t, '05'); a, b, c = [C['btn_' + k] for k in 'abc']; mix = lambda p, q, u: [lerp(i, j, u) for i, j in zip(p, q)]
    k1, k2 = smooth((t - BT1) / 0.16), ease_io((t - BT2) / 0.42)              # not cuts: a snap push onto his face, then a fast pan along the arm to the button and to who is sitting under it
    q = mix(mix(mix(a[0], a[1], (t - t0) / (BT1 - t0)), mix(b[0], b[1], (t - BT1) / (BT2 - BT1)), k1), mix(c[0], c[1], (t - BT2) / (CEIL2 - BT2)), k2)
    r, s_ = sway(t); return view(src, *q, rot=r, sh=s_)[0]
CT1 = L['06'] + wt('06', '去年') - 0.06; CT2 = L['06'] + wt('06', '是') - 0.10; CT3 = L['07'] - 0.08
def S_ceil2(t, t0):
    if t < CT1:                                                              # 烂车？！  a snap in on the grille, which rattles
        k = smooth((t - L['06'] + 0.04) / 0.12); z_ = 0.12 * (t - t0); a = [lerp(p, q, k) for p, q in zip((768, 432, 1.02 + z_), (600, 380, 1.38 + z_))]; r, s = sway(t); q = rattle('06', t, 9)
        img, M = view(IM['ceiling'], *a, rot=r, sh=q); img = voice_arcs(img, M, t, '06')
        if 0 < t - L['06'] < 0.4: m_, c_ = focus_lines(t, alpha=0.45 * (1 - (t - L['06']) / 0.4), seed=5, inner=(0.8, 0.74)); img = over(img, c_, m_)
        return img
    if t < CT2: return cam(IM['lookup'], 'look2', (t - CT1) / (CT2 - CT1), t, sh=rattle('06', t, 2.5))[0]
    k = smooth((t - CT3) / 0.18); r, s_ = sway(t); q = rattle('06', t, 5); u = clamp01((t - CT3) / (GRAB0 - CT3)); a, b = C['ceil2'][1], C['dome']      # a snap push from the grille to the lens
    p = [lerp(a[i] , lerp(b[0][i], b[1][i], u), k) for i in range(3)]; p[2] += 0.05 * clamp01((t - CT2) / (CT3 - CT2)) * (1 - k)
    img, M = view(IM['ceiling'], *p, rot=r, sh=(s_[0] + q[0], s_[1] + q[1])); img = led(voice_arcs(img, M, t, '06') if t < CT3 else img, M, t); return card_in(img, CARD_LAN2, t, CARD6, (1510, 210))
def S_grab(t, t0):
    a = swing_ang(t); return view(IM['grab'], 768, 470, 1.17, rot=a, sh=(a * 14 + shake(t, t0, 22, 0.3, 4)[0], shake(t, t0, 22, 0.3, 5)[1]))[0]
def S_swing(t, t0):
    a = -swing_ang(t, 6.5); return view(IM['ah_a'], 512, 350, 1.2, rot=a, sh=(-a * 12, 0))[0]
def S_turn(t, t0):
    u = smooth((t - t0 - 0.18) / 0.35); a, b = C['turn']; r = -swing_ang(t, 3.0) * (1 if t < MOVE0 else 0.5); j = shake(t, MOVE0, 12, 0.3, 8)
    return view(IM['ah_b'], lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) + 0.06 * U('turn', t), rot=r, sh=j)[0]
AT1 = L['08'] + wt('08', '你') - 0.10
def S_ask(t, t0):
    return snap(lids('ask', t, '08'), 'ask_a', 'ask_b', t, t0, AT1, TEACH0)[0]
TT1 = L['09'] + wt('09', '猫', 1) - 0.12
SP9 = (L['09'] + wt('09', '熊', 1) + 0.02, L['09'] + wt('09', '猫', 1) + 0.02)
def S_teach(t, t0):
    img, M = snap(lids('teach', t, '09'), 'teach_a', 'teach_b', t, t0, TT1, NOTE0)
    for s_ in SP9: img = gold_spark(img, *pt(M, *FINGER), t, s_)
    return card_in(img, CARD_XM, t, CARD9, (375, 230))
def S_note(t, t0): return clipboard(t, WRITE9, ['胸毛', 'colon', '在成都'], True, 'chest hair: in Chengdu', 2.5, blurred('ask', (1100, 700, 1.5), 16, 0.35), per=0.14, k=1 + 0.028 * (t - t0))
S_shou = simple('shou', 'shou', '10')
SP11 = L['11'] + wt('11', '抢', 1) + 0.02
def S_point(t, t0):
    img, M = cam(lids('point', t, '11'), 'point', U('point', t), t); img = gold_spark(img, *pt(M, *FINGER11), t, SP11)
    return card_in(img, CARD_BEI, t, CARD11, (1475, 735))
def S_mpov(t, t0):
    a = -1.6 * math.sin(2 * math.pi * t / 5.3); img, M = view(IM['mpov2'], 768, 440, 1.02 + 0.055 * U('mpov', t), rot=a * 0.6, sh=(a * 9, 3 * math.sin(t * 2.4))); img = comp(img * (1 - LENSV), POVLAY, 1.0)
    for k, t1 in (('logan', HUD12 - 0.2), ('spies', HUD12B - 0.2)):
        if t >= t1:
            u = ease_out((t - t1) / 0.18); x0, y0 = pt(M, *BOX[k][:2]); x1, y1 = pt(M, *BOX[k][2:]); g = 90 * (1 - u); img = brackets(img, x0 - g, y0 - g, x1 + g, y1 + g, 1.0, 60, th=6)
    img = card_in(img, HUD_L, t, HUD12, (520, 810)); img = card_in(img, HUD_S, t, HUD12B, (1330, 810)); img = card_in(img, HUD_B, t, HUD12C, (960, 975))
    return img
S_whisper = simple('whisper', 'whisper')
def S_up(t, t0): return card_in(cam(lids('up', t, '14'), 'up', U('up', t), t)[0], CARD_SXT, t, CARD14, (450, 735))
def S_ceil3(t, t0):
    img, M = cam(IM['ceiling'], 'ceil3', U('ceil3', t), t, sh=rattle('15', t, 1.5)); return comp(voice_arcs(img, M, t, '15', 0.55), CARD_SXT, 1.0)
def S_up2(t, t0):
    k = smooth((t - t0) / 0.14); img = view(IM['up'], 768, lerp(440, 300, k), lerp(1.05, 1.30, k) + 0.07 * U('up2', t), rot=sway(t)[0], sh=sway(t)[1])[0]; return img
def S_phone(t, t0): return cam(IM['phone'], 'phone', U('phone', t), t, sh=shake(t, t0 + 0.1, 5, 0.4, 2))[0]
def S_msg(t, t0):
    k = back_out(clamp01((t - t0) / 0.25), 1.2); bg = blurred('phone', (700, 520, 1.3), 18, 0.45); z = 1 + 0.022 * (t - t0); bg = bgdrift(bg, t); cx = 960 + 11 * math.sin(t * 1.9); dy = 30 + 7 * math.sin(t * 2.7); rot = 0.9 * math.sin(t * 1.5)
    if t < PAGE0: return phone_over(bg, UI_T[int(twos(t) * 6) % 3] if t < t0 + 0.55 else UI_A, cx, dy + (1 - k) * 500, 690 * z, rot)
    u = ease_out((t - PAGE0) / 0.2); ui = UI_B
    if u < 1: ui = Image.new('RGB', (UW, UH)); ui.paste(UI_A, (int(-UW * u), 0)); ui.paste(UI_B, (int(UW * (1 - u)), 0))      # the page slides in, as a phone does
    return phone_over(bg, ui, cx, dy, 690 * z, rot)
def S_phone2(t, t0): return cam(lids('phone', t, '17'), 'phone2', U('phone2', t), t)[0]
S_tilt = simple('tilt', 'tilt')
def S_note2(t, t0): return clipboard(t, WRITE17, ['机票', 'dot', '今天', 'dot', '$900'], False, 'flight · today · $900', -2.0, blurred('tilt', (768, 700, 1.4), 16, 0.35), sz=150, per=0.11, k=1 + 0.028 * (t - t0))
def wind(img, t, a, seed):
    m, c = speed_lines_h(t, 34, a, seed); return over(img, c, m)
def S_doors(t, t0):
    img = cam(IM['doors'], 'doors', ease_out((t - t0) / 1.5), t, still=True)[0]; img = wind(img, t, 0.35, 4)
    u = ease_io((t - t0) / 0.32)                                              # the two leaves slide apart, light first
    if u < 1:
        img = flash(img, 0.55 * (1 - u)); x = int(W / 2 * u); dk = np.array([0.10, 0.12, 0.15], np.float32)
        img[:, :W // 2 - x] = dk; img[:, W // 2 + x:] = dk; 
        for xx in (W // 2 - x, W // 2 + x - 1): img[:, max(0, xx - 8):min(W, xx + 8)] = 0.03
    return img
def S_wedge(t, t0):
    u = t - t0; j = 0.0
    for k, dt in enumerate((0.0, 0.55, 1.1)):
        if 0 <= u - dt < 0.3: j += (16, -13, 18)[k] * math.exp(-(u - dt) * 12) * math.cos((u - dt) * 38)
    img = cam(IM['wedge'], 'wedge', U('wedge', t), t, sh=(j, abs(j) * 0.3), still=True)[0]; return snow(img, t * 6, 60, 3, 0.55, 90, (1.5, 3.5))

def pylon(img, t):
    """the shadow of a pylon crossing the cabin: one slanted bar, 0.45 s."""
    for t0 in PYLON:
        u = (t - t0) / 0.45
        if 0 <= u <= 1:
            x = lerp(-500, W + 500, u); m = np.zeros((H, W), np.float32)
            for off, w in ((0, 260), (330, 90)): cv2.fillConvexPoly(m, np.array([[x + off + 120, 0], [x + off + w + 120, 0], [x + off + w - 120, H], [x + off - 120, H]], np.int32), 1.0, cv2.LINE_AA)
            return img * (1 - 0.32 * cv2.GaussianBlur(m, (0, 0), 14)[..., None])
    return img
