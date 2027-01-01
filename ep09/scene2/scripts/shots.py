# ------------------------------------------------------------------ camera on each drawing (source px: centre x, centre y, zoom) at the start and the end of the shot; frame = 1536/zoom wide
C = {
 'mill': ((768, 520, 1.03), (768, 540, 1.11)), 'hang': ((800, 385, 1.30), (795, 375, 1.40)), 'rib': ((768, 436, 1.05), (745, 424, 1.13)), 'glov': ((480, 395, 1.70), (490, 385, 1.82)),
 'try': ((775, 478, 1.06), (778, 470, 1.15)), 'bop': ((768, 440, 1.03), (775, 445, 1.07)), 'water': ((700, 440, 1.24), (690, 420, 1.34)), 'slap': ((768, 455, 1.03), (768, 455, 1.05)), 'quilt': ((768, 432, 1.0), (790, 440, 1.03)),
 'mama': ((740, 425, 1.50), (725, 415, 1.62)), 'war': ((768, 320, 1.36), (765, 312, 1.44)), 'war2': ((765, 240, 1.82), (765, 236, 1.95)), 'win': ((768, 470, 1.04), (800, 440, 1.16)),
 'down': ((768, 470, 1.04), (768, 400, 1.30)), 'two': ((768, 440, 1.02), (885, 345, 1.34))}
BLK = ((758, 602, 1.03), (748, 585, 1.12))                                   # rows 3 to 6: ONE held layout, one slow push from GA0 to RIB0, hard cuts between the poses
# the gold marks, source px of the P drawings, start to end of the move.  ˉ and ˋ run beside the arm so that the arm stays visible; ˇ is the path of her head, above the hair
MARK = {'1': [(690, 306), (946, 306)], '2': [(925, 585), (1012, 318)], '3': [(600, 224), (672, 312), (744, 224)], '4': [(765, 208), (905, 345)], '4c': [(780, 214), (860, 298)]}
for _k, _p in OPENS.items():
    if _k in IM: IM[_k + '_o'] = patch_on(IM[_k], _p)
if 'two' in IM: IM['two_b'] = patch_on(IM['two'], 'two_brow')
def hold(t):
    """a camera held by hand: a slow drift, nothing else moves."""
    return 0.10 * math.sin(2 * math.pi * t / 7.3), (3.2 * math.sin(2 * math.pi * t / 5.1), 2.4 * math.sin(2 * math.pi * t / 3.7 + 0.6))
def cam(src, ab, u, t, sh=(0, 0)):
    a, b = ab; r, s = hold(t); return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), rot=r, sh=(s[0] + sh[0], s[1] + sh[1]))
def shot(name, key, t, *ids, u=None, sh=(0, 0)): return cam(lids(key, t, *ids), C[name], U(name, t) if u is None else u, t, sh)
_CD = {}
def card(img, row, t, t0, xy, t1=1e9, **kw):
    """a teaching card from ui9, popped in; xy = its top left corner."""
    if t < t0 or t >= t1: return img
    k = (row, xy)
    if k not in _CD: _CD[k] = ui9.card_layer(**ui9.CARDS[row], x=xy[0], y=xy[1], **kw)
    ys, xs = np.where(_CD[k][..., 3] > 0.5); return card_in(img, _CD[k], t, t0, ((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2))
ROW13 = '2.13b' if BILI else '2.13'
CP = {'2.2': (60, 56), '2.9': (60, 610), '2.10': (60, 56), '2.11': (1230, 70), '2.13': (60, 420)}       # card corners, screen px
DATEL = ui9.date_layer(ui9.DATES['2.1'])
# ------------------------------------------------------------------ hits: contact drawing on the sound's frame, one impact frame, a jolt that dies in four frames, then stillness
def jolt(t, t0, amp, dx=1.0, dy=0.5):
    n = int(round((t - t0) * FPS)); k = [0, 1.0, -0.62, 0.34, -0.15][n] if 0 <= n <= 4 else 0.0; return (amp * dx * k, amp * dy * k)
def frames(t, t0): return int(round((t - t0) * FPS))
def still(t, t0, n=8): return t0 if 0 <= frames(t, t0) < n else t            # the camera itself stops on a hit
def lit(img): g = img.mean(2, keepdims=True); return np.clip((1 - g) * 1.5 - 0.35, 0, 1) * np.array([1.0, 0.98, 0.92], np.float32)   # the one impact frame
def mark(img, M, k, t, t0, lead=5 / FPS, hold_=0.95, fade=0.15):
    """the gold tone mark: drawn in the last frames before the contact, complete on the contact frame."""
    u = (t - t0 + lead) / lead
    if u <= 0 or t > t0 + hold_ + fade: return img
    return comp(img, ui9.tone_path_layer([pt(M, *q) for q in MARK[k]], t=min(1, u), w=26, fade=clamp01((t0 + hold_ + fade - t) / fade)))
def blk(t): return ease_io((t - GA0) / (RIB0 - GA0)) * 0.999
def pose(key, t, *ids, sh=(0, 0)): return cam(lids(key, t, *ids), BLK, blk(t), still(t, shot_at(t)[1]), sh)
def guard(t, lid, k, t1): img, M = pose('P0', t, lid); return mark(img, M, k, t, t1)
def S_g1(t, t0): return guard(t, '03', '1', JAB)
def S_g2(t, t0): return guard(t, '04', '2', UPP)
def S_g3(t, t0):
    img, M = pose('P0', t, '05'); return img
def S_jab(t, t0): img, M = pose('P1', t, sh=jolt(t, t0, 6)); return mark(img, M, '1', t, t0)
def S_upp(t, t0):
    img, M = pose('P2', t, sh=jolt(t, t0, 9, 0.3, -1.0)); img = mark(img, M, '2', t, t0)
    return lit(img) if frames(t, t0) == 0 else img
DL = DUP - DIP + 2 / FPS
def S_dip(t, t0): img, M = pose('P3', t); return mark(img, M, '3', t, DUP, lead=DL)
def S_g4(t, t0): img, M = pose('P0', t, '06'); return mark(mark(img, M, '3', t, DUP, lead=DL, hold_=0.45), M, '4', t, OVR)
# the beans: solid, outlined, thrown from the split in the sack (source px) and falling onto the mat
_r = np.random.default_rng(6); NB = 150
BEAN = dict(a=np.radians(_r.uniform(-165, -15, NB)), v=_r.uniform(120, 620, NB), x=_r.uniform(-45, 45, NB), y=_r.uniform(-70, 110, NB), d=_r.uniform(0, 0.55, NB) ** 1.2, f=_r.uniform(770, 985, NB), s=_r.uniform(4.6, 6.6, NB), c=_r.uniform(0.82, 1.06, NB), q=_r.uniform(0.2, 0.42, NB))
SPLIT = (935, 480)
def beans(img, M, t, t0):
    k = math.hypot(M[0, 0], M[1, 0]); im = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)); d = ImageDraw.Draw(im); G_ = 1500.0
    for i in range(NB):
        u = t - t0 - BEAN['d'][i]
        if u <= 0: continue
        vx, vy = math.cos(BEAN['a'][i]) * BEAN['v'][i], math.sin(BEAN['a'][i]) * BEAN['v'][i]; x0, y0, fl = SPLIT[0] + BEAN['x'][i], SPLIT[1] + BEAN['y'][i], BEAN['f'][i]
        tl = (-vy + math.sqrt(vy * vy + 2 * G_ * (fl - y0))) / G_                                  # when it lands
        if u < tl: x, y = x0 + vx * u, y0 + vy * u + G_ / 2 * u * u
        else:
            b = u - tl; v1 = (vy + G_ * tl) * BEAN['q'][i]; tb = 2 * v1 / G_; x = x0 + vx * tl + vx * 0.45 * min(b, tb); y = fl - max(0, v1 * b - G_ / 2 * b * b) if b < tb else fl      # one small bounce, then it lies there
        sx, sy = pt(M, x, y); r = BEAN['s'][i] * k * 0.62; c = BEAN['c'][i] * (0.55 + 0.45 * clamp01((1250 - x) / 500)); col = tuple(int(min(255, v * c)) for v in (226, 186, 116))
        d.ellipse([sx - r * 1.12 - 1.5, sy - r * 0.9 - 1.5, sx + r * 1.12 + 1.5, sy + r * 0.9 + 1.5], fill=(70, 44, 22)); d.ellipse([sx - r * 1.12, sy - r * 0.9, sx + r * 1.12, sy + r * 0.9], fill=col)
    return np.array(im).astype(np.float32) / 255
def S_ovr(t, t0):
    img, M = pose('P4', t, sh=jolt(t, t0, 14, 0.5, 1.0)); n = frames(t, t0)
    if n == 0: return lit(img)
    return mark(beans(img, M, t, t0 + 0.06), M, '4', t, t0)
# ------------------------------------------------------------------ the other shots
def S_mill(t, t0):
    img, M = shot('mill', 'mill', t)
    if t < DATE: return img
    k = back_out(clamp01((t - DATE) / 0.22)); return comp(img, DATEL, min(1, k * 1.5))
def S_hang(t, t0): return card(shot('hang', 'hang', t, '02')[0], '2.2', t, CARD2, CP['2.2'])
def S_rib(t, t0): return shot('rib', 'rib', t, '07')[0]
def S_glov(t, t0): return shot('glov', 'P0', t, '08')[0]
def S_try(t, t0): return shot('try', 'try', t, '09')[0]
def rays(img, M, p, t, t0, d=0.45, a=0.7, seed=4):
    if t - t0 >= d: return img
    x, y = pt(M, *p); m, col = focus_lines(t, 80, (0.42, 0.48), cx=x, cy=y, alpha=a * (1 - (t - t0) / d), seed=seed); return over(img, col, m)
def S_bop(t, t0):
    u = ease_io((still(t, t0) - t0) / (shot_end('bop') - t0)); img, M = shot('bop', 'bop', still(t, t0), u=u, sh=jolt(t, t0, 12, 1.0, 0.1))
    if frames(t, t0) == 0: return lit(img)
    return card(rays(img, M, (995, 270), t, t0), '2.9', t, CARD9, CP['2.9'])
def S_water(t, t0): return shot('water', 'water', t, '10')[0]
def S_slap(t, t0):
    i = SLAP1 if t >= SLAP1 - 1e-4 else t0; img, M = shot('slap', 'slap', still(t, i), u=0.5 if i == SLAP1 else 0.0, sh=jolt(t, i, 13, -1.0, 0.15))
    if frames(t, i) == 0: return lit(img)
    return rays(img, M, (770, 480), t, i, 0.36, seed=5 if i == t0 else 9)
def S_quilt(t, t0): return card(shot('quilt', 'quilt', t)[0], '2.10', t, CARD10, CP['2.10'])
def S_mama(t, t0): return card(shot('mama', 'mama', t, '11')[0], '2.11', t, CARD11, CP['2.11'])
def S_war(t, t0): return shot('war', 'warrior', t, '12')[0]
def S_war2(t, t0): return shot('war2', 'warrior', t, '12')[0]
def S_win(t, t0):
    key = 'window_s' if t >= L['13'] and not flap('13', t) else 'window'
    if t > end('13') + 0.05: key = 'window_s'
    img, M = cam(IM[key], C['win'], ease_out((t - t0) / (shot_end('win') - t0)), t, shake(t, t0, 10, 0.3, 6)); return card(img, ROW13, t, CARD13, CP['2.13'])
# 14: one, three, four.  The same three drawings, cropped so that what is hit is outside the frame (it is him)
CMB = {'P1': (566, 335, 2.10), 'P3': (562, 392, 2.10), 'P4': (540, 382, 2.40)}
def _nobeans(a):
    """the overhand without the beans that fly in front of the wall: in row 14 there is no sack."""
    m = np.zeros(a.shape[:2], np.uint8); r = a[440:660, 800:900]; m[440:660, 800:900] = ((r[..., 0] > 0.34) & (r[..., 0] - r[..., 2] > 0.14)) * 255
    return cv2.inpaint((np.clip(a, 0, 1) * 255).astype(np.uint8), cv2.dilate(m, np.ones((7, 7), np.uint8)), 5, cv2.INPAINT_TELEA).astype(np.float32) / 255
if 'P4' in IM: IM['P4c'] = _nobeans(IM['P4'])
def combo(key, t, t0, amp=0, k=None):
    a = CMB[key]; img, M = cam(IM['P4c' if key == 'P4' else key], (a, a), 0, t0, jolt(t, t0, amp)); return img if k is None else mark(img, M, k, t, t0, lead=3 / FPS, hold_=0.3, fade=0.08)
def S_cj(t, t0): return combo('P1', t, sn(C1), 7, '1')
def S_cd(t, t0): return combo('P3', t, sn(C3) + 2 / FPS, 0, '3')
def S_co(t, t0):
    img = combo('P4', t, t0, 14, '4c'); return lit(img) if frames(t, t0) == 0 else img
def S_down(t, t0):
    u = ease_out((t - t0) / (shot_end('down') - t0)); return shot('down', 'down', t, u=u, sh=jolt(t, t0, 10, 0.2, 1.0))[0]
def S_two(t, t0):
    return cam(IM['two_b'] if t >= BROW else lids('two', t, '15'), C['two'], U('two', t), t)[0]
