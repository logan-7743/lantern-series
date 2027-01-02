# ------------------------------------------------------------------ Ep09 scene 8 (陪, script rows 1-15).  Everything in source px is measured on the drawings (cams.json, Q below).
sys.path.insert(0, _R + '/ep09/ref/scripts')
import ui9
Q = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'quads.json')))           # measured corners: posters, the phone's glass, the two lenses, the glints
C = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cams.json')))             # camera moves: (centre x, centre y, zoom) at the start and the end of each shot
def poster(src, pic, quad):
    """ui9.on_paper on a wall in deep blue light: the blue would turn the yellow poster green, so most of the tint is taken out of the light first."""
    g = src.mean(2, keepdims=True); n = ui9.on_paper(src * .35 + g * np.float32([1.22, 1.16, 1.20]) * .65, pic, quad); m = np.zeros(src.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(quad)], 1); a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), .7)[..., None]; return src * (1 - a) + n * a
for _k in ('wide', 'mill', 'siyudoor', 'stay', 'glasses', 'lsay', 'nod', 'tlbowl'):                                                          # Casey's poster hangs on that wall since scene 3
    if Q.get('poster_' + _k) and _k in IM:
        _pp = cv2.GaussianBlur(ui9.poster_paper(), (0, 0), 16) if _k in ('glasses', 'lsay', 'nod', 'tlbowl') else ui9.poster_paper()        # out of focus behind the glasses, like the wall it hangs on
        for _s in ('', '_o'):
            if _k + _s in IM: IM[_k + _s] = poster(IM[_k + _s], _pp, Q['poster_' + _k])
def hold(t):
    """a camera held by hand in a still yard: a slow drift, nothing else moves."""
    return 0.07 * math.sin(2 * math.pi * t / 7.3), (2.6 * math.sin(2 * math.pi * t / 5.1), 2.0 * math.sin(2 * math.pi * t / 3.7 + 0.6))
def cam(src, name, u, t, sh=(0, 0)):
    a, b = C[name]; r, s = hold(t); return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), rot=r, sh=(s[0] + sh[0], s[1] + sh[1]))
def shot(name, key, t, *ids, u=None, sh=(0, 0)): return cam(lids(key, t, *ids), name, U(name, t) if u is None else u, t, sh)
def gold_glint(img, x, y, t, t0, s):
    u = (t - t0) / 0.75
    if u < 0 or u > 1: return img
    m = np.zeros((H, W), np.float32); star(m, x, y, s * math.sin(math.pi * u), 0.0); return over(over(img, np.float32([1, .78, .3]), np.clip(cv2.GaussianBlur(m, (0, 0), 8), 0, 1)), np.float32([1, .93, .68]), m)
def steam(img, M, src_pts, t, seed=0, a=0.10):
    """a few slow wisps, anchored to the rim of the bowl in the drawing."""
    m = np.zeros((H // 2, W // 2), np.float32)
    for i, (x, y, w) in enumerate(src_pts):
        for k in range(3):
            u = (t * 0.28 + k / 3 + 0.17 * i + seed) % 1.0; px = x + w * (k - 1) * 0.5 + 9 * math.sin(t * 1.1 + k * 2 + 5 * u); X, Y = pt(M, px, y - 95 * u); s = float(np.linalg.norm(M[0, :2]))
            cv2.ellipse(m, (int(X / 2), int(Y / 2)), (int((7 + 15 * u) * s / 2), int((20 + 16 * u) * s / 2)), 12 * math.sin(t + k), 0, 360, 0.55 * math.sin(math.pi * u), -1, cv2.LINE_AA)
    m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 9), (W, H)); return over(img, np.float32([.86, .90, 1.0]), np.clip(m, 0, 1) * a * 3)
# ------------------------------------------------------------------ rows 1-5
def S_wide(t, t0): return shot('wide', 'wide', t)[0]
def S_two(t, t0): img, M = shot('two', 'two', t, '01'); return steam(img, M, Q['steam_two'], t)
def S_glov(t, t0): return shot('glov', 'gloves', t)[0]
def S_lsay(t, t0): return shot('lsay', 'lsay', t, '03')[0]
def S_bowl(t, t0): img, M = shot('bowl', 'tlbowl', t); return steam(img, M, Q['steam_bowl'], t, 0.4)
COUNTER = ui9.counter_layer(new=9, old=8, at=(64, 60))
def S_hear(t, t0):
    img = shot('hear', 'lhear', t)[0]; return img if t < COUNT else comp(img, COUNTER, min(1, (t - COUNT) / 0.12))
# ------------------------------------------------------------------ rows 6-7
CARD_L = ui9.card_layer(**ui9.CARDS['8.6'], x=Q['card'][0], y=Q['card'][1])
def _mid(l): ys, xs = np.where(l[..., 3] > .5); return (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
CARD_M = _mid(CARD_L)
def S_tiema(t, t0): return card_in(shot('tiema', 'tiema', t, '06')[0], CARD_L, t, CARD_PEI, CARD_M)
def S_ans(t, t0):
    img, M = shot('ans', 'lhear', t, '07')
    for i, (x, y, s) in enumerate(Q['glints']): img = gold_glint(img, *pt(M, x, y), t, SPARK + 0.14 * i, s)
    return img
def S_nod(t, t0):
    v = t - NODT; d = 0 if v < 0 else 26 * math.sin(math.pi * clamp01(v / 0.62)) ** 2                    # the nod: the picture dips once and comes back
    return shot('nod', 'nod', t, sh=(0, d))[0]
def S_mill(t, t0): return shot('mill', 'mill', t)[0]
# ------------------------------------------------------------------ rows 8-11: the message
def S_door(t, t0): return shot('door', 'siyudoor', t)[0]
def S_stay(t, t0): return shot('stay', 'stay', t)[0]
def _tall(p, col):                       # the shared screens are 1000x1500, his phone is longer: the same background above and below
    h = round(1000 * Q['phone_ratio']); out = np.empty((h, 1000, 3), np.float32); out[:] = np.float32(col); y = (h - 1500) // 2; out[y:y + 1500] = p; return out
_gl = None
def on_phone(pic):
    """light from the glass: the picture replaces the drawn blank screen, rounded corners and frame stay as drawn."""
    global _gl
    src = IM['phone']; h, w = src.shape[:2]; q = np.float32(Q['phone']); ph, pw = pic.shape[:2]; k = pw / math.dist(q[0], q[1])
    if _gl is None:
        m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.int32(q)], 1); m &= (src.mean(2) > 0.40).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); _gl = cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), .7)[..., None]
    Mq = cv2.getPerspectiveTransform(np.float32([[0, 0], [pw, 0], [pw, ph], [0, ph]]), q); p = cv2.warpPerspective(cv2.GaussianBlur(pic, (0, 0), max(.01, k * .35)), Mq, (w, h), borderMode=cv2.BORDER_REPLICATE); return src * (1 - _gl) + p * _gl
def _paper_tall():
    """the ticket, with the app's dark foot under the last row: the captions land there, and white on white does not read."""
    out = _tall(ui9.eticket_paper(), ui9.eticket_paper()[1400:1490, 20:980].mean((0, 1))); out[1655:] = np.float32([22, 36, 61]) / 255 * (255 if out.max() > 1.5 else 1); return out
_VC = {}
def voice_scr(p):
    k = round(p * 52)
    if k not in _VC: v = ui9.voice_message_screen(k / 52); _VC[k] = on_phone(_tall(v, v[5, 5]))
    return _VC[k]
def S_phone(t, t0): return cam(voice_scr(clamp01((t - PLAY) / MSG_D)), 'phone', U('phone', t), t)[0]
def S_done(t, t0): return cam(voice_scr(clamp01((t - PLAY) / MSG_D)), 'done', U('done', t), t)[0]
def S_face(t, t0): return shot('face', 'lface', t)[0]
_TK = []
def S_tick(t, t0):
    if not _TK: _TK.append(on_phone(_paper_tall()))
    return cam(_TK[0], 'tick', U('tick', t), t)[0]
def S_siyu(t, t0): return shot('siyu', 'siyu', t)[0]
# ------------------------------------------------------------------ rows 12-15
def S_mom(t, t0): return shot('mom', 'lface', t, '12')[0]
def S_zhe(t, t0): return shot('zhe', 'siyu', t, '13')[0]
_two = ui9.two_lens_layer(1, 1); NAME_L = np.zeros_like(_two); NAME_L[755:905] = _two[755:905]          # across both: 安守仁 · 预测：？？？  (the lenses themselves are the drawn ones)
NAME_L = np.roll(NAME_L, Q['name_dy'], 0)
_GO = []
def S_glas(t, t0):
    if not _GO:                                                                                         # the glass turns dark behind its writing (the yellow door is behind the left lens), inside the drawn frame
        m = np.zeros(IM['glasses'].shape[:2], np.uint8)
        for g in ('glassL', 'glassR'): cv2.fillPoly(m, [np.int32(Q[g])], 1)
        a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), .9)[..., None]; dk = IM['glasses'] * (1 - a * .80); lit = ui9.lenses_on(dk, Q['lensL'], Q['lensR'], 1.0); k = np.clip(((lit - dk).max(2, keepdims=True) - .05) / .12, 0, 1) * a; _GO.append(dk * (1 - k) + lit * k)      # only the letters and their glow, only on the glass: the panel behind them is a rectangle and showed past the curved rim
    v = t - LIT; on = 0.0 if v < 0 else (0.55 if v < 0.06 else 0.15 if v < 0.12 else min(1.0, 0.55 + (v - 0.12) * 2.2))        # it flickers on by itself
    src = IM['glasses'] * (1 - on) + _GO[0] * on; img = cam(src, 'glas', U('glas', t), t)[0]
    return img if t < NAME else comp(img, NAME_L, min(1, (t - NAME) / 0.16))
def S_stand(t, t0): return shot('stand', 'stand', t)[0]
def S_black(t, t0): return np.zeros((H, W, 3), np.float32)
_EC = {}
def _words(pg, t, t0):
    k = int(clamp01((t - t0 - 0.2) / (0.05 * len(ui9.PAGES[pg]))) * len(ui9.PAGES[pg]))
    if (pg, k) not in _EC: _EC.clear(); _EC[(pg, k)] = ui9.words_screen(pg, k)
    return _EC[(pg, k)]
def S_endc(t, t0): return _words(0, t, t0) * smooth((t - t0) / 0.3)
def S_endc2(t, t0): return _words(1, t, t0)
_END = ui9.end_screen()
def S_title(t, t0): return _END * smooth((t - t0) / 0.35)
