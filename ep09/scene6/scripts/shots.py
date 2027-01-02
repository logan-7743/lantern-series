# ------------------------------------------------------------------ measured on the drawings (source px)
C = {}      # camera moves: (centre x, centre y, zoom) at the start and the end of the shot: filled in below
Q = {}      # quads of blank papers and screens: top left, top right, bottom right, bottom left
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "measured.py")).read())
fix_drawings()                                                                                         # small repairs in source px (measured.py)
for _k, _p in OPENS.items(): IM[_k + '_o'] = patch_on(IM[_k], _p)
IM['two_l'] = patch_on(IM['two'], 'twol_open'); IM['two_r'] = patch_on(IM['two'], 'twor_open')         # one drawing, two speakers
for _k, _x, _y, _r in CORNERS:                                                                         # the end of the old closed mouth line beside three of the open mouths: filled with the skin round it
    _b = (IM[_k][_y - 16:_y + 16, _x - 16:_x + 16] * 255).astype(np.uint8); _m = np.zeros((32, 32), np.uint8); cv2.circle(_m, (16, 16), _r, 255, -1); IM[_k][_y - 16:_y + 16, _x - 16:_x + 16] = cv2.inpaint(_b, _m, 3, cv2.INPAINT_TELEA).astype(np.float32) / 255
def hold(t):
    """a camera held by hand: a slow drift, nothing else moves."""
    return 0.07 * math.sin(2 * math.pi * t / 7.3), (2.4 * math.sin(2 * math.pi * t / 5.1), 1.8 * math.sin(2 * math.pi * t / 3.7 + 0.6))
def cam(src, name, u, t, sh=(0, 0)):
    a, b = C[name]; r, s = hold(t); return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), rot=r, sh=(s[0] + sh[0], s[1] + sh[1]))
def shot(name, key, t, *ids, u=None): return cam(lids(key, t, *ids), name, U(name, t) if u is None else u, t)
def sq(M, quad): return tuple(pt(M, *p) for p in quad)
def printed(img, M, pic, quad, **k): return np.clip(X.on_paper(img, pic, sq(M, quad), **k), 0, 1)        # printed at output size, so it stays sharp under the camera; the drawing's own light stays on it
def screen_in(img, M, ui, quad, a=1.0, r=0.07, cover=None):
    """a phone screen: it shines, so it is laid on, not multiplied.  Corners rounded.  cover = source-size mask of whatever lies in front of it."""
    h, w = ui.shape[:2]; q = np.float32(sq(M, quad)); P_ = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), q); k = w / max(1, math.dist(q[0], q[1])); m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], int(w * r), fill=255)
    lay = cv2.warpPerspective(cv2.GaussianBlur(ui, (0, 0), max(.01, k * .38)), P_, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); al = cv2.warpPerspective(np.array(m).astype(np.float32) / 255, P_, (W, H))[..., None] * a
    if cover is not None: al = al * (1 - cv2.warpAffine(cover, M, (W, H), flags=cv2.INTER_LINEAR)[..., None])
    return img * (1 - al) + lay * al
def grade(img, m, lift=(0, 0, 0)): return np.clip(img * np.array(m, np.float32) + np.array(lift, np.float32), 0, 1)
def bright(img, g): return np.clip(img, 1e-4, 1) ** g                                                  # the drawings are darker than the rest of the episode: lift the middle, keep the blacks
def fit_ui(ui, quad):
    """the same shape as the drawn screen, its bottom filled with the screen's own last row."""
    r = math.dist(quad[0], quad[3]) / math.dist(quad[0], quad[1]); h = int(ui.shape[1] * r); return ui[:h] if ui.shape[0] >= h else np.vstack([ui, np.repeat(ui[-1:], h - ui.shape[0], 0)])
_UI = {}
def call_ui(state, t, quad, lids_=()):
    """Rex on the line: the clock runs and the bars move only while he speaks."""
    talk = int(twos(t) * 12) + 1 if any(l in L and L[l] <= t <= L[l] + speech_end(l) for l in lids_) else None; key = (state, int(t - CALL0) + 1 if state == 'talk' else 0, talk, quad)
    if key not in _UI:
        if len(_UI) > 40: _UI.clear()
        _UI[key] = fit_ui(X.call_screen(state, max(1, key[1]), talk=talk), quad)
    return _UI[key]
REXL = ('04', '05', '07', '10', '12', '13')
FINE_UI = fit_ui(X.notice_screen('fine'), Q['board'])
CARD_3 = X.card_layer(**X.CARDS['6.3'], **CARDXY['6.3']); CARD_15 = X.card_layer(**X.CARDS['6.15'], **CARDXY['6.15'])
STAT = X.status_layer(365, 6)
DP = {n: X.deal_paper(n) for n in (1, 2, 3)}
def pov(img, st): return glow_layer(comp(img * (1 - LENSV), POVLAY), st, 1.0, 0.5)
def card15(img, t): return card_in(img, CARD_15, t, CARD15, CARDC['6.15'])
# ------------------------------------------------------------------ shots
def S_fine(t, t0):
    j = 2.6 * math.sin(t * 150) if t < 0.38 else 0; img, M = cam(IM['board'], 'fine', U('fine', t), t, (j, 0)); return pov(screen_in(img, M, FINE_UI, Q['board']), STAT)
def S_group(t, t0): return bright(shot('group', 'group', t)[0], 0.86)
def S_two(t, t0): return bright(cam(IM['two_l'] if flap('02', t) else IM['two'], 'two', U('two', t), t)[0], 0.86)
def S_si3(t, t0):
    return card_in(bright(cam(IM['two_r'] if flap('03', t) else IM['two'], 'si3', U('si3', t), t)[0], 0.86), CARD_3, t, CARD3, CARDC['6.3'])
def _board(name, t, state, *l, jit=0):
    img, M = cam(IM['board'], name, U(name, t), t, (jit, 0)); return screen_in(img, M, call_ui(state, t, Q['board'], l), Q['board'])
def S_ring(t, t0): return _board('ring', t, 'ring', jit=2.8 * math.sin(t * 150) if (t - t0) % 0.62 < 0.40 else 0)
def S_call(t, t0): return _board('call', t, 'talk', '04')
def S_clv(t, t0):
    img, M = cam(IM['board'], 'clv', ease_out((t - t0) / (shot_end('clv') - t0)), t); img = screen_in(img, M, call_ui('talk', t, Q['board'], ('04',)), Q['board'])
    u = clamp01((t - t0 - 0.25) / 0.9); a, b = EDGE; p = pt(M, lerp(a[0], b[0], u), lerp(a[1], b[1], u)); return sparkle_glint(img, *p, t, t0 + 0.45, 120)
def S_lis(t, t0): return bright(shot('lis', 'hard', t)[0], 0.86)
def S_ma(t, t0):
    img, M = shot('ma', 'ma_tea', t, u=ease_io(clamp01((t - t0 - 0.75) / 1.0)) * 0.95 + 0.05 * (t - t0) / (shot_end('ma') - t0));      # the cup she fills for the phone, then up to her kind face
    img = bright(img, 0.90); img = screen_in(img, M, call_ui('talk', t, Q['tea'], ('05',)), Q['tea']); return steam(img, t, *pt(M, *CUP), w=46, h=150, a=0.22, seed=3)
def S_hard(t, t0): return bright(shot('hard', 'hard', t, '06')[0], 0.86)
def S_call2(t, t0): return _board('call2', t, 'talk', '07')
def S_hand(t, t0): return bright(shot('hand', 'hard', t, u=ease_out((t - t0) / 1.6) * 0.8 + 0.2 * (t - t0) / (shot_end('hand') - t0))[0], 0.86)
def _pick(name, t, state, *l, jit=0):
    img, M = cam(IM['pick'], name, U(name, t), t, (jit, 0)); return screen_in(bright(img, 0.9), M, call_ui(state, t, Q['pick'], l), Q['pick'])
def S_pick(t, t0): return _pick('pick', t, 'talk')
def S_sph(t, t0): return bright(shot('sph', 'si_phone', t, '08')[0], 0.80)
def S_sph2(t, t0): return bright(shot('sph2', 'si_phone', t, '08')[0], 0.80)
def S_lgb(t, t0): return bright(shot('lgb', 'lg_bai', t)[0], 0.86)
def S_bai(t, t0): return bright(shot('bai', 'lg_bai', t)[0], 0.86)
def S_wr(t, t0): return bright(shot('wr', 'si_write', t, '09')[0], 0.84)
def S_wr2(t, t0): return bright(shot('wr2', 'si_write', t, '09')[0], 0.84)
def _deal(name, t, n):
    img, M = shot(name, 'deal', t); return printed(bright(img, 0.9), M, DP[n], Q['deal'])
def S_deal1(t, t0): return _deal('deal1', t, 1)
def S_pick2(t, t0): return _pick('pick2', t, 'talk', '10')
def S_look(t, t0): return bright(shot('look', 'si_look', t)[0], 0.84)
def S_logl(t, t0): return bright(shot('logl', 'lg_bai', t)[0], 0.86)
def S_off(t, t0): return bright(shot('off', 'lg_off', t, '11', u=ease_io(clamp01((t - t0 - 0.55) / 0.75)) * 0.94 + 0.06 * (t - t0) / (shot_end('off') - t0))[0], 0.86)      # the glasses on the board, then up to his face
def S_deal2(t, t0): return _deal('deal2', t, 2)
def S_pick3(t, t0): return _pick('pick3', t, 'talk', '12')
def S_blk(t, t0): return bright(shot('blk', 'blank', t)[0], 0.88)
def S_deal3(t, t0): return _deal('deal3', t, 3)
def S_blk2(t, t0): return bright(shot('blk2', 'blank', t, '14')[0], 0.88)
def S_sdl(t, t0): return card15(bright(shot('sdl', 'si_deal', t, '15')[0], 0.84), t)
def S_over(t, t0): return card15(_pick('over', t, 'talk' if t < HANG else 'over', jit=2.0 if HANG <= t < HANG + 0.1 else 0), t)
def S_water(t, t0):
    img, M = shot('water', 'water', t); img = bright(img, 0.9); m = np.zeros((H, W), np.float32); wx, wy = WRIST       # she shakes: small quick rings round the wrist, the hand itself is the held drawing
    for i in range(5):
        u = ((t - t0) * 1.9 + i / 5) % 1.0; cx, cy = pt(M, wx, wy); k = M[0, 0]; rx = (70 + 190 * u) * k; j = 2.0 * math.sin(t * 60 + i); cv2.ellipse(m, (int(cx + j), int(cy)), (int(rx), int(rx * RIPK)), 0, 0, 360, (1 - u) ** 1.3 * 0.55, max(1, int(3.2 * (1 - u))), cv2.LINE_AA)
    m = cv2.GaussianBlur(m, (0, 0), 1.2) * cv2.warpAffine(WATERM, M, (W, H), flags=cv2.INTER_LINEAR); return card15(np.clip(img + m[..., None] * np.float32([1.0, 0.92, 0.78]) * 0.6, 0, 1), t)
def S_forty(t, t0): return bright(shot('forty', 'forty', t, '16')[0], 0.86)
def S_tl(t, t0):
    img, M = shot('tl', 'tielan', t, '17'); img = bright(img, 0.86); u = (t - t0 - 0.02) / 0.56                                # one opaque cut-out, moved rigidly: out of her open hand, toward him, out of the picture
    if 0 <= u < 1: a = pt(M, *PALM); x = lerp(a[0], FLYTO[0], u); y = lerp(a[1], FLYTO[1], u) - 1150 * u * (1 - u); img = paste(img, GLR, GLA, x, y, lerp(0.34, 1.7, u * u), rot=-30 + 260 * u)
    return img
def S_fin(t, t0):
    """the same cut-out pair, lying on the counter in front of him, with its shadow."""
    img, M = cam(IM['forty'], 'fin', ease_out((t - t0) / 1.4), t); img = bright(img, 0.80); k = M[0, 0]; x, y = pt(M, *LIE); w, h = GLR.shape[1], GLR.shape[0]; s = 172 * k / w
    sh = np.zeros((H, W), np.float32); cv2.ellipse(sh, (int(x + 6 * k), int(y + 34 * k)), (int(92 * k), int(17 * k)), 2, 0, 360, 1.0, -1, cv2.LINE_AA); img = img * (1 - 0.72 * cv2.GaussianBlur(sh, (0, 0), 5 * k)[..., None])
    big = cv2.copyMakeBorder(np.dstack([GLR, GLA]), 60, 60, 60, 60, cv2.BORDER_CONSTANT); R = cv2.getRotationMatrix2D((w / 2 + 60, h / 2 + 60), -14, 1.0)
    g = cv2.warpAffine(big, R, (w + 120, h + 120), flags=cv2.INTER_LINEAR); g = cv2.resize(g, None, fx=1.0, fy=0.66, interpolation=cv2.INTER_AREA)                       # seen from a little above: flatter than in the air
    return paste(img, np.clip(g[..., :3] ** 0.94 * np.float32((1.06, 1.0, 0.92)), 0, 1), g[..., 3], x, y, s)
