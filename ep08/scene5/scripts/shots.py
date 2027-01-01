# ------------------------------------------------------------------ Ep08 scene 5 shots.  Cameras (cams.py): (centre x, centre y, zoom) in source px, start -> end
C = {}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cams.py')).read())
def sway(t):
    """a hand-held camera: every shot drifts a little, always."""
    return 0.16 * math.sin(2 * math.pi * t / 5.1), (7.0 * math.sin(2 * math.pi * t / 3.7 + 0.6), 5.0 * math.sin(2 * math.pi * t / 2.9))
def cam(src, name, u, t, sh=(0, 0), k=1.0):
    q = 2 if src.shape[1] > 2000 else 1                                         # printed plates are kept at twice the drawing's size, so the letters stay sharp
    a, b = C[name]; r, s = sway(t); return view(src, q * lerp(a[0], b[0], u), q * lerp(a[1], b[1], u), lerp(a[2], b[2], u) * 1.012, rot=r * k, sh=(s[0] * k + sh[0], s[1] * k + sh[1]))
def up2(a): return np.clip(cv2.resize(a, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC), 0, 1)
def q2(quad): return tuple((2 * x, 2 * y) for x, y in quad)
def V(name, t): return 0.35 * U(name, t) + 0.65 * clamp01((t - shot_start(name)) / (shot_end(name) - shot_start(name)))      # mostly linear: the push never stops at the ends
def VF(name, t): u = clamp01((t - shot_start(name)) / (shot_end(name) - shot_start(name))); return 0.62 * ease_out(u * 3.2) + 0.38 * u      # an action beat: a fast lurch in, then a slow drift
def gold_spark(img, x, y, t, t0, s=70):
    u = (t - t0) / 0.6
    if u < 0 or u > 1: return img
    k = math.sin(math.pi * u) ** 0.7; m = np.zeros((H, W), np.float32); star(m, x, y, s * k, 0.0); star(m, x + s * 0.7, y - s * 0.45, s * 0.35 * k, 0.0)
    img = np.clip(img + cv2.GaussianBlur(m, (0, 0), 10)[..., None] * GOLDC * 1.6, 0, 1); img = over(img, np.array([0.95, 0.66, 0.12], np.float32), cv2.dilate(m, np.ones((5, 5), np.uint8)))
    return over(img, np.array([1.0, 0.95, 0.70], np.float32), m)
def fl(img, t, a, seed, inner=(0.86, 0.8), cx=960, cy=480):
    if a <= 0: return img
    m_, c_ = focus_lines(t, alpha=a, seed=seed, inner=inner, cx=cx, cy=cy); return over(img, c_, m_)
_L = {}
def lay(key, fn):
    if key not in _L: _L[key] = fn()
    return _L[key]
def live(img, t):
    """直播中 · 在线 N万 on neutral roof shots: 300万, then it climbs to 410万 while the comments come in (row 9)."""
    n = 300 if t < COMM0 else int(round(lerp(300, 410, ease_out((t - COMM0 - 0.2) / 1.7)))) if t < COMM0 + 2.2 else 410
    return comp(img, lay(('live', n), lambda: ui8.live_layer(f'{n}万')))
def note(img, en, a=1.0):
    """English for a sign or a screen, at the height of the caption's English line; only while nobody speaks."""
    def mk():
        def dr(im, d): d.text((W / 2, H - 66), en, font=font('song', 38), fill=(255, 252, 245, 255), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, 215))
        return rgba_layer(dr)
    return comp(img, lay(('note', en), mk), a)
def card(img, key, t, t0, t1, xy):
    if t < t0 or t >= t1: return img
    L_ = lay(('card', key, xy), lambda: ui8.card_layer(**ui8.CARDS[key], x=xy[0], y=xy[1], hs={'5.2': 60, '5.6': 85, '5.10': 78}.get(key, 92))); ys, xs = lay(('cardbox', key, xy), lambda: np.where(L_[..., 3] > 0.5)); return card_in(img, L_, t, t0, ((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2))
def N(key, name, t, lid=None, sh=(0, 0), v=V): return live(cam(lids(key, t, lid) if lid else IM[key], name, v(name, t), t, sh)[0], t)
# ------------------------------------------------------------------ printed plates (made once): the notice, the sheet, the contract, the number
_SRC = {}
def src(key):
    if key not in _SRC: _SRC[key] = MK[key]()
    return _SRC[key]
def wquad(q, w=1500): return (w, int(w * (math.dist(q[0], q[3]) + math.dist(q[1], q[2])) / (math.dist(q[0], q[1]) + math.dist(q[3], q[2]))))
def keep(plate, key):
    """hands on a paper stay in front of the print: mask from the drawing's own colours (prep_hands.py)."""
    p = G + f'layers/{key}_hand.png'
    if not os.path.exists(p): return plate
    m = cv2.GaussianBlur(up2(rd(p)[..., 0]), (0, 0), 1.2)[..., None]; return plate * (1 - m) + up2(IM[key]) * m
def mk_poster(): return keep(ui8.on_paper(up2(IM['poster']), ui8.street_poster_bili() if BILI else ui8.street_poster(), q2(Q['poster'])), 'poster')
def square_contract():
    """ui8's Boss Lei contract is tall and the drawn sheet is nearly square: the same print, its blocks moved together (nothing is stretched), clear of her pen hand"""
    c = ui8.contract_paper('lei'); w, h = 1250, 1215; o = np.array(ui8._paper(w, h, seed=3).convert('RGB')).astype(np.float32) / 255; o[:150] = c[8, 8]; o[0:290, 125:1125] = c[0:290]; y = 300
    for a, b in ((322, 438), (640, 930), (1230, 1345)): o[y:y + b - a, 95:1055] = c[a:b, 40:1000]; y += b - a + 24
    return o
def mk_paper(): return keep(ui8.on_paper(up2(IM['ins_paper']), square_contract(), q2(Q['paper'])), 'ins_paper')
def mk_hand(): return keep(ui8.on_paper(up2(IM['hand']), ui8.number_paper('088'), q2(Q['hand'])), 'hand')
def wall_poster(plate, quad, mask, key):
    """the 1986 film poster on the hut wall, behind whoever stands in front of it"""
    out = ui8.on_paper(plate, ui8.poster_paper(), quad)
    if not mask: return out
    m = cv2.GaussianBlur(cv2.resize(rd(G + f'layers/{mask}.png')[..., 0], plate.shape[1::-1]), (0, 0), 0.8)[..., None]; return out * (1 - m) + plate * m
def mk_queue():
    pic = ui8.sheet_screen([], viewers='300万', size=wquad(Q['queue'])); h, w = pic.shape[:2]; im = Image.fromarray((pic * 255).astype(np.uint8)); ui8._lantern(ImageDraw.Draw(im), w / 2, h * 0.56, h * 0.46, (255, 205, 90), 12)
    p = up2(IM['queue']); m = cv2.GaussianBlur(cv2.resize(rd(G + 'layers/queue_mask.png')[..., 0], p.shape[1::-1], interpolation=cv2.INTER_LINEAR), (0, 0), 3.0) > 0.5; h_ = np.zeros(m.shape, np.uint8); [cv2.fillPoly(h_, [np.int32(np.array(q_) * 32)], 1, cv2.LINE_8, 4) for q_ in ([(401.5, 460), (400.8, 453.5), (403, 450), (405.4, 449), (406.2, 446.6), (408, 446.2), (409.6, 448), (409.2, 454.5), (413.5, 462), (404, 463)], [(411, 453), (413.5, 451.8), (416.3, 455), (416.4, 461), (413.5, 460), (413.5, 456.5), (411, 455)])]; m |= h_ > 0; a = ui8.on_cloth(p, np.array(im).astype(np.float32) / 255, q2(Q['queue']), person=m); return wall_poster(a, q2(Q['queue_poster']), 'queue_poster', 'queue')
def sheet_pic(row, n, viewers):
    """the picture on the sheet with the first n lines on; the others wait in the dark"""
    k = ui8.SHEET[row]; pic = ui8.sheet_screen(**k, viewers=viewers, size=wquad(Q['screen'])).copy(); rows = k.get('rows') or []; y0 = 134
    if rows and n < len(rows): h, w = pic.shape[:2]; g = (h - y0) / len(rows); pic[int(y0 + g * n):h - 20, 22:w - 22] = pic[int(y0 + 4), 40]
    return pic
def night(img, tint=(0.20, 0.30, 0.60), keep=0.30, lamp=0.0):
    """grade a sunset drawing to the blue night of the 088 and stone shots: most of its own colour goes, the rest turns blue.  lamp: how much of a small warm light survives"""
    l = (img @ np.float32([0.30, 0.59, 0.11]))[..., None]; o = (img * keep + l * (1 - keep)) * np.float32(tint) + np.float32([0.004, 0.008, 0.022])
    return np.clip(o, 0, 1)
def screen(row, n, viewers):
    key = ('sheet', row, n, viewers)
    if key not in _SRC:
        red = ui8.SHEET[row].get('red'); bright = src('screen2'); base = night(bright, (0.095, 0.19, 0.37), 0.25) if red else bright
        a = ui8.on_cloth(bright, sheet_pic(row, n, viewers), q2(Q['screen'])); m = np.zeros(a.shape[:2], np.float32); cv2.fillPoly(m, [np.int32(q2(Q['screen']))], 1.0)
        if red: m3 = cv2.GaussianBlur(m, (0, 0), 0.8)[..., None]; glow = cv2.GaussianBlur(m, (0, 0), 130)[..., None]; a = np.clip(base * (1 - m3) + base * glow * np.float32([0.8, 0.05, 0.03]) * (1 - m3) + a * m3 * 1.12, 0, 1)
        _SRC[key] = a
    return _SRC[key]
def mk_oh(): return wall_poster(IM['crowd_oh'], Q['crowd_poster'], 'crowd_poster', 'crowd_oh')
def mk_quiet():
    """deeper dusk than the drawing (the next shots are night); the bulb over the door keeps its light"""
    a = wall_poster(IM['quiet'], Q['quiet_poster'], None, 'quiet'); h, w = a.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); k = (0.85 * np.exp(-(((xx - BULB[0]) ** 2 + (yy - BULB[1]) ** 2) / (2 * 75 ** 2))) * np.clip((yy - ROOF) / 14, 0, 1))[..., None]
    return night(a, (0.50, 0.50, 0.80), 0.55) * (1 - k) + a * k
def mk_stone(): return wall_poster(IM['stone'], Q['stone_poster'], None, 'stone')
MK = {'stone': mk_stone, 'oh': mk_oh, 'quiet': mk_quiet, 'screen2': lambda: up2(IM['screen']), 'poster': mk_poster, 'paper': mk_paper, 'hand': mk_hand, 'queue': mk_queue}
# ------------------------------------------------------------------ shots, in order
def S_poster(t, t0): return note(cam(src('poster'), 'poster', V('poster', t), t)[0], "Don't believe it? Come up. The roof. No door. Come hit Hard Bro. Free." if not BILI else "Don't believe it? Come up. The roof. No door. Come hit Eagle Bro. Free.")
def S_queue(t, t0): return cam(src('queue'), 'queue', V('queue', t), t)[0]                      # the sheet itself says 直播中 · 在线 300万
def S_fam(t, t0): return cam(lids('si_fam', t, '02'), 'fam', V('fam', t), t)[0]            # her raised hand is where the live counter would sit; the sheet has just shown it
def S_stairs(t, t0): return card(cam(IM['stairs_w'], 'stairs', V('stairs', t), t)[0], '5.2', t, CARD2, 99, POS['5.2'])
def S_rider(t, t0): return N('rider', 'rider', t, '03')
def sheet_shot(name, row, t, t0, steps, viewers, en, v=V, sh=(0, 0)):
    n = sum(t >= t0 + s for s in steps); img = cam(screen(row, n, viewers), name, v(name, t), t, sh)[0]
    for s in steps:
        if 0 <= t - t0 - s < 0.10: img = np.clip(img * 1.10, 0, 1)
    return note(img, en) if en else img
def S_sh3(t, t0): return sheet_shot('sh3', '5.3', t, t0, (0.0, 0.42, 0.84), '300万', 'Prediction: right hand, then checks his phone. 100%')
def S_punch(t, t0):
    img = N('punch', 'punch', t, None, shake(t, t0 + 0.04, 16, 0.25, 3), VF); u = (t - t0) / 0.30
    if u < 1: m, c = speed_lines_h(t, 46, 0.55 * (1 - u), 5); m[:, :] *= np.clip(1 - np.abs(np.arange(H)[:, None] - 470) / 420, 0, 1); img = over(img, c, m)
    return img
def S_rph(t, t0): return cam(IM['rider_ph'], 'rph', V('rph', t), t)[0]            # no live counter: his helmet is in that corner
def S_oh(t, t0): return fl(live(cam(src('oh'), 'oh', VF('oh', t), t, shake(t, t0, 8, 0.3, 8))[0], t), t, 0.45 * clamp01(1.4 - (t - t0)), 4)
def S_dama(t, t0): return cam(lids('dama_roll', t, '05'), 'dama', V('dama', t), t)[0]            # no live counter in her two shots: her curls are in that corner
def S_sh5(t, t0): return sheet_shot('sh5', '5.5', t, t0, (0.0, 0.36), '300万', 'Prediction: a slap, left cheek. 100%')
def S_face(t, t0): return card(cam(lids('lg_face', t, '06'), 'face', VF('face', t), t)[0], '5.6', t, CARD6, 99, POS['5.6'])
def S_duck(t, t0):
    img, M = cam(IM['duck'], 'duck', VF('duck', t), t, shake(t, t0, 12, 0.25, 2)); x, y = pt(M, *SPARK); img = gold_spark(img, x, y, t, SPARK6, 90); return card(img, '5.6', t, CARD6, 99, POS['5.6'])
def S_sh7(t, t0): return sheet_shot('sh7', '5.7', t, t0, (0.0,), '300万', 'Prediction: ???', VF, shake(t, t0, 14, 0.5, 6))
def S_slap(t, t0):
    u = t - t0; img, M = cam(IM['slap'], 'slap', VF('slap', t), t, shake(t, t0, 34, 0.45, 7)); x, y = pt(M, *SLAPPT); img = fl(img, t, 0.75 * clamp01(1.3 - u / 0.8), 9, (0.62, 0.62), x, y)
    if u < 0.5:
        k = back_out(clamp01(u / 0.10)) * (1 - clamp01((u - 0.28) / 0.22)); m = np.zeros((H, W), np.float32); r = np.random.default_rng(3)
        for i in range(9): a = 2 * math.pi * i / 9 + 0.3; r0, r1 = 120 * k, (190 + 90 * r.random()) * k; w_ = 0.055; cv2.fillConvexPoly(m, np.int32([[x + math.cos(a - w_) * r0, y + math.sin(a - w_) * r0], [x + math.cos(a) * r1, y + math.sin(a) * r1], [x + math.cos(a + w_) * r0, y + math.sin(a + w_) * r0]]), 1.0, cv2.LINE_AA)
        img = over(img, np.array([0.35, 0.05, 0.03], np.float32), cv2.dilate(m, np.ones((7, 7), np.uint8))); img = over(img, np.array([1, 0.93, 0.55], np.float32), m)
    if u < 0.09: img = flash(img, 0.75)
    return live(img, t)
def S_dtwo(t, t0): return cam(lids('dama_two', t, '08'), 'dtwo', V('dtwo', t), t)[0]
def S_cheek(t, t0): return N('lg_cheek', 'cheek', t)
COMM = [('总不能都收钱了吧？！', "They can't ALL be paid off!"), ('灯是真的', 'Lantern is real'), ('大妈无敌', 'Auntie is invincible'), ('我明天请假去打他', "I'm taking tomorrow off to go hit him")]
def S_comm(t, t0):
    img = N('si_tripod', 'comm', t); n = sum(t >= x for x in CT)
    if n: img = comp(img, lay(('comm', n), lambda: ui8.comments_layer([c for c, _ in COMM], n, at=(70, 300), s=62, step=122))); img = note(img, COMM[n - 1][1])
    return img
def S_leid(t, t0): return N('lei_door', 'leid', t, '10')
def S_fists(t, t0): return N('lei_fists', 'fists', t, '10', v=VF)
def S_sh10(t, t0): return sheet_shot('sh10', '5.10', t, t0, (0.0, 0.36), '410万', 'Prediction: throws his back out. 100%')
def S_back(t, t0):
    img, M = cam(IM['lei_back'], 'back', VF('back', t), t, shake(t, CRACK, 26, 0.5, 5)); img = live(img, t); x, y = pt(M, *BACKPT); u = t - CRACK
    if 0 <= u < 0.7:
        k = back_out(clamp01(u / 0.10)) * (1 - clamp01((u - 0.45) / 0.25)); m = np.zeros((H, W), np.float32)
        for a in (-95, -55, -15, 25): a = math.radians(a); p = [(x + math.cos(a) * 70, y + math.sin(a) * 70), (x + math.cos(a + 0.10) * (70 + 60 * k), y + math.sin(a + 0.10) * (70 + 60 * k)), (x + math.cos(a - 0.08) * (70 + 80 * k), y + math.sin(a - 0.08) * (70 + 80 * k)), (x + math.cos(a) * (70 + 150 * k), y + math.sin(a) * (70 + 150 * k))]; cv2.polylines(m, [np.int32(p)], False, 1.0, 9, cv2.LINE_AA)
        img = over(img, np.array([0.30, 0.03, 0.03], np.float32), cv2.dilate(m, np.ones((9, 9), np.uint8))); img = over(img, np.array([1, 0.85, 0.35], np.float32), m)
    return card(img, '5.10', t, CARD10, 99, POS['5.10'])
def S_floor(t, t0): return N('lei_floor', 'floor', t, '11')
def corner(img, t, at=(64, 742)):
    if t < COUNT: return img
    u = t - COUNT; spin = u < 0.75; v = 100 if not spin else int(np.random.default_rng(int(u * 24) // 2).integers(3, 99)); lit = 1.0 if u < 1.1 else 0.0
    return comp(img, lay(('st', v, lit, at), lambda: ui8.status_layer(v, 39, money_from=0, lit=lit, at=at)))
def S_envup(t, t0): return corner(N('env_up', 'envup', t), t)
def S_hund(t, t0): return corner(N('si_hundred', 'hund', t, '12', v=VF), t, (64, 60))            # both her hands are where the corner sits in the shot before
def S_env(t, t0): return N('si_env', 'env', t)
def S_sign(t, t0): return card(cam(lids('si_sign', t, '13'), 'sign', V('sign', t), t)[0], '5.13', t, CARD13, 99, POS['5.13'])
def S_paper(t, t0): return card(cam(src('paper'), 'paper', V('paper', t), t)[0], '5.13', t, CARD13, 99, POS['5.13'])
def S_quiet(t, t0): return live(cam(src('quiet'), 'quiet', V('quiet', t), t)[0], t)
def S_hand(t, t0): return vig(cam(src('hand'), 'hand', V('hand', t), t, shake(t, PLACE, 9, 0.22, 4))[0], 0.4)
def S_stone(t, t0): return live(vig(cam(src('stone'), 'stone', V('stone', t), t)[0], 0.35), t)
RED_EN = ('Name: ???', 'Prediction: left hook. 100%', 'Advice: LEAVE.')
def red_note(img, n):
    """the English comes on with the Chinese, one line at a time; every part has its final place from the start, so nothing jumps"""
    def mk():
        def dr(im, d):
            f = font('song', 38); ws = [d.textlength(s, font=f) for s in RED_EN]; x = W / 2 - (sum(ws) + 2 * 44) / 2
            for s, w in list(zip(RED_EN, ws))[:n]: d.text((x, H - 66), s, font=f, fill=(255, 252, 245, 255), anchor='lm', stroke_width=4, stroke_fill=(0, 0, 0, 215)); x += w + 44
        return rgba_layer(dr)
    return comp(img, lay(('red_en', n), mk)) if n else img
def S_red(t, t0):
    img = sheet_shot('red', '5.14', t, t0, RED_STEPS, '410万', None); n = sum(t >= t0 + s for s in RED_STEPS)
    return red_note(img, n) if t - t0 >= 0.08 else flash(img, 0.5, (1.0, 0.15, 0.1))
