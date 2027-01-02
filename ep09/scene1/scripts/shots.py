# Ep09 scene 1 shots.  Camera moves: (centre x, centre y, zoom) in source px at the start and the end of the shot.
C = {'open': ((768, 470, 1.0), (775, 468, 1.045)), 'ma': ((800, 500, 1.0), (880, 500, 1.10)), 'wide': ((768, 440, 1.0), (790, 430, 1.05)), 'trio': ((768, 470, 1.0), (768, 462, 1.05)), 'belt': ((768, 470, 1.0), (810, 440, 1.10)),
     'poli': ((768, 440, 1.0), (790, 432, 1.05)), 'stop': ((644, 462, 1.20), (644, 462, 1.205)), 'ear': ((768, 432, 1.0), (775, 421, 1.03)), 'horr': ((768, 480, 1.0), (768, 440, 1.10)), 'palm': ((768, 470, 1.0), (790, 462, 1.05)),
     'bowl': ((768, 470, 1.0), (768, 480, 1.05)), 'sack': ((768, 520, 1.0), (790, 520, 1.05)), 'wrap': ((768, 470, 1.0), (768, 462, 1.05)), 'fist': ((768, 440, 1.0), (775, 436, 1.04)), 'mutt': ((768, 578, 1.0), (768, 578, 1.04)), 'tast': ((768, 470, 1.02), (768, 490, 1.14))}
def smile_corner(a):
    """the closing patch left a dark smear of the old open mouth at the right corner: skin over it, then the line runs to a clean end."""
    im = (np.clip(a, 0, 1) * 255).astype(np.uint8); m = np.zeros(im.shape[:2], np.uint8); box = im[452:496, 924:964]
    d = (box.astype(int).sum(2) < np.median(box.astype(int).sum(2)) - 24).astype(np.uint8) * 255; m[452:496, 924:964] = cv2.dilate(d, np.ones((5, 5), np.uint8))
    out = cv2.inpaint(im, m, 4, cv2.INPAINT_TELEA); S8 = 8; big = np.zeros((80 * S8, 80 * S8), np.uint8); P = lambda x, y: (int((x - 900) * S8), int((y - 430) * S8))
    cv2.polylines(big, [np.int32([P(923, 470.6), P(930, 468.4), P(939, 465), P(947, 460.5)])], False, 255, 13, cv2.LINE_AA); cv2.circle(big, P(947.5, 460.3), 15, 255, -1, cv2.LINE_AA)
    k = cv2.resize(big, (80, 80), interpolation=cv2.INTER_AREA)[..., None] / 255.0; r = out[430:510, 900:980].astype(np.float32) / 255; res = out.astype(np.float32) / 255; res[430:510, 900:980] = r * (1 - k) + np.float32([.13, .06, .04]) * k
    return res
# ------------------------------------------------------------------ printing on the drawings
import belt_print
SIGN_MA = ((668, 126), (1026, 126), (1026, 200), (668, 200)); BELT_MA = ((1364, 458), (1484, 458), (1484, 572), (1364, 572))
IM['wide'] = belt_print.letters(ui9.letters_on(IM['wide'], '铁家豆腐', ui9.SIGN_QUAD), ui9.BELT_QUAD)
IM['ma'] = belt_print.letters(ui9.letters_on(IM['ma'], '铁家豆腐', SIGN_MA), BELT_MA)
SIGN_STOP = ((860, 104), (1172, 104), (1172, 146), (860, 146)); IM['stop'] = ui9.letters_on(IM['stop'], '铁家豆腐', SIGN_STOP)
IM['belt'] = belt_print.letters(IM['belt_press'])
UNDOT = (789, 390, 798, 396)
MOUTHS = {'ma': 'ma_open', 'trio': 'trio_open', 'polite': 'poli_open', 'palms': 'palm_open', 'bowl': 'bowl_open', 'wrap': 'wrap_open', 'fist': 'fist_open', 'mutter': 'mutt_open'}
IM['open_o'] = IM['open']; IM['open'] = smile_corner(patch_on(IM['open'], 'open_shut'))                 # drawn with the mouth open: the patch closes it
for _k, _b in MOUTHS.items(): IM[_k + '_o'] = patch_on(IM[_k], _b)
def undot(a, x0, y0, x1, y1):
    """the tip of the closed mouth line stays beside the open mouth: skin over it."""
    im = (np.clip(a, 0, 1) * 255).astype(np.uint8); m = np.zeros(im.shape[:2], np.uint8); m[y0:y1, x0:x1] = 255; return cv2.inpaint(im, m, 3, cv2.INPAINT_TELEA).astype(np.float32) / 255
IM['mutter_o'] = undot(IM['mutter_o'], *UNDOT)
for _k, _b in (('1', 'eyes_half'), ('2', 'eyes_wide')): IM['polite' + _k] = patch_on(IM['polite'], _b); IM['polite' + _k + '_o'] = patch_on(IM['polite' + _k], 'poli_open')
def bright(a, g=.88, k=1.06): return np.clip(a ** g * k, 0, 1)                          # lamplight, not gloom: the drawings came back a little dark
for _k in list(IM): IM[_k] = bright(IM[_k]).astype(np.float32)
def talk(k, t, *ids): return IM[k + '_o'] if any(flap(i, t) for i in ids) else IM[k]
def cam(src, name, t, sh=(0, 0), rot=0.0, e=None, end=None):
    a, b = C[name]; u = U(name, t) if e is None else e; return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), rot=rot, sh=sh)
def wisps(img, M, t, pts, a=.16):
    """soft steam over the pots, anchored to the drawing."""
    for i, (x, y, w, h) in enumerate(pts): X, Y = pt(M, x, y); img = steam(img, t, X, Y, w, h, a, seed=i * 2.1)
    return img
# ------------------------------------------------------------------ rows 1-7
def S_open(t, t0):
    op = t < 0.16 or flap('01', t); return cam(IM['open_o' if op else 'open'], 'open', t, sh=shake(t, L['01'] + wt('01', '打'), 11, 0.3, 3))[0]
def S_ma(t, t0): img, M = cam(talk('ma', t, '02'), 'ma', t); return wisps(img, M, t, [(330, 650, 120, 420), (180, 660, 90, 360)])
STAT = ui9.status_layer(99, 10, at=(64, 64)); HUD3 = ui9.hud_layer(**ui9.HUD['1.3'], at=(560, 905))
def S_wide(t, t0):
    img, M = cam(IM['wide'], 'wide', t); img = wisps(img, M, t, [(280, 540, 110, 330)]); img = comp(img, STAT)
    if t >= HUD0: k = back_out(clamp01((t - HUD0) / .2)); img = glow_layer(img, HUD3, min(1, k * 1.5), .5 + .8 * math.exp(-(t - HUD0) * 5))
    return img
def S_trio(t, t0): return cam(talk('trio', t, '04'), 'trio', t)[0]
CARD_5 = ui9.card_layer(**ui9.CARDS['1.5'], x=70, y=70)
def drop(img, x, y, z):
    """one clear water drop, opaque, with a bright rim like the drawn ones."""
    for r, c in ((1.0, (.20, .14, .09)), (.72, (.86, .80, .68)), (.32, (1, .98, .92))):
        m = np.zeros((H, W), np.float32); w = z * r; cv2.circle(m, (int(x * 8), int(y * 8)), int(w * 8), 1.0, -1, cv2.LINE_AA, 3); cv2.fillConvexPoly(m, np.int32([[(x - w * .9) * 8, (y - w * .3) * 8], [x * 8, (y - w * 2.3) * 8], [(x + w * .9) * 8, (y - w * .3) * 8]]), 1.0, cv2.LINE_AA, 3); img = over(img, np.float32(c), m)
    return img
DRIPS = [(767, 548, .95, .10), (948, 552, 1.3, .55), (808, 545, 1.15, .80)]
def S_belt(t, t0):
    img, M = cam(IM['belt'], 'belt', t)
    for x, y, per, ph in DRIPS:
        u = (((t - t0) / per) + ph) % 1.0
        if u > .35: v = (u - .35) / .65; X, Y = pt(M, x, y + 270 * v * v); img = drop(img, X, Y, 6.5)
    return card_in(img, CARD_5, t, CARD5, (330, 160))
def S_poli(t, t0):
    k = 'polite' if t < EYES0 else 'polite1' if t < EYES0 + .55 and 'polite1' in IM else 'polite2'; return cam(talk(k, t, '06'), 'poli', t)[0]
def S_stop(t, t0): return cam(IM['stop'], 'stop', t, sh=shake(t, t0, 16, .17, 5))[0]
# ------------------------------------------------------------------ rows 8-10
CARD_8 = ui9.card_layer(**ui9.CARDS['1.8b' if BILI else '1.8'], x=0, y=0); K8 = .66 if BILI else .70
def S_ear(t, t0):
    img, _ = cam(IM['ear'], 'ear', t)
    if t >= CARD8: k = back_out(clamp01((t - CARD8) / .22)); z = K8 * (.9 + .1 * k); img = comp(img, CARD_8, min(1, k * 1.5), dx=990, dy=16, scale=z, cx=0, cy=0)
    return img
def S_horr(t, t0):
    img, _ = cam(IM['horror'], 'horr', t, sh=shake(t, t0, 14, .25, 9), e=ease_out((t - t0) / 1.3)); return img
def S_palm(t, t0): return cam(talk('palms', t, '09'), 'palm', t, sh=shake(t, L['09'] + wt('09', '一口'), 7, .2, 4))[0]
CARD_10 = ui9.card_layer(**ui9.CARDS['1.10'], x=70, y=70)
def S_bowl(t, t0):
    """the bowl first, in four hands; then up to the two faces before she speaks (the caption would cover the bowl)."""
    k = ease_io((t - t0 - .30) / .55); u = clamp01((t - t0) / (SACK0 - BOWL0)); return card_in(view(talk('bowl', t, '10'), 768, lerp(545, 468, k), 1.0 + .03 * u)[0], CARD_10, t, CARD10, (300, 160))
# ------------------------------------------------------------------ rows 11-14
def S_sack(t, t0): return cam(IM['sacks'], 'sack', t, sh=shake(t, t0, 6, .2, 6))[0]
def S_wrap(t, t0): return cam(talk('wrap', t, '12'), 'wrap', t)[0]
CARD_13 = ui9.card_layer(**ui9.CARDS['1.13'], x=70, y=70)
def S_fist(t, t0): return card_in(cam(talk('fist', t, '13'), 'fist', t, sh=shake(t, t0, 8, .2, 8))[0], CARD_13, t, CARD13, (360, 160))
def S_mutt(t, t0): return cam(talk('mutter', t, '14'), 'mutt', t)[0]
TITLE = ui9.title_layer(y=800)
GLINT = [(716, 347), (852, 328)]
def tast(t):
    u = ease_out((t - TAST0) / (T_END - TAST0)); a, b = C['tast']; img, M = view(IM['taste'], lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u))
    for i, (x, y) in enumerate(GLINT): X, Y = pt(M, x, y); img = sparkle_glint(img, X + 14, Y - 12, t, TAST0 + .30 + .12 * i, 46)      # one glint in each eye
    return img
def S_tast(t, t0): return tast(t)
def S_title(t, t0):
    k = ease_out((t - t0) / 0.16); j = shake(t, t0 + 0.12, 9, 0.3, 8); g = np.clip((np.arange(H) - 560) / 220.0, 0, 1)[:, None, None].astype(np.float32); return comp(tast(t) * (1 - 0.5 * k * g), TITLE, min(1, k * 1.6), dx=j[0], dy=j[1], scale=1.5 - 0.5 * k + 0.010 * (t - t0), cx=W / 2, cy=800)
