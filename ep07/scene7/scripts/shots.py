# ------------------------------------------------------------------ ep07 scene 7 shots.  Cameras: (centre x, centre y, zoom) in source px, start -> end
C = {
 'assist': ((768, 440, 1.0), (735, 425, 1.10)), 'lyph': ((775, 445, 1.0), (795, 435, 1.07)), 'lgrib': ((768, 470, 1.0), (765, 455, 1.07)), 'lyhard': ((508, 330, 1.0), (508, 318, 1.14)),
 'hang': ((508, 322, 1.0), (508, 330, 1.05)), 'step': ((768, 440, 1.0), (800, 440, 1.07)), 'lycam': ((768, 440, 1.0), (752, 446, 1.045)), 'glass': ((768, 500, 1.02), (768, 490, 1.13)),
 'pov6': ((768, 470, 1.0), (790, 450, 1.10)), 'lysit': ((860, 385, 1.35), (880, 335, 1.58)), 'siwat': ((768, 440, 1.0), (790, 425, 1.09)), 'lydawn': ((508, 340, 1.0), (508, 330, 1.10)),
 'siwait': ((640, 420, 1.14), (640, 410, 1.20)), 'lyd2': ((508, 326, 1.12), (508, 318, 1.24)), 'shake': ((768, 505, 1.0), (768, 490, 1.06)), 'sitip': ((700, 420, 1.06), (690, 410, 1.12)),
 'sitip2': ((690, 410, 1.12), (680, 400, 1.18)), 'count': ((745, 455, 1.0), (738, 440, 1.07)), 'sigrow': ((792, 440, 1.0), (800, 425, 1.09)), 'off': ((508, 400, 1.0), (500, 380, 1.08)),
 'sipack': ((768, 440, 1.0), (800, 430, 1.10)), 'wipe': ((508, 330, 1.0), (520, 325, 1.10)), 'guard': ((508, 330, 1.0), (500, 330, 1.05)), 'guard2': ((508, 340, 1.0), (520, 345, 1.10)),
 'pov15': ((768, 440, 1.0), (768, 420, 1.10)), 'sisoft': ((508, 330, 1.0), (508, 325, 1.10)), 'wide17': ((768, 455, 1.0), (768, 440, 1.10)), 'grey': ((768, 440, 1.0), (755, 425, 1.13)),
 'bai': ((768, 506, 1.0), (768, 510, 1.03)), 'flat': ((930, 500, 1.11), (912, 512, 1.005))}
# ---- blood: the dried smear under HIS LEFT nostril, measured in source px (ui7.blood is the only blood in the episode)
BLOOD = {}
if os.path.exists(S3 + 'scripts/blood.json'): BLOOD = json.load(open(S3 + 'scripts/blood.json'))
OPEN = {'logan_rib': 'logan_rib_open', 'ly_cam': 'ly_cam_open', 'ly_sit': 'ly_sit_open', 'si_water': 'si_water_open', 'ly_dawn': 'ly_dawn_open', 'si_talk': 'si_talk_open', 'pov_shake': 'pov_shake_open', 'logan_count': 'logan_count_open',
        'si_pack': 'si_pack_open', 'guard_a': 'guard_a_open', 'guard_b': 'guard_b_open', 'si_soft': 'si_soft_open', 'logan_grey': 'logan_grey_open', 'bai_face': 'bai_face_open'}
def bleed(img, k):
    b = BLOOD.get(k)
    return img if not b else ui7.blood(img, tuple(b[0]), b[1], b[2], b[3], smear=True, on=not BILI)
def unpale(s, a=0.5):
    """row 17: the drawing has stone-grey skin.  Half of the way back to his normal skin colour, on face, ears and neck alike: pale, not grey.
    Only warm-grey skin pixels move (hair and gold are far more saturated for their brightness, shadows included; wall, shirt, frames, teeth and eye whites are neutral or blue)."""
    pm = np.zeros(s.shape[:2], np.uint8); cv2.fillPoly(pm, [np.int32([(398, 250), (520, 130), (900, 110), (960, 240), (1000, 262), (985, 470), (960, 590), (1030, 640), (1030, 800), (950, 905), (820, 930), (680, 915), (545, 825), (490, 690), (520, 585), (440, 550), (385, 400)])], 255)
    lum = s.mean(2); ch = (s[..., 0] - s[..., 2]) * 255
    w = np.clip((ch - 5) / 8, 0, 1) * np.clip((.44 - ch / (s[..., 0] * 255 + 1)) / .08, 0, 1) * np.clip((lum - .10) / .10, 0, 1) * (cv2.GaussianBlur(pm, (0, 0), 2) / 255.)
    w = cv2.GaussianBlur(w.astype(np.float32), (0, 0), .8)[..., None]; u = np.clip((lum - .40) / .30, 0, 1)[..., None]
    full = np.array([1.13, .87, .57], np.float32) * (1 - u) + np.array([1.13, .955, .76], np.float32) * u      # measured: normal skin / grey skin, in shade and in light
    return np.clip(s * (1 - w) + s * (1 + (full - 1) * a) * w, 0, 1)
for _k, _p in OPEN.items():
    _o = patch_on(IM[_k], _p); IM[_k + '_o'] = bleed(unpale(_o) if _k == 'logan_grey' else _o, _k)
IM['logan_grey'] = unpale(IM['logan_grey'])
for _k in BLOOD: IM[_k] = bleed(IM[_k], _k)
# row 18: the overhead drawing is turned a quarter turn (rotated, never mirrored) so that he lies ACROSS the frame; the canvas is continued at both ends to fill 16:9 (mirrored on the corner post, which the drawing cuts in half)
IM['logan_floor'] = cv2.copyMakeBorder(np.ascontiguousarray(np.rot90(IM['logan_floor'], 1)[:, 24:]), 0, 0, 214, 94, cv2.BORDER_REFLECT)

def sway(t): return 0.14 * math.sin(2 * math.pi * t / 5.1), (6.0 * math.sin(2 * math.pi * t / 3.7 + 0.6), 4.5 * math.sin(2 * math.pi * t / 2.9))
def V(name, t): return 0.35 * U(name, t) + 0.65 * clamp01((t - shot_start(name)) / (shot_end(name) - shot_start(name)))
def cam(src, name, t, sh=(0, 0), k=1.0, u=None):
    a, b = C[name]; u = V(name, t) if u is None else u; r, s = sway(t)
    return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) * 1.012, rot=r * k, sh=(s[0] * k + sh[0], s[1] * k + sh[1]))
def talk(key, name, t, lid, sh=(0, 0)): return cam(lids(key, t, lid) if lid else IM[key], name, t, sh)
def fl(img, t, a, seed, inner=(0.86, 0.8), cx=960, cy=480):
    if a <= 0: return img
    m_, c_ = focus_lines(t, alpha=a, seed=seed, inner=inner, cx=cx, cy=cy); return over(img, c_, m_)
def bgdrift(bg, t): return view(bg, W / 2 + 40 * math.sin(t * 1.3), H / 2, 1.06)[0]
REDC = (235, 45, 40, 255)
# ------------------------------------------------------------------ REC mark (her phone, neutral shots until she turns it off), status corner, lens
def _rec():
    def dr(im, d): d.rounded_rectangle([1690, 40, 1872, 104], 32, fill=(10, 10, 12, 185)); dot(d, 1724, 72, 12, REDC); d.text((1750, 72), 'REC', font=font('heavy', 40), fill=(255, 255, 255, 255), anchor='lm')
    return rgba_layer(dr)
RECL = _rec()
def rec(img): return comp(img, RECL)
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
def pov(img, a=1.0): img = comp(img * (1 - LENSV * a), POVLAY, a); return comp(img, STATUS, a)
# ------------------------------------------------------------------ cards
def base_card(d, x, y, w, h): d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110)); d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 246), outline=(230, 180, 70, 255), width=5)
def eq(d, x, y, w, col): d.line([(x, y - 7), (x + w, y - 7)], fill=col, width=5); d.line([(x, y + 7), (x + w, y + 7)], fill=col, width=5)
def big_card(x, y, w, han, py, lines, hsz=112, psz=54, esz=40):
    h = int(36 + hsz + 14 + len(lines) * (esz + 14) + 26)
    def dr(im, d):
        base_card(d, x, y, w, h); f = font('heavy', hsz); d.text((x + 34, y + 30 + hsz / 2), han, font=f, fill=GOLDT, anchor='lm'); d.text((x + 34 + d.textlength(han, font=f) + 28, y + 36 + hsz / 2), py, font=font('song', psz), fill=DARK, anchor='lm')
        for i, s in enumerate(lines): d.text((x + 38, y + 36 + hsz + 14 + (i + .5) * (esz + 14)), s, font=font('song', esz), fill=MID, anchor='lm')
    return rgba_layer(dr)
def note_card(x, y, w, h, han, sub, en):
    """a callback card: 没人要 (第4集)"""
    def dr(im, d): base_card(d, x, y, w, h); f = font('heavy', 112); d.text((x + 34, y + 84), han, font=f, fill=GOLDT, anchor='lm'); d.text((x + 34 + d.textlength(han, font=f) + 22, y + 92), sub, font=font('demi', 46), fill=MID, anchor='lm'); d.text((x + 38, y + 186), en, font=font('song', 38), fill=MID, anchor='lm')
    return rgba_layer(dr)
DDX = 310                                                                     # his face is on the left third, so the shared card is laid 310 px further right
CARD_DD = [np.roll(ui7.daduan_card(second=1.0), DDX, 1), np.roll(ui7.daduan_card(second=1.0, tick=True), DDX, 1)]
CARD_JY = big_card(1240, 90, 620, '解约', 'jiěyuē', ['= to cancel a contract'])
CARD_MR = note_card(1130, 60, 730, 236, '没人要', '(第4集)', 'nobody wants (him): Episode 4')
CARD_ZZ = big_card(1130, 60, 730, '增长', 'zēngzhǎng', ['= growth', '(startup word for "no money")'])
CARD_PF = big_card(530, 660, 860, '破防', 'pòfáng', ['= your guard is broken;', 'online: it got to me, I nearly cried'], esz=38)
HUD_18 = P(1190, 200, 640, [['客户', ('colon',), ('pct', '1'), ('dot',), '试用', ('dot',), ('h', '¥0', (255, 205, 90))]], 'clients: 1 (first ever). free trial. ¥0', sz=66, rh=96)
HUD_PF = P(1190, 200, 670, [[('pct', '破防'), ' = 防守被打破']], 'pòfáng = guard broken (literally)', sz=72, rh=108)
def hud6(t):
    """the name with its league, a line through it, then no prediction at all."""
    x, y, w = 96, 200, 780; two = t >= PRED; h = 236 if two else 132
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 14, fill=(20, 14, 8, 224), outline=GOLD, width=3); f = font('heavy', 62); cy = y + 66; cx = x + 34; g = TXT if t < STRIKE else (190, 178, 150, 255)
        d.text((cx, cy), '陆野', font=f, fill=g, anchor='lm'); cx += d.textlength('陆野', font=f); dot(d, cx + 28, cy + 2, 7, GOLD); cx += 56; d.text((cx, cy), 'GFC 雏量级', font=f, fill=g, anchor='lm'); e = cx + d.textlength('GFC 雏量级', font=f)
        if t >= STRIKE: u = ease_out((twos(t) - STRIKE) / 0.25); d.line([(x + 24, cy + 3), (x + 24 + (e - x - 12) * u, cy + 3)], fill=(255, 110, 85, 255), width=9)
        if two: cy = y + 174; d.text((x + 34, cy), '预测', font=f, fill=TXT, anchor='lm'); c_ = x + 34 + d.textlength('预测', font=f); dot(d, c_ + 16, cy - 13, 6, TXT); dot(d, c_ + 16, cy + 15, 6, TXT); d.text((c_ + 40, cy), '？？？', font=f, fill=GOLD, anchor='lm')
        d.text((x + w - 24, y + h + 26), 'bantamweight' if not two else 'prediction: ???', font=font('song', 34), fill=(255, 240, 200, 255), anchor='rm', stroke_width=3, stroke_fill=(20, 14, 8, 220))
    return rgba_layer(dr)
# ------------------------------------------------------------------ phone screens (UW x UH, all code)
def ui_call(t):
    im = Image.new('RGB', (UW, UH), (24, 27, 34)); d = ImageDraw.Draw(im); p = 0.5 + 0.5 * math.sin(twos(t) * 16)
    d.text((UW / 2, 150), '来电', font=font('heavy', 92), fill=(190, 198, 210), anchor='mm'); d.text((UW / 2, 236), 'incoming call', font=font('song', 48), fill=(150, 158, 172), anchor='mm')
    for q in range(2): r = 170 + 26 * q + 18 * p; d.ellipse([UW / 2 - r, 470 - r, UW / 2 + r, 470 + r], outline=(120 - 40 * q, 98 - 34 * q, 52 - 18 * q), width=6)
    d.ellipse([UW / 2 - 150, 320, UW / 2 + 150, 620], fill=(222, 176, 70)); d.text((UW / 2, 468), 'R', font=font('heavy', 180), fill=(24, 27, 34), anchor='mm')
    d.text((UW / 2, 770), '老板', font=font('heavy', 190), fill=(255, 255, 255), anchor='mm'); d.text((UW / 2, 900), 'The Boss', font=font('song', 60), fill=(190, 198, 210), anchor='mm')
    for x, c, r in ((250, (215, 60, 52), 135), (650, (60, 180, 95), 45)):
        d.ellipse([x - 92, 1080, x + 92, 1264], fill=c); d.arc([x - 48, 1140, x + 48, 1236], 200, 340, fill=(255, 255, 255), width=22)
    return im
def ui_live(t):
    """the call as it runs on speaker, then 通话结束. The red button sits under the thumb."""
    done = t >= ENDED; im = Image.new('RGB', (650, 1312), (24, 27, 34) if not done else (16, 17, 21)); d = ImageDraw.Draw(im)
    if done:
        d.text((325, 330), '通话结束', font=font('heavy', 132), fill=(255, 255, 255), anchor='mm'); d.text((325, 450), 'call ended', font=font('song', 62), fill=(200, 205, 214), anchor='mm');
        d.text((300, 640), '老板', font=font('heavy', 70), fill=(150, 156, 168), anchor='rm'); dot(d, 330, 642, 7, (150, 156, 168)); f = font('heavy', 66); d.text((362, 640), '0', font=f, fill=(150, 156, 168), anchor='lm'); dot(d, 418, 628, 5, (150, 156, 168)); dot(d, 418, 654, 5, (150, 156, 168)); d.text((434, 640), '05', font=f, fill=(150, 156, 168), anchor='lm')
    else: d.text((325, 300), '老板', font=font('heavy', 170), fill=(255, 255, 255), anchor='mm'); d.text((325, 430), 'The Boss', font=font('song', 62), fill=(190, 198, 210), anchor='mm'); d.text((325, 580), '通话中', font=font('heavy', 76), fill=(120, 215, 150), anchor='mm')
    k = 0.90 if t < HANG + 0.30 else 1.0; r = 118 * k; c = (120, 40, 36) if done else ((255, 90, 76) if t < HANG + 0.30 else (215, 60, 52)); d.ellipse([318 - r, 1010 - r, 318 + r, 1010 + r], fill=c)
    return im
def ui_mail(t):
    im = Image.new('RGB', (UW, UH), (240, 240, 244)); d = ImageDraw.Draw(im); ink = (30, 32, 40); red = (200, 40, 36)
    d.rectangle([0, 0, UW, 190], fill=(24, 24, 28)); f = font('heavy', 92); d.text((50, 98), 'GFC', font=font('hira', 104), fill=(222, 176, 70), anchor='lm'); dot(d, 312, 100, 10, (222, 176, 70)); d.text((352, 98), '通知', font=f, fill=(245, 240, 230), anchor='lm'); d.text((UW - 40, 104), 'notice', font=font('song', 50), fill=(170, 170, 178), anchor='rm')
    d.rounded_rectangle([40, 230, UW - 40, 1240], 36, fill=(255, 255, 255), outline=(212, 212, 220), width=3)
    if t >= MAILS[0]: d.text((84, 330), '陆野', font=font('heavy', 120), fill=ink, anchor='lm'); d.text((UW - 84, 340), 'Lu Ye', font=font('song', 56), fill=(120, 120, 130), anchor='rm')
    if t >= MAILS[1]: d.text((84, 480), '违反合同第9条', font=font('heavy', 96), fill=ink, anchor='lm'); d.text((84, 566), 'breach of contract, clause 9', font=font('song', 50), fill=(120, 120, 130), anchor='lm')
    if t >= MAILS[2]:
        k = back_out(clamp01((t - MAILS[2]) / 0.2)); d.text((UW / 2, 770), '解约', font=font('heavy', int(200 + 40 * k)), fill=red, anchor='mm'); d.text((UW / 2, 920), 'contract cancelled', font=font('song', 56), fill=(140, 70, 66), anchor='mm')
    if t >= MAILS[3]: d.text((UW / 2, 1050), '立即生效', font=font('heavy', 110), fill=ink, anchor='mm'); d.text((UW / 2, 1144), 'effective immediately', font=font('song', 50), fill=(120, 120, 130), anchor='mm')
    return im
TIPROWS = [('打赏', 'tips', '¥54,400', 0), ('平台', 'platform, half', '-¥27,200', 1), ('陆野', 'Lu Ye', '¥13,600', 0), ('我们', 'us', '¥13,600', 0), ('还债', 'the debt', '-¥13,600', 1), ('剩下', 'left', '¥0', 2)]
def tips_layer(t):
    """her phone lying across the picture: one row of the sum at a time.  54,400 − 27,200 = 27,200 = 13,600 + 13,600;  13,600 − 13,600 = 0."""
    S_ = 1; w, h = 1330, 800; im = Image.new('RGBA', (w + 60, h + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, w + 59, h + 59], 74, fill=(12, 12, 14, 255), outline=(70, 72, 80, 255), width=5); d.rounded_rectangle([30, 30, w + 30, h + 30], 46, fill=(250, 249, 246, 255))
    for i, (zh, en, amt, kind) in enumerate(TIPROWS):
        y = 30 + 70 + i * 132
        if i in (2, 4, 5): d.line([(80, y - 66), (w - 20, y - 66)], fill=(205, 200, 190, 255), width=6 if i == 5 else 3)
        if t < T11[i]: continue
        k = back_out(clamp01((t - T11[i]) / 0.2)); now = i == max(j for j in range(6) if t >= T11[j])
        if now: d.rounded_rectangle([56, y - 58, w + 4, y + 58], 22, fill=(255, 238, 196, 255))
        ink = (30, 32, 40, 255); col = (200, 44, 38, 255) if kind == 1 else ((205, 140, 20, 255) if kind == 2 else ink)
        d.text((84, y), zh, font=font('heavy', 92), fill=ink, anchor='lm'); d.text((300, y + 8), en, font=font('song', 54), fill=(120, 116, 110, 255), anchor='lm'); f_ = font('hira', int(96 * (0.86 + 0.14 * k))); neg = amt[0] == '-'; amt = amt.lstrip('-'); d.text((w - 30, y), amt, font=f_, fill=col, anchor='rm')
        if neg: xm = w - 30 - d.textlength(amt, font=f_) - 24; d.rectangle([xm - 44, y - 5, xm, y + 5], fill=col)     # the minus sign is drawn: the font has none
    return im
# ------------------------------------------------------------------ the wall, and screens mapped into drawings
def wall_text(src, key, items):
    """live-screen words laid on the drawing's own dark blank wall (source px), a little soft like the wall itself.  items: (x, y, size, kind, text)"""
    h, w = src.shape[:2]; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for x, y, s, kind, txt in items:
        f = font('heavy', s)
        if kind == 'live': dot(d, x + s * .35, y, s * .28, REDC); d.text((x + s * .95, y), txt, font=f, fill=(255, 255, 255, 255), anchor='lm')
        elif kind == 'view': dot(d, x, y, s * .12, (150, 230, 200, 255)); d.text((x + s * .5, y), txt, font=f, fill=(255, 255, 255, 255), anchor='lm')
        else: tw = d.textlength(txt, font=f); d.rounded_rectangle([x, y - s * .8, x + tw + s, y + s * .8], int(s * .45), fill=(58, 74, 84, 255)); d.text((x + s * .5, y), txt, font=f, fill=(240, 246, 244, 255), anchor='lm')
    a = np.array(im).astype(np.float32) / 255; free = (src.max(2) < .30).astype(np.float32)[..., None]; al = a[..., 3:4] * free
    al = cv2.GaussianBlur(al, (0, 0), .6)[..., None]; return src * (1 - al) + a[..., :3] * al
def green_fill(src, ui, quad):
    """a UI drawing into the flat green phone screen; the thumb in front of the glass stays in front."""
    u = np.array(ui).astype(np.float32) / 255; h, w = src.shape[:2]; M = cv2.getPerspectiveTransform(np.float32([[0, 0], [u.shape[1], 0], [u.shape[1], u.shape[0]], [0, u.shape[0]]]), np.float32(quad))
    k = max(1.0, u.shape[1] / (quad[1][0] - quad[0][0])); c = cv2.warpPerspective(cv2.GaussianBlur(u, (0, 0), 0.35 * k), M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    g = src[..., 1] - np.maximum(src[..., 0], src[..., 2]); a = np.clip((g - 0.08) / 0.42, 0, 1)[..., None]; s = src.copy(); s[..., 1] = np.minimum(s[..., 1], np.maximum(s[..., 0], s[..., 2]))
    return s * (1 - a) + c * a
LIVE = (('live', '直播中'), ('view', '在线 360万'))
W_PHONE = wall_text(IM['ly_phone'], 'ly_phone', [(112, 150, 52, 'live', '直播中'), (352, 150, 52, 'view', '在线 360万'), (112, 256, 46, 'c', '谁的电话？'), (112, 352, 46, 'c', '开免提！')])
def ring_waves(img, x, y, t, a=1.0):
    m = np.zeros((H, W), np.float32); j = 5 * ((fr(twos(t)) // 2) % 2)
    for k in (0, 1, 2):
        for c in (180, 0): cv2.ellipse(m, (int(x), int(y)), (170 + 44 * k + j, 210 + 44 * k + j), 0, c - 24, c + 24, 1.0, 9, cv2.LINE_AA)
    return over(over(img, np.array([0.10, 0.12, 0.14], np.float32), cv2.dilate(m, np.ones((7, 7), np.uint8)) * a), np.ones(3, np.float32), m * a)
# ------------------------------------------------------------------ shots
def _assist():
    s = IM['assist']; u = np.array(ui_call(0.1)).astype(np.float32) / 255; M = cv2.getPerspectiveTransform(np.float32([[0, 0], [UW, 0], [UW, UH], [0, UH]]), np.float32([(222, 168), (354, 168), (354, 434), (224, 434)]))
    c = cv2.warpPerspective(cv2.GaussianBlur(u, (0, 0), 2.4), M, (s.shape[1], s.shape[0]), flags=cv2.INTER_AREA); box = np.zeros(s.shape[:2], np.float32); box[164:438, 218:358] = 1; a = np.clip((s.min(2) - .80) / .12, 0, 1) * box
    n, lab = cv2.connectedComponents((a > .5).astype(np.uint8)); a = a * cv2.dilate((lab == lab[300, 288]).astype(np.uint8), np.ones((3, 3), np.uint8)); return s * (1 - a[..., None]) + c * a[..., None]
IM['assist'] = _assist()
def _hang():
    """the drawing's empty white backdrop becomes the dim room, out of focus."""
    s = IM['ins_hang']; w = (s.min(2) > .955).astype(np.uint8); n, lab = cv2.connectedComponents(w); keep = np.zeros_like(w)
    for i in range(1, n):
        if (lab == i).sum() > 200: keep |= (lab == i).astype(np.uint8)
    a = cv2.GaussianBlur(cv2.dilate(keep, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), .7)[..., None]; b = cv2.resize(cv2.GaussianBlur(IM['ly_assist'][:760, 200:1216], (0, 0), 24), (s.shape[1], s.shape[0])) * .9
    return s * (1 - a) + b * a
IM['ins_hang'] = _hang()
def ringing(t): return any(a <= t < a + 0.95 for a in RING)
def S_assist(t, t0):
    b = 4 * math.sin(2 * math.pi * 11 * twos(t)) if ringing(t) else 0; img, M = cam(IM['assist'], 'assist', t, (b, 0)); x, y = pt(M, 286, 300)
    if ringing(t): img = ring_waves(img, x, y, t)
    return rec(img)
def S_call(t, t0):
    b = 7 * math.sin(2 * math.pi * 11 * twos(t)) if ringing(t) else 0; bg = bgdrift(blurred('assist', (500, 400, 1.2), 18, 0.35), t); return phone_over(bg, ui_call(t), 960 + b, 24 + 4 * math.sin(t * 2.7), 690 * (1 + 0.03 * (t - t0)), 0.8 * math.sin(t * 1.5))
def S_lyph(t, t0): return rec(cam(W_PHONE, 'lyph', t)[0])
def S_lgrib(t, t0):
    o = MO0 <= t < MO0 + 0.30; return rec(cam(IM['logan_rib_o' if o else 'logan_rib'], 'lgrib', t)[0])
MO0 = LYHARD - 0.42                                                            # his mouth opens to object, and the picture leaves him
def S_lyhard(t, t0): return rec(cam(IM['ly_hard'], 'lyhard', t)[0])
HQ = [(341, -8), (669, -8), (669, 654), (341, 654)]; OQ = [(106, 186), (577, 186), (577, 417), (106, 417)]     # screen corners on the two inserts, source px
def S_hang(t, t0): return cam(green_fill(IM['ins_hang'], ui_live(t), HQ), 'hang', t, shake(t, t0, 12, 0.22, 3))[0]
def S_step(t, t0): return rec(cam(IM['ly_assist'], 'step', t)[0])
def wall_cam(t):
    n = sum(t >= HUNG + d for d in (0, 0.45, 0.9)); it = [(812, 490, 50, 'c', '挂了？？'), (812, 595, 50, 'c', '他挂了老板的电话！'), (1085, 490, 50, 'c', '打断了！！！')][:n]
    return wall_text(lids('ly_cam', t, '04'), 'ly_cam', it) if n else lids('ly_cam', t, '04')
def S_lycam(t, t0):
    img = cam(wall_cam(t), 'lycam', t, k=0.6)[0]
    if t >= TICK: img = comp(img, CARD_DD[1]); img = gold_tick(img, t)
    else: img = card_in(img, CARD_DD[0], t, CARD4, (960 + DDX, 255))
    return rec(img)
def gold_tick(img, t):
    """the tick lands: a flash of gold round it and a ring, on line 1 (to interrupt)."""
    u = (t - TICK) / 0.7
    if u > 1: return img
    m = np.zeros((H, W), np.float32); cv2.circle(m, (1256 + DDX, 294), int(30 + 90 * ease_out(u)), (1 - u) ** 1.3, 8, cv2.LINE_AA); s = 60 * math.sin(math.pi * min(1, u * 1.4)) if u < .71 else 0
    if s > 2: star(m, 1316 + DDX, 262, s, 0.0)
    return over(np.clip(img + cv2.GaussianBlur(m, (0, 0), 9)[..., None] * GOLDC * .5, 0, 1), np.array([0.96, 0.70, 0.16], np.float32), np.clip(m, 0, 1))
def S_mail(t, t0):
    k = back_out(clamp01((t - t0) / 0.22), 1.2); bg = bgdrift(blurred('ly_phone', (885, 440, 1.2), 18, 0.25), t); z = 1 + 0.022 * (t - t0)
    img = phone_over(bg, ui_mail(t), 700 + 8 * math.sin(t * 1.9), 20 + 5 * math.sin(t * 2.7) + (1 - k) * 500, 700 * z, 0.6 * math.sin(t * 1.5)); return card_in(img, CARD_JY, t, CARD5, (1550, 200))
def S_glass(t, t0): return rec(cam(IM['hands_glasses'], 'glass', t)[0])
def S_pov6(t, t0):
    img = cam(IM['ly_sit'], 'pov6', t)[0]
    if t < SHARP: s = 28 * (1 - ease_io((t - t0) / (SHARP - t0))) ** 1.2; img = cv2.GaussianBlur(img, (0, 0), s) if s > 0.4 else img
    img = pov(img, clamp01((t - t0 - 0.12) / 0.2)); return card_in(img, hud6(t), t, HUD6, (486, 300))
def S_lysit(t, t0): return rec(talk('ly_sit', 'lysit', t, '07')[0])
def S_siwat(t, t0): return rec_low(card_in(talk('si_water', 'siwat', t, '08')[0], CARD_MR, t, CARD8, (1495, 178)), t >= CARD8)
def rec_low(img, hide): return img if hide else rec(img)                       # the card takes the REC mark's corner
def S_lydawn(t, t0): return rec(talk('ly_dawn', 'lydawn', t, '09')[0])
def S_siwait(t, t0): return rec(cam(IM['si_talk'], 'siwait', t)[0])
def S_lyd2(t, t0): img = lids('ly_dawn', t, '09', '10'); return rec(cam(img, 'lyd2', t)[0])
def S_shake(t, t0):
    u = t - t0; q = (0, 9 * math.sin(2 * math.pi * 2.6 * u) * math.exp(-1.6 * u)); return card_in(pov(talk('pov_shake', 'shake', t, '10', q)[0]), HUD_18, t, HUD10, (1510, 270))
def S_sitip(t, t0): return rec(talk('si_talk', 'sitip', t, '11')[0])
def S_sitip2(t, t0): return rec(talk('si_talk', 'sitip2', t, '11')[0])
def tips_pic(t, t0, z0, z1, t1):
    bg = bgdrift(blurred('si_talk', (760, 560, 1.3), 20, 0.35), t); im = tips_layer(t); a = np.array(im).astype(np.float32) / 255; u = (t - t0) / (t1 - t0); z = lerp(z0, z1, u) * 0.94; x, y = 960 + 6 * math.sin(t * 1.9), 432 + 4 * math.sin(t * 2.5)
    sh_ = np.zeros((H, W), np.float32); w2, h2 = a.shape[1] * z / 2, a.shape[0] * z / 2; cv2.rectangle(sh_, (int(x - w2 + 20), int(y - h2 + 24)), (int(x + w2 + 14), int(y + h2 + 20)), 1.0, -1); bg = bg * (1 - cv2.GaussianBlur(sh_, (0, 0), 16)[..., None] * .5)
    return paste(bg, a[..., :3], a[..., 3:4], x, y, z)
def S_tips(t, t0): return tips_pic(t, t0, 0.96, 0.98, shot_end('tips'))
def S_tips2(t, t0): return tips_pic(t, t0, 0.98, 1.02, shot_end('tips2'))
def S_count(t, t0): return rec(talk('logan_count', 'count', t, '12')[0])
def S_sigrow(t, t0): return rec_low(card_in(talk('si_talk', 'sigrow', t, '13')[0], CARD_ZZ, t, CARD13, (1495, 200)), t >= CARD13)
def ui_rec(t):
    on = t < PRESS; im = Image.new('RGB', (1404, 684), (6, 7, 9)); d = ImageDraw.Draw(im)
    if on:
        im.paste(LIVEPIC, (0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([50, 44, 400, 164], 60, fill=(10, 10, 12)); dot(d, 118, 104, 30, REDC); d.text((172, 104), 'REC', font=font('heavy', 84), fill=(255, 255, 255), anchor='lm')
    return im
_w = view(IM['logan_wide'], 768, 440, 1.0)[0]; LIVEPIC = Image.fromarray((np.clip(_w, 0, 1) * 255).astype(np.uint8)).resize((1404, 790)).crop((0, 20, 1404, 704))     # what her phone has been filming all evening
def S_off(t, t0): return cam(green_fill(IM['ins_off'], ui_rec(t), OQ), 'off', t, shake(t, PRESS, 5, 0.12, 2) if t >= PRESS else (0, 0))[0]
def S_sipack(t, t0): return talk('si_pack', 'sipack', t, '14')[0]
def S_wipe(t, t0): return cam(IM['si_wipe'], 'wipe', t)[0]
def S_guard(t, t0):
    q = shake(t, t0, 20, 0.35, 5); return fl(talk('guard_a', 'guard', t, '15', q)[0], t, 0.55 * (1 - 0.5 * (t - t0)), 6, inner=(0.95, 0.95))
def S_guard2(t, t0): return card_in(talk('guard_b', 'guard2', t, '15', shake(t, t0, 12, 0.25, 7))[0], CARD_PF, t, CARD15, (960, 806))
def S_pov15(t, t0): return card_in(pov(cam(IM['si_back'], 'pov15', t)[0]), HUD_PF, t, HUD15, (1525, 285))
def S_sisoft(t, t0): return talk('si_soft', 'sisoft', t, '16')[0]
def S_wide17(t, t0): return talk('logan_wide', 'wide17', t, None)[0]
def S_grey(t, t0): return talk('logan_grey', 'grey', t, '17')[0]
def S_bai(t, t0): return talk('bai_face', 'bai', t, '18')[0]
def S_flat(t, t0): return cam(IM['logan_floor'], 'flat', t, shake(t, t0, 12, 0.3, 4), k=0.4)[0]
