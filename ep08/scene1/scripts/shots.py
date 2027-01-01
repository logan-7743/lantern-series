# Ep08 scene 1 shots.  Camera moves: (centre x, centre y, zoom) in source px at the start and the end of the shot.
C = {'open': ((768, 512, 1.0), (768, 520, 1.06)), 'buck': ((560, 325, 1.36), (560, 330, 1.42)), 'drip': ((768, 452, 1.0), (800, 440, 1.035)), 'rain': ((686, 418, 1.12), (735, 405, 1.19)),
     'phone': ((768, 470, 1.02), (775, 460, 1.09)), 'clip1': ((700, 470, 1.02), (690, 470, 1.07)), 'clip2': ((640, 340, 1.18), (630, 340, 1.24)), 'clip3': ((565, 480, 1.12), (560, 480, 1.18)), 'comm': ((768, 470, 1.0), (740, 470, 1.05)),
     'who': ((768, 470, 1.02), (760, 455, 1.10)), 'glas': ((768, 470, 1.02), (760, 455, 1.09)), 'rice': ((768, 512, 1.04), (768, 520, 1.12)), 'wide': ((800, 540, 1.0), (1090, 500, 1.36)), 'tabl': ((768, 440, 1.03), (775, 430, 1.09)),
     'door': ((1085, 530, 1.72), (1095, 535, 1.79)), 'post': ((650, 484, 1.15), (768, 455, 1.03)), 'walk': ((768, 500, 1.02), (505, 485, 1.66)), 'smile': ((768, 470, 1.02), (780, 455, 1.12))}
PH0, PH1, PHW = (205, 678), (790, 505), 186
DR_DRIP = [(484, 238, .95, .30), (1100, 410, 1.1, .62), (1062, 574, .9, .15)]; DR_RAIN = [(958, 690, 1.05, .2)]; DR_WHO = [(581, 604, 1.0, .25)]; DR_GLAS = [(713, 345, .9, .1), (671, 331, .8, .55)]
IM['open'] = IM['open'][::-1, ::-1].copy()                                          # drawn the right way up with her hair falling "up", then turned round (a rotation, not a mirror)
# ------------------------------------------------------------------ printing on the drawings (ui8): the 1986 poster, the marker on the door, the clip on her phone
POSTER = ui8.poster_paper()
IM['wide'] = ui8.on_paper(IM['wide'], POSTER, ((1135, 274), (1264, 270), (1265, 498), (1134, 497)))
IM['bai_wet'] = ui8.on_paper(IM['bai_wet'], POSTER, ((1243, 405), (1342, 404), (1342, 589), (1243, 590)))
IM['poster'] = ui8.on_paper(IM['poster'], POSTER, ((338, 100), (722, 94), (722, 776), (336, 780)))
IM['door_top'] = np.clip(IM['door_top'] ** .80 * 1.12, 0, 1)                         # the drawing came back dark: morning light, and the marker must be readable
_clean = IM['door_top'].copy()
IM['door_top'] = ui8.on_paper(IM['door_top'], ui8.door_marker(0, 40), ((120, 272), (640, 272), (640, 487), (120, 487)), stroke=True)
_in = np.zeros(_clean.shape[:2], bool); _in[279:480, 127:632] = True; IM['door_top'][~_in] = _clean[~_in]      # the layer's own edge printed as a hairline: keep only its inside
def _screen():
    """row 5: the clip, small, on the phone she holds out; only the blank grey pixels of the drawn screen are replaced, so her fingers stay in front."""
    s = IM['si_phone']; p = cv2.resize(IM['gh_low'][110:1010, 90:690], (600, 900)); p = p * .92; c = np.float32([1, 1, 1]); cv2.circle(p, (300, 450), 92, (.08, .08, .10), -1, cv2.LINE_AA); cv2.fillConvexPoly(p, np.int32([[268, 394], [268, 506], [362, 450]]), (1.0, .8, .35), cv2.LINE_AA)
    q = np.float32([(686, 256), (850, 250), (870, 580), (709, 590)]); M = cv2.getPerspectiveTransform(np.float32([[0, 0], [600, 0], [600, 900], [0, 900]]), q); w = cv2.warpPerspective(cv2.GaussianBlur(p, (0, 0), 1.2), M, (1536, 1024))
    box = np.zeros(s.shape[:2], np.uint8); cv2.fillConvexPoly(box, np.int32(q), 1); g = (np.abs(s - s[400:440, 760:800].mean((0, 1))).max(2) < .075) & (box > 0); g = cv2.morphologyEx(g.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); a = cv2.GaussianBlur(cv2.dilate(g, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), .7)[..., None]
    IM['si_phone'] = s * (1 - a) + w * a
_screen()
MOUTHS = {'si_smile': 'smile_big', 'bai_wet': 'rain_open', 'si_phone': 'phone_open', 'an_wet': 'who_open', 'si_glasses': 'glas_open', 'bai_table': 'tabl_open', 'poster': 'post_open'}
for _k, _b in MOUTHS.items(): IM[_k + '_o'] = patch_on(IM[_k], _b)
IM['bolt_o'] = IM['bolt']; IM['bolt'] = patch_on(IM['bolt'], 'bolt_shut')           # these two were drawn with the mouth open: the patch closes it
IM['open_o'] = IM['open']; IM['open'] = patch_on(IM['open'][::-1, ::-1].copy(), 'open_shut')[::-1, ::-1].copy()
def talk(k, t, *ids): return IM[k + '_o'] if any(flap(i, t) for i in ids) else IM[k]
def cam(src, name, t, sh=(0, 0), rot=0.0, e=None):
    a, b = C[name]; u = U(name, t) if e is None else e; return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), rot=rot, sh=sh)
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
SOFT = np.clip((np.sqrt(((_xx - 1120) / 1050) ** 2 + ((_yy - 540) / 800) ** 2) - 0.72) / 0.34, 0, 1)[..., None]
SOFT_C = np.clip((np.sqrt(((_xx - 960) / 1050) ** 2 + ((_yy - 560) / 640) ** 2) - 0.40) / 0.5, 0, 1)[..., None]
def soft_edges(img, m, s=9): return img * (1 - m) + cv2.GaussianBlur(img, (0, 0), s) * m       # he has no glasses on: sharp in the middle, soft at the edges
# ------------------------------------------------------------------ rows 1-5
def S_open(t, t0):
    op = t < 0.20 or flap('01', t); img, _ = cam(IM['open_o' if op else 'open'], 'open', t, sh=shake(t, L['01'] + 0.18, 13, 0.4, 3)); return soft_edges(img, SOFT)
def S_bolt(t, t0):
    k = ease_out((t - t0) / 0.20); u = U('bolt', t); y = 60 * (1 - k); s = shake(t, t0 + 0.05, 12, 0.35, 2)
    for th in (0.42, 0.62, 0.82, 1.02, 1.20): j = shake(t, t0 + th, 7, 0.12, int(th * 100)); s = (s[0] + j[0], s[1] + j[1])       # slapping himself: small jolts of the whole frame
    img, M = view(talk('bolt', t, '02'), 790, lerp(420, 385, u), 1.45 - 0.12 * (1 - k) + 0.12 * u, sh=(s[0], s[1] + y)); f = fr(twos(t)) // 2
    if t > L['02'] + 0.1 and f % 3 != 2:
        m = np.zeros((H, W), np.float32)
        for sx, sy, a in ((652, 470, 205), (640, 520, 178), (655, 572, 150), (942, 470, -25), (956, 520, 2), (944, 572, 30)):           # slap marks: they start on the edge of his hands
            x, y_ = pt(M, sx, sy); c, q = math.cos(math.radians(a)), math.sin(math.radians(a)); r = 14 + 6 * (f % 2); cv2.line(m, (int(x + c * r), int(y_ + q * r)), (int(x + c * (r + 44)), int(y_ + q * (r + 44))), 1.0, 9, cv2.LINE_AA)
        img = over(over(img, np.array([.12, .06, .04], np.float32), cv2.dilate(m, np.ones((7, 7), np.uint8))), np.array([1, .93, .7], np.float32), m)
    return img
def S_see(t, t0):
    u = ease_out((t - t0) / 0.42); return soft_edges(view(IM['set'], lerp(866, 898, u), lerp(548, 560, u), lerp(3.50, 3.85, u), sh=shake(t, t0, 10, .3, 4))[0], SOFT_C, 11)
def S_buck(t, t0): return cam(IM['bucket1'], 'buck', t, sh=shake(t, t0 + .04, 22, .6, 7))[0]
def wet(img, x, y, z):
    """a clear water drop like the drawn ones (the library's sweat drop is blue): pale body, thin warm-grey edge, one glint."""
    Z = 8; r = int(z * 3) + 3; x0, y0 = int(x) - r, int(y) - r
    if x0 < 0 or y0 < 0 or x0 + 2 * r > img.shape[1] or y0 + 2 * r > img.shape[0]: return img
    def m(k):
        a = np.zeros((2 * r * Z, 2 * r * Z), np.uint8); cx, cy = (x - x0) * Z, (y - y0) * Z; w = z * .5 * k * Z; cv2.circle(a, (int(cx), int(cy + z * .35 * Z)), int(w), 255, -1)
        cv2.fillPoly(a, [np.int32([(cx - w * .93, cy + z * .2 * Z), (cx, cy - z * (1.0 + (k - 1) * .6) * Z), (cx + w * .93, cy + z * .2 * Z)])], 255); return cv2.resize(a, (2 * r, 2 * r), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
    o, i = m(1.22), m(.86); q = img[y0:y0 + 2 * r, x0:x0 + 2 * r].astype(np.float32); hi = 1.0 if img.max() > 2 else 1 / 255
    q = q * (1 - o * .6) + np.float32([112, 118, 128]) * hi * o * .6; q = q * (1 - i * .8) + np.float32([240, 240, 238]) * hi * i * .8; img = img.copy(); img[y0:y0 + 2 * r, x0:x0 + 2 * r] = q.astype(img.dtype); return img
def drops(img, M, t, pts, n=1.0, s=8):
    """drips leaving measured points (source px): each falls about 150 source px, then the next one gathers."""
    for i, (x, y, per, ph) in enumerate(pts):
        u = ((t / per) + ph) % 1.0; v = max(0.0, (u - .45) / .55); g = min(1, u / .45); X, Y = pt(M, x, y + 210 * v * v); z = s * M[0, 0] * (.45 + .55 * g); img = wet(img, X, Y + z * .5, z)
    return img
def S_drip(t, t0):
    img, M = cam(IM['bucket2'], 'drip', t); return drops(img, M, t, DR_DRIP, s=5)
def S_rain(t, t0):
    img, M = cam(talk('bai_wet', t, '04'), 'rain', t); return drops(img, M, t, DR_RAIN, s=6)
CARD_HUO = ui8.card_layer(**ui8.CARDS['1.5'], x=70, y=90)
# ------------------------------------------------------------------ rows 5-7: the clip
def grab_ghost(k):
    """the gold prediction: line art and a faint fill of the kicking 陆野, only where the kick drawing differs from the guard drawing (method of ep07 scene 4)."""
    a, b = IM['pov_m'], IM[k]; d = cv2.GaussianBlur(np.abs(a - b).max(2), (0, 0), 3) > 0.07; d[:, 770:] = False
    m = cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
    g = (cv2.cvtColor(b, cv2.COLOR_RGB2GRAY) * 255).astype(np.uint8); fig = ((b.max(2) > 0.36) | (cv2.GaussianBlur(cv2.Laplacian(g, cv2.CV_32F), (0, 0), 1) > 40)).astype(np.uint8) * m; fig = cv2.morphologyEx(fig, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    hs = b.max(2) - b.min(2); fig[590:][(hs[590:] < .10)] = 0; fig = cv2.morphologyEx(fig, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    e = cv2.Canny(g, 50, 130).astype(np.float32) / 255 * cv2.dilate(fig, np.ones((7, 7), np.uint8)); e = cv2.dilate(e, np.ones((2, 2), np.uint8)); return np.clip(e + 0.16 * cv2.GaussianBlur(fig.astype(np.float32), (0, 0), 1), 0, 1)
GH = {k: grab_ghost(k) for k in ('gh_low', 'gh_high')}
def ghost_on(img, M, k, a, t):
    if a <= 0: return img
    g = cv2.warpAffine(GH[k], M, (W, H), flags=cv2.INTER_LINEAR); sh = np.clip(cv2.GaussianBlur((g > .05).astype(np.float32), (0, 0), 12), 0, 1); img = img * (1 - 0.5 * sh[..., None] * a)
    img = np.clip(img + (cv2.GaussianBlur(g, (0, 0), 8) * 0.55)[..., None] * GOLDC * a, 0, 1); return over(img, np.array([1.0, 0.80, 0.28], np.float32), np.clip(g * 1.2, 0, 1) * a * (0.9 + 0.1 * math.sin(twos(t) * 40)))
_CH = {}
def chrome(img, t):
    """the player round the clip: title and plays at the top left, clear of the high kick, a thin progress bar at the very top edge.  The number runs up and stops on 4100万."""
    n = int(round(4100 * ease_out((t - CLIP1) / 1.1))) if t < CLIP1 + 1.1 else 4100
    if n not in _CH:
        it = ['《灯的视角》', '.', '播放 ', (f'{n}万', (255, 205, 90, 255))]; full = ['《灯的视角》', '.', '播放 4100万']
        def dr(im, d):
            w = ui8.line_w(d, full, 47) + 52; x = 36; d.rounded_rectangle([x, 28, x + w, 106], 16, fill=(14, 15, 22, 232), outline=(255, 205, 90, 255), width=3); ui8.line(d, x + 26, 67, it, 47, (255, 255, 255, 255))
        if len(_CH) > 60: _CH.clear()
        _CH[n] = rgba_layer(dr)
    img = comp(img, _CH[n]); k = clamp01((t - CLIP1) / (WHO0 - CLIP1)); img = img.copy(); img[0:12] = np.float32([.16, .16, .2]); img[0:12, :int(W * k)] = np.float32([1.0, .8, .35]); return img
def kick(t, t0, tk, key, name):
    """guard -> gold ghost -> 0.3 s later 陆野 is exactly there."""
    real = t >= tk; img, M = cam(IM[key if real else 'pov_m'], name, t, sh=shake(t, tk, 20, .3, int(tk * 10)))
    if t >= tk - GAP: img = ghost_on(img, M, key, clamp01((t - tk + GAP) / .06) if not real else clamp01(1 - (t - tk - .10) / .14), t)
    if real and t - tk < 0.09: m, c = focus_lines(t, 80, (.55, .55), (1, .95, .8), .8, 9, cx=pt(M, 480, 420)[0], cy=pt(M, 480, 420)[1]); img = over(img, c, m)
    return chrome(img, t)
def S_phone(t, t0):
    src = talk('si_phone', t, '05'); img, M = cam(src, 'phone', t); return card_in(img, CARD_HUO, t, CARD5, (400, 250))
def S_clip1(t, t0): return kick(t, t0, KICK1, 'gh_low', 'clip1')
def S_clip2(t, t0): return kick(t, t0, KICK2, 'gh_high', 'clip2')
def S_clip3(t, t0): return kick(t, t0, KICK3, 'gh_low', 'clip3')
COMMENTS = ['每一脚它都提前知道？？', '这不是特效？？', '老外有点东西', '鹰哥！！！' if BILI else '硬哥！！！']
CL = [ui8.comments_layer(COMMENTS[i:i + 1], at=(90, 560 + 122 * i), s=68 if i < 3 else 86, step=1) for i in range(4)]
def S_comm(t, t0):
    img, _ = cam(IM['gh_high'], 'comm', t); img = chrome(img * 0.62, t)
    for i, a in enumerate(COMM):
        if t >= a: k = back_out(clamp01((t - a) / .2)); img = comp(img, CL[i], min(1, k * 1.6), dx=-240 * (1 - k), scale=1 + (.12 * math.exp(-(t - a) * 5) if i == 3 else 0), cx=300, cy=560 + 122 * i)
    return img
# ------------------------------------------------------------------ rows 8-12
def S_who(t, t0): img, M = cam(talk('an_wet', t, '08'), 'who', t); return drops(img, M, t, DR_WHO, s=8)
def S_glas(t, t0): img, M = cam(talk('si_glasses', t, '09'), 'glas', t); return drops(img, M, t, DR_GLAS, s=6)
def S_rice(t, t0): k = ease_out((t - t0) / .3); return cam(IM['rice'], 'rice', t, sh=(0, -14 * math.exp(-(t - t0) * 9) * math.cos((t - t0) * 34)))[0]
def S_wide(t, t0): return cam(IM['wide'], 'wide', t, e=ease_io((t - t0 - .35) / 2.4))[0]
def S_tabl(t, t0): return cam(talk('bai_table', t, '11'), 'tabl', t)[0]
def S_door(t, t0): return cam(IM['door_top'], 'door', t, sh=shake(t, t0, 8, .25, 6))[0]
def S_post(t, t0): return cam(talk('poster', t, '12'), 'post', t, e=.9 * ease_io((t - t0 - .55) / 1.5) + .1 * clamp01((t - t0) / (WALK0 - POST0)))[0]
# ------------------------------------------------------------------ row 13: her phone walks across the door (a rigid, opaque code-drawn phone in the space of the door)
def _phone_sprite():
    p = ui8.missed_layer(); s = 0.5; p = cv2.resize(p, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); h, w = p.shape[:2]; b = 26; im = Image.new('RGBA', (w + 2 * b, h + 2 * b), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w + 2 * b - 1, h + 2 * b - 1], 74, fill=(22, 23, 28, 255), outline=(112, 116, 128, 255), width=6); m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 50, fill=255); im.paste(Image.fromarray((p * 255).astype(np.uint8)), (b, b), m); return np.array(im).astype(np.float32) / 255
PH = _phone_sprite()
def phone_on(src, x, y, rot, wpx):
    """src = the door drawing; the phone lies flat on it, seen from straight above, with a hard edge and a small contact shadow away from the sun."""
    ph, pw = PH.shape[:2]; k = wpx / pw; M = cv2.getRotationMatrix2D((pw / 2, ph / 2), rot, k); M[0, 2] += x - pw / 2; M[1, 2] += y - ph / 2; h, w = src.shape[:2]
    lay = cv2.warpAffine(cv2.GaussianBlur(np.dstack([PH[..., :3] * PH[..., 3:], PH[..., 3]]), (0, 0), .38 / k), M, (w, h), flags=cv2.INTER_LINEAR); a = lay[..., 3:4]
    sd = cv2.GaussianBlur(np.roll(np.roll(a[..., 0], 5, 0), 9, 1), (0, 0), 4)[..., None] * .6; return src * (1 - sd) * (1 - a) + lay[..., :3]
Z2 = 2
DOOR2 = cv2.resize(IM['door_top'], None, fx=Z2, fy=Z2, interpolation=cv2.INTER_CUBIC).clip(0, 1)
def walk_at(t):
    """where the phone is: it moves only while it buzzes."""
    k = 0.0
    for b in BUZZ: k += clamp01((t - b) / .45) / 3
    on = any(b <= t < b + .45 for b in BUZZ); f = fr(t); return lerp(PH0[0], PH1[0], k), lerp(PH0[1], PH1[1], k), lerp(-16, 5, k) + (1.6 if f % 2 else -1.6) * on, on
def S_walk(t, t0):
    x, y, r, on = walk_at(t); src = phone_on(DOOR2, x * Z2, y * Z2, r, PHW * Z2); a, b = C['walk']; u = ease_io((t - t0 - .3) / 2.0); return view(src, lerp(a[0], b[0], u) * Z2, lerp(a[1], b[1], u) * Z2, lerp(a[2], b[2], u) + .03 * (t - t0), sh=(3 * on * (1 if fr(t) % 2 else -1), 0))[0]
def _title(im, d):
    f = font('heavy', 190); k = dict(font=f, fill=(255, 205, 90, 255), anchor='lm', stroke_width=16, stroke_fill=(24, 12, 8, 255)); a, b = '第8集', '《天台》'; wa, wb = d.textlength(a, font=f), d.textlength(b, font=f); x = (W - (wa + 104 + wb - 150)) / 2
    d.text((x, TY), a, **k)
    for y in (TY - 42, TY + 46): dot(d, x + wa + 42, y, 32, (24, 12, 8, 255)); dot(d, x + wa + 42, y, 17, (255, 205, 90, 255))
    d.text((x + wa + 104 - 58, TY), b, **k); d.text((W / 2, TY + 152), 'Episode 8: "The Rooftop"', font=font('heavy', 54), fill=(255, 250, 240, 255), anchor='mm', stroke_width=8, stroke_fill=(24, 12, 8, 255))
TY = 800; TITLE = rgba_layer(_title)
SMILE_ON = SMILE0 + 0.55
def smile(t): k = 'si_smile_o' if t >= SMILE_ON else 'si_smile'; u = clamp01((t - SMILE0) / (T_END - SMILE0)); a, b = C['smile']; return view(IM[k], lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u))[0]
def S_smile(t, t0): return smile(t)
def S_title(t, t0):
    k = ease_out((t - t0) / 0.16); j = shake(t, t0 + 0.12, 9, 0.3, 8); g = np.clip((np.arange(H) - 560) / 220.0, 0, 1)[:, None, None].astype(np.float32); return comp(smile(t) * (1 - 0.5 * k * g), TITLE, min(1, k * 1.6), dx=j[0], dy=j[1], scale=1.5 - 0.5 * k + 0.010 * (t - t0), cx=W / 2, cy=TY)
