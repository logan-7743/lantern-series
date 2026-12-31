# ------------------------------------------------------------------ ep07 scene 2 shots.  Cameras: (centre x, centre y, zoom) in source px, start -> end
C = {
 'door': ((768, 434, 1.0), (752, 414, 1.06)), 'pov2': ((768, 330, 1.42), (768, 340, 1.56)), 'desk3': ((768, 440, 1.03), (768, 430, 1.14)), 'trio': ((800, 440, 1.0), (800, 430, 1.07)), 'hero': ((770, 432, 1.0), (745, 380, 1.16)),
 'desk5': ((768, 440, 1.04), (768, 425, 1.16)), 'btn': ((508, 300, 1.02), (480, 270, 1.16)), 'si6': ((768, 432, 1.02), (800, 432, 1.10)), 'nod6': ((600, 316, 1.42), (590, 302, 1.54)), 'desk7': ((768, 420, 1.16), (768, 410, 1.24)),
 'sofa': ((508, 380, 1.0), (508, 360, 1.12)), 'clip8': ((768, 440, 1.03), (768, 430, 1.10)), 'pose9': ((768, 440, 1.0), (768, 410, 1.16)), 'clip10': ((768, 410, 1.24), (768, 400, 1.34)), 'slump': ((768, 440, 1.02), (790, 430, 1.10)),
 'idol': ((768, 440, 1.02), (768, 430, 1.13)), 'brow': ((508, 360, 1.02), (520, 350, 1.12)), 'pov13': ((752, 500, 1.0), (748, 508, 1.07)), 'nods': ((768, 440, 1.02), (760, 430, 1.09)), 'pov13b': ((742, 510, 1.08), (736, 516, 1.14)),
 'sign': ((768, 436, 1.02), (760, 424, 1.09)), 'hud14': ((722, 480, 1.12), (715, 485, 1.20)), 'mem': ((768, 440, 1.0), (768, 450, 1.09)), 'si16': ((768, 440, 1.02), (760, 435, 1.08)), 'snarl': ((508, 380, 1.0), (508, 370, 1.10)),
 'check': ((508, 380, 1.0), (508, 370, 1.08)), 'snarl2': ((508, 370, 1.10), (508, 365, 1.18)), 'nod16': ((760, 435, 1.08), (750, 430, 1.16)), 'ring': ((768, 520, 1.0), (766, 514, 1.03)), 'exc': ((768, 440, 1.02), (760, 430, 1.12)),
 'pov17': ((508, 340, 1.02), (508, 330, 1.12)), 'turn': ((508, 290, 1.0), (500, 292, 1.08)), 'face18': ((470, 372, 1.45), (460, 376, 1.55))}
OPEN = {k: k + '_open' for k in ('door', 'desk_a', 'trio', 'logan_hero', 'desk_b', 'si_desk', 'desk_c', 'bai_pose', 'bai_slump', 'desk_d', 'desk_e', 'logan_sign', 'si_nod', 'logan_excuse')}
IM['door'] = sign_on(IM['door'])
IM['hero_shut'] = patch_on(IM['logan_hero'], 'hero_eyes'); IM['trio'] = IM['trio']
for _k, _p in OPEN.items(): IM[_k + '_o'] = patch_on(IM[_k], _p)
IM['pose_w'] = patch_on(IM['bai_pose'], 'tuft')            # the chin tuft blown to one side: hard swaps, only while the wind blows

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
def bgdrift(bg, t): return view(bg, W / 2 + 40 * math.sin(t * 1.3), H / 2, 1.06)[0]
# ------------------------------------------------------------------ status corner and lens
BILI_TXT = {'hud14': ('受伤', 'injured')} if BILI else {'hud14': ('断胳膊断腿', 'broken arms, broken legs')}
def status(days, big=1.0, hide=False):
    segs = ['钱够', 'colon', days, '天', 'dot', '签证', 'colon', '41', '天']; k = big; x, y, hgt = 64, 742 if big == 1 else 640, 76 * k; f = font('heavy', int(46 * k))
    def dr(im, d):
        wtot = 84 * k
        for s_ in segs: wtot += 30 * k if s_ == 'colon' else (48 * k if s_ == 'dot' else d.textlength(s_, font=f) + 2)
        d.rounded_rectangle([x, y, x + wtot + 26 * k, y + hgt], 12, fill=(20, 14, 8, 215), outline=GOLD, width=3); draw_lantern(d, x + 44 * k, y + hgt / 2 - 3, 40 * k, GOLD, 3); cx = x + 84 * k
        for i, s_ in enumerate(segs):
            if s_ == 'colon': dot(d, cx + 12 * k, y + hgt / 2 - 11 * k, 5 * k, HTXT); dot(d, cx + 12 * k, y + hgt / 2 + 13 * k, 5 * k, HTXT); cx += 30 * k
            elif s_ == 'dot': dot(d, cx + 24 * k, y + hgt / 2 + 1, 6 * k, GOLD); cx += 48 * k
            else:
                col = ((255, 110, 85, 255) if s_ == '0' else GOLD) if s_.isdigit() else HTXT
                if not (hide and i == 2): d.text((cx, y + hgt / 2), s_, font=f, fill=col, anchor='lm')
                cx += d.textlength(s_, font=f) + 2
    return rgba_layer(dr)
STATUS = status('0'); ST2 = {(n, h): status(n, 1.7, h) for n, h in (('1', False), ('0', False), ('0', True))}
def pov(img, a=1.0, st=STATUS):
    img = comp(img * (1 - LENSV * a * 0.7), POVLAY, a); return comp(img, st, a) if st is not None else img
def rec_pill(img, t):
    """丝雨's clip: a small corner mark on neutral shots only (never on a POV or a code insert)."""
    def dr(im, d):
        d.rounded_rectangle([1716, 44, 1872, 98], 27, fill=(10, 10, 12, 165)); r = 10 + math.sin(twos(t) * 6); dot(d, 1746, 71, r, (235, 45, 40, 255)); d.text((1768, 71), 'REC', font=font('heavy', 34), fill=(255, 255, 255, 255), anchor='lm')
    return comp(img, rgba_layer(dr))
# ------------------------------------------------------------------ cards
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
def stack_card(x, y, w, han, py, lines, hsz=120, psz=52, esz=36):
    h = int(40 + hsz + psz + 34 + len(lines) * (esz + 10) + 20)
    def dr(im, d):
        base_card(d, x, y, w, h); d.text((x + 34, y + 26 + hsz / 2), han, font=font('heavy', hsz), fill=GOLDT, anchor='lm'); cy = y + 40 + hsz + psz / 2 + 6; d.text((x + 38, cy), py, font=font('song', psz), fill=DARK, anchor='lm')
        for i, s in enumerate(lines): d.text((x + 38, cy + psz / 2 + 30 + i * (esz + 10)), s, font=font('song', esz), fill=MID, anchor='lm')
    return rgba_layer(dr)
def day_card(x, y, w=600, h=146):
    def dr(im, d):
        base_card(d, x, y, w, h); f = font('heavy', 72); cx = x + 36; cy = y + 54; d.text((cx, cy), '星期天', font=f, fill=GOLDT, anchor='lm'); cx += d.textlength('星期天', font=f); dot(d, cx + 34, cy + 2, 8, GOLDT); d.text((cx + 68, cy), '傍晚', font=f, fill=GOLDT, anchor='lm')
        d.text((x + 38, y + 118), 'Sunday, just before dark', font=font('song', 32), fill=MID, anchor='lm')
    return rgba_layer(dr)

def seg_text(d, x, y, items, f, col, r=7):
    """'·' and ':' are drawn as shapes."""
    s_ = f.size
    for it in items:
        if it == '·': dot(d, x + s_ * .45, y + 2, r, col); x += s_ * .9
        elif it == ':': dot(d, x + s_ * .22, y - s_ * .22, r * .8, col); dot(d, x + s_ * .22, y + s_ * .24, r * .8, col); x += s_ * .5
        else: d.text((x, y), it, font=f, fill=col, anchor='lm'); x += d.textlength(it, font=f)
    return x
def day_card7(x, y, w=548, h=126):
    def dr(im, d):
        base_card(d, x, y, w, h); seg_text(d, x + 28, y + 46, ['星期二', '·', '晚上 7', ':', '30'], font('heavy', 57), GOLDT, 6); d.text((x + 31, y + 97), 'Tuesday, 7:30 in the evening', font=font('song', 34), fill=MID, anchor='lm')
    return rgba_layer(dr)
CARD_DAY = day_card7(206, 368)
CARD_TG = pair_card(48, 56, 800, '踢馆', 'tīguǎn', '= to challenge a gym', '提款', 'tíkuǎn', '= to withdraw cash', gsz=120, bsz=100)
def bai_card(x=48, y=70, w=780):
    def dr(im, d):
        base_card(d, x, y, w, 340); d.text((x + 34, y + 88), '白', font=font('heavy', 116), fill=(120, 112, 106, 255), anchor='lm'); d.text((x + 300, y + 62), 'bái', font=font('song', 52), fill=DARK, anchor='lm'); d.text((x + 300, y + 122), '= white; a surname', font=font('song', 38), fill=MID, anchor='lm')
        d.line([(x + 30, y + 172), (x + w - 30, y + 172)], fill=(225, 215, 200, 255), width=3); d.text((x + 34, y + 254), '白干', font=font('heavy', 116), fill=GOLDT, anchor='lm'); d.text((x + 300, y + 228), 'bái gàn', font=font('song', 52), fill=DARK, anchor='lm'); d.text((x + 300, y + 290), '= to work for nothing', font=font('song', 38), fill=MID, anchor='lm')
    return rgba_layer(dr)
CARD_BG = bai_card()
CARD_BQ = rows_card(1000, 560, 860, [('表情', 'biǎoqíng', '= facial expression')], hsz=112, rh=172, psz=52, esz=38)
CARD_DD = rows_card(1090, 124, 770, [('打断', 'dǎduàn', '= to interrupt')], hsz=124, rh=186, psz=58, esz=44)
def hud_dots(x, y, w):       # 翻译中…… 12%  with drawn dots
    return P(x, y, w, [['翻译中', ('ell',), ('pct', '12%')]], 'translating', sz=60, rh=84)
HUD_13 = hud_dots(60, 190, 560)
_t, _e = BILI_TXT['hud14']; HUD_14 = P(56, 170, 610 if not BILI else 420, [[('c', _t, RED)]], '= ' + _e, sz=84, rh=120)
HUD_15 = [P(725, 42, 470, [['人 ×', ('pct', '9')], ['镜头 ×', ('pct', '40')], ['在训练', ('colon',), ('c', '0', RED)]][:n], ['people: 9', 'cameras: 40', 'training: 0'][n - 1], sz=56, rh=74) for n in (1, 2, 3)]
HUD_17 = P(70, 190, 560, [['发音', ('colon',), '正确', ('check',)]], 'pronunciation: correct', sz=56, rh=78)
def counter(t, x=1310, y=48, w=560):
    h = 226; on = t >= TICK14
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 18, fill=(14, 12, 16, 232), outline=(235, 230, 220, 255), width=3)
        def colon(cx, cy, r): dot(d, cx + 14, cy - 13, r, TXT); dot(d, cx + 14, cy + 15, r, TXT)
        g_ = (200, 192, 180, 255); f = font('heavy', 62); cy = y + 50; cx = x + 28; d.text((cx, cy), '假装听懂', font=f, fill=TXT, anchor='lm'); cx += d.textlength('假装听懂', font=f); colon(cx, cy, 7); cx += 44; d.text((cx, cy), '6', font=f, fill=(190, 180, 165, 255) if on else TXT, anchor='lm'); cx += 50
        if on:
            d.line([(cx, cy), (cx + 48, cy)], fill=TXT, width=7); d.line([(cx + 30, cy - 16), (cx + 50, cy), (cx + 30, cy + 16)], fill=TXT, width=7, joint='curve'); cx += 74; k = back_out(clamp01((t - TICK14) / 0.2)); d.text((cx + 20, cy), '7', font=font('heavy', int(62 + 24 * k)), fill=(255, 120, 95, 255), anchor='mm')
        d.text((x + 28, y + 102), 'pretended to understand', font=font('song', 28), fill=g_, anchor='lm'); d.line([(x + 24, y + 128), (x + w - 24, y + 128)], fill=(90, 86, 92, 255), width=2)
        f2 = font('heavy', 42); cy = y + 162; cx = x + 28; d.text((cx, cy), '真的听懂', font=f2, fill=g_, anchor='lm'); cx += d.textlength('真的听懂', font=f2); colon(cx, cy, 5); d.text((cx + 42, cy), '5', font=f2, fill=TXT, anchor='lm'); d.text((x + 28, y + 202), 'really understood', font=font('song', 26), fill=g_, anchor='lm')
    return rgba_layer(dr)
# ------------------------------------------------------------------ code props: the ticket, the form, the phone
def rot_paste(img, art, cx, cy, k, rot, clip=None, sh=0.45):
    """an opaque PIL RGBA sheet laid on the picture with a soft contact shadow."""
    b = np.array(art).astype(np.float32) / 255; h, w = b.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, k); M[0, 2] += cx - w / 2; M[1, 2] += cy - h / 2
    lay = cv2.warpAffine(cv2.GaussianBlur(b, (0, 0), 0.4 / k) if k < 1 else b, M, (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR); a = lay[..., 3]
    if clip is not None: a = a * clip
    s = cv2.GaussianBlur(np.roll(np.roll(a, 16, 0), 10, 1), (0, 0), 14)[..., None] * sh
    return img * (1 - s) * (1 - a[..., None]) + lay[..., :3] * a[..., None]
def _ticket():
    im = Image.new('RGBA', (900, 780), (0, 0, 0, 0)); d = ImageDraw.Draw(im); ink = (38, 36, 40, 255); mint = (70, 160, 135, 255)
    pts = [(0, 0), (900, 0), (900, 750)] + [(900 - i * 30, 780 if i % 2 else 750) for i in range(31)] + [(0, 750)]; d.polygon(pts, fill=(253, 252, 247, 255)); d.line(pts + [pts[0]], fill=(120, 116, 112, 255), width=5)
    d.text((450, 130), '踢馆', font=font('heavy', 150), fill=ink, anchor='mm'); d.text((450, 238), 'gym challenge', font=font('song', 48), fill=(120, 114, 110, 255), anchor='mm')
    for x in range(50, 850, 40): d.line([(x, 292), (x + 22, 292)], fill=(150, 146, 140, 255), width=5)
    f = font('heavy', 230); w_ = d.textlength('003', font=f) + 24 + d.textlength('号', font=font('heavy', 110)); x = 450 - w_ / 2; d.text((x, 430), '003', font=f, fill=mint, anchor='lm'); d.text((x + d.textlength('003', font=f) + 24, 470), '号', font=font('heavy', 110), fill=mint, anchor='lm')
    d.text((450, 612), '前面还有2位', font=font('heavy', 92), fill=ink, anchor='mm'); d.text((450, 694), 'number 3  -  2 people ahead of you', font=font('song', 44), fill=(120, 114, 110, 255), anchor='mm'); return im
TICKET = _ticket()
def _form():
    im = Image.new('RGBA', (1500, 1000), (0, 0, 0, 0)); d = ImageDraw.Draw(im); ink = (38, 36, 40, 255); g = (128, 122, 118, 255); f = font('heavy', 100)
    d.rounded_rectangle([0, 0, 1499, 999], 30, fill=(222, 224, 226, 255), outline=(70, 70, 76, 255), width=6); d.rectangle([44, 90, 1456, 960], fill=(254, 253, 249, 255), outline=(150, 146, 142, 255), width=3); d.rounded_rectangle([590, 12, 910, 112], 22, fill=(168, 172, 178, 255), outline=(70, 70, 76, 255), width=5)
    for i, (items, en) in enumerate(((['体重', ':', '78公斤'], 'weight: 78 kg'), (['师父', ':', '白（白干的白）'], 'master: Bai, as in "for nothing"'), (['签名', ':'], 'signature'))):
        y = 220 + 262 * i; x = seg_text(d, 110, y, items, f, ink, 9); d.text((114, y + 92), en, font=font('song', 48), fill=g, anchor='lm'); d.line([(104, y + 144), (1396, y + 144)], fill=(204, 200, 194, 255), width=4)
    return im
FORM = _form()
def _sig():
    im = Image.new('RGBA', (820, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 10
    for ch, dy, sz in (('安', 6, 196), ('守', -6, 176), ('仁', 10, 206)): d.text((x, 130 + dy), ch, font=font('kai', sz), fill=(24, 48, 130, 255), anchor='lm', stroke_width=3, stroke_fill=(24, 48, 130, 255)); x += sz * 1.04
    return im.rotate(3, resample=Image.BICUBIC)
SIGN_ = _sig()
def form_at(t):
    im = FORM.copy(); u = clamp01((t - SIG[0]) / (SIG[1] - SIG[0]))
    if u > 0: n = int(820 * u); s = SIGN_.crop((0, 0, n, 260)); im.alpha_composite(s, (410, 600))
    return im
FORM_DONE = form_at(1e9)
def ui_rex(stage):
    """陆野's phone: the same two bubbles as Episode 6 scene 8; under them, small and grey, 已读 · 未回复."""
    im = Image.new('RGB', (UW, UH), (14, 15, 20)); d = ImageDraw.Draw(im); d.rectangle([0, 0, UW, 170], fill=(24, 26, 34)); d.text((UW / 2, 100), 'Rex', font=font('heavy', 76), fill=(255, 205, 90), anchor='mm'); d.line([(74, 72), (46, 100), (74, 128)], fill=(150, 156, 170), width=9, joint='curve')
    d.ellipse([40, 214, 140, 314], fill=(120, 92, 36)); d.text((90, 263), 'R', font=font('heavy', 62), fill=(255, 240, 200), anchor='mm'); f = font('heavy', 92); w = (240, 240, 245); d.rounded_rectangle([166, 208, 866, 618], 40, fill=(40, 43, 56))
    for i, s in enumerate(('下周不是切磋。', '打断点什么。', '直播。')): d.text((206, 288 + i * 126), s, font=f, fill=w if i != 1 else (255, 130, 100), anchor='lm')
    d.rounded_rectangle([166, 648, 800, 794], 40, fill=(40, 43, 56)); d.text((206, 720), '合同第9条。', font=f, fill=w, anchor='lm')
    if stage: seg_text(d, 176, 846, ['已读', '·', '未回复'], font('heavy', 46), (150, 152, 162), 5); d.text((470, 848), 'read, not answered', font=font('song', 38), fill=(150, 152, 162), anchor='lm')
    return im
UI_REX = ui_rex(True)
def soft_bg(key, camv, t, s=16, dim=0.25): return bgdrift(blurred(key, camv, s, dim), t)
# ------------------------------------------------------------------ shots
R_ = rec_pill
def S_door(t, t0): return R_(card_in(talk('door', 'door', t, '01')[0], CARD_DAY, t, CARD1, (506, 430)), t)
def S_pov2(t, t0):
    img = cam(IM['set_gym'], 'pov2', V('pov2', t), t)[0]; n = '0' if t >= TICK2 else '1'; hide = any(0 <= t - b < 0.2 for b in BLINK2); img = pov(img, 1, None); st = ST2[(n, hide)]
    return comp(img, st, 1, scale=1 + 0.05 * (1 - clamp01((t - TICK2) / 0.2)) if t >= TICK2 else 1, cx=400, cy=700)
def S_desk3(t, t0): return R_(talk('desk_a', 'desk3', t, '03')[0], t)
def S_trio(t, t0): return R_(talk('trio', 'trio', t, '04')[0], t)
def S_hero(t, t0):
    if t >= SHUT4: img = cam(IM['hero_shut'], 'hero', V('hero', t), t)[0]
    else: img = talk('logan_hero', 'hero', t, '04')[0]
    return R_(img, t)
def S_desk5(t, t0): return R_(talk('desk_b', 'desk5', t, '05')[0], t)
def S_btn(t, t0): return R_(cam(IM['button'], 'btn', V('btn', t), t)[0], t)
def S_si6(t, t0): return R_(card_in(talk('si_desk', 'si6', t, '06')[0], CARD_TG, t, CARD6, (448, 226)), t)
def S_nod6(t, t0): return R_(cam(IM['logan_hero'], 'nod6', V('nod6', t), t, sh=(0, 13 * abs(math.sin(math.pi * clamp01((t - t0 - 0.25) / 0.9) * 2))))[0], t)
def S_desk7(t, t0): return R_(talk('desk_a', 'desk7', t, '07')[0], t)
def S_ticket(t, t0):
    img = soft_bg('logan_sign', (1190, 340, 2.2), t, 14, 0.10); z = 1.02 + 0.035 * (t - t0) / 2.6; u = ease_io((t - t0 - 0.05) / 0.62); k = 0.80 * z; top = 168
    def dr(im, d):                                                             # the machine: a white box with one dark slot; the paper comes out of the slot, in front of the lower lip
        d.rounded_rectangle([430, -40, 1490, 212], 36, fill=(240, 243, 243, 255), outline=(60, 66, 70, 255), width=5); d.rounded_rectangle([470, 0, 1450, 92], 20, fill=(200, 230, 220, 255)); d.rounded_rectangle([540, 148, 1380, 180], 12, fill=(28, 32, 36, 255)); dot(d, 1420, 164, 9, (90, 210, 150, 255))
    img = comp(img, rgba_layer(dr)); clip = np.zeros((H, W), np.float32); clip[top:] = 1
    return rot_paste(img, TICKET, 960 + 3 * math.sin(2 * t), top + 390 * k - (1 - u) * 780 * k + 2, k, 0.7 * math.sin(1.9 * t) * u, clip)
def S_sofa(t, t0): return R_(cam(IM['sofa'], 'sofa', V('sofa', t), t)[0], t)
def S_clip8(t, t0): return R_(talk('desk_c', 'clip8', t, '08')[0], t)
def S_pose9(t, t0):
    on = WIND9[0] <= t < WIND9[1]; key = 'pose_w' if on and (fr(twos(t)) // 2) % 3 != 2 else None
    img = cam(IM[key], 'pose9', V('pose9', t), t)[0] if key else talk('bai_pose', 'pose9', t, '09')[0]
    if on:
        a = math.sin(math.pi * (t - WIND9[0]) / (WIND9[1] - WIND9[0])); m, c = speed_lines_h(t, 16, 0.45 * a, 5); m[330:700, 620:1300] *= 0.25; img = over(img, c, m)
    if GONG9 <= t < GONG9 + 0.5: img = fl(img, t, 0.4 * (1 - (t - GONG9) / 0.5), 7, inner=(0.95, 0.9))
    return R_(img, t)
def S_clip10(t, t0): return R_(talk('desk_c', 'clip10', t, '10')[0], t)
def S_slump(t, t0): return R_(card_in(talk('bai_slump', 'slump', t, '11')[0], CARD_BG, t, CARD11, (438, 240)), t)
def S_idol(t, t0): return R_(talk('desk_d', 'idol', t, '12')[0], t)
def S_brow(t, t0): return R_(cam(IM['brow_u'] if any(0 <= t - w < 0.17 for w in TW) else IM['brow'], 'brow', V('brow', t), t)[0], t)
def S_pov13(t, t0): return card_in(pov(talk('desk_e', 'pov13', t, '13')[0]), HUD_13, t, H13, (340, 260))
def S_nods(t, t0): return R_(cam(IM['logan_sign'], 'nods', V('nods', t), t, sh=(0, 12 * abs(math.sin(math.pi * 1.9 * (t - t0)))))[0], t)
def S_pov13b(t, t0): return comp(pov(talk('desk_e', 'pov13b', t, '13')[0]), HUD_13)
def S_sign(t, t0): return R_(talk('logan_sign', 'sign', t, '14')[0], t)
def S_form(t, t0):
    img = soft_bg('desk_a', (768, 650, 1.4), t, 18, 0.22); z = 0.74 + 0.012 * (t - t0); img = rot_paste(img, FORM_DONE if t >= SIG[1] else form_at(twos(t)), 700 - 10 * (t - t0), 420 - 6 * (t - t0), z, -1.2 + 0.4 * math.sin(1.3 * t)); return comp(img, counter(t))
def S_hud14(t, t0): return card_in(pov(cam(IM['desk_e'], 'hud14', V('hud14', t), t)[0]), HUD_14, t, H14, (360, 270))
def S_mem(t, t0):
    img = pov(cam(IM['members'], 'mem', V('mem', t), t)[0]); n = sum(t >= x for x in H15)
    return card_in(img, HUD_15[n - 1], t, H15[0], (960, 188)) if n else img
def S_si16(t, t0): return R_(talk('si_nod', 'si16', t, '16')[0], t)
def S_snarl(t, t0): return R_(cam(IM['snarl'], 'snarl', V('snarl', t), t, sh=(2.5 * math.sin(70 * twos(t)), 2 * math.sin(83 * twos(t))))[0], t)
def S_check(t, t0): return R_(cam(IM['check'], 'check', V('check', t), t)[0], t)
def S_snarl2(t, t0): return R_(cam(IM['snarl'], 'snarl2', V('snarl2', t), t, sh=(3 * math.sin(70 * twos(t)), 2.5 * math.sin(83 * twos(t))))[0], t)
def S_nod16(t, t0): return R_(card_in(cam(IM['si_nod'], 'nod16', V('nod16', t), t, sh=(0, 15 * math.sin(math.pi * clamp01((t - t0 - 0.2) / 0.8))))[0], CARD_BQ, t, CARD16, (1430, 650)), t)
def S_ring(t, t0): return R_(cam(IM['ring_wide'], 'ring', V('ring', t), t)[0], t)
def S_exc(t, t0):
    img, M = talk('logan_excuse', 'exc', t, '17'); x, y = pt(M, *SPARK); img = gold_spark(img, x, y, t, CARD17 + 0.55, 70); return R_(card_in(img, CARD_DD, t, CARD17, (1475, 224)), t)
def S_pov17(t, t0): return card_in(pov(cam(IM['luye_back'], 'pov17', V('pov17', t), t)[0]), HUD_17, t, H17, (350, 260))
def S_turn(t, t0): return R_(cam(IM['luye_turn'], 'turn', V('turn', t), t)[0], t)
def S_msg(t, t0):
    k = back_out(clamp01((t - t0) / 0.2), 1.2); z = 1 + 0.020 * (t - t0); return phone_over(soft_bg('luye_back', (508, 480, 1.3), t, 18, 0.45), UI_REX, 960 + 4 * math.sin(t * 1.5), 4 - 15 * (t - t0) + (1 - k) * 500, 800 * z, 0.5 * math.sin(t * 1.3))
def S_face18(t, t0): return R_(cam(IM['luye_turn'], 'face18', V('face18', t), t)[0], t)
def S_msg2(t, t0):
    z = 1.25 + 0.03 * (t - t0); return phone_over(soft_bg('luye_back', (508, 480, 1.3), t, 18, 0.5), UI_REX, 960 + 4 * math.sin(t * 1.5), -192 - 20 * (t - t0), 830 * z, 0.4 * math.sin(t * 1.3))
