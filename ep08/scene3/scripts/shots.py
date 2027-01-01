# ------------------------------------------------------------------ measured on the drawings (source px)
C = {   # camera moves: (centre x, centre y, zoom) at the start and the end of the shot; frame = 1536/zoom wide
 'towel': ((768, 450, 1.03), (800, 420, 1.13)), 'flick': ((768, 440, 1.03), (768, 455, 1.09)), 'arm': ((768, 570, 1.04), (640, 590, 1.20)),
 'kick': ((768, 500, 1.03), (768, 510, 1.09)), 'ground': ((768, 540, 1.02), (775, 505, 1.12)), 'glass': ((768, 440, 1.03), (768, 420, 1.13)), 'pov': ((768, 500, 1.04), (768, 502, 1.055)),
 'teach1': ((768, 430, 1.02), (768, 418, 1.08)), 'feint': ((800, 455, 1.05), (790, 440, 1.12)), 'belly': ((755, 470, 1.06), (752, 480, 1.12)), 'teach2': ((768, 432, 1.02), (750, 425, 1.09)),
 'pig': ((768, 520, 1.02), (768, 520, 1.10)), 'tree': ((768, 432, 1.02), (780, 425, 1.09)), 'wait1': ((716, 485, 1.075), (712, 485, 1.085)), 'wait2': ((716, 505, 1.075), (712, 505, 1.085)), 'wait3': ((768, 480, 1.08), (768, 450, 1.16)),
 'swing': ((768, 432, 1.02), (768, 420, 1.18)), 'slip': ((768, 470, 1.01), (768, 465, 1.06)), 'fist': ((768, 470, 1.03), (775, 465, 1.10)), 'amaz': ((768, 480, 1.02), (775, 474, 1.06)), 'rabb': ((790, 440, 1.04), (800, 440, 1.10)),
 'nwide': ((768, 540, 1.0), (768, 520, 1.05)), 'nlog': ((768, 470, 1.03), (768, 465, 1.08)), 'nbai': ((768, 470, 1.03), (768, 465, 1.07)), 'nwide2': ((790, 400, 1.10), (790, 400, 1.13)), 'nbai2': ((790, 440, 1.10), (800, 430, 1.19)),
 'nlog2': ((740, 450, 1.10), (740, 440, 1.18)), 'stop': ((768, 432, 1.0), (765, 408, 1.10))}
POSTER = {'feint': ((1171, 307), (1308, 300), (1307, 550), (1171, 549)), 'glasses': ((1181, 304), (1297, 299), (1296, 527), (1181, 524)), 'pig': ((1213, 161), (1320, 157), (1320, 345), (1213, 343)),
          'amazed': ((1262, 292), (1372, 283), (1372, 474), (1262, 478)), 'nwide': ((1229, 158), (1339, 152), (1339, 347), (1229, 346)), 'nlogan': ((1119, 321), (1271, 307), (1272, 630), (1120, 625)), 'nbai': ((1020, 187), (1230, 180), (1231, 595), (1020, 590)), 'nstop': ((1075, 186), (1273, 180), (1273, 603), (1075, 600))}      # the blank panel on the hut wall: corners, top left, clockwise
POSTPIC = ui8.poster_paper()
for _k, _q in POSTER.items():
    if _k in IM: IM[_k] = ui8.on_paper(IM[_k], POSTPIC, _q)
for _k, _p in OPENS.items():
    if _k in IM: IM[_k + '_o'] = patch_on(IM[_k], _p)
def hold(t):
    """a camera held by hand: a slow drift, nothing else moves."""
    return 0.10 * math.sin(2 * math.pi * t / 7.3), (3.2 * math.sin(2 * math.pi * t / 5.1), 2.4 * math.sin(2 * math.pi * t / 3.7 + 0.6))
def cam(src, name, u, t, sh=(0, 0)):
    a, b = C[name]; r, s = hold(t); return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), rot=r, sh=(s[0] + sh[0], s[1] + sh[1]))
def shot(name, key, t, *ids, u=None, sh=(0, 0)): return cam(lids(key, t, *ids), name, U(name, t) if u is None else u, t, sh)
def card(img, row, t, t0, xy, t1=1e9, **kw):
    """a teaching card from ui8, popped in; xy = its top left corner."""
    if t < t0 or t >= t1: return img
    k = (row, xy)
    if k not in _CD: _CD[k] = ui8.card_layer(**ui8.CARDS[row], x=xy[0], y=xy[1], **kw)
    ys, xs = np.where(_CD[k][..., 3] > 0.5); return card_in(img, _CD[k], t, t0, ((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2))
_CD = {}
# ------------------------------------------------------------------ row 5: what he sees
HUD5L = ui8.hud_layer(['木人', '.', '预测', ':', '不动', '.', '100%'], at=(640, 74), s=60); STAT5 = ui8.status_layer(0, 40, at=(64, 742))
def rice(img, x, y, s=1.0):
    """one grain of rice stuck to the lens, far too close to focus on: a soft, solid pale blob."""
    m = np.zeros((H, W), np.float32); cv2.ellipse(m, (int(x), int(y)), (int(92 * s), int(38 * s)), -24, 0, 360, 1.0, -1, cv2.LINE_AA); m = cv2.GaussianBlur(m, (0, 0), 7)
    hi = np.zeros_like(m); cv2.ellipse(hi, (int(x - 18 * s), int(y - 10 * s)), (int(46 * s), int(12 * s)), -24, 0, 360, 1.0, -1, cv2.LINE_AA); hi = cv2.GaussianBlur(hi, (0, 0), 9)
    return over(over(img, np.array([0.90, 0.88, 0.82], np.float32), m * 0.97), np.ones(3, np.float32), hi * 0.8 * m)
POVSH = np.clip(cv2.GaussianBlur(cv2.dilate(POVLAY[..., 3], np.ones((9, 9), np.uint8)), (0, 0), 7), 0, 1)[..., None] * 0.62      # a soft dark edge under the gold marks, so they read on the bright sky
DUMMY = (684, 236, 876, 868)                                                                       # the MIDDLE dummy in gen/armdown.png
GRAIN = (420, 610)
# ------------------------------------------------------------------ shots
def S_towel(t, t0): return shot('towel', 'towel', t, '01')[0]
def S_row(t, t0):
    """one unbroken move along the three dummies to the man, then a slow push: rows 2a and 2b are the same drawing, so there is no cut between them."""
    a = ease_io((t - ROW0) / 2.5); b = clamp01((t - ROW0 - 2.5) / (FLICK0 - ROW0 - 2.5)); r, s = hold(t)
    img, M = view(lids('three', t, '02'), lerp(500, 1000, a) + 20 * b, lerp(480, 372, a) - 8 * b, 1.55 + 0.05 * b, rot=r, sh=s); return card(img, '3.2', t, CARD2, CP['3.2'])
S_three = S_row
def S_flick(t, t0): return shot('flick', 'flick', t, u=ease_out((t - t0) / 1.1))[0]
def S_arm(t, t0): return shot('arm', 'armdown', t, sh=(0, -5 * math.exp(-(t - t0) * 14) * math.cos((t - t0) * 50)))[0]
def S_kick(t, t0):
    q = shake(t, t0, 30, 0.45, 5); u = ease_out((t - t0) / 0.9); img, M = shot('kick', 'kick', t, u=u, sh=q)
    if t - t0 < 2.5 / FPS: g = img.mean(2, keepdims=True); img = np.clip((1 - g) * 1.5 - 0.35, 0, 1) * np.array([1.0, 0.98, 0.92], np.float32)      # impact frame
    elif t - t0 < 0.85: x, y = pt(M, *HITP); m, col = focus_lines(t, 80, (0.45, 0.5), cx=x, cy=y, alpha=0.75 * (1 - (t - t0) / 0.9), seed=4); img = over(img, col, m)
    return img
def S_ground(t, t0): return shot('ground', 'ground', t, '04', sh=(1.6 * math.sin(t * 47) * math.exp(-(t - t0) * 1.6), 0))[0]
def S_glass(t, t0):
    img, M = shot('glass', 'glasses', t); return sparkle_glint(img, *pt(M, *GLINT), t, CHIME, 80)
def S_pov(t, t0):
    img, M = cam(IM['armdown'], 'pov', U('pov', t), t); img = glow_layer(comp(img * (1 - LENSV) * (1 - POVSH), POVLAY), STAT5, 1.0, 0.5)
    if t >= HUD5 - 0.15:
        x0, y0 = pt(M, *DUMMY[:2]); x1, y1 = pt(M, *DUMMY[2:]); g = 70 * (1 - ease_out((t - HUD5 + 0.15) / 0.25)); img = brackets(img, x0 - g, y0 - g, x1 + g, y1 + g, 1.0, 46, th=5)
    if t >= HUD5: k = back_out(clamp01((t - HUD5) / 0.2)); img = glow_layer(img, HUD5L, min(1, k), 0.5)
    return rice(img, *GRAIN)
def S_teach1(t, t0): return shot('teach1', 'teach1', t, '06')[0]
def S_feint(t, t0):
    q = shake(t, t0, 12, 0.2, 3); img, M = shot('feint', 'feint', t, u=ease_out((t - t0) / 0.8), sh=q)
    if t - t0 < 0.5: x, y = pt(M, *EYES); m, col = focus_lines(t, 60, (0.36, 0.46), cx=x, cy=y, alpha=0.6 * (1 - (t - t0) / 0.5), seed=8); img = over(img, col, m)
    return img
def S_belly(t, t0): return card(shot('belly', 'belly', t)[0], '3.6', t, CARD6, CP['3.6b'])
def S_teach2(t, t0): return shot('teach2', 'teach2', t, '07')[0]
def S_pig(t, t0): q = 16 * math.exp(-(t - t0) * 9) * math.cos((t - t0) * 32); return shot('pig', 'pig', t, '08', sh=(0, q))[0]
def S_tree(t, t0): return card(shot('tree', 'tree', t, '09')[0], '3.9', t, CARD9, CP['3.9'])
def S_wait1(t, t0): return card(shot('wait1', 'wait1', t)[0], '3.10', t, CARD10, CP['3.10'], hs=74)
def S_wait2(t, t0): return card(shot('wait2', 'wait2', t)[0], '3.10', t, CARD10, CP['3.10'], hs=74)
def S_wait3(t, t0): return shot('wait3', 'wait3', t)[0]
def S_swing(t, t0):
    u = ease_out((t - t0) / 1.4); key = 'swing_o' if t >= L['11'] and not flap('11', t) else 'swing'; img, M = cam(IM[key], 'swing', u, t, shake(t, t0, 14, 0.3, 6))
    if t - t0 < 1.2: x, y = pt(M, *FACE11); m, col = focus_lines(t, 80, (0.60, 0.62), cx=x, cy=y, alpha=0.55, seed=11); img = over(img, col, m)
    return img
def S_slip(t, t0):
    q = shake(t, t0, 10, 0.3, 9); img, M = shot('slip', 'slip', t, u=ease_out((t - t0) / 1.5), sh=q); return drops(img, M, t, t0)
def drops(img, M, t, t0):
    """water off the wet cloth: small solid drops thrown on from the knot (a measured point), falling."""
    u = t - t0
    if u > 0.75: return img
    r = np.random.default_rng(12); m = np.zeros((H, W), np.float32); ox, oy = pt(M, *KNOT)
    for i in range(26):
        a = math.radians(r.uniform(*KDIR)); v = r.uniform(420, 1500); x = ox + math.cos(a) * v * u; y = oy + math.sin(a) * v * u + 1500 * u * u; vx, vy = math.cos(a) * v, math.sin(a) * v + 3000 * u; n = math.hypot(vx, vy); L_ = r.uniform(5, 13); w = r.uniform(2, 4.6)
        cv2.line(m, (int(x), int(y)), (int(x - vx / n * L_), int(y - vy / n * L_)), 1.0, int(w), cv2.LINE_AA)
    return over(over(img, np.array([0.32, 0.30, 0.42], np.float32), cv2.dilate(m, np.ones((3, 3), np.uint8))), np.array([1.0, 0.93, 0.86], np.float32), cv2.GaussianBlur(m, (0, 0), 0.6))
def S_fist(t, t0): return shot('fist', 'fist', t)[0]
def S_amaz(t, t0):
    img, M = shot('amaz', 'amazed', t)
    if t >= SPARK - 0.05:
        x, y = pt(M, *FISTP); img = sparkle_glint(img, x, y, t, SPARK, 150); a = clamp01((t - SPARK) / 0.2) * clamp01((shot_end('amaz') + 0.4 - t) / 0.4); s = sparkles(img.copy(), t, 16, 23, (x - 330, y - 260, x + 330, y + 260), 12, 34, (1, 0.85, 0.45)); img = img * (1 - a) + s * a
    return img
def S_rabb(t, t0): return shot('rabb', 'rabbit', t, '13')[0]
def S_nwide(t, t0): return shot('nwide', 'nwide', t)[0]
def S_nlog(t, t0): return shot('nlog', 'nlogan', t, '14')[0]
def S_nbai(t, t0): return shot('nbai', 'nbai', t, '15')[0]
def S_nwide2(t, t0): return card(shot('nwide2', 'nwide', t, '15')[0], '3.15', t, CARD15, CP['3.15'])
def S_nbai2(t, t0): return shot('nbai2', 'nbai', t, '16')[0]
def S_nlog2(t, t0): return shot('nlog2', 'nlogan', t, '17')[0]
def S_stop(t, t0): return shot('stop', 'nstop', t)[0]
# measured points (source px of the drawing named) and card corners (screen px)
HITP = (765, 560); GLINT = (648, 301); EYES = (930, 170); FACE11 = (770, 300); KNOT = (350, 145); KDIR = (120, 240); FISTP = (1010, 730)
CP = {'3.2': (60, 50), '3.6b': (880, 850), '3.9': (60, 50), '3.10': (30, 50), '3.15': (270, 40)}
