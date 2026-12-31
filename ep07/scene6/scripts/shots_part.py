# ------------------------------------------------------------------ this scene's graphics
CARD_FU = word_card(70, 160, 800, '浮固', 'fúgù', 'Knee on Belly', hsz=112)
CARD_CAI = word_card(1350, 160, 480, '才', 'cái', '= only then', hsz=120)
def two_card(x, y, w=720, h=300):
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110)); d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        for i, (a, b, c) in enumerate((('又', 'yòu', '= again'), ('也', 'yě', '= too, either'))):
            cy = y + 78 + 144 * i; d.text((x + 40, cy), a, font=font('heavy', 104), fill=GOLDT, anchor='lm'); d.text((x + 180, cy), b, font=font('song', 54), fill=DARK, anchor='lm'); d.text((x + 330, cy), c, font=font('song', 44), fill=MID, anchor='lm')
        d.line([(x + 30, y + h / 2), (x + w - 30, y + h / 2)], fill=(225, 215, 200, 255), width=3)
    return rgba_layer(dr)
CARD_YOU = two_card(1110, 170)
REDH = (255, 110, 85)
HUD_ARM = P(1215, 500, 640, [['建议', ('colon',), ('pct', '十字固')], ['成功率 ', ('pct', '94%')]], 'suggestion: armbar · success rate 94%', sz=62, rh=80)
HUD_KICK = P(50, 270, 865, [['下一招', ('colon',), ('c', '踢右臂', REDH), ('dot',), '0.3秒', ('dot',), ('c', '100%', REDH)]], 'next move: kick to the RIGHT ARM · 0.3 s · 100%', col=REDH, sz=54, rh=84)
HUD_Q = P(50, 270, 865, [['预测', ('colon',), ('pct', '？？？')]], 'prediction: ???', sz=66, rh=84)
def shatter_lay(lay, u, seed=5):
    """the panel comes apart in slices and falls away."""
    r = np.random.default_rng(seed); o = np.zeros_like(lay); y = 230
    while y < 460:
        h_ = int(r.integers(8, 30)); dx = int(r.normal(0, 520) * u); dy = int(r.uniform(-20, 260) * u * u); src = lay[y:y + h_]; Y = min(H - h_, y + dy)
        o[Y:Y + h_] = np.maximum(o[Y:Y + h_], np.roll(src, dx, 1)); y += h_
    o[..., 3] *= max(0., 1 - u) ** .6; return o
def ctxt(t): return ui7.clock_text(clock(t))
SET2 = cv2.resize(SETIMG, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC).clip(0, 1); QUAD2 = tuple((x * 2, y * 2) for x, y in ui7.RING_QUAD)
def wall_frame(content, cam0, cam1, u, sh=(0, 0)):
    src = ui7.wall_on(SET2, content, QUAD2); return mv(src, cam0, cam1, u, sh=sh)[0]
def wide(k, t0, t, a, b, u, sh=(0, 0), rot=0.0): return view(IM[k], lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), rot=rot, sh=sh)
def tint_arm(img, M, mask, a, col, t):
    """an arm lit up by the HUD: a mask in source px, filled and outlined through the same camera."""
    m = cv2.warpAffine(mask, M, (W, H), flags=cv2.INTER_LINEAR); e = np.clip(cv2.dilate(m, np.ones((7, 7), np.uint8)) - m, 0, 1); p = 0.75 + 0.25 * math.sin(twos(t) * 26)
    lum = img.mean(2, keepdims=True); c = np.array(col, np.float32); fill = c * (0.35 + 0.9 * lum)
    img = img * (1 - m[..., None] * .62 * a * p) + fill * m[..., None] * .62 * a * p
    return np.clip(img + (e + cv2.GaussianBlur(e, (0, 0), 8) * .9)[..., None] * c * a, 0, 1)
def lm(k):
    p = G + f'layers/mask_{k}.png'; return np.array(Image.open(p).convert('L')).astype(np.float32) / 255 if os.path.exists(p) else np.zeros(IM[k].shape[:2], np.float32)
MARM, MSTR, MGH = lm('pov_arm'), lm('pov9'), lm('pov9_gh')
def ghost_art():
    """the gold prediction: line art and a faint fill of the kicking leg in the second drawing."""
    b = IM['pov9_gh']; g = (cv2.cvtColor(b, cv2.COLOR_RGB2GRAY) * 255).astype(np.uint8); e = cv2.Canny(g, 50, 130).astype(np.float32) / 255 * cv2.dilate((MGH > .5).astype(np.uint8), np.ones((5, 5), np.uint8))
    return np.clip(cv2.dilate(e, np.ones((2, 2), np.uint8)) + .28 * MGH, 0, 1)
GH = ghost_art()
def ghost_on(img, M, a, t, broken=0.0):
    g = cv2.warpAffine(GH, M, (W, H), flags=cv2.INTER_LINEAR)
    if broken > 0:
        r = np.random.default_rng(303 + fr(twos(t))); o = np.zeros_like(g); y = 0
        while y < H:
            h_ = int(r.integers(14, 60)); dx = int(r.normal(0, 190 * broken))
            if r.uniform() > broken * .6: o[y:y + h_] = np.roll(g[y:y + h_], dx, 1)
            y += h_
        g = o
    img = img * (1 - .35 * np.clip(g, 0, 1)[..., None] * a); return np.clip(img + (g + cv2.GaussianBlur(g, (0, 0), 9) * .9)[..., None] * GOLDC * a * (.88 + .12 * math.sin(twos(t) * 40)), 0, 1)
def goldlight(img, a, side=1):
    """the light of the wall screen, from one side."""
    x = np.linspace(0, 1, W, dtype=np.float32); x = x if side > 0 else 1 - x; g = np.clip(x, 0, 1)[None, :, None]
    return np.clip(img * (1 + a * g * (np.array([.45, .16, -.55], np.float32))), 0, 1)
def dust(img, x, y, t, t0, s=1.0, seed=3, d=.55):
    """chalk dust knocked up off the canvas by a landing: opaque-edged little puffs, low and fast."""
    u = (t - t0) / d
    if not 0 <= u <= 1: return img
    r = np.random.default_rng(seed); m = np.zeros((H, W), np.float32)
    for i in range(26):
        sd = -1 if i % 2 else 1; dx = sd * (60 + 420 * r.uniform() * ease_out(u)) * s; dy = -r.uniform(0, 90) * ease_out(u) * s; rr = (8 + 30 * r.uniform()) * (1 - .6 * u) * s; cv2.ellipse(m, (int(x + dx), int(y + dy)), (int(rr * 1.6) + 1, int(rr) + 1), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
    return over(img, np.array([.97, .97, 1.0], np.float32), cv2.GaussianBlur(m, (0, 0), 3) * .55 * (1 - u) ** .8)
def slam(img, f, x, y, t, t0, s, seed):
    if f == 0: return burst(invert_impact(img), x, y, t, t0, s * 1.4, seed, .3, (1, 1, 1))
    if f == 1: return 1 - invert_impact(img)
    return burst(img, x, y, t, t0 + 2 / FPS, s, seed)
def ff(t, t0): return int(round((t - t0) * FPS))

# ------------------------------------------------------------------ shots.  Cameras: (centre x, centre y, zoom) in source px.  Full-height drawings are widened to 1820 x 1024 (prep_keys.py).
def S_kob(t, t0):                                                             # 1: the knee arrives with the cut
    u = U('kob', t); w_ = 1 - ease_out((t - t0) / .30); k = 'kob' if (t < L['01'] or flap('01', t) or t > end('01')) else 'kob_c'
    img, M = view(IM.get(k, IM['kob']), lerp(910, 960, u), lerp(512, 440, u), lerp(1.0, 1.16, u) + .16 * w_, rot=1.6 * w_, sh=plus(jolt(t, t0, 46, .45, 3), hand(t, 4))); x, y = pt(M, *P_KNEE); f = ff(t, t0)
    if f < 1: return 1 - invert_impact(img)
    img = fl(img, t, .55 * (1 - u) + .12, 2, x, y - 120, (.62, .62)); img = burst(img, x, y, t, t0 + 1 / FPS, 260, 5); img = dust(img, x, y + 130, t, t0 + 1 / FPS, 1.2)
    return card_in(rec(img, t), CARD_FU, t, CARD1, (470, 255))
P_KNEE = (870, 745); P_GRIN = (1130, 160)
def S_press(t, t0):
    u = U('press', t); img, M = wide('press', t0, t, (768, 560, 1.05), (840, 540, 1.32), ease_out(u * .9), sh=plus(jolt(t, t0, 40, .4, 7), hand(t, 6))); return rec(spray(fl(img, t, .5 * (1 - u) + .15, 8, 1000, 520, (.66, .62)), *pt(M, *P_PRESS), t, t0, -60, 26, 5, .7, 900), t)
P_PRESS = (1050, 430)
def S_pov_arm(t, t0):                                                         # 2: her view: the arm is a present
    img, M = mv(IM['pov_arm'], (768, 440, 1.0), (775, 420, 1.13), U('pov_arm', t), sh=plus(jolt(t, t0, 20, .25, 9), hand(t, 6))); img = tint_arm(img, M, MARM, clamp01((t - HUD2) / .12), (1.0, .8, .3), t)
    return card_in(pov(img), HUD_ARM, t, HUD2 + .02, (1535, 610))
def S_wrist(t, t0): return rec(mv(lids('wrist', t, '03'), (768, 440, 1.0), (790, 440, 1.12), U('wrist', t), sh=plus(jolt(t, t0, 16, .25, 10), hand(t, 5)))[0], t)       # 3
def S_ly_under(t, t0): return rec(mv(IM['ly_under'], (702, 470, 1.70), (712, 440, 1.84), U('ly_under', t), sh=hand(t, 5))[0], t)
def S_fold(t, t0):                                                            # 4: his face while he says it, then down to the hands for the two pats
    u = U('fold', t); q_ = ease_out((t - end('04') + .15) / .32); sh = plus(jolt(t, end('04') + .10, 8, .16, 11), plus(jolt(t, end('04') + .36, 8, .16, 12), hand(t, 4)))
    return rec(mv(lids('fold', t, '04'), (768 + 20 * u, 440, 1.0 + .08 * u), (830, 712, 1.55 + .05 * u), q_, sh=sh)[0], t)
def S_si_rope(t, t0):                                                         # 5
    z = .16 * back_out(clamp01((t - L['05'] - wi('05', 7) + .05) / .14)); u = U('si_rope', t)
    img, M = view(lids('si_rope', t, '05'), lerp(768, 775, u), lerp(500, 440, u), lerp(1.0, 1.16, u) + z, sh=plus(jolt(t, t0, 30, .4, 13), plus(jolt(t, L['05'] + wi('05', 7), 24, .4, 14), hand(t, 7))))
    return card_in(rec(fl(img, t, .35, 15, 960, 480, (.8, .78)), t), CARD_CAI, t, CARD5, (1590, 255))
def S_logan_oh(t, t0): return card_in(rec(mv(IM['logan_oh'], CAM_OH[0], CAM_OH[1], U('logan_oh', t), sh=hand(t, 5))[0], t), CARD_CAI, t, CARD5, (1590, 255))
CAM_OH = ((900, 470, 1.22), (915, 450, 1.38))
def S_ankle(t, t0):                                                           # 6
    if t < GRAB: u = (t - t0) / (GRAB - t0); return rec(mv(IM['ankle'], CAM_AN[0], CAM_AN[1], ease_in(u), sh=hand(t, 7))[0], t)
    u = clamp01((t - GRAB) / (FALL - GRAB)); w_ = 1 - ease_out((t - GRAB) / .2); a, b = CAM_AN[2], CAM_AN[3]
    img, M = view(IM['ankle'], lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) + .12 * w_, sh=plus(jolt(t, GRAB, 46, .4, 16), hand(t, 8))); x, y = pt(M, *P_ANK); f = ff(t, GRAB)
    if f == 0: return rec(1 - invert_impact(img), t)
    return rec(burst(fl(img, t, .6, 17, x, y, (.5, .5)), x, y, t, GRAB, 220, 18), t)
P_ANK = (1007, 838); CAM_AN = ((910, 512, 1.0), (940, 520, 1.06), (1080, 720, 1.9), (1060, 690, 1.68))
def S_fall(t, t0):
    f = ff(t, t0); a = t - t0
    if a < .62: u = a / .62; img, M = view(IM['fall'], lerp(560, 620, u), lerp(640, 600, u), 1.42 - .10 * ease_out(u) + .12 * (1 - ease_out(a / .2)), rot=-1.5 * (1 - ease_out(a / .3)), sh=plus(jolt(t, t0, 64, .5, 19), hand(t, 6)))
    else: u = (a - .62) / (GIFT - t0 - .62); q_ = ease_out((a - .62) / .3); img, M = view(IM['fall'], lerp(lerp(620, 1090, q_), 1120, u), lerp(600, 560, q_), lerp(1.32, 1.30, q_) + .16 * u, sh=plus(jolt(t, t0 + .92, 18, .25, 20), hand(t, 6)))
    x, y = pt(M, *P_BUTT)
    if a < .62: img = dust(slam(fl(img, t, .5, 21, x, y - 100, (.6, .55)), f, x, y, t, t0, 240, 22) if f > 1 else slam(img, f, x, y, t, t0, 240, 22), x, y, t, t0 + 2 / FPS, 1.4, 8)
    else: img = dust(fl(img, t, .30 * u, 23, 960, 480, (.75, .72)), *pt(M, *P_LYF), t, t0 + .92, .8, 9)
    return rec(img, t)
P_BUTT = (470, 838); P_LYF = (1500, 855)
def belt(img, x, y, s, t):
    """a flat gold champion's belt (code): strap, side plates, a big round plate with a star.  No letters, no real league."""
    def dr(im, d):
        ink = (92, 52, 8, 255); w = max(3, int(s * .035)); R = lambda a, b: (x + a * s, y + b * s)
        d.rounded_rectangle([*R(-2.3, -.34), *R(2.3, .34)], int(s * .16), fill=(38, 30, 34, 255), outline=ink, width=w)
        for q in (-1.45, 1.45): d.rounded_rectangle([*R(q - .42, -.46), *R(q + .42, .46)], int(s * .12), fill=(240, 184, 62, 255), outline=ink, width=w); d.ellipse([*R(q - .2, -.2), *R(q + .2, .2)], fill=(214, 70, 40, 255), outline=ink, width=w)
        d.ellipse([*R(-.86, -.86), *R(.86, .86)], fill=(255, 205, 80, 255), outline=ink, width=w); d.ellipse([*R(-.66, -.66), *R(.66, .66)], fill=(255, 226, 130, 255), outline=ink, width=w)
        p = [R(math.sin(math.pi * i / 5) * (.52 if i % 2 == 0 else .22), -math.cos(math.pi * i / 5) * (.52 if i % 2 == 0 else .22)) for i in range(10)]; d.polygon(p, fill=(214, 70, 40, 255)); d.line(p + [p[0], p[1]], fill=ink, width=w, joint='curve')
    return comp(img, rgba_layer(dr))
def S_wall_g(t, t0):                                                          # 7
    g = ('老板', '送出 金腰带 ×1', '第9条。现在。') if t > BELT else None; c = ui7.wall_content('360万', gift=g, clock=ctxt(t))
    img = wall_frame(c, (1556, 700, 1.36), (1530, 640, 1.60), U('wall_g', t), sh=plus(jolt(t, BELT, 16, .3, 24), hand(t, 3)))
    if t > BELT:
        k = back_out(clamp01((t - BELT) / .28)); img = belt(img, 960, 800 + 10 * math.sin(t * 3), 140 * (.3 + .7 * k), t); r = np.random.default_rng(5); m = np.zeros((H, W), np.float32)
        for i in range(30):
            q_ = twos(t) - BELT - r.uniform(0, 1.9)
            if 0 < q_ < .6: star(m, r.uniform(500, 1420), r.uniform(650, 940), 40 * math.sin(math.pi * q_ / .6), .3)
        img = over(img, np.array([1, .9, .5], np.float32), m)
    return img
def S_ly_gold(t, t0): return rec(goldlight(mv(IM['ly_gold'], (768, 440, 1.02), (768, 380, 1.30), U('ly_gold', t), sh=hand(t, 4))[0], .22 + .05 * math.sin(t * 9), -1), t)
def S_bai_face(t, t0): return rec(mv(lids('bai_face', t, '08'), (768, 460, 1.02), (768, 440, 1.13), U('bai_face', t), sh=hand(t, 2.5))[0], t)      # 8
def S_standup(t, t0):
    u = U('standup', t); img, M = view(IM['standup'], lerp(890, 860, u), lerp(512, 470, u), lerp(1.0, 1.20, u), sh=plus(jolt(t, t0 + .02, 22, .3, 25), plus(jolt(t, t0 + .55, 16, .3, 26), hand(t, 4))))
    p = max(0., math.sin((t - t0 - .5) / .36 * math.pi)) if t0 + .5 < t < t0 + .86 else 0      # the rib answers: one dull red pulse at the edges
    img = vig(img, round(.10 + .5 * p, 2), (.35, .02, .02)); return rec(fl(img, t, .10 + .25 * u, 27, *pt(M, *P_SFACE), (.72, .70)), t)
P_HAND = (610, 815); P_SFACE = (880, 200)
def S_pov9(t, t0):                                                            # 9
    img, M = mv(IM['pov9'], CAM_P9[0], CAM_P9[1], U('pov9', t), sh=hand(t, 9)); img = tint_arm(img, M, MSTR, clamp01((t - t0 - .15) / .12), (1.0, .22, .14), t); img = ghost_on(img, M, clamp01((t - t0 - .55) / .12), t)
    return card_in(pov(img), HUD_KICK, t, t0 + .10, (482, 345))
CAM_P9 = ((910, 512, 1.0), (985, 520, 1.12))
def S_si_name(t, t0): return rec(fl(mv(lids('si_name', t, '10'), (768, 480, 1.02), (768, 460, 1.34), ease_in(U('si_name', t)), sh=plus(jolt(t, t0, 30, .5, 28), hand(t, 10)))[0], t, .45, 29, 960, 470, (.82, .8)), t)      # 10
def S_wind(t, t0): u = U('wind', t); return rec(fl(mv(IM['wind'], CAM_W[0], CAM_W[1], u * u, sh=plus(jolt(t, t0, 26, .3, 30), hand(t, 12)))[0], t, .4 + .5 * u, 31, 1000, 420, (.62, .6)), t)
CAM_W = ((768, 512, 1.0), (840, 440, 1.28))
def slow(t): return (2.6 * math.sin(t * 1.9), 2.0 * math.sin(t * 1.5 + 1))
def S_freeze(t, t0):                                                          # 11: nothing moves but the camera
    u = U('freeze', t); a, b = CAM_FZ; img = view(IM['freeze'], lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), sh=slow(t))[0]; return rec(vig(img, .25), t)
CAM_FZ = ((1060, 600, 1.55), (910, 512, 1.0))                                       # the foot and the elbow first, then the whole picture
def S_ly_wall(t, t0): return rec(goldlight(mv(IM['ly_wall'], (768, 470, 1.02), (790, 440, 1.18), U('ly_wall', t), sh=slow(t))[0], .35, 1), t)      # 12
def S_ly_arm(t, t0): return rec(mv(IM['ly_arm'], (768, 440, 1.04), (768, 470, 1.20), U('ly_arm', t), sh=slow(t))[0], t)
def S_logan_up(t, t0): return rec(mv(IM['logan_up'], (545, 470, 1.40), (560, 445, 1.56), U('logan_up', t), sh=slow(t))[0], t)
def S_foot(t, t0):                                                            # 13: the camera comes down with the foot
    a = clamp01((t - t0) / (SET - t0)); 
    if t < SET: img, M = view(IM['foot'], 795, lerp(400, 560, a * a), 1.10, sh=(0, 0))
    else: img, M = mv(IM['foot'], (795, 560, 1.10), (790, 560, 1.20), (t - SET) / (shot_end('foot') - SET), sh=plus(jolt(t, SET, 9, .22, 32), slow(t)))
    return rec(dust(img, *pt(M, *P_FOOT), t, SET, .45, 14), t)
P_FOOT = (980, 800)
def S_pov_break(t, t0):
    img, M = mv(IM['pov9'], CAM_P9[1], CAM_P9[0], U('pov_break', t) * .7, sh=hand(t, 5)); b = clamp01((t - BREAK) / .5); a = 1 - b
    img = tint_arm(img, M, MSTR, a, (1.0, .22, .14), t)
    if a > .02: img = ghost_on(img, M, a, t, .15 + .85 * b if t > BREAK else 0)
    img = pov(img)
    if t < BREAK: return comp(img, HUD_KICK)
    if t < BREAK + .5: return comp(img, shatter_lay(HUD_KICK, (t - BREAK) / .5))
    return card_in(img, HUD_Q, t, BREAK + .5, (482, 345))
def rise(k, t, t0, a, b, x, y, seed, lines=.45):
    u = U(k, t); img, M = view(IM[k], lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), sh=plus(jolt(t, t0 + .06, 34, .3, seed), hand(t, 7))); return img, M, fl(img, t, lines, seed + 1, *pt(M, x, y), (.66, .64))
def S_hips(t, t0): img, M, o = rise('hips', t, t0, (910, 512, 1.0), (890, 485, 1.08), 640, 170, 33); return rec(o, t)                                # 14
def S_legback(t, t0): img, M, o = rise('legback', t, t0, (768, 432, 1.0), (850, 420, 1.13), 1000, 230, 35, .6); return rec(o, t)
def S_up(t, t0):
    if t < BELL:
        u = (t - t0) / (BELL - t0); img, M = view(IM['up'], 910, lerp(640, 520, ease_out(u)), lerp(1.24, 1.04, ease_out(u)), sh=plus(jolt(t, t0 + .3, 26, .3, 37), hand(t, 6))); return rec(img, t)
    f = ff(t, BELL)
    if f < 2: return np.ones((H, W, 3), np.float32)                           # the bell: a white frame
    u = (t - BELL) / (shot_end('up') - BELL); img, M = view(IM['up'], lerp(910, 930, u), lerp(512, 440, u), lerp(1.0, 1.22, u), sh=plus(jolt(t, BELL, 50, .6, 38), hand(t, 4))); img = fl(img, t, .75 * (1 - u) + .1, 39, *pt(M, *P_UPC), (.6, .6))
    return rec(flash(img, max(0., 1 - (t - BELL - 2 / FPS) / .25)), t)
P_UPC = (910, 420)
def S_pair(t, t0): u = U('pair', t); return rec(view(IM['pair'], lerp(910, 920, u), lerp(512, 480, u), lerp(1.0, 1.14, u), sh=(3 * math.sin(t * 2.2), 7 * math.sin(t * 5.6)))[0], t)      # 15: the camera breathes with them
def br(t, a=6): return (3 * math.sin(t * 2.2), a * math.sin(t * 5.6))
def S_ly15(t, t0): return rec(mv(lids('ly15', t, '15'), (768, 480, 1.02), (750, 460, 1.16), U('ly15', t), sh=br(t))[0], t)
def S_lg16(t, t0): return card_in(rec(mv(lids('lg16', t, '16'), (768, 480, 1.02), (790, 460, 1.14), U('lg16', t), sh=br(t))[0], t), CARD_YOU, t, CARD16, (1470, 320))      # 16
SHOUT = [(0, 'h'), (.06, 'o'), (.22, 'h'), (.32, ''), (.62, 'h'), (.72, 'o'), (.94, 'h'), (1.02, 'o'), (1.30, 'h'), (1.42, '')]      # read off the waveform: wo ... ying le
def shout(t):
    q = ''
    for a, m in SHOUT:
        if t - L['17'] >= a - 1e-6: q = m
    return IM['hard_' + q] if q else IM['hard']
def S_hard(t, t0):                                                            # 17
    u = U('hard', t); w_ = 1 - ease_out((t - t0) / .25); img, M = view(shout(t), 910, lerp(512, 480, u), lerp(1.0, 1.10, u) + .14 * w_, sh=plus(jolt(t, t0, 30, .35, 40), plus(jolt(t, L['17'] + wi('17', 1), 26, .4, 41), hand(t, 5))))
    return rec(sparkles(fl(img, t, .45, 42, 960, 430, (.78, .76)), t, 18, 7, (150, 60, W - 150, 700), 14, 40, (1, .92, .6)), t)
def _qb():
    """nine rows of bubbles side by side, no overlaps, in the order in which they pop up."""
    r = np.random.default_rng(12); d = ImageDraw.Draw(Image.new('RGB', (8, 8))); o = []
    for i in range(9):
        x = int(r.integers(14, 60))
        while True:
            q_, s_ = int(r.integers(2, 6)), int(r.integers(56, 78)); w_ = int(d.textlength('？' * q_, font=ui7.F(s_))) + 40
            if x + w_ > 1590: break
            o.append((x, 172 + 94 * i, q_, s_, w_)); x += w_ + 14
    r.shuffle(o); return [tuple(int(v) for v in b) for b in o]
QB = _qb()
def quake(t):
    """the wall after he has said it: nothing at all, then the same question from floor to ceiling, then one suggestion that stays."""
    im = Image.fromarray((ui7.wall_content('360万')[..., :3] * 255).astype(np.uint8)); d = ImageDraw.Draw(im); r = np.random.default_rng(12)
    if t >= QS:
        n = int(math.ceil(len(QB) * clamp01((t - QS + 1 / FPS) / .95) ** 1.5))
        for x, y, q_, s_, w_ in QB[:n]: d.rounded_rectangle([x, y - 43, x + w_, y + 43], 26, fill=(44, 58, 66)); d.text((x + 20, y), '？' * q_, font=ui7.F(s_), fill=(240, 246, 244), anchor='lm')
    if t >= REN:
        k = back_out(clamp01((t - REN) / .2)); s_ = int(126 * (.6 + .4 * k)); txt = '建议改名'; nm = '鹰哥' if BILI else '硬哥'; f = ui7.F(s_); a, b = d.textlength(txt, font=f), d.textlength(nm, font=f); tot = a + 70 + b; x = 800 - tot / 2; y = 532
        d.rounded_rectangle([x - 60, y - 112, x + tot + 60, y + 112], 44, fill=(16, 20, 24), outline=(255, 205, 90), width=12); d.text((x, y), txt, font=f, fill=(255, 255, 255), anchor='lm')
        for dy in (-28, 30): d.ellipse([x + a + 24, y + dy - 11, x + a + 46, y + dy + 11], fill=(255, 255, 255))
        d.text((x + a + 70, y), nm, font=f, fill=(255, 205, 90), anchor='lm')
    return np.array(im).astype(np.float32) / 255
def S_wall_q(t, t0): return wall_frame(quake(t), (1556, 800, 1.30), (1556, 780, 1.52), U('wall_q', t), sh=plus(jolt(t, QS, 24, 1.1, 43), plus(jolt(t, REN, 26, .35, 44), hand(t, 3))))      # 18
def S_ly_away(t, t0): u = U('ly_away', t); return rec(mv(lids('ly_away', t, '19'), (800, 470, 1.16), (740, 470, 1.02), ease_out(u), sh=plus(jolt(t, t0 + .1, 12, .2, 45), hand(t, 4)))[0], t)      # 19
def S_bai_paper(t, t0): return rec(mv(IM['bai_paper'], (768, 432, 1.0), (768, 420, 1.10), U('bai_paper', t), sh=hand(t, 2.5))[0], t)
FN = {k[2:]: v for k, v in list(globals().items()) if k.startswith('S_')}
NOFIN = ('wall_g', 'wall_q')
def frame(t):
    name, t0 = shot_at(t); img = np.clip(FN[name](t, t0), 0, 1)
    if name not in NOFIN: img = finish(img)
    return comp(img, ui7.clock_chip(ctxt(t), clock(t) <= 5 and clock(t) > 0)) if t < PAIR - 1e-6 else img

if __name__ == '__main__':
    out = sys.argv[1]
    if '--preview' in sys.argv:
        for i, t in enumerate(float(x) for x in sys.argv[sys.argv.index('--preview') + 1].split(',')): Image.fromarray((np.clip(frame(t), 0, 1) * 255).astype(np.uint8)).save(f'{out}_{i:02d}_{t:.2f}.jpg', quality=88)
        sys.exit()
    nf = int(round(T_END * FPS))
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-tune', 'animation', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(nf):
        p.stdin.write((np.clip(frame(i / FPS), 0, 1) * 255 + 0.5).astype(np.uint8).tobytes())
        if i % 240 == 0: print('frame', i, '/', nf, shot_at(i / FPS)[0], flush=True)
    p.stdin.close(); p.wait(); print('wrote', out)
