# ------------------------------------------------------------------ Ep08 scene 4 shots.  Cameras: (centre x, centre y, zoom) in source px, start -> end
C = {
 'phone1': ((768, 500, 1.0), (768, 490, 1.10)), 'read': ((800, 440, 1.0), (850, 410, 1.10)), 'arms': ((768, 470, 1.0), (768, 440, 1.07)), 'rib': ((768, 440, 1.0), (760, 440, 1.07)),
 'si3': ((768, 440, 1.0), (775, 430, 1.08)), 'lg5': ((768, 440, 1.0), (775, 430, 1.09)), 'si6': ((768, 440, 1.0), (768, 425, 1.09)), 'lg7': ((790, 430, 1.10), (790, 425, 1.14)),
 'door': ((560, 520, 1.12), (470, 500, 1.22)), 'ly9': ((768, 440, 1.0), (790, 430, 1.08)), 'glass': ((768, 440, 1.0), (768, 425, 1.09)), 'pov9': ((768, 440, 1.02), (800, 420, 1.12)),
 'si11': ((768, 440, 1.0), (780, 430, 1.08)), 'ly12': ((768, 440, 1.0), (755, 430, 1.07)), 'lg12': ((620, 430, 1.22), (620, 425, 1.26)), 'ly12b': ((780, 430, 1.07), (800, 420, 1.12)), 'lg13': ((768, 440, 1.0), (768, 425, 1.12)),
 'siw': ((768, 425, 1.09), (768, 420, 1.15)), 'ph14': ((730, 500, 1.12), (1090, 500, 1.16)), 'lg15': ((768, 470, 1.0), (768, 455, 1.06)), 'wide': ((768, 460, 1.0), (775, 440, 1.06)), 'bai': ((768, 440, 1.0), (790, 430, 1.07)),
 'doorway': ((1080, 420, 1.42), (1180, 440, 1.62))}
try: C.update(CAMS)                                                              # corrections measured on the finished drawings (cams.py)
except NameError: pass
YG = '鹰哥' if BILI else '硬哥'
OPEN = {'read2': 'read2_open', 'arms_up': 'arms_up_open', 'si_flat': 'si_flat_open', 'lg_sad': 'lg_sad_open', 'si_edit': 'si_edit_open', 'ly_door': 'ly_door_open', 'si_post': 'si_post_open', 'ly_bun': 'ly_bun_open', 'lg_firm': 'lg_firm_open',
        'lg_dignity': 'lg_dignity_open', 'bai_nod': 'bai_nod_open'}
if BILI: IM['lg_dignity'] = patch_on(IM['lg_dignity'], 'lg_hair')               # Bilibili: his left hand pulls his own hair
def hang(k, q):                                                                  # the film poster hangs on the hut wall whenever we see that wall; in the wide shot it stays BEHIND the aunt's hair
    im = IM[k]; out = ui8.on_paper(im, ui8.poster_paper() * (np.float32([.84, .84, .88]) if k == 'ly_door' else 1), q)
    if k == 'wide_look':
        hi, lo = im.max(2), im.min(2); m = (((hi - lo) / (hi + 1e-3) > .42) | (hi < .42)).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(m); keep = np.float32(lab == lab[400, 1370]); m = cv2.GaussianBlur(cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)), (0, 0), .6)[..., None]; out = out * (1 - m) + im * m
    return out
for _k, _q in POSTERS.items(): IM[_k] = hang(_k, _q)
for _k, _p in OPEN.items(): IM[_k + '_o'] = patch_on(IM[_k], _p)

def sway(t): return 0.14 * math.sin(2 * math.pi * t / 5.1), (6.0 * math.sin(2 * math.pi * t / 3.7 + 0.6), 4.5 * math.sin(2 * math.pi * t / 2.9))
def V(name, t): return 0.35 * U(name, t) + 0.65 * clamp01((t - shot_start(name)) / (shot_end(name) - shot_start(name)))
def cam(src, name, t, sh=(0, 0), k=1.0, u=None):
    a, b = C[name]; u = V(name, t) if u is None else u; r, s = sway(t)
    return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) * 1.012, rot=r * k, sh=(s[0] * k + sh[0], s[1] * k + sh[1]))
def talk(key, name, t, lid, sh=(0, 0)): return cam(lids(key, t, lid) if lid else IM[key], name, t, sh)
def bgdrift(bg, t): return view(bg, W / 2 + 40 * math.sin(t * 1.3), H / 2, 1.06)[0]
def card(row, x, y, **k): return ui8.card_layer(**ui8.CARDS[row], x=x, y=y, **k)
def cardbox(lay): a = lay[..., 3] > .5; ys, xs = np.where(a); return ((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2)
# ------------------------------------------------------------------ cards, status corner, view through the glasses
def _day():
    def dr(im, d):
        f = font('heavy', 84); a, b = d.textlength('星期四', font=f), d.textlength('早上', font=f); w = a + b + 170; x, y = 400 - w / 2, 66
        base_card(d, x, y, w, 216); d.text((x + 50, y + 82), '星期四', font=f, fill=GOLDT, anchor='lm'); dot(d, x + 50 + a + 35, y + 84, 8, GOLDT); d.text((x + 50 + a + 70, y + 82), '早上', font=f, fill=GOLDT, anchor='lm'); d.text((400, y + 166), 'Thursday morning', font=font('song', 46), fill=MID, anchor='mm')
    return rgba_layer(dr)
def base_card(d, x, y, w, h): d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110)); d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 246), outline=(230, 180, 70, 255), width=5)
CARD_DAY = _day()
CXY = dict(jia=(1180, 60), zj=(1210, 70), pei=(70, 70))
try: CXY.update(CARDXY)
except NameError: pass
CARD_JIA, CARD_ZJ, CARD_PEI = card('4.3', *CXY['jia']), card('4.11', *CXY['zj']), card('4.12', *CXY['pei'])
STATUS = ui8.status_layer(0, 39)
def pov(img, a=1.0, status=True): img = comp(img * (1 - LENSV * a), POVLAY, a); return comp(img, STATUS, a) if status else img
HUD_LY = ui8.hud_layer(['陆野', '.', '收钱', ':', ('0', ui8.GOLD)], at=(110, 180), s=54, sub=['Lu Ye. Paid: 0'])
HUD_EV = ui8.hud_layer([('找到证据', ui8.GOLD)], at=(110, 180), s=70, sub=['evidence found'])
# ------------------------------------------------------------------ Episode 7 film, straight out of the finished clean files (no new drawings)
CW, CH = 1440, 810
def film(ep, t0, t1):
    d = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t0:.4f}', '-t', f'{t1 - t0:.4f}', '-i', R7 + ep, '-vf', f'scale={CW}:{CH}:flags=area,fps=24', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(d, np.uint8).reshape(-1, CH, CW, 3)
R7 = _R + '/ep07/'
CUT1 = 16.50                                                                     # ep07 scene 3: first frame of her shot
F1 = film('scene3/scene3.clean.mp4', CUT1, 18.95); F2 = film('scene3/scene3.clean.mp4', 49.00, 50.20); F3 = film('scene6/scene6.clean.mp4', 9.42, 10.60); F4 = film('scene6/scene6.clean.mp4', 39.50, 40.84)
def fpick(F, u): return F[int(min(max(u, 0), len(F) / 24 - .001) * 24 + 1e-6)].astype(np.float32) / 255
def clip_at(t):
    if t < V2: return fpick(F1, 16.695 - CUT1 + (t - V1A))
    if t < V3: return fpick(F2, 49.31 - 49.00 + (t - V2A))
    if t < V4: return fpick(F3, t - V3)
    return fpick(F4, (t - V4) * 0.72)
def _bar():
    im = Image.new('RGBA', (CW, CH), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rectangle([0, 0, CW, 124], fill=(14, 14, 18, 255)); s = f'【{YG}踢馆是假赛】'; d.text((CW / 2, 63), s, font=font('heavy', 84), fill=(255, 226, 90, 255), anchor='mm'); return np.array(im).astype(np.float32) / 255
VBAR = _bar()
def red_text(s, x):
    im = Image.new('RGBA', (CW, CH), (0, 0, 0, 0)); ImageDraw.Draw(im).text((x, 722), s, font=font('heavy', 112), fill=(236, 30, 26, 255), anchor='lm', stroke_width=9, stroke_fill=(255, 255, 255, 255)); return np.array(im).astype(np.float32) / 255
RT = (red_text('他们是朋友。', 40), red_text('他们分钱。', 800))
def lay_on(p, l, a=1.0): al = l[..., 3:4] * a; return p * (1 - al) + l[..., :3] * al
def phone_land(bg, pic, t, z=1.0, sh=(0, 0)):
    """a phone lying across the picture; pic is CW x CH."""
    b = 34; im = Image.new('RGBA', (CW + 2 * b, CH + 2 * b), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, CW + 2 * b - 1, CH + 2 * b - 1], 78, fill=(12, 12, 14, 255), outline=(74, 76, 84, 255), width=5); a = np.array(im).astype(np.float32) / 255
    m = Image.new('L', (CW, CH), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, CW - 1, CH - 1], 46, fill=255); m = np.array(m).astype(np.float32)[..., None] / 255; a[b:b + CH, b:b + CW, :3] = a[b:b + CH, b:b + CW, :3] * (1 - m) + pic * m
    x, y = 960 + sh[0] + 5 * math.sin(t * 1.7), 424 + sh[1] + 3 * math.sin(t * 2.3); w2, h2 = a.shape[1] * z / 2, a.shape[0] * z / 2; s = np.zeros((H, W), np.float32); cv2.rectangle(s, (int(x - w2 + 20), int(y - h2 + 24)), (int(x + w2 + 14), int(y + h2 + 20)), 1.0, -1)
    return paste(bg * (1 - cv2.GaussianBlur(s, (0, 0), 16)[..., None] * .5), a[..., :3], a[..., 3:4], x, y, z)
def BG(t): return bgdrift(blurred('read2', (560, 620, 1.5), 22, 0.45), t)
def S_vid(t, t0):
    p = lay_on(clip_at(t), VBAR)
    for l, a in zip(RT, (RED1, RED2)):
        if t >= a: p = lay_on(p, l)
    j = min((t - a for a in (V1, V2, V3, V4) if t >= a)); q = shake(t, t - j, 7, 0.14, 5)
    return phone_land(BG(t), p, t, 0.940 + 0.012 * min(1, (t - V1) / (LG5 - V1)), q)
S_v1 = S_v2 = S_v3 = S_v4 = S_vid
# ------------------------------------------------------------------ the headline on her phone
def _thumb(F, i, w, h): return Image.fromarray(F[i]).resize((w, h), Image.LANCZOS)
def ui_head(mark):
    im = Image.new('RGB', (UW, UH), (246, 245, 243)); d = ImageDraw.Draw(im); d.rectangle([0, 0, UW, 150], fill=(206, 32, 30)); d.text((UW / 2, 76), '热搜第一', font=font('heavy', 84), fill=(255, 244, 226), anchor='mm')
    f = font('heavy', 166); y1, y2 = 300, 510
    for s, y in ((f'【{YG}踢馆', y1), ('是假赛】', y2)):
        x = 24; d.text((x, y), s, font=f, fill=(26, 24, 28), anchor='lm')
    if mark > 0: x0 = 24 + d.textlength('是', font=f); x1 = x0 + d.textlength('假赛', font=f); d.line([(x0 + 4, y2 + 104), (x0 + 4 + (x1 - x0 - 8) * mark, y2 + 104)], fill=(214, 34, 30), width=16); d.text((x0, y2), '假赛'[:1 + (mark > .5)], font=f, fill=(214, 34, 30), anchor='lm')
    th = _thumb(F2, 12, 600, 337).crop((0, 0, 600, 215)); im.paste(th, (150, 640)); d.rectangle([0, 885, UW, UH], fill=(52, 54, 62));      # everything readable stays above the captions
    d.ellipse([630, 738, 734, 842], fill=(20, 20, 24)); d.polygon([(666, 760), (666, 820), (716, 790)], fill=(255, 255, 255))
    return im
HEADUI = {m: ui_head(m) for m in (0, .34, .67, 1.0)}
def head_pic(t, t0, u): return phone_over(BG(t), HEADUI[u], 960 + 6 * math.sin(t * 1.9), 22 + 5 * math.sin(t * 2.7), 800 * (1 + 0.035 * (t - t0)), 0.7 * math.sin(t * 1.5))
def S_head(t, t0): return head_pic(t, t0, 0)
MARK3 = at('03', '假', 2, -0.12)
def S_head3(t, t0): return head_pic(t, t0 - 1.2, 0 if t < MARK3 else .34 if t < MARK3 + .06 else .67 if t < MARK3 + .12 else 1.0)
# ------------------------------------------------------------------ an editor's timeline: four true clips, one lie
TH = [np.array(_thumb(*x, 452, 254)).astype(np.float32) / 255 for x in ((F1, 14), (F2, 12), (F3, 8), (F4, 20))]
def _tag():
    def dr(im, d): d.rounded_rectangle([0, 0, 164, 84], 20, fill=(24, 120, 66, 255)); d.text((22, 42), '真', font=font('heavy', 62), fill=(255, 255, 255, 255), anchor='lm'); _check(d, 98, 22, 42, (255, 255, 255, 255), 9)
    return rgba_layer(dr, (166, 86))
TAG = _tag()
def _stamp():
    def dr(im, d): d.rounded_rectangle([14, 14, 466, 466], 50, outline=(214, 26, 22, 255), width=30); d.text((240, 236), '假', font=font('heavy', 370), fill=(214, 26, 22, 255), anchor='mm')
    return rgba_layer(dr, (480, 480))
STAMPL = _stamp()
TRUE4 = [EDIT + 0.16 * i - 0.05 for i in range(4)]
def S_edit(t, t0):
    img = np.ones((H, W, 3), np.float32) * np.float32([.10, .105, .125]); yy = 250; u = ease_io((t - JOIN) / 0.42); gap = lerp(26, 0, u); x = 960 - (4 * 452 + 3 * gap) / 2; z = 1 + .016 * (t - t0)
    def dr(im, d):
        d.rectangle([0, 150, W, 214], fill=(38, 41, 50, 255)); [d.line([(k, 176 if k % 200 else 158), (k, 214)], fill=(120, 126, 140, 255), width=3) for k in range(40, W, 40)]; d.rectangle([0, 226, W, 624], fill=(30, 32, 40, 255)); d.rectangle([0, 640, W, 800], fill=(30, 32, 40, 255))
        r = np.random.default_rng(4); h_ = np.abs(r.normal(0, 1, W // 8)) * (0.35 + 0.65 * (np.sin(np.arange(W // 8) * .23) > -.2)); [d.line([(k * 8 + 4, 720 - min(62, 24 * v)), (k * 8 + 4, 720 + min(62, 24 * v))], fill=(86, 170, 150, 255), width=5) for k, v in enumerate(h_)]
    img = comp(img, EDITBG if 'EDITBG' in globals() else globals().setdefault('EDITBG', rgba_layer(dr)))
    for i, th in enumerate(TH):
        x0 = int(round(x + i * (452 + gap))); dy = int(round(lerp((-14, 16, -8, 14)[i], 0, u))); y0 = yy + 74 + dy; img[y0:y0 + 254, x0:x0 + 452] = th
        if u < 1: cv2.rectangle(img, (x0, y0), (x0 + 452, y0 + 254), (.92, .92, .95), 4)
        if t >= TRUE4[i]: a = TAG; q = img[y0 - 94:y0 - 8, x0 + 143:x0 + 309]; q[:] = q * (1 - a[..., 3:]) + a[..., :3] * a[..., 3:]
    if u >= 1: cv2.rectangle(img, (int(x), yy + 74), (int(x + 4 * 452), yy + 328), (.96, .80, .35), 8)
    px = int(lerp(200, 1720, clamp01((t - t0) / (shot_end('edit') - t0)))); cv2.line(img, (px, 150), (px, 800), (.95, .30, .25), 5, cv2.LINE_AA)
    if t >= STAMP:
        k = 1 + .9 * (1 - ease_out((t - STAMP) / .14)); img = paste(img, STAMPL[..., :3], STAMPL[..., 3:], 960, yy + 200, k, 9)
    return view(np.ascontiguousarray(img), 960, 512, z, sh=shake(t, STAMP, 14, .25, 3) if t >= STAMP else (0, 0))[0]
# ------------------------------------------------------------------ Rex, in the next video
def S_rex(t, t0):
    u = (t - t0) / (shot_end('rex') - t0); p = view(IM['rex_mic'], lerp(790, 800, u), lerp(605, 601, u), lerp(1.225, 1.25, u), rot=.25 * math.sin(t * 1.3), sh=(0, 5 * math.sin(t * 2.2)))[0]; p = cv2.resize(p, (CW, CH), interpolation=cv2.INTER_AREA)
    return phone_land(BG(t), lay_on(p, REXBAR), t, 0.945)
def _rexbar():
    im = Image.new('RGBA', (CW, CH), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([34, 30, 330, 118], 44, fill=(14, 14, 18, 215)); d.ellipse([46, 38, 118, 110], fill=(150, 112, 40, 255)); d.text((82, 74), 'R', font=font('hira', 50), fill=(255, 240, 205, 255), anchor='mm'); d.text((142, 74), 'Rex', font=font('hira', 60), fill=(255, 255, 255, 255), anchor='lm')
    d.rectangle([0, CH - 16, CW, CH], fill=(80, 80, 86, 255)); d.rectangle([0, CH - 16, int(CW * .4), CH], fill=(235, 50, 44, 255)); return np.array(im).astype(np.float32) / 255
REXBAR = _rexbar()
# ------------------------------------------------------------------ the list un-signs itself
_CL = {}
def _clients(n, note):                                                            # his message stands alone: the struck names behind it go dark and out of focus, so nothing readable is under the caption
    a = ui8.clients_screen(n, undo=True, note=note)
    if not note: return a
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rounded_rectangle([330, 400, 1590, 690], 50, fill=255); m = np.array(m).astype(np.float32)[..., None] / 255; return cv2.GaussianBlur(ui8.clients_screen(n, undo=True), (0, 0), 20) * .42 * (1 - m) + a * m
def S_list(t, t0):
    n = 12 - sum(t >= x for x in UN) if t < UNLAST else 0; note = t >= NOTE
    if (n, note) not in _CL: _CL[(n, note)] = _clients(n, note)
    j = [t - x for x in UN + [UNLAST, NOTE] if t >= x]; q = shake(t, t - min(j), 5 if t < UNLAST else 11, .12 if t < UNLAST else .22, 8) if j else (0, 0)
    return view(_CL[(n, note)], 960, 540, 1.0 + .045 * (t - t0) / (shot_end('list') - t0), sh=q)[0]
# ------------------------------------------------------------------ the door: marker, contract, phone (quads measured on the drawing, cams.py)
def _door(on=None):
    s = ui8.on_paper(IM['phone_door'], ui8.contract_paper('cream'), Q_PAPER); s = ui8.on_paper(s, ui8.door_marker(0, 39), Q_MARK, stroke=True)
    return screen_on(s, on, Q_PHONE) if on is not None else s
def screen_on(src, ui, quad, r=70):
    ui = np.array(ui).astype(np.float32) / 255 if isinstance(ui, Image.Image) else ui; h, w = ui.shape[:2]; m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=255); M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(quad))
    k = max(1, w / math.dist(quad[0], quad[1])); c = cv2.warpPerspective(cv2.GaussianBlur(ui, (0, 0), .35 * k), M, (src.shape[1], src.shape[0]), flags=cv2.INTER_LINEAR); a = cv2.GaussianBlur(cv2.warpPerspective(np.array(m).astype(np.float32) / 255, M, (src.shape[1], src.shape[0])), (0, 0), .6)[..., None]
    return src * (1 - a) + c * a
def ui_call(live):
    im = Image.new('RGB', (UW, UH), (30, 60, 128) if not live else (24, 74, 58)); d = ImageDraw.Draw(im); d.ellipse([270, 230, 630, 590], fill=(232, 190, 70)); d.text((450, 406), '霜', font=font('heavy', 210), fill=(40, 50, 100), anchor='mm')
    d.text((450, 730), '品牌经理', font=font('heavy', 180), fill=(255, 255, 255), anchor='mm'); d.text((450, 880), '来电' if not live else '免提', font=font('heavy', 120), fill=(210, 224, 255) if not live else (150, 245, 180), anchor='mm')
    if live: d.ellipse([350, 1110, 550, 1310], fill=(215, 60, 52)); d.arc([396, 1180, 504, 1288], 200, 340, fill=(255, 255, 255), width=24)
    else: d.ellipse([130, 1110, 330, 1310], fill=(215, 60, 52)); d.arc([176, 1180, 284, 1288], 200, 340, fill=(255, 255, 255), width=24); d.ellipse([570, 1110, 770, 1310], fill=(60, 180, 95)); d.arc([616, 1180, 724, 1288], 200, 340, fill=(255, 255, 255), width=24)
    out = Image.new('RGB', (UW, 1725), im.getpixel((4, 4))); out.paste(im, (0, 110)); return out      # the drawn phone is taller than our usual screen
D_OFF, D_RING, D_LIVE = _door(), _door(ui_call(False)), _door(ui_call(True))
def S_phone1(t, t0): return card_in(cam(D_OFF, 'phone1', t)[0], CARD_DAY, t, CARD1, (400, 170))
def S_door(t, t0): return cam(D_OFF, 'door', t)[0]
def ringing(t): return any(a <= t < a + 0.85 for a in RINGS)
def S_ph14(t, t0):
    b = 5 * math.sin(2 * math.pi * 11 * twos(t)) if ringing(t) else 0; w = at('14', '假', 0, -.25); u = .12 * clamp01((t - t0) / (w - t0)) + .88 * ease_io((t - w) / 1.5)
    img, M = cam(D_LIVE if t >= PICK else D_RING, 'ph14', t, (b, 0), u=u)
    if t < PICK or L['14'] <= t < w: x, y = pt(M, *PHC); img = ring_waves(img, x, y, t, 1.0 if t < PICK else .6)
    return img
def ring_waves(img, x, y, t, a=1.0):
    m = np.zeros((H, W), np.float32); j = 5 * ((fr(twos(t)) // 2) % 2)
    for k in (0, 1, 2):
        for c in (180, 0): cv2.ellipse(m, (int(x), int(y)), (PHR[0] + 46 * k + j, PHR[1] + 46 * k + j), 0, c - 20, c + 20, 1.0, 9, cv2.LINE_AA)
    return over(over(img, np.array([0.10, 0.12, 0.14], np.float32), cv2.dilate(m, np.ones((7, 7), np.uint8)) * a), np.ones(3, np.float32), m * a)
# ------------------------------------------------------------------ people
def S_read(t, t0): return talk('read2', 'read', t, '02')[0]
def S_arms(t, t0):
    q = (0, -13 * abs(math.sin(2 * math.pi * 1.9 * (t - t0))) * math.exp(-.5 * (t - t0))); img = talk('arms_up', 'arms', t, '02', q)[0]; m_, c_ = focus_lines(t, alpha=.42 * (1 - .5 * (t - t0) / 2.5), seed=6, inner=(.95, .95), cx=960, cy=480, col=(1, .93, .72)); return over(img, c_, m_)
def S_rib(t, t0): return cam(IM['rib_down'], 'rib', t, shake(t, t0, 26, .4, 5))[0]
def S_si3(t, t0): return card_in(talk('si_flat', 'si3', t, '03')[0], CARD_JIA, t, CARD3, cardbox(CARD_JIA))
def S_lg5(t, t0): return talk('lg_sad', 'lg5', t, '05')[0]
def S_si6(t, t0): return talk('si_edit', 'si6', t, '06')[0]
def S_lg7(t, t0): return cam(IM['lg_sad'], 'lg7', t)[0]
def S_ly9(t, t0): return talk('ly_door', 'ly9', t, '09')[0]
def S_glass(t, t0):
    img, M = cam(IM['lg_glasses'], 'glass', t); x, y = pt(M, *GLINT); return sparkle_glint(img, x, y, t, t0 + .75, 90)
def S_pov9(t, t0):
    img = talk('ly_door', 'pov9', t, '09')[0]; s = 20 * (1 - ease_io((t - t0) / .28)) ** 1.2
    if s > .4: img = cv2.GaussianBlur(img, (0, 0), s)
    img = pov(img, clamp01((t - t0 - .05) / .15))
    return card_in(img, HUD_EV, t, PING, cardbox(HUD_EV))
def S_ev(t, t0):
    u = (t - t0) / (shot_end('ev') - t0); img = view(EVPIC, 2 * lerp(766, 772, u), 2 * lerp(582, 588, u), lerp(1.22, 1.36, u))[0]; img = brackets_q(img, t, t0, u); return comp(pov(img), HUD_EV)
def brackets_q(img, t, t0, u): return img
def ui_msg():
    im = Image.new('RGB', (1600, 760), (26, 28, 34)); d = ImageDraw.Draw(im); d.rectangle([0, 0, 1600, 150], fill=(38, 41, 49)); d.ellipse([52, 25, 152, 125], fill=(120, 92, 40)); d.text((102, 75), 'R', font=font('hira', 70), fill=(255, 235, 190), anchor='mm'); d.text((186, 75), 'Rex', font=font('hira', 88), fill=(255, 255, 255), anchor='lm')
    d.rounded_rectangle([52, 200, 1330, 710], 50, fill=(240, 242, 246)); f = font('heavy', 196); d.text((110, 334), '打断点什么。', font=f, fill=(24, 26, 32), anchor='lm'); d.text((110, 572), '直播。', font=f, fill=(24, 26, 32), anchor='lm'); return np.array(im).astype(np.float32) / 255
_ip = np.array(Image.open(R7 + 'scene3/gen/ins_phone.png').convert('RGB')).astype(np.float32) / 255
EVPIC = screen_on(cv2.resize(_ip * .62, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC), ui_msg(), [(2 * x, 2 * y) for x, y in ((376, 522), (1048, 434), (1236, 592), (447, 718))], 96)
def S_si11(t, t0): return card_in(talk('si_post', 'si11', t, '11')[0], CARD_ZJ, t, CARD11, cardbox(CARD_ZJ))
def S_ly12(t, t0): return card_in(talk('ly_bun', 'ly12', t, '12')[0], CARD_PEI, t, CARD12, cardbox(CARD_PEI))
def S_lg12(t, t0): return card_in(cam(IM['lg_firm'], 'lg12', t)[0], CARD_PEI, t, CARD12, cardbox(CARD_PEI))
def S_ly12b(t, t0): return card_in(talk('ly_bun', 'ly12b', t, '12')[0], CARD_PEI, t, CARD12, cardbox(CARD_PEI))
def S_lg13(t, t0): return talk('lg_firm', 'lg13', t, '13')[0]
EVTH = Image.fromarray((np.clip(view(EVPIC, 1600, 1130, 1.24)[0], 0, 1) * 255).astype(np.uint8)).resize((720, 405), Image.LANCZOS)
def trash(d, cx, cy, s, col, lid=0): d.rounded_rectangle([cx - s * .36, cy - s * .30, cx + s * .36, cy + s * .5], int(s * .08), outline=col, width=10); d.line([(cx - s * .5, cy - s * .34 - lid), (cx + s * .5, cy - s * .34 - lid * 1.6)], fill=col, width=12); d.line([(cx - s * .14, cy - s * .44 - lid), (cx + s * .14, cy - s * .44 - lid)], fill=col, width=12); [d.line([(cx + q * s, cy - s * .12), (cx + q * s, cy + s * .34)], fill=col, width=8) for q in (-.14, .14)]
def ui_del(t):
    im = Image.new('RGB', (UW, UH), (26, 28, 34)); d = ImageDraw.Draw(im); d.rectangle([0, 0, UW, 150], fill=(38, 41, 49)); d.text((UW / 2, 76), '证据', font=font('heavy', 92), fill=(255, 255, 255), anchor='mm'); tap = t >= TAPD; u = clamp01((t - TAPD - .12) / .38); gone = t >= GONE
    trash(d, 450, 800, 200, (235, 90, 76) if tap else (150, 156, 168), 34 if tap and not gone else 0)
    if u < 1: k = 1 - .86 * ease_io(u); w, h = int(720 * k), int(405 * k); y = lerp(450, 740, ease_io(u) ** 1.3); im.paste(EVTH.resize((w, h), Image.LANCZOS), (int(450 - w / 2), int(y - h / 2)))
    if gone: d.text((450, 420), '已删除', font=font('heavy', 200), fill=(255, 255, 255), anchor='mm'); d.text((450, 570), 'deleted', font=font('song', 88), fill=(190, 196, 208), anchor='mm')
    s_ = .95 if tap and t < TAPD + .14 else 1; d.rounded_rectangle([450 - 340 * s_, 1060 - 95 * s_, 450 + 340 * s_, 1060 + 95 * s_], 60, fill=((255, 100, 86) if s_ < 1 else (206, 52, 44)) if not gone else (58, 61, 70)); d.text((330, 1060), '删除', font=font('heavy', 118), fill=(255, 255, 255) if not gone else (120, 124, 134), anchor='mm'); d.text((610, 1067), 'delete', font=font('song', 68), fill=(255, 226, 220) if not gone else (120, 124, 134), anchor='mm')
    return im
def S_del(t, t0):
    k = back_out(clamp01((t - t0) / .2), 1.2); img = phone_over(bgdrift(blurred('lg_firm', (768, 470, 1.2), 22, .45), t), ui_del(t), 960 + 5 * math.sin(t * 1.9), 20 + 4 * math.sin(t * 2.6) + (1 - k) * 300, 730 * (1 + .012 * (t - t0)), .6 * math.sin(t * 1.5)); return img
def S_siw(t, t0): return cam(IM['si_edit'], 'siw', t)[0]
def S_lg15(t, t0): return talk('lg_dignity', 'lg15', t, '15')[0]
def S_wide(t, t0): return cam(IM['wide_look'], 'wide', t)[0]
def S_bai(t, t0): return talk('bai_nod', 'bai', t, '16')[0]
_dw = ui8.on_paper(ui8.on_paper(np.array(Image.open(E + 'ref/set_roof_day.png').convert('RGB')).astype(np.float32) / 255, ui8.poster_paper(), ui8.POSTER_QUAD), ui8.door_marker(0, 39), ui8.DOOR_QUAD, stroke=True)
def S_doorway(t, t0): return cam(_dw, 'doorway', t)[0]
