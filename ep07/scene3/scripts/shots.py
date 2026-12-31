# ------------------------------------------------------------------ ep07 scene 3 shots.  Cameras: (centre x, centre y, zoom) in source px, start -> end
C = {}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cams.py')).read())
def sway(t):
    """a hand-held camera: every shot drifts a little, always."""
    return 0.16 * math.sin(2 * math.pi * t / 5.1), (7.0 * math.sin(2 * math.pi * t / 3.7 + 0.6), 5.0 * math.sin(2 * math.pi * t / 2.9))
def cam(src, name, u, t, sh=(0, 0), k=1.0):
    a, b = C[name]; r, s = sway(t); return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) * 1.012, rot=r * k, sh=(s[0] * k + sh[0], s[1] * k + sh[1]))
def V(name, t): return 0.35 * U(name, t) + 0.65 * clamp01((t - shot_start(name)) / (shot_end(name) - shot_start(name)))      # mostly linear: the push never stops at the ends
def talk(key, name, t, lid, sh=(0, 0)): return cam(lids(key, t, lid) if lid else IM[key], name, V(name, t), t, sh)
def gold_spark(img, x, y, t, t0, s=70):
    u = (t - t0) / 0.6
    if u < 0 or u > 1: return img
    k = math.sin(math.pi * u) ** 0.7; m = np.zeros((H, W), np.float32); star(m, x, y, s * k, 0.0); star(m, x + s * 0.7, y - s * 0.45, s * 0.35 * k, 0.0)
    img = np.clip(img + cv2.GaussianBlur(m, (0, 0), 10)[..., None] * GOLDC * 1.6, 0, 1); img = over(img, np.array([0.95, 0.66, 0.12], np.float32), cv2.dilate(m, np.ones((5, 5), np.uint8)))
    return over(img, np.array([1.0, 0.95, 0.70], np.float32), m)
def fl(img, t, a, seed, inner=(0.86, 0.8), cx=960, cy=480):
    if a <= 0: return img
    m_, c_ = focus_lines(t, alpha=a, seed=seed, inner=inner, cx=cx, cy=cy); return over(img, c_, m_)
def _status():
    segs = ['钱够', 'colon', '0', '天', 'dot', '签证', 'colon', '41', '天']; x, y, hgt = 64, 742, 76; f = font('heavy', 46)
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
def pov(img, a=1.0, status=True):
    img = comp(img * (1 - LENSV * a), POVLAY, a); return comp(img, STATUS, a) if status else img# ------------------------------------------------------------------ cards
def base_card(d, x, y, w, h): d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110)); d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 246), outline=(230, 180, 70, 255), width=5)
def rows_card(x, y, w, rows, hsz=84, rh=116, psz=46, esz=36):
    """one word per row: big characters, pinyin, English (one or two lines)."""
    h = int(rh * len(rows) + 18)
    def dr(im, d):
        base_card(d, x, y, w, h); f = font('heavy', hsz); hw = max(d.textlength(r[0], font=f) for r in rows)
        for i, (han, py, en) in enumerate(rows):
            cy = y + 9 + rh * (i + 0.5)
            if i: d.line([(x + 30, cy - rh / 2), (x + w - 30, cy - rh / 2)], fill=(225, 215, 200, 255), width=3)
            d.text((x + 32, cy - 2), han, font=f, fill=GOLDT, anchor='lm'); tx = x + 32 + hw + 26
            d.text((tx, cy - rh * 0.20), py, font=font('song', psz), fill=DARK, anchor='lm'); d.text((tx, cy + rh * 0.24), en, font=font('song', esz), fill=MID, anchor='lm')
    return rgba_layer(dr)
def rec(img, t):
    """丝雨's phone on the apron is filming: the REC mark on neutral shots (never on a POV, an insert or a title)."""
    def dr(im, d):
        x, y = 56, 48; d.rounded_rectangle([x, y, x + 176, y + 62], 31, fill=(10, 10, 12, 165)); r = 12 + 1.2 * math.sin(twos(t) * 6); dot(d, x + 36, y + 31, r, (235, 45, 40, 255)); d.text((x + 62, y + 31), 'REC', font=font('heavy', 36), fill=(255, 255, 255, 255), anchor='lm')
    return comp(img, rgba_layer(dr))
def N(key, name, t, lid=None, sh=(0, 0)): return rec(talk(key, name, t, lid, sh)[0], t)
# ------------------------------------------------------------------ the giant screen (shared graphic: ui7)
COMM = ['来了来了', '谁来踢馆？', '是耳光哥！！', '野哥别打脸', '他能站几秒？', '我赌十秒', '前排卖瓜子', '后面那个爷爷好帅', '别眨眼', '教练，灯借我一个']
def wall_step(k):
    """the shared screen graphic, its dark ground lifted to the charcoal the screens are drawn in (48, 50, 56): slivers of the drawn screen beside a figure then match"""
    c = ui7.wall_content('210万', COMM[max(0, k - 5):k + 1] if k >= 0 else []).copy(); w = np.clip(1 - c[..., :3].max(2, keepdims=True) * 1.6, 0, 1) ; w = np.minimum(1, w * 1.8); c[..., :3] = np.clip(c[..., :3] + np.array([26, 20, 20], np.float32) / 255 * w, 0, 1); return c
_WC = {}
def walled(key, k, sfx=''):
    """the drawing with the screen switched on, k = index of the newest comment (-1 = none yet, None = off)"""
    if k is None: return IM[key + sfx]
    if (key + sfx, k) not in _WC:
        q, m = SCR[key]; _WC[(key + sfx, k)] = ui7.wall_on(IM[key + sfx], wall_step(k), q, m)
        if len(_WC) > 40: _WC.pop(next(iter(_WC)))
    return _WC[(key + sfx, k)]
# ------------------------------------------------------------------ cards and HUD
CARD_SUAN = rows_card(*POS['suan'], 520, [('算', 'suàn', '= to count as')], hsz=112, rh=172, psz=56, esz=40)
def _kang(x, y, w=490, h=236):
    """like rows_card, with the English on two lines: the free space beside his face is narrow"""
    def dr(im, d):
        base_card(d, x, y, w, h); d.text((x + 28, y + h / 2 - 2), '扛', font=font('heavy', 124), fill=GOLDT, anchor='lm'); tx = x + 174
        d.text((tx, y + 56), 'káng', font=font('song', 60), fill=DARK, anchor='lm')
        for i, e in enumerate(('= to carry;', 'to take punishment')): d.text((tx, y + 124 + 52 * i), e, font=font('song', 33), fill=MID, anchor='lm')
    return rgba_layer(dr)
CARD_KANG = _kang(*POS['kang'])
HUD_WEL = P(*POS['wel'], 780, [['新用户', ('colon',), ('c', '刘丝雨', (255, 205, 90)), ('dot',), '你好！']], 'new user: Liu Siyu. Hello!', sz=58, rh=84)
HUD_12 = P(*POS['p12'], 660, [['上一位用户', ('colon',), '安守仁'], ['听建议', ('colon',), ('c', '12%', RED)]], 'previous user: advice taken, 12%', sz=62, rh=92)
def ui_phone():
    """陆野's phone lying on the canvas: Rex's message, big enough to read."""
    im = Image.new('RGB', (1600, 760), (26, 28, 34)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 1600, 128], fill=(38, 41, 49)); d.ellipse([52, 24, 132, 104], fill=(120, 92, 40)); d.text((92, 64), 'R', font=font('hira', 56), fill=(255, 235, 190), anchor='mm'); d.text((160, 64), 'Rex', font=font('hira', 68), fill=(255, 255, 255), anchor='lm')
    d.rounded_rectangle([52, 176, 1548, 700], 46, fill=(240, 242, 246)); f = font('heavy', 146)
    d.text((104, 316), '下周不是切磋。', font=f, fill=(24, 26, 32), anchor='lm'); d.text((104, 548), '打断点什么。直播。', font=f, fill=(24, 26, 32), anchor='lm')
    return np.array(im).astype(np.float32) / 255
UI_PH = ui_phone()
def put_quad(src, ui, quad):
    h, w = src.shape[:2]; S_ = 2; M = cv2.getPerspectiveTransform(np.float32([[0, 0], [ui.shape[1], 0], [ui.shape[1], ui.shape[0]], [0, ui.shape[0]]]), np.float32(quad) * S_)
    big = cv2.resize(src, (w * S_, h * S_), interpolation=cv2.INTER_CUBIC); m0 = np.zeros(ui.shape[:2], np.uint8); r = 96; cv2.rectangle(m0, (r, 0), (ui.shape[1] - r, ui.shape[0]), 255, -1); cv2.rectangle(m0, (0, r), (ui.shape[1], ui.shape[0] - r), 255, -1)
    for cx in (r, ui.shape[1] - r):
        for cy in (r, ui.shape[0] - r): cv2.circle(m0, (cx, cy), r, 255, -1)
    k = cv2.warpPerspective(ui, M, (w * S_, h * S_), flags=cv2.INTER_AREA); a = cv2.warpPerspective(m0.astype(np.float32) / 255, M, (w * S_, h * S_), flags=cv2.INTER_LINEAR)[..., None]
    return np.clip(big * (1 - a) + k * a, 0, 1)
IM['phone_ui'] = put_quad(IM['ins_phone'] * 0.60, UI_PH, PH_QUAD)
def trans_panel(n, x=170, y=148, w=1580):
    """the HUD: Rex's message on top (the part being translated in gold), the English lines under it one at a time."""
    segs = ['下周不是切磋。', '打断点什么。', '直播。']; h = 566
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 18, fill=(20, 14, 8, 236), outline=GOLD, width=4); f = font('heavy', 76); cx = x + 50; cy = y + 84
        d.text((cx, cy), 'Rex', font=font('hira', 72), fill=GOLD, anchor='lm'); cx += d.textlength('Rex', font=font('hira', 72)); dot(d, cx + 30, cy + 2, 8, GOLD); cx += 60
        for i, s in enumerate(segs): d.text((cx, cy), s, font=f, fill=GOLD if i == n - 1 else TXT, anchor='lm'); cx += d.textlength(s, font=f)
        d.line([(x + 40, y + 158), (x + w - 40, y + 158)], fill=(150, 120, 60, 255), width=3)
        for i in range(n):
            yy = y + 232 + 130 * i; e = font('hira', 88); cx = x + 60
            for s, col in ([('Not sparring next week.', TXT)], [('INTERRUPT', GOLD), (' something.', TXT)], [('Live.', TXT)])[i]: d.text((cx, yy), s, font=e, fill=col, anchor='lm'); cx += d.textlength(s, font=e)
    return rgba_layer(dr)
TRP = [trans_panel(i) for i in range(4)]
def chip(img): return comp(img, CHIP)
CHIP = ui7.clock_chip('3:00')
# ------------------------------------------------------------------ his eyes without the glasses: forty soft white moons and one silver smear
def _blurplate():
    a = cv2.resize(IM['ly_bounce'], (W, int(1024 * W / 1536)), interpolation=cv2.INTER_AREA)[100:100 + H]; m = cv2.resize(MASK['ly_bounce'].astype(np.float32), (W, int(1024 * W / 1536)))[100:100 + H]
    big = cv2.dilate((m > 0.3).astype(np.uint8), np.ones((41, 41), np.uint8)); small = cv2.resize(a, (480, 270), interpolation=cv2.INTER_AREA); bg = cv2.inpaint((np.clip(small, 0, 1) * 255).astype(np.uint8), cv2.resize(big, (480, 270), interpolation=cv2.INTER_NEAREST), 5, cv2.INPAINT_TELEA)
    bg = cv2.resize(bg.astype(np.float32) / 255, (W, H), interpolation=cv2.INTER_CUBIC); lay = np.zeros((H, W), np.float32); r = np.random.default_rng(7)
    for i in range(40):                                                         # counted: 4 rows of 10
        x = 110 + 189 * (i % 10) + r.uniform(-34, 34) + (45 if (i // 10) % 2 else 0); y = 120 + 155 * (i // 10) + r.uniform(-28, 28); cv2.circle(lay, (int(x), int(y)), int(r.uniform(44, 58)), 1.0, -1, cv2.LINE_AA)
    bg = cv2.GaussianBlur(bg, (0, 0), 28) * np.array([0.62, 0.70, 0.70], np.float32); moon = cv2.GaussianBlur(lay, (0, 0), 24)[..., None]
    return np.clip(bg * (1 - moon * 0.92) + moon * 0.92 * np.array([1.0, 1.0, 0.98], np.float32), 0, 1), a, m
BP, BF, BM = _blurplate()
def blurry(t, t0):
    u = t - t0; hop = abs(math.sin(math.pi * u / 0.40)); dx = 90 * math.sin(2 * math.pi * u / 1.6); dy = 58 - 62 * hop; s = 1.0 + 0.05 * u
    M = np.array([[s, 0, W * (1 - s) / 2 + dx], [0, s, H * (1 - s) / 2 + dy]], np.float32); f = cv2.warpAffine(BF, M, (W, H), borderMode=cv2.BORDER_REPLICATE); m = cv2.warpAffine(BM, M, (W, H))
    m = cv2.GaussianBlur((m > 0.5).astype(np.float32), (0, 0), 24)[..., None]; f = cv2.GaussianBlur(f, (0, 0), 28); lum = f.mean(2, keepdims=True); f = np.clip((f * 0.45 + lum * 0.55 * np.array([0.98, 1.0, 1.06], np.float32)) * 0.86, 0, 1)
    b = view(BP, W / 2 + 14 * math.sin(t * 1.1), H / 2 + 8 * math.sin(t * 1.7), 1.03 + 0.02 * u)[0]; return b * (1 - m) + f * m
# ------------------------------------------------------------------ shots, in order
def S_fam(t, t0):
    k = None if t < WALLON else (-1 if t < WALLON + 0.5 else int((t - WALLON - 0.5) / 0.42)); s = '_o' if flap('01', t) else ''
    img = cam(walled('fam', k, s), 'fam', V('fam', t), t)[0]
    if 0 <= t - WALLON < 0.25: img = flash(img, 0.22 * (1 - (t - WALLON) / 0.25), (0.85, 1.0, 0.96))
    return img                                                                  # no REC mark over the giant screen: it already says 直播中
def S_wall(t, t0): return cam(walled('ring', min(len(COMM) - 1, 4 + int((t - t0) / 0.38))), 'wall', V('wall', t), t)[0]
def S_si(t, t0): return N('si_deal', 'si', t, '02')
def S_deal(t, t0): return N('deal_two', 'deal', t)
def suan(img, t): return card_in(img, CARD_SUAN, t, CARD3, CC['suan']) if t < CARD3 + 3.4 else img
def S_ly(t, t0): return suan(N('ly_terms', 'ly', t, '03'), t)
def S_asst(t, t0): return suan(N('asst', 'asst', t, None, (0, 340 * (1 - back_out(clamp01((t - t0) / 0.28), 1.4)))), t) if False else suan(N('asst', 'asst', t), t)
def S_ly1(t, t0): return suan(N('ly_terms', 'ly1', t, '03'), t)
def S_si1(t, t0): return N('si_deal', 'si1', t, '04')
def S_shake(t, t0): b = 9 * abs(math.sin(math.pi * (t - t0 - 0.15) / 0.26)) if 0.15 < t - t0 < 0.93 else 0; return cam(IM['ins_shake'], 'shake', V('shake', t), t, (0, b))[0]
def S_palm(t, t0): return N('si_palm', 'palm', t)
def ping(img, M, xy, t, t0):
    u = (t - t0) / 0.6
    if u < 0 or u > 1: return img
    x, y = pt(M, *xy); m = np.zeros((H, W), np.float32)
    for j in (0, 1): cv2.circle(m, (int(x), int(y)), int(16 + 74 * ease_out(u) * (1 - 0.4 * j)), 1.0, 5, cv2.LINE_AA)
    m *= 1 - u; return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 6))[..., None] * GOLDC, 0, 1)
def S_corner(t, t0): img, M = talk('lg_corner', 'corner', t, None); return rec(ping(ping(img, M, PINGXY, t, PING), M, PINGXY, t, PING + 0.3), t)
def S_phone(t, t0):
    k = V('phone', t); a, b = C['phone']; r, s = sway(t); img, M = view(IM['phone_ui'], 2 * lerp(a[0], b[0], k), 2 * lerp(a[1], b[1], k), lerp(a[2], b[2], k) * 1.012, rot=r, sh=s); img = pov(img)
    if t >= BRK:
        q = [pt(M, 2 * x, 2 * y) for x, y in PH_QUAD]; x0, y0, x1, y1 = min(p[0] for p in q) - 40, max(152, min(p[1] for p in q) - 40), max(p[0] for p in q) + 40, max(p[1] for p in q) + 40; e = 1 - back_out(clamp01((t - BRK) / 0.25))
        img = brackets(img, x0 - 90 * e, y0 - 90 * e, x1 + 90 * e, y1 + 90 * e, clamp01((t - BRK) / 0.12), 70, th=8)
    return img
def S_trans(t, t0):
    n = sum(t >= x for x in TR); img = pov(bgdrift(TBG, t)); k = 1.0 + 0.006 * (t - t0); lay = TRP[n]
    if n and t - TR[n - 1] < 0.12: k *= 1.012
    return comp(img, lay, 1.0, scale=k, cx=960, cy=460)
def bgdrift(bg, t): return view(bg, W / 2 + 40 * math.sin(t * 1.3), H / 2, 1.06)[0]
TBG = cv2.GaussianBlur(view(IM['phone_ui'], 2 * C['phone'][1][0], 2 * C['phone'][1][1], C['phone'][1][2])[0], (0, 0), 20) * 0.6
def S_think(t, t0): return N('lg_think', 'think', t, '06')
def S_decide(t, t0): return N('lg_corner', 'decide', t)
def S_hand(t, t0): return N('hand_sh', 'hand', t, '07')
def S_kind(t, t0): return N('lg_kind', 'kind', t, '07')
def pale(src, k):
    """the colour drains out of his skin (his own pixels regraded; nothing moves)."""
    if k <= 0: return src
    g = src.mean(2, keepdims=True); grey = g * np.array([1.0, 1.02, 1.05], np.float32); f = src * (1 - 0.62 * k * SKIN) + grey * 0.62 * k * SKIN; f = f + 0.045 * k * SKIN
    return np.clip(f * (1 - 0.30 * k * (1 - PERS)), 0, 1)
def S_pale(t, t0):
    k = smooth((t - DRAIN[0]) / (DRAIN[1] - DRAIN[0])); s = '_o' if flap('08', t) else ''; img = cam(pale(IM['ly_pale' + s], k), 'pale', V('pale', t), t)[0]; return rec(vig(img, 0.35 * k), t)
def S_thumb(t, t0): return N('lg_thumb', 'thumb', t, '09')
def S_arm(t, t0): return vig(cam(IM['ins_arm'], 'arm', V('arm', t), t)[0] * 0.92, 0.75)
def kang(img, t): return card_in(img, CARD_KANG, t, CARD10, CC['kang'])
def S_quiet(t, t0): return kang(N('ly_quiet', 'quiet', t, '10'), t)
def S_smile(t, t0): return kang(N('lg_thumb', 'smile', t), t)
def S_lgr(t, t0): return N('lg_ready', 'lgr', t, None, shake(t, t0 + 0.42, 12, 0.25, 4))
def S_lyb(t, t0): return N('ly_bounce', 'lyb', t, None, (0, -20 * abs(math.sin(math.pi * (t - t0) / 0.42))))
def S_sal(t, t0): return cam(walled('lg_salute', 5 + int((t - t0) / 0.6), '_o' if flap('12', t) else ''), 'sal', V('sal', t), t)[0]
def S_baic(t, t0): return N('bai_corner', 'baic', t)
def S_sal1(t, t0):
    img, M = cam(walled('lg_salute', 7 + min(2, int((t - t0) / 0.6)), '_o' if flap('12', t) else ''), 'sal1', V('sal1', t), t); x, y = pt(M, *SPARK); return gold_spark(img, x, y, t, KICK + 0.35, 90)
def S_fist(t, t0): return N('lyk_fist', 'fist', t, '13')
def S_bow(t, t0): return N('lyk_bow', 'bow', t)
def S_brow(t, t0): return N('bai_brow', 'brow', t)
def S_out(t, t0): return N('ho_out', 'out', t)
def S_take(t, t0): return cam(IM['ins_take'], 'take', V('take', t), t)[0]
def S_on(t, t0):
    img, M = talk('si_on', 'on', t, None); return rec(ping(img, M, BARREL, t, CHIME), t)
def S_pov(t, t0): return card_in(pov(cam(IM['siyu_pov'], 'pov', V('pov', t), t)[0] * 0.88, clamp01((t - t0) / 0.18)), HUD_WEL, t, WEL, CC['wel'])
def S_read(t, t0): return N('si_shock', 'read', t, '15')
def S_prev(t, t0):
    img, M = cam(IM['siyu_pov'], 'prev', V('prev', t), t); img = pov(img * 0.88); x0, y0 = pt(M, *BACKBOX[:2]); x1, y1 = pt(M, *BACKBOX[2:]); return card_in(brackets(img, x0, y0, x1, y1, clamp01((t - t0) / 0.15), 60, th=6), HUD_12, t, t0 + 0.08, CC['p12'])
def S_monk(t, t0): return N('lg_monkey', 'monk', t, '16')
def S_brow1(t, t0): return N('bai_brow', 'brow1', t, '17')
def S_bare(t, t0): return chip(N('lg_bare', 'bare', t, '18'))
def S_blur(t, t0): return chip(blurry(t, t0))
