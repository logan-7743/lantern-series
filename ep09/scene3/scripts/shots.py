# ------------------------------------------------------------------ Ep09 scene 3 shots.  Cameras: (centre x, centre y, zoom) in source px, start -> end
C = {
 'wall': ((330, 430, 2.0), (470, 440, 1.75)), 'siq': ((880, 480, 1.14), (860, 470, 1.20)), 'tl2': ((700, 470, 1.0), (680, 440, 1.06)), 'note': ((768, 592, 1.0), (775, 600, 1.05)), 'ly4': ((800, 440, 1.02), (850, 430, 1.10)),
 'tl5': ((768, 440, 1.0), (768, 430, 1.12)), 'ly6': ((768, 460, 1.0), (768, 455, 1.07)), 'tl7': ((768, 460, 1.0), (780, 455, 1.05)), 'lg8': ((768, 440, 1.04), (740, 430, 1.16)), 'lg9': ((768, 470, 1.0), (768, 455, 1.09)),
 'tl10': ((768, 440, 1.0), (740, 430, 1.08)), 'lg10': ((768, 440, 1.0), (790, 430, 1.09)), 'si11': ((768, 440, 1.0), (770, 430, 1.12)), 'tl12': ((768, 440, 1.14), (768, 436, 1.20)), 'belt': ((800, 400, 1.12), (830, 360, 1.24)),
 'ba13': ((768, 440, 1.0), (768, 430, 1.07)), 'br13': ((768, 440, 1.0), (810, 430, 1.08)), 'bb13': ((768, 430, 1.07), (768, 420, 1.16)), 'lg14': ((768, 440, 1.0), (768, 430, 1.16)), 'bh15': ((768, 440, 1.0), (775, 435, 1.05)), 'nail': ((740, 500, 1.15), (760, 470, 1.32))}
C.update(CAMS)                                                                   # corrections measured on the finished drawings (cams.py)
POSTER = ui9.poster_paper()
def _note():                                                                     # the pencil note of ui9 with blank paper added below, so that the signature stays above the captions
    a = ui9.spy_note(); return np.concatenate([a, a[:34][::-1], a[:34]], 0)
def behind(src, pic, quad):
    """print on a blank white sheet that hands and a shoulder partly cover: only the paper itself (pale, no colour) inside the corners takes the print."""
    hi, lo = src.max(2), src.min(2); m = ((lo > .42) & (hi - lo < .10)).astype(np.uint8); q = np.zeros(m.shape, np.uint8); cv2.fillPoly(q, [np.int32(np.round(quad))], 1); m &= cv2.dilate(q, np.ones((3, 3), np.uint8)); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    if not m.any(): return src
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=4); m = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8); inv = 1 - m; n, lab, st, _ = cv2.connectedComponentsWithStats(inv); [m.__setitem__(lab == i, 1) for i in range(1, n) if st[i, 4] < 60]
    a = cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), .6)[..., None]; return src * (1 - a) + ui9.on_paper(src, pic, quad) * a
IM['spy_hand'] = ui9.on_paper(IM['spy_hand'], _note(), Q_NOTE)
for _k, _q in (('tl_poster', Q_TL), ('bai_hair', Q_BH)): IM[_k] = behind(IM[_k], POSTER, _q)
OPEN = {k: k + '_open' for k in ('si_q', 'tl_sweep', 'ly_stool', 'tl_flat', 'ly_droop', 'tl_poster', 'lg_nose', 'lg_fourteen', 'tl_up', 'si_rex', 'bai_frame', 'lg_woman', 'bai_hair')}
for _k, _p in OPEN.items(): IM[_k + '_o'] = patch_on(IM[_k], _p)
YARD = rd(E + 'ref/set_yard_day.png'); YARDP = ui9.on_paper(YARD, POSTER, ui9.POSTER_QUAD); IM['yard'] = YARD
_bp = E + 'scene1/gen/shared/'; BELTIM = rd(_bp + 'belt_press_gfc.png')          # scene 1's drawing, lettering already on it

def sway(t): return 0.14 * math.sin(2 * math.pi * t / 5.1), (6.0 * math.sin(2 * math.pi * t / 3.7 + 0.6), 4.5 * math.sin(2 * math.pi * t / 2.9))
def V(name, t): return 0.35 * U(name, t) + 0.65 * clamp01((t - shot_start(name)) / (shot_end(name) - shot_start(name)))
def cam(src, name, t, sh=(0, 0), k=1.0, u=None):
    a, b = C[name]; u = V(name, t) if u is None else u; r, s = sway(t)
    return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) * 1.012, rot=r * k, sh=(s[0] * k + sh[0], s[1] * k + sh[1]))
def talk(key, name, t, lid, sh=(0, 0)): return cam(lids(key, t, lid) if lid else IM[key], name, t, sh)
def bgdrift(bg, t): return view(bg, W / 2 + 40 * math.sin(t * 1.3), H / 2, 1.06)[0]
def card(row, x, y, **k): return ui9.card_layer(**ui9.CARDS[row], x=x, y=y, **k)
def cardbox(lay): a = lay[..., 3] > .5; ys, xs = np.where(a); return ((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2)
CXY = {'3.2': (1240, 70), '3.4': (70, 70), '3.7': (70, 70), '3.12': (70, 70), '3.13': (70, 70)}; CXY.update(CARDXY)
CD = {r: card(r, *p) for r, p in CXY.items()}
CT = {'3.2': (CARD2, NOTE), '3.4': (CARD4, TL5), '3.7': (CARD7, LG8), '3.12': (CARD12, BA13), '3.13': (CARD13, LG14)}      # up from, to
def put(img, row, t): return card_in(img, CD[row], t, CT[row][0], cardbox(CD[row]))
STATUS = ui9.status_layer(98, 9)
HUD39 = ui9.hud_layer(**ui9.HUD['3.9'], at=(110, 180), s=64)
def pov(img, a=1.0): return comp(comp(img * (1 - LENSV * a), POVLAY, a), STATUS, a)
# ------------------------------------------------------------------ inserts in code
def flat_pic(bg, pic, t, cx, cy, h, rot=0.0, sh=(0, 0), shadow=.55):
    """a flat picture (poster) in front of a blurred set, with a soft shadow."""
    k = h / pic.shape[0]; p = cv2.resize(pic, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) if k < 1 else pic; z = 1.0 if k < 1 else k
    a = np.ones(p.shape[:2] + (1,), np.float32); s = paste(np.zeros((H, W, 3), np.float32), np.ones_like(p), a, cx + 18, cy + 22, z, rot)
    return paste(bg * (1 - cv2.GaussianBlur(s, (0, 0), 16) * shadow), p, a, cx + sh[0], cy + sh[1], z, rot)
COLDUI = {n: ui9.colds_screen(n) for n in range(13)}
def S_colds(t, t0):
    """twelve messages arrive; the list scrolls so that the newest one stays above the captions."""
    n = sum(t >= x for x in COLD_T); ui = COLDUI[n]; bg = bgdrift(blurred('tl_sweep', (700, 450, 1.2), 22, .45), t); k = .62; view_h = int(790 / k)
    last = 190 + max(0, n - 1) * 128 + 150; u = last
    if n: tl = COLD_T[n - 1]; prev = 190 + max(0, n - 2) * 128 + 150; u = lerp(prev, last, ease_out((t - tl) / .09))
    off = int(max(0, u - view_h)); body = ui[off + 160:off + view_h].copy(); scr = np.concatenate([ui[:160], body], 0); h, w = scr.shape[:2]
    b = 26; im = Image.new('RGBA', (w + 2 * b, h + 2 * b + 60), (0, 0, 0, 0)); ImageDraw.Draw(im).rounded_rectangle([0, 0, w + 2 * b - 1, h + 2 * b + 59], 80, fill=(12, 12, 14, 255), outline=(70, 72, 80, 255), width=5); a = np.array(im).astype(np.float32) / 255
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h + 80], 58, fill=255); m = np.array(m).astype(np.float32)[..., None] / 255; a[b:b + h, b:b + w, :3] = a[b:b + h, b:b + w, :3] * (1 - m) + scr * m
    j = min([t - x for x in COLD_T if t >= x] or [9]); q = (0, 5 * math.exp(-j * 30)); z = k * (1 + .012 * (t - t0)); sh2 = cv2.resize(a, None, fx=.5 if z < .5 else 1, fy=.5 if z < .5 else 1)
    return put(paste(bg, cv2.GaussianBlur(a[..., :3], (0, 0), .6), a[..., 3:4], 700 + 5 * math.sin(t * 1.9), 26 + a.shape[0] * k / 2 + q[1], z, .5 * math.sin(t * 1.4)), '3.2', t)
def S_po7(t, t0):
    u = (t - t0) / (shot_end('po7') - t0); bg = bgdrift(blurred('tl_flat', (768, 470, 1.2), 24, .5), t); k = 1 + .25 * (1 - ease_out((t - t0) / .12))
    return put(flat_pic(bg, POSTER, t, 1180, lerp(436, 430, u), lerp(800, 835, u) * k, lerp(-1.2, .6, u), shake(t, t0 + .1, 9, .25, 4)), '3.7', t)
def S_pov9(t, t0):
    u = (t - t0) / (shot_end('pov9') - t0); s = 16 * (1 - ease_io((t - t0) / .28)); bg = bgdrift(blurred('tl_flat', (768, 470, 1.2), 24, .35), t); h = lerp(1560, 1760, ease_io(u))
    img = flat_pic(bg, POSTER, t, 1400, 130 + h * .5 - 60 * u, h, .3 * math.sin(t * 1.2))
    if s > .4: img = cv2.GaussianBlur(img, (0, 0), s)
    return card_in(pov(img, clamp01((t - t0 - .05) / .15)), HUD39, t, HUD9, cardbox(HUD39))
# ------------------------------------------------------------------ people
def S_wall(t, t0): return cam(YARD, 'wall', t)[0]
def S_siq(t, t0): return talk('si_q', 'siq', t, '01')[0]
def S_tl2(t, t0): return talk('tl_sweep', 'tl2', t, '02')[0]
def S_note(t, t0): return cam(IM['spy_hand'], 'note', t)[0]
def S_ly4(t, t0): return put(talk('ly_stool', 'ly4', t, '04')[0], '3.4', t)
def S_tl5(t, t0): return talk('tl_flat', 'tl5', t, '05')[0]
def S_ly6(t, t0): return talk('ly_droop', 'ly6', t, '06')[0]
def S_tl7(t, t0): return put(talk('tl_poster', 'tl7', t, '07', shake(t, t0 + .32, 8, .2, 2))[0], '3.7', t)
def S_lg8(t, t0):
    img = talk('lg_nose', 'lg8', t, '08', shake(t, t0, 16, .3, 5))[0]; m_, c_ = focus_lines(t, alpha=.34 * (1 - .5 * (t - t0)), seed=6, inner=(.95, .95), cx=LGF[0], cy=LGF[1]); return over(img, c_, m_)
LGF = (880, 400)
def S_lg9(t, t0): return talk('lg_fourteen', 'lg9', t, '09')[0]
def S_tl10(t, t0): return talk('tl_up', 'tl10', t, '10')[0]
def S_lg10(t, t0): return cam(IM['lg_solemn'], 'lg10', t)[0]
def S_si11(t, t0): return talk('si_rex', 'si11', t, '11')[0]
def S_tl12(t, t0): return talk('tl_flat', 'tl12', t, '12')[0]
def S_belt(t, t0):
    img, M = cam(BELTIM, 'belt', t); z = M[0, 0]; m = np.zeros((H, W), np.float32)
    for i, (x, y0, y1, ph) in enumerate(((766, 600, 790, .28), (948, 645, 800, .84), (808, 625, 760, 1.40))):      # falling drops: the sound cues are on the same beat
        v = (t - t0 - ph) % 1.68
        if 0 <= t - t0 - ph and v < .34: y = lerp(y0, y1, (v / .34) ** 2); px, py = pt(M, x, y); cv2.ellipse(m, (int(px), int(py)), (int(3.2 * z), int(6.5 * z)), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
    return put(over(img, np.float32([1, .96, .86]), m * .9), '3.12', t)
def S_ba13(t, t0): return talk('bai_frame', 'ba13', t, '13')[0]
def S_br13(t, t0): return cam(IM['bai_round'], 'br13', t)[0]
def S_bb13(t, t0): return put(talk('bai_frame', 'bb13', t, '13')[0], '3.13', t)
def S_lg14(t, t0): return talk('lg_woman', 'lg14', t, '14')[0]
def S_bh15(t, t0):
    if t < MATCH: return talk('bai_hair', 'bh15', t, '15')[0]
    u = clamp01((t - MATCH) / (shot_end('bh15') - MATCH)); a, b = C.get('match', ((700, 330, 1.70), (700, 326, 1.78))); img, M = view(IM['bai_hair'], lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u))      # a punch-in on the two heads of hair
    for i, (x, y) in enumerate(HAIR): px, py = pt(M, x, y); img = sparkle_glint(img, px, py, t, MATCH + .10 + .16 * i, 95)
    return img
HAIR = ((505, 128), (899, 252)) if 'HAIR_' not in globals() else HAIR_
def S_nail(t, t0):
    j = [t - t0 - x for x in (.10, .44) if t >= t0 + x]; q = shake(t, t - min(j), 7, .16, 3) if j else (0, 0)
    return cam(YARDP, 'nail', t, q)[0]
