# ------------------------------------------------------------------ measured on the drawings (source px)
C = {}      # camera moves: (centre x, centre y, zoom) at the start and the end of the shot: filled in below
Q = {}      # quads of blank papers, frames and screens: top left, top right, bottom right, bottom left
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "measured.py")).read())
for _k, _p in OPENS.items(): IM[_k + '_o'] = patch_on(IM[_k], _p) if _k in IM else None
IM['wave_s'] = patch_on(IM['logan_wave'], 'wave_shut')                                               # 丝雨's eyes shut
def hold(t):
    """a camera held by hand on a still roof: a slow drift, nothing else moves."""
    return 0.10 * math.sin(2 * math.pi * t / 7.3), (3.2 * math.sin(2 * math.pi * t / 5.1), 2.4 * math.sin(2 * math.pi * t / 3.7 + 0.6))
def cam(src, name, u, t, sh=(0, 0)):
    a, b = C[name]; r, s = hold(t); return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), rot=r, sh=(s[0] + sh[0], s[1] + sh[1]))
def shot(name, key, t, *ids, u=None): return cam(lids(key, t, *ids), name, U(name, t) if u is None else u, t)
def sq(M, quad): return tuple(pt(M, *p) for p in quad)
def printed(img, M, pic, quad, **k): return np.clip(X.on_paper(img, pic, sq(M, quad), **k), 0, 1)        # printed at output size, so it stays sharp under the camera; the drawing's own light stays on it
def through(img, M, done, ms):
    """keep the print only where the mask (source px) says the paper is not hidden by something in front."""
    a = cv2.warpAffine(ms, M, (W, H), flags=cv2.INTER_LINEAR)[..., None]; return img * (1 - a) + done * a
def poly_mask(shape, poly): m = np.zeros(shape[:2], np.float32); cv2.fillPoly(m, [np.int32(poly)], 1.0, cv2.LINE_AA); return m
def _framemask():
    s = IM['street']; m = poly_mask(s.shape, Q['frame']); med = np.median(s[345:480, 460:630].reshape(-1, 3), 0); k = (np.abs(s - med).max(2) < 0.075).astype(np.uint8); k = cv2.morphologyEx(cv2.morphologyEx(k, cv2.MORPH_CLOSE, np.ones((3, 3))), cv2.MORPH_OPEN, np.ones((5, 5)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(k * (m > .5).astype(np.uint8)); return cv2.GaussianBlur((lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.float32), (0, 0), 0.8)
FRAMEM = _framemask()
IM['logan_yes'] = patch_on(IM['logan_yes'], 'yes_bits'); IM['logan_yes_o'] = patch_on(IM['logan_yes'], 'yes_open')      # the broken dummies behind him
def banner(img, M):
    """BILI: a retirement banner hangs over the flowers and the candles."""
    d = Image.new('RGB', (1500, 210), (196, 34, 38)); g = ImageDraw.Draw(d); g.rectangle([10, 10, 1489, 199], outline=(255, 214, 110), width=6); g.text((750, 102), '热烈欢送白师父光荣退休', font=font('heavy', 118), fill=(255, 224, 130), anchor='mm')
    q = np.float32(sq(M, ((128, 556), (850, 560), (850, 657), (128, 653)))); P_ = cv2.getPerspectiveTransform(np.float32([[0, 0], [1500, 0], [1500, 210], [0, 210]]), q); a = cv2.warpPerspective(np.ones((210, 1500), np.float32), P_, (W, H))[..., None]
    return img * (1 - a) + cv2.warpPerspective(np.array(d).astype(np.float32) / 255, P_, (W, H)) * 0.86 * a
def screen_in(img, M, ui, quad, a=1.0):
    """a phone screen: it shines, so it is laid on, not multiplied.  Corners rounded."""
    h, w = ui.shape[:2]; q = np.float32(sq(M, quad)); P_ = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), q); k = w / max(1, math.dist(q[0], q[1])); m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], int(w * 0.07), fill=255)
    lay = cv2.warpPerspective(cv2.GaussianBlur(ui, (0, 0), max(.01, k * .38)), P_, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); al = cv2.warpPerspective(np.array(m).astype(np.float32) / 255, P_, (W, H))[..., None] * a
    return img * (1 - al) + lay * al
def grade(img, m, lift=(0, 0, 0)): return np.clip(img * np.array(m, np.float32) + np.array(lift, np.float32), 0, 1)
def flicker(img, t, k=0.05):
    """candle flames: only the bright warm pixels breathe a little."""
    w = np.clip((img[..., 0] - 0.80) / 0.15, 0, 1) * np.clip((img[..., 0] - img[..., 2] - 0.25) / 0.2, 0, 1); w = cv2.GaussianBlur(w, (0, 0), 9)[..., None]
    return np.clip(img * (1 + w * k * (math.sin(twos(t) * 17) + 0.6 * math.sin(twos(t) * 29 + 1))), 0, 1)
CARD_ZH = X.card_layer(**X.CARDS['9.1'], **CARDXY['9.1']) if not BILI else X.card_layer([('退休', 'tuìxiū', 'to retire', None)], **CARDXY['9.1'])
CARD_PL = X.card_layer(**X.CARDS['9.16'], **CARDXY['9.16'])
GREYP = (lambda g: np.dstack([g * 0.97, g * 0.97, g]))(IM['photo'][225:975, 130:880].mean(2) * 0.92 + 0.03)              # the bad photo, black and white
_po = X.poster_paper()
# ------------------------------------------------------------------ the news on 丝雨's phone, and her video
def mk_obit():
    w, h = UW, 1500; im = Image.new('RGB', (w, h), (244, 244, 242)); d = ImageDraw.Draw(im); d.rectangle([0, 0, w, 150], fill=(34, 34, 38)); d.text((w / 2, 78), '白师父退休了' if BILI else '白师父，一路走好', font=font('heavy', 84), fill=(245, 245, 240), anchor='mm')
    p = Image.fromarray((np.clip(GREYP, 0, 1) * 255).astype(np.uint8)).resize((660, 660), Image.LANCZOS); d.rectangle([92, 196, 808, 912], fill=(196, 40, 40) if BILI else (24, 24, 26)); im.paste(p, (120, 224))
    if not BILI:
        d.rectangle([0, 930, w, 1040], fill=(34, 34, 38))
        for i in range(9): X._candle(d, 130 + i * 80, 990, 74)
    return im
OBIT = mk_obit()
def mk_video(k):
    """the vertical video as her app shows it."""
    v = IM['youtiao']; h, w = v.shape[:2]; vh = int(w * 1500 / 900); y0 = max(0, min(h - vh, VY)); v = cv2.resize(v[y0:y0 + vh] if vh <= h else v, (UW, 1500), interpolation=cv2.INTER_CUBIC)
    im = Image.fromarray((np.clip(v, 0, 1) * 255).astype(np.uint8)); d = ImageDraw.Draw(im, 'RGBA'); d.rectangle([0, 0, UW, 150], fill=(0, 0, 0, 120)); d.text((40, 78), '他活着。', font=font('heavy', 92), fill=(255, 255, 255), anchor='lm')
    d.ellipse([UW - 130, 38, UW - 50, 118], outline=(255, 255, 255), width=6); d.polygon([(UW - 100, 58), (UW - 100, 98), (UW - 68, 78)], fill=(255, 255, 255)); return im
VIDEO = mk_video(0)
def mk_comment():
    """the top comment, with its likes."""
    def dr(im, d):
        x, y, w, h = 800, 300, 1040, 350; d.rounded_rectangle([x + 8, y + 10, x + w + 8, y + h + 10], 34, fill=(0, 0, 0, 90)); d.rounded_rectangle([x, y, x + w, y + h], 34, fill=(255, 255, 255, 250))
        d.ellipse([x + 40, y + 44, x + 130, y + 134], fill=(150, 160, 178, 255)); d.ellipse([x + 70, y + 60, x + 100, y + 90], fill=(238, 240, 244, 255)); d.pieslice([x + 56, y + 94, x + 114, y + 152], 180, 360, fill=(238, 240, 244, 255)); d.rounded_rectangle([x + 160, y + 54, x + 330, y + 118], 14, fill=(226, 62, 60, 255)); d.text((x + 245, y + 86), '热评', font=font('heavy', 44), fill=(255, 255, 255, 255), anchor='mm')
        d.text((x + 160, y + 206), 'AI做的吧。', font=font('heavy', 122), fill=(30, 30, 36, 255), anchor='lm')
        hx, hy = x + w - 262, y + 88; d.polygon([tuple(p) for p in heart_poly(hx, hy, 34).tolist()], fill=(226, 62, 60, 255)); d.text((hx + 52, hy), '80万', font=font('heavy', 64), fill=(226, 62, 60, 255), anchor='lm')
        d.text((x + 160, y + 306), "That's AI.     800,000 likes", font=font('song', 38), fill=(120, 120, 128, 255), anchor='lm')
    return rgba_layer(dr)
CMTL = mk_comment()
# ------------------------------------------------------------------ the sign and the street
def mk_sign():
    im = Image.new('RGB', (900, 420), (255, 255, 255)); d = ImageDraw.Draw(im); d.text((450, 205), '十块一根', font=font('heavy', 196), fill=(20, 20, 24), anchor='mm'); return np.array(im.rotate(1.2, resample=Image.BICUBIC, fillcolor=(255, 255, 255))).astype(np.float32) / 255
SIGN = mk_sign()
def framed(img, M, quad):
    f = cv2.resize(GREYP, (800, 800)); w = math.dist(quad[0], quad[1]); h = math.dist(quad[0], quad[3]); a = w / h; f = f[:, int(400 - 400 * a):int(400 + 400 * a)] if a < 1 else f[int(400 - 400 / a):int(400 + 400 / a)]
    return printed(img, M, f, quad)
# ------------------------------------------------------------------ the airliner: one opaque cut-out, moved rigidly
def mk_plane():
    p = IM['plane']; g = p[..., 1] - np.maximum(p[..., 0], p[..., 2]); a = (g < 0.16).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(a); a = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8) if n > 1 else a
    a = cv2.erode(a, np.ones((3, 3), np.uint8)); ys, xs = np.where(a > 0); x0, x1, y0, y1 = xs.min() - 6, xs.max() + 7, ys.min() - 6, ys.max() + 7; x0 = max(0, x0); y0 = max(0, y0); c = p[y0:y1, x0:x1].copy(); c[..., 1] = np.minimum(c[..., 1], np.maximum(c[..., 0], c[..., 2]) + 0.02); return c, a[y0:y1, x0:x1].astype(np.float32)
PLR, PLA = mk_plane()
def plane_at(img, cx, cy, wpx, rot, tint=(1, 1, 1), haze=0.0, hz=(1, 0.7, 0.45)):
    k = wpx / PLR.shape[1]; Mx = cv2.getRotationMatrix2D((PLR.shape[1] / 2, PLR.shape[0] / 2), rot, k); Mx[0, 2] += cx - PLR.shape[1] / 2; Mx[1, 2] += cy - PLR.shape[0] / 2; s = max(0.01, 0.42 / k) if k < 1 else 0.01
    al = PLA[..., None]; pm = cv2.GaussianBlur(PLR * al, (0, 0), s); pa = cv2.GaussianBlur(PLA, (0, 0), max(s, 0.7)); r = cv2.warpAffine(pm, Mx, (W, H), flags=cv2.INTER_LINEAR); a = cv2.warpAffine(pa, Mx, (W, H), flags=cv2.INTER_LINEAR)[..., None]
    r = r * np.array(tint, np.float32); r = r * (1 - haze) + a * np.array(hz, np.float32) * haze; return img * (1 - a) + r
# ------------------------------------------------------------------ his phone
TW = lambda d, s, f: d.textlength(s, font=f)
def wave_(d, cx, y, t, talk):
    r = np.random.default_rng(int(twos(t) * 24))
    for i in range(21): hh = (10 + 70 * r.uniform() * math.sin(math.pi * (i + 0.5) / 21)) if talk else 6; d.rounded_rectangle([cx - 250 + i * 24, y - hh, cx - 250 + i * 24 + 12, y + hh], 6, fill=(255, 205, 90))
def ui_call(t, state):
    """state: ring = 来电 · 老板, talk = 通话中, over = 通话结束 (same screen as ep05 to ep07)."""
    im = Image.new('RGB', (UW, 1240), (16, 18, 24)); d = ImageDraw.Draw(im); cx = UW / 2; f = font('heavy', 76); g = (190, 196, 210)
    d.ellipse([cx - 120, 150, cx + 120, 390], fill=(52, 56, 68)); d.ellipse([cx - 44, 196, cx + 44, 284], fill=(110, 116, 132)); d.pieslice([cx - 86, 290, cx + 86, 460], 180, 360, fill=(110, 116, 132)); d.text((cx, 490), '老板', font=font('heavy', 130), fill=(245, 245, 250), anchor='mm')
    def hook(x, y, col, down):
        d.ellipse([x - 84, y - 84, x + 84, y + 84], fill=col); d.arc([x - 48, y - (22 if down else 60), x + 48, y + (74 if down else 36)], 200 if down else 20, 340 if down else 160, fill=(255, 255, 255), width=22)
    if state == 'ring': d.text((cx, 640), '来电', font=f, fill=(120, 220, 140), anchor='mm'); d.text((cx, 714), 'incoming call: the boss', font=font('song', 44), fill=g, anchor='mm'); hook(cx - 210, 960, (228, 60, 56), True); hook(cx + 210, 960, (62, 190, 96), False)
    elif state == 'over': d.text((cx, 650), '通话结束', font=f, fill=(235, 90, 80), anchor='mm'); d.text((cx, 724), 'call ended', font=font('song', 44), fill=g, anchor='mm'); hook(cx, 960, (90, 92, 100), True)
    else: d.text((cx - 100, 640), '通话中', font=font('heavy', 60), fill=(120, 220, 140), anchor='mm'); d.text((cx + 20, 641), f'00:{1 + int(max(0, t - CALL0)):02d}', font=font('hira', 56), fill=g, anchor='lm'); wave_(d, cx, 790, t, any(flap('13', t - k) for k in (0, 0.09, 0.17))); hook(cx, 960, (228, 60, 56), True)
    return im
def fit_ui(ui):
    """the same width as the drawn screen, its bottom filled with the screen's own last row."""
    ui = np.array(ui).astype(np.float32) / 255 if not isinstance(ui, np.ndarray) else ui; q = Q['phone']; r = math.dist(q[0], q[3]) / math.dist(q[0], q[1]); h = int(ui.shape[1] * r)
    return ui[:h] if ui.shape[0] >= h else np.vstack([ui, np.repeat(ui[-1:], h - ui.shape[0], 0)])
_MS = {}
def msg_ui(row, n):
    if (row, n) not in _MS:
        nm, b = X.MSG[row]
        if row == '9.11': b = [[['【签证代办】', '安先生', ':']]] + b[1:]                                   # the script's sender tag and colon
        _MS[(row, n)] = fit_ui(X.phone(nm, b[:n], size=(1000, 2200)))
    return _MS[(row, n)]
def hand(name, t, ui, st=None, rise=1.0, jit=0.0):
    j = jit * math.sin(t * 150); img, M = cam(IM['phone_hand'], name, U(name, t), t, (j, 0)); img = printed(img, M, _po, Q['hand_poster']); img = screen_in(img, M, ui, Q['phone'])
    img = pov(img, st if st is not None else X.status_layer(99, 10)); return img
def pov(img, st): return glow_layer(comp(img * (1 - LENSV), POVLAY), st, 1.0, 0.5)
# ------------------------------------------------------------------ shots
def S_bai(t, t0): return card_in(shot('bai', 'bai_phone', t, '01')[0], CARD_ZH, t, CARD1, CARDC['9.1'])
def S_obit(t, t0):
    k = back_out(clamp01((t - t0) / 0.20), 1.2); r, s = hold(t); bg = blurred('bai_phone', (500, 420, 1.6), 16, 0.28); bg = view(bg, W / 2 + 16 * math.sin(t * 0.8), H / 2, 1.06, rot=r)[0]
    ui = OBIT.crop((0, 0, UW, 1040)); return comp(phone_over(bg, ui, 1300 + s[0], 24 + s[1] + (1 - k) * 380, 660 * (1 + 0.016 * (t - t0)), 1.2 + r * 2), CARD_ZH)
def S_go(t, t0):
    img, M = shot('go', 'bai_go', t, '02'); return printed(img, M, _po, Q['poster']) if Q.get('poster') else img
def S_wave(t, t0):
    src = IM['wave_s'] if t >= SHUT else lids('logan_wave', t, '03'); return cam(src, 'wave', U('wave', t), t)[0]
def S_street(t, t0):
    img, M = shot('street', 'street', t); img = through(img, M, framed(img, M, Q['frame']), FRAMEM); img = banner(img, M) if BILI else img; img = printed(img, M, SIGN, Q['sign'], stroke=True) if Q.get('sign') else img; return flicker(img, t)
def S_candle(t, t0):
    img, M = shot('candle', 'candle', t, u=ease_io((t - t0 - 1.15) / 1.2)); return flicker(printed(img, M, SIGN, Q['sign2'], stroke=True), t)
def S_post(t, t0): return shot('post', 'siyu_post', t, '05')[0]
def S_vid(t, t0):
    k = back_out(clamp01((t - t0) / 0.20), 1.2); r, s = hold(t); bg = blurred('siyu_post', (900, 420, 1.8), 16, 0.28); bg = view(bg, W / 2 + 16 * math.sin(t * 0.8), H / 2, 1.06, rot=r)[0]
    v = VIDEO.crop((0, 0, UW, 1290)); img = phone_over(bg, v, 450 + s[0], 24 + s[1] + (1 - k) * 380, 590 * (1 + 0.012 * (t - t0)), -1.0 + r * 2); return card_in(img, CMTL, t, CMT, (1320, 465))
def S_post2(t, t0): return shot('post2', 'siyu_post', t, '06')[0]
def S_door(t, t0):
    img, M = shot('door', 'door_top', t); img = printed(img, M, X.door_marker(99, 38), Q['door'], stroke=True); return printed(img, M, X.contract_paper('lei'), Q['door_paper']) if Q.get('door_paper') else img
def mk_note():
    """瘦哥's pencil on the drawn paper: only the strokes are printed, the paper itself is the drawing's."""
    n = X.pencil_note(); p = np.clip(n / np.median(n, (0, 1)), 0, 1); p = np.where(p > 0.90, 1, p).astype(np.float32); w = np.ones((1085, 1000, 3), np.float32); w[250:870] = p; return w
NOTE_P = mk_note()
def S_note(t, t0):
    u = ease_io((t - t0 - 0.35) / 1.0); img, M = shot('note', 'note', t, u=u + 0.03 * U('note', t)); return printed(img, M, NOTE_P, Q['note'], stroke=True)
def S_plook(t, t0): return shot('plook', 'logan_plane', t, '08')[0]
def S_sky(t, t0):
    img = shot('sky', 'sky', t)[0]; u = (t - t0) / (shot_end('sky') - t0); return plane_at(img, lerp(-760, 2560, u), lerp(610, 250, u), lerp(1500, 1240, u), 6.0)
def S_pair(t, t0):
    img, M = shot('pair', 'pair', t) if t < PAIRCUT else cam(IM['pair'], 'pair2', (t - PAIRCUT) / (shot_end('pair') - PAIRCUT), t); img = printed(img, M, _po, Q['pair_poster']); u = (t - t0) / (shot_end('pair') - t0); a, b = PAIRP; x = lerp(a[0], b[0], ease_out(u) * 0.35 + u * 0.65); y = lerp(a[1], b[1], u); return plane_at(img, *pt(M, x, y), lerp(a[2], b[2], u), 5.0, haze=0.10 + 0.22 * u)
_HM = poly_mask((1024, 1536), HAPPYWALL)
def S_happy(t, t0):
    img, M = shot('happy', 'logan_happy', t, '10') if t < HAPPYCUT else cam(lids('logan_happy', t, '10'), 'happy2', (t - HAPPYCUT) / (shot_end('happy') - HAPPYCUT), t); return through(img, M, printed(img, M, _po, Q['happy_poster']), _HM)
def S_msg(t, t0):
    n = sum(t >= b for b in BUB); return hand('msg', t, msg_ui('9.11', n), X.status_layer(99, 38), jit=2.2 if t < t0 + 0.4 else 0)
def S_read(t, t0): return shot('read', 'logan_read', t)[0]
_ST = {}
def S_msg2(t, t0):
    k = 0 if t < FLIP else 1; lit = 1.0 if FLIP <= t < FLIP + 0.9 and int((t - FLIP) / 0.15) % 2 == 0 else 0.0; key = (k, lit)
    if key not in _ST: _ST[key] = X.status_layer(99, 38) if k == 0 else X.status_layer(99, 10, visa_from=38, lit=lit)
    return hand('msg2', t, msg_ui('9.11', 4 if t >= BUB4 else 3), _ST[key], jit=2.2 if FLIP <= t < FLIP + 0.2 else 0)
def S_si(t, t0):
    img, M = shot('si', 'siyu_lock', t, '12'); return printed(img, M, _po, Q['lock_poster'])
_LEI = X.contract_paper('lei')
def S_lei(t, t0):
    u = ease_io((t - t0) / 1.1); r, s = hold(t); z = 1.10 + 0.10 * u + 0.012 * (t - t0); x0 = W / 2 - 500 * z + s[0]; y0 = lerp(-330, -560, u) + s[1]; q = np.float32([[z, 0, x0], [0, z, y0]])
    bg = blurred('siyu_lock', (900, 420, 1.6), 18, 0.35); bg = view(bg, W / 2, H / 2, 1.06, rot=r)[0]; p = cv2.warpAffine(_LEI, q, (W, H), flags=cv2.INTER_LINEAR); a = cv2.warpAffine(np.ones(_LEI.shape[:2], np.float32), q, (W, H)); sh = cv2.GaussianBlur(np.roll(np.roll(a, 14, 0), 10, 1), (0, 0), 12)[..., None] * 0.5
    return bg * (1 - sh) * (1 - a[..., None]) + p * np.array([0.93, 0.92, 0.96], np.float32) * a[..., None]
def S_ring(t, t0): return hand('ring', t, fit_ui(ui_call(t, 'ring')), jit=2.6 if (t - t0) % 0.62 < 0.40 else 0)
def S_call(t, t0): return hand('call', t, fit_ui(ui_call(t, 'talk')))
def S_lis(t, t0): return shot('lis', 'logan_read', t)[0]
def _dusk():
    """the empty hut after sundown: the day picture and the night picture of the set are the same drawing pixel for pixel; this is the light between them."""
    d, n = IM['set'], _nt; return np.clip(d * np.array([0.40, 0.36, 0.46], np.float32) + n * np.array([0.62, 0.62, 0.70], np.float32), 0, 1)
DUSKSET = X.on_paper(_dusk(), _po, X.POSTER_QUAD)
def S_hut(t, t0):
    img, M = cam(DUSKSET, 'hut', U('hut', t), t); return printed_sharp(img, M)
def printed_sharp(img, M): return img
def S_call2(t, t0): return hand('call2', t, fit_ui(ui_call(t, 'talk')))
def S_empty(t, t0): return grade(shot('empty', 'sky', t)[0], (0.74, 0.66, 0.86), (0.0, 0.0, 0.02))
def S_tl(t, t0):
    n = sum(t >= b for b in BT); under = msg_ui('9.11', 4)
    if t < BT[0]: return hand('tl', t, fit_ui(ui_call(t, 'over')) if t < t0 + 0.02 else under)
    k = back_out(clamp01((t - BT[0]) / 0.22), 1.1); top = msg_ui('9.14', n); h = top.shape[0]; ui = under * 0.55; o = int(max(0, (1 - k)) * h); ui[o:] = top[:h - o]; return hand('tl', t, ui, jit=2.2 if t < BT[0] + 0.3 else 0)
def S_ask(t, t0): return shot('ask', 'logan_read', t, '15')[0]
def S_bdoor(t, t0):
    img, M = shot('bdoor', 'bai_door', t, '16'); return card_in(flicker(printed(img, M, _po, Q['bdoor_poster']), t, 0.03), CARD_PL, t, CARD16, CARDC['9.16'])
def S_yes(t, t0):
    img, M = shot('yes', 'logan_yes', t, '17'); img = printed(img, M, _po, Q['yes_poster']); return sparkle_glint(img, *pt(M, *GLINT), t, SPARK, 90)
# ------------------------------------------------------------------ end card: the words of all nine scenes, in order, two pages
BLACK = np.zeros((H, W, 3), np.float32)
TITLE = shadowed([('未完待续……', 'kai', 110, (W / 2, H * 0.4), CREAM), ('第9集：《陪练》', 'heavy', 84, (W / 2, H * 0.58), (255, 205, 90, 255)), ('To be continued…  Episode 9: "The Sparring Partner"', 'song', 40, (W / 2, H * 0.69), (225, 225, 230, 255))])
ALLW = """火 huǒ fire; (online) to blow up|手机 shǒujī mobile phone|录 lù to record|发 fā to post, to send|进水 jìn shuǐ to get water inside|门 mén door|租 zū to rent|收 shōu to take in, collect
会员 huìyuán member|重新 chóngxīn all over again|后天 hòutiān the day after tomorrow|红 hóng red; famous|代言 dàiyán to endorse|太阳 tàiyáng the sun|防晒 fángshài sun protection|涂 tú to smear on
真 zhēn real|道具 dàojù a prop|招 zhāo a move, a trick|蛇 shé snake|兔子 tùzi rabbit|等 děng to wait|摔 shuāi to fall|年轻 niánqīng young
假 jiǎ fake|放假 fàngjià to be on holiday|真的 zhēn_de really; the real one|一起 yìqǐ together|粉丝 fěnsī fans|证据 zhèngjù evidence|赔 péi to pay damages|介意 jièyì to mind
先 xiān first|再 zài then; again|只 zhǐ only|低头 dītóu duck! (lower your head)|电梯 diàntī lift, elevator|付钱 fù qián to pay|地址 dìzhǐ address
输 shū to lose|左手 zuǒshǒu left hand|退休 tuìxiū to retire|戴 dài to wear (glasses)|够 gòu enough|停 tíng to stop|结束 jiéshù to end
走 zǒu to leave; to walk|碰 pèng to touch|差 chà to be short by|吓 xià to scare|哭 kū to cry|假戏真做 jiǎ_xì_zhēn_zuò to act until it is real|因为 yīnwèi because|扶 fú to help someone up
票 piào ticket|怕 pà to be afraid|签 qiān to sign|飞 fēi to fly|折 zhé to fold|飞机 fēijī aeroplane
走好 zǒu_hǎo farewell (to the dead)|照片 zhàopiàn photo|活着 huózhe alive|空 kōng empty|比 bǐ compared with, than|陪练 péiliàn sparring partner|包住 bāo_zhù a bed is included"""      # a word that returns in a later scene is shown once, where it first appears (as in ep06 and ep07)
_w = []
for _l in ALLW.replace(chr(10), '|').split('|'):
    _p = _l.split(' ')
    _n = 2
    while _p[1] in ('jìn', 'fù') and _n < 3: _n = 3
    _w.append((_p[0], ' '.join(_p[1:_n]).replace('_', ' '), ' '.join(_p[_n:])))
WORDS = [_w[:NW1], _w[NW1:]]; assert [len(p) for p in WORDS] == [NW1, NW2], [len(p) for p in WORDS]
def mk_endcard(pg, k):
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im, 'RGBA')
    for y in range(H): d.line([(0, y), (W, y)], fill=(int(16 + 10 * y / H), int(18 + 12 * y / H), int(34 + 26 * y / H), 255))
    d.text((W / 2 - 40, 70), '第8集', font=font('heavy', 58), fill=(255, 205, 90, 255), anchor='rm'); d.ellipse([W / 2 - 8, 62, W / 2 + 8, 78], fill=(255, 205, 90, 255)); d.text((W / 2 + 40, 70), '金色词汇', font=font('heavy', 58), fill=(255, 205, 90, 255), anchor='lm')
    d.text((W / 2, 124), f'Episode 8 · gold words · {pg + 1} / 2', font=font('song', 32), fill=(210, 210, 225, 255), anchor='mm'); n = 0
    for i, w_ in enumerate(WORDS[pg]):
        if w_ is None: continue
        n += 1
        if n > k: break
        zh, py, en = w_; x = 42 + (i // 9) * 462; y = 162 + (i % 9) * 101; f = font('heavy', 52 if len(zh) < 4 else 44)
        d.rounded_rectangle([x, y, x + 446, y + 91], 16, fill=(255, 250, 242, 30), outline=(230, 180, 70, 160), width=2)
        if '…' in zh:                                                         # the dots are drawn, not typed
            a, b = zh.split('……'); d.text((x + 16, y + 45), a, font=f, fill=(255, 205, 90, 255), anchor='lm'); q = x + 16 + d.textlength(a, font=f)
            for j in range(3): dot(d, q + 12 + j * 14, y + 52, 4, (255, 205, 90, 255))
            d.text((q + 52, y + 45), b, font=f, fill=(255, 205, 90, 255), anchor='lm'); tw = d.textlength(a + b, font=f) + 52
        else: d.text((x + 16, y + 45), zh, font=f, fill=(255, 205, 90, 255), anchor='lm'); tw = d.textlength(zh, font=f)
        tx = x + 16 + max(110, tw) + 14; ps = 34
        while d.textlength(py, font=font('song', ps)) > x + 438 - tx: ps -= 1
        es = 25
        while d.textlength(en, font=font('song', es)) > x + 438 - tx: es -= 1
        d.text((tx, y + 28), py, font=font('song', ps), fill=(245, 245, 250, 255), anchor='lm'); d.text((tx, y + 66), en, font=font('song', es), fill=(200, 205, 225, 255), anchor='lm')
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
