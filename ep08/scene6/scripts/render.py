# Ep08 scene 6 renderer (左勾拳, script rows 1-17).  Held drawings + camera moves, hard cuts, mouth flaps on twos, impact frames, code graphics (ep08/ref/scripts/ui8.py).
# Helpers: rlib.py.  Logan's own view through the glasses (rows 8, 10, 12) is the only place with the lens edge and the status corner.   usage: render.py OUT_clean.mp4 [--preview t1,t2,...]
BILI = False      # the milder Bilibili version: here only the drop of blood in row 11.  Also switched on by --bili
import sys, os, math, subprocess, json
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import times as T
from times import S3, G, E, L, BT, FPS, T_END, SHOTS, shot_at, shot_start, shot_end, wt, end
import rlib
from rlib import *   # noqa
sys.path.insert(0, E + 'ref/scripts')
import ui7, ui8
BILI = BILI or '--bili' in sys.argv
CAND = E + 'cand/'
# ------------------------------------------------------------------ drawings
KEYS = ['coat', 'stone_wide', 'stone_face', 'whisper', 'fist', 'baozi', 'lg_bun', 'kick', 'snapped', 'offer', 'tie', 'ready', 'feet', 'bai_see', 'pov_guard', 'pov_jab', 'pov_cross', 'pov_hook', 'crowd', 'bai_shout', 'flick', 'nod', 'lg_oh', 'enough',
        'shou', 'redroof', 'load', 'bai_walk', 'fistlens']
# rows 4, 10 and 13 wait for the owner's choice: until gen/<key>.png exists, the recommended candidate stands in, framed as listed (centre x, y, zoom)
STAND = {'hook_body': ('hook_body_A', None), 'counter': ('counter_A', None), 'hook_rib': ('hook_rib_A', None), 'jab': ('hook_body_A', (800, 215, 2.3)), 'knees': ('hook_body_A', (1020, 420, 2.0)), 'slip': ('counter_A', (900, 230, 1.9)), 'lg_shout': ('@ready', None),
         'turned': ('counter_A', (480, 170, 3.0)), 'arm': ('hook_rib_A', (930, 260, 2.4)), 'catch': ('hook_rib_A', (1220, 175, 3.2)), 'lg_down': ('hook_rib_A', (1010, 330, 1.9))}
ALT = json.load(open(S3 + 'scripts/alt.json')) if os.path.exists(S3 + 'scripts/alt.json') else {}      # key -> the drawing used instead of the first try
PT = json.load(open(S3 + 'scripts/points.json')) if os.path.exists(S3 + 'scripts/points.json') else {}   # measured points, source px
STANDIN = set()
def kfile(k):
    for p in (G + f'layers/key_{k}.png', G + ALT.get(k, k) + '.png'):
        if os.path.exists(p): return p
for k in KEYS:
    p = kfile(k)
    if p is None: print('MISSING', k); IM[k] = np.full((1024, 1536, 3), .25, np.float32)
    else: IM[k] = rd(p)
for k, (src, cam) in STAND.items():
    p = kfile(k)
    if p: IM[k] = rd(p)
    else: IM[k] = IM[src[1:]] if src[0] == '@' else rd(CAND + src + '.png'); STANDIN.add(k)
def barrel(img, x, y, w, h, ang):
    """the ONE ribbed gold barrel on HIS RIGHT temple arm, where a drawing left it out (measured, source px)."""
    S_ = 8; n = int(3 * max(w, h)); m = np.zeros((n * S_, n * S_), np.uint8); r = np.zeros_like(m); c = n * S_ / 2; ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang)); q = lambda u, v: [c + (u * ca - v * sa) * S_, c + (u * sa + v * ca) * S_]
    cv2.fillPoly(m, [np.array([q(-w / 2, -h / 2), q(w / 2, -h / 2), q(w / 2, h / 2), q(-w / 2, h / 2)], np.int32)], 255)
    for i in range(3): u = w * (-.25 + .25 * i); cv2.line(r, [int(v) for v in q(u, -h / 2)], [int(v) for v in q(u, h / 2)], 255, max(1, int(S_ * w * .07)))
    m, r = [cv2.resize(a, (n, n), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255 for a in (m, r)]; x0, y0 = int(round(x - n / 2)), int(round(y - n / 2)); o = img.copy(); g = o[y0:y0 + n, x0:x0 + n]; g = g * (1 - m) + np.float32([.80, .58, .20]) * m; g = g * (1 - r * .55) + np.float32([.35, .22, .08]) * r * .55; o[y0:y0 + n, x0:x0 + n] = g; return o
for k, v in PT.get('barrel', {}).items(): IM[k] = barrel(IM[k], *v)
for k, (x, y, ln, wd) in PT.get('blood', {}).items(): IM[k] = ui7.blood(IM[k], (x, y), ln, 0, wd, on=not BILI)
IM['enough'] = IM['enough'][:, ::-1].copy()      # she stands on Logan's side and shouts at 石脸, who is on the viewer's left
IM['fist'] = IM['fist'][:, ::-1].copy()      # drawn on the viewer's left of the thigh, which reads as his right hand: mirrored, it is his LEFT
def _degold(k, x, y, w, h, ang):                                                # a second gold mark drawn on the wrong temple: the ONE barrel is on HIS RIGHT
    a = IM[k]; q = cv2.boxPoints(((x, y), (w, h), ang)); m = np.zeros(a.shape[:2], np.float32); cv2.fillPoly(m, [np.int32(q * 16)], 1.0, cv2.LINE_AA, 4); m = cv2.GaussianBlur(m, (0, 0), .7)[..., None]; IM[k] = a * (1 - m) + a.mean(2, keepdims=True) * np.float32([.36, .38, .44]) * m
_degold('ready', 890, 302, 14, 10, -10); _degold('whisper', 1147, 359, 9, 7, -10)
if 'slip' not in STANDIN: _degold('slip', 960.5, 585.5, 34, 9.5, -36)
if 'lg_shout' not in STANDIN: _degold('lg_shout', 1074, 323, 22, 13, -28)
def _poly(im, p, mul): m = np.zeros(im.shape[:2], np.float32); cv2.fillPoly(m, [np.int32(np.float32(p) * 16)], 1.0, cv2.LINE_AA, 4); m = cv2.GaussianBlur(m, (0, 0), .8)[..., None]; return im * (1 - m + m * np.float32(mul))
if 'catch' not in STANDIN: _degold('catch', 804, 275, 9, 20, 10)
if 'knees' not in STANDIN: IM['knees'] = _poly(IM['knees'], [(1008, 772), (1046, 766), (1032, 836), (1006, 828)], (.28, .28, .32))
for p in ([(835, 370), (840, 355), (853, 355), (861, 346), (891, 342), (909, 350), (915, 365), (912, 382), (908, 397), (894, 401), (867, 403), (849, 408), (837, 397)], [(633, 290), (644, 270), (663, 231), (697, 226), (718, 249), (710, 284), (691, 308), (657, 326), (634, 308)]): IM['hook_rib'] = _poly(IM['hook_rib'], p, (.64, .68, .76))      # 石脸's gloves darker than the white tape
def _sky(im, x0, y0, x1, y1, dy): src = (im * 255).astype(np.uint8); p = src[y0 - dy:y1 - dy, x0:x1]; return cv2.seamlessClone(p, src, np.full(p.shape[:2], 255, np.uint8), ((x0 + x1) // 2, (y0 + y1) // 2), cv2.NORMAL_CLONE).astype(np.float32) / 255
IM['hook_rib'] = _sky(IM['hook_rib'], 1146, 120, 1292, 222, 104)      # the glasses drawn there were the wrong shape
def _glasses():
    a = rd(E + 'ref/lantern_glasses.png')[570:1000, 800:1500]; neu = a[..., 0] - a[..., 2]; m = np.clip((.065 - neu) / .05, 0, 1); gold = (a[..., 0] > .5) & (neu > .2); m = np.maximum(m, gold); lab_n, lab, st, _ = cv2.connectedComponentsWithStats((m > .5).astype(np.uint8)); keep = np.isin(lab, [i for i in range(1, lab_n) if st[i, 4] > 400]); m = m * cv2.dilate(keep.astype(np.uint8), np.ones((3, 3), np.uint8))
    lay = np.dstack([np.clip(a * 1.2 + .03, 0, 1), m]).astype(np.float32); b = np.zeros(m.shape, np.float32); return lay
GLS_ = _glasses()
POSTER_Q = {'stone_wide': [(1182, 299), (1294, 291), (1295, 592), (1182, 592)], 'bai_walk': [(1180, 252), (1318, 235), (1319, 541), (1179, 538)]}      # the 1986 film poster left of the doorway
for k, q in POSTER_Q.items(): IM[k] = ui8.on_paper(IM[k], ui8.poster_paper(), q)
_m = np.zeros(IM['whisper'].shape[:2], np.uint8); cv2.ellipse(_m, (374, 363), (8, 14), 0, 0, 360, 255, -1); IM['whisper'] = cv2.inpaint((IM['whisper'] * 255).astype(np.uint8), _m, 4, cv2.INPAINT_TELEA).astype(np.float32) / 255      # his hoop is in the other ear
PATCH = ['whisper', 'baozi', 'offer', 'ready', 'lg_oh', 'shou', 'bai_walk']
for k in PATCH: IM[k + '_o'] = patch_on(IM[k], k + '_open')
if 'lg_shout' in STANDIN: IM['lg_shout'] = IM['ready_o']
rlib.STATUS = ui8.status_layer(100, 39)
# ------------------------------------------------------------------ this scene's graphics
def talk(name, t, a, b, *ids, sh=(0, 0), io=False): u = U(shot_at(t)[0], t); return mv(lids(name, t, *ids), a, b, ease_io(u) if io else u, sh=sh)
def grade(img, r, g, b): return np.clip(img * np.float32([r, g, b]), 0, 1)
def flick_(t): return .9 + .1 * math.sin(twos(t) * 37)
CARD2 = ui8.card_layer(**ui8.CARDS['6.2'], x=70, y=60)
HUDRIB = ui8.hud_layer(['右边肋骨'], at=(1370, 560), s=84, col=ui8.WARN)
def _sm(p):                                                                    # a closed smooth curve through the measured outline
    p = np.float32(p); n = len(p); o = []
    for i in range(n):
        a, b, c, d = p[i - 1], p[i], p[(i + 1) % n], p[(i + 2) % n]
        for u in (0, .25, .5, .75): o.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return o
OUTL = {k: _sm(v) for k, v in dict(                                            # his outline in the three first-person punches, measured, source px
    pov_jab=[(400, 1023), (430, 930), (505, 800), (520, 680), (462, 510), (440, 560), (395, 640), (300, 712), (245, 660), (250, 545), (350, 430), (400, 310), (470, 252), (555, 270), (578, 330), (590, 320), (560, 235), (530, 175), (540, 80), (640, 14), (738, 75), (755, 170), (735, 235), (780, 262), (930, 260), (1020, 285), (1190, 257), (1400, 330), (1482, 470), (1450, 640), (1360, 662), (1130, 650), (1100, 704), (1000, 680), (940, 620), (890, 690), (865, 810), (915, 1023)],
    pov_cross=[(500, 1023), (520, 910), (610, 780), (670, 690), (640, 560), (590, 512), (540, 580), (430, 600), (300, 570), (180, 620), (90, 570), (25, 400), (110, 220), (330, 133), (470, 175), (530, 245), (650, 240), (780, 235), (800, 215), (785, 150), (805, 60), (910, 8), (1002, 60), (1018, 160), (1000, 235), (1080, 222), (1130, 300), (1180, 410), (1255, 510), (1262, 630), (1205, 668), (1100, 610), (1050, 510), (1000, 600), (985, 705), (1080, 830), (1130, 920), (1150, 1023)],
    pov_hook=[(400, 1023), (520, 860), (595, 780), (570, 660), (515, 590), (420, 670), (300, 715), (255, 650), (270, 560), (345, 480), (400, 310), (500, 250), (560, 275), (592, 340), (575, 240), (550, 180), (562, 80), (665, 18), (772, 70), (795, 175), (780, 245), (870, 245), (1000, 200), (1110, 235), (1230, 218), (1420, 240), (1520, 370), (1500, 520), (1420, 640), (1370, 740), (1200, 755), (1040, 735), (1000, 650), (955, 780), (985, 1023)]).items()}
def art(k):
    """gold prediction: line art plus a faint fill of 石脸 in the drawing of the punch that is about to come."""
    b = IM[k]; g = (cv2.cvtColor(cv2.GaussianBlur(b, (0, 0), 1), cv2.COLOR_RGB2GRAY) * 255).astype(np.uint8); m = np.zeros(g.shape, np.uint8); q = np.int32(OUTL[k]); cv2.fillPoly(m, [q], 1); rim = np.zeros(g.shape, np.uint8); soft = cv2.Canny((cv2.cvtColor(cv2.GaussianBlur(b, (0, 0), 3.5), cv2.COLOR_RGB2GRAY) * 255).astype(np.uint8), 14, 34)      # the near glove is painted out of focus: its knuckle lines need a softer look
    soft[:, 500:950] = 0; cv2.polylines(rim, [q], True, 255, 4, cv2.LINE_AA)
    e = cv2.dilate(np.maximum(cv2.Canny(g, 60, 150), soft).astype(np.float32) / 255 * cv2.erode(m, np.ones((13, 13), np.uint8)), np.ones((2, 2), np.uint8)); e = np.maximum(e, rim.astype(np.float32) / 255 * .9); return np.clip(e + .12 * cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1), 0, 1)
GH = {k: art(k) for k in ('pov_jab', 'pov_cross', 'pov_hook')}
def ghost(img, M, k, a, t, col=(1.0, .80, .28)):
    g = cv2.warpAffine(GH[k], M, (W, H), flags=cv2.INTER_LINEAR); c = np.float32(col); sh = np.clip(cv2.GaussianBlur((g > .05).astype(np.float32), (0, 0), 12), 0, 1); img = img * (1 - .55 * sh[..., None] * a)
    img = np.clip(img + (cv2.GaussianBlur(g, (0, 0), 8) * .45)[..., None] * c * a, 0, 1); return over(img, c, np.clip(g * 1.15, 0, 1) * a * flick_(t))
_XX = np.linspace(0, 1, W, dtype=np.float32)[None, :]; _YY = np.linspace(0, 1, H, dtype=np.float32)[:, None]
def red_side(img, a):
    """row 12: the whole right-hand side of what he sees goes red, because that is the side of his own bad rib."""
    m = np.clip((_XX - .56) / .44, 0, 1) ** 1.3 * a; return np.clip(img * (1 - .55 * m[..., None]) + np.float32([.95, .10, .06]) * .62 * m[..., None], 0, 1)
# ------------------------------------------------------------------ shots.  Cameras: (centre x, centre y, zoom) in source px
def S_coat(t, t0): return mv(IM['coat'], (640, 520, 1.12), (800, 560, 1.0), ease_out(U('coat', t)), sh=plus(jolt(t, t0 + .02, 30, .3, 1), jolt(t, t0 + .62, 18, .25, 2)))[0]
def S_stone_wide(t, t0): return mv(IM['stone_wide'], (880, 428, 1.12), (820, 344, 1.42), U('stone_wide', t), sh=hand(t, 3))[0]
def S_stone_face(t, t0): return mv(IM['stone_face'], (768, 420, 1.0), (768, 350, 1.2), U('stone_face', t), sh=hand(t, 3))[0]
def S_whisper(t, t0): return talk('whisper', t, (800, 430, 1.02), (790, 378, 1.16), '02', sh=hand(t, 3))[0]
def S_fist(t, t0):
    img = mv(IM['fist'], (768, 500, 1.0), (*PT.get('fist', (860, 590)), 1.25), U('fist', t), sh=plus(jolt(t, t0 + .85, 12, .3, 3), hand(t, 3)))[0]; return card_in(img, CARD2, t, T.CARD2, (500, 150))
def S_stone_face2(t, t0): return comp(mv(IM['stone_face'], (580, 380, 1.33), (545, 330, 1.52), U('stone_face2', t), sh=hand(t, 3))[0], CARD2)
def S_baozi(t, t0): return talk('baozi', t, (768, 438, 1.02), (750, 372, 1.2), '03', sh=plus(jolt(t, t0 + .16, 12, .25, 4), hand(t, 4)))[0]
def standcam(k, t, z=1.12, sh=(0, 0), rot=0.0):
    c = STAND[k][1]; u = U(k, t); return view(IM[k], c[0], c[1], c[2] * lerp(1, z, u), rot=rot, sh=sh)
def S_jab(t, t0):                                                              # 4
    j = plus(jolt(t, t0 + 1 / FPS, 40, .25, 5), jolt(t, t0 + .30, 34, .25, 6), hand(t, 7))
    if 'jab' in STANDIN: img, M = standcam('jab', t, 1.12, j); x, y = pt(M, 738, 188)
    else: a = PT['jab']; img, M = mv(IM['jab'], (a[0] + 235, a[1] + 175, 1.02), (a[0] + 150, a[1] + 90, 1.24), U('jab', t), sh=j); x, y = pt(M, *a)
    f = int(round((t - t0) * FPS)); img = 1 - invert_impact(img) if f == 0 else img
    return burst(burst(fl(img, t, .4, 5, x, y, (.55, .6)), x, y, t, t0 + 1 / FPS, 170, 5, .2), x, y, t, t0 + .30, 170, 6, .2)
def S_jab_none(t, t0): return mv(IM['stone_face'], (768, 380, 1.5), (768, 330, 1.85), U('jab_none', t), sh=hand(t, 4))[0]
def S_hook_body(t, t0): x, y = PT['hook_body']; return whit('hook_body', t, t0, (x - 10, y + 40, 1.45), (x, y + 10, 2.9), (x, y), -10, amp=60, seed=7, d=shot_end('hook_body') - t0, s=230)      # on the screen for under half a second, pushing in on the fist
def S_knees(t, t0):
    j = plus(jolt(t, t0 + .10, 30, .3, 8), jolt(t, t0 + .62, 22, .3, 9), hand(t, 4)); return standcam('knees', t, 1.2, j)[0] if 'knees' in STANDIN else mv(IM['knees'], *PT['knees_cam'], U('knees', t), sh=j)[0]
def S_lg_bun(t, t0): x, y = PT.get('lg_bun', (768, 430)); return mv(IM['lg_bun'], (x, y + 40, 1.0), (x, y, 1.3), U('lg_bun', t), sh=plus(jolt(t, t0, 14, .25, 10), hand(t, 3)))[0]
def S_kick(t, t0): x, y = PT['kick']; return whit('kick', t, t0, (x - 40, 520, 1.0), (x + 60, y - 60, 1.3), (x, y), 0, amp=80, seed=11, d=.75, s=340, sweat=False)      # 5
def S_snapped(t, t0):
    s_ = plus(*[jolt(t, t0 + d, a, .25, 12 + i) for i, (d, a) in enumerate(((.10, 40), (.45, 12), (.95, 14), (1.42, 16)))]); return mv(IM['snapped'], (768, 440, 1.0), (*PT.get('snapped', (890, 372)), 1.2), U('snapped', t), sh=plus(s_, hand(t, 4)))[0]
def S_offer(t, t0): return talk('offer', t, (768, 434, 1.0), (810, 372, 1.2), '06', sh=hand(t, 3))[0]                                                    # 6
def S_tie(t, t0): return mv(IM['tie'], (768, 480, 1.0), (*PT.get('tie', (768, 430)), 1.3), U('tie', t), sh=plus(jolt(t, t0 + 1.12, 12, .2, 16), hand(t, 3)))[0]
def S_ready(t, t0):                                                            # 7
    img, M = talk('ready', t, (768, 460, 1.0), (768, 420, 1.18), '07', sh=hand(t, 3))
    for i, p in enumerate(PT.get('ready_lens', [])): img = gold_glint(img, *pt(M, *p), t, t0 + .10 + .1 * i, 60, .55)
    return img
def S_feet(t, t0): x, y = PT.get('feet', (560, 760)); img, M = mv(IM['feet'], (768, 540, 1.12), (x + 120, y - 120, 1.3), U('feet', t), sh=plus(jolt(t, T.A2, 44, .35, 17), hand(t, 5))); return dust(img, *pt(M, x + 60, y + 90), t, T.A2, 620, 3, .6, 40)
def S_bai_see(t, t0): return mv(IM['bai_see'], (768, 470, 1.02), (*PT.get('bai_see', (740, 380)), 1.3), U('bai_see', t), sh=hand(t, 3))[0]
def miss(name, k, dx, dy, seed, t, t0):
    """row 8: 0.30 s of the gold prediction over his guard, then the real punch on the same line, and the view gets out of its way."""
    r = t0 + .30; gx = {'pov_jab': 840, 'pov_cross': 662, 'pov_hook': 820}[k]      # the guard is framed so that his head is where the prediction starts from
    if t < r: img, M = mv(IM['pov_guard'], (gx, 304, 1.72), (gx, 298, 1.86), (t - t0) / .30, sh=hand(t, 9)); return pov(ghost(img, view(IM[k], 768, 500, 1.10, sh=hand(t, 9))[1], k, clamp01((t - t0) / .08), t))
    u = ease_out((t - r) / (shot_end(name) - r)); f = int(round((t - r) * FPS)); img, M = view(IM[k], 768 + dx * u, 500 + dy * u, 1.10 + .30 * u, rot=(3.5 if dx > 0 else -3.5 if dx < 0 else 0) * u, sh=plus(jolt(t, r, 30, .3, seed), hand(t, 9)))
    if f == 0: img = 1 - invert_impact(img)
    return pov(fl(img, t, .65 * (1 - .5 * u), seed, 960 - dx * 1.2, 500, (.55, .6)))
def S_miss1(t, t0): return miss('miss1', 'pov_jab', -190, 40, 18, t, t0)            # slips to his left: the glove goes by on the right
def S_miss2(t, t0): return miss('miss2', 'pov_cross', 190, 40, 19, t, t0)
def S_miss3(t, t0): return miss('miss3', 'pov_hook', 0, 210, 20, t, t0)             # and under
def S_crowd(t, t0): b_ = abs(math.sin((t - t0) * 9)); return mv(IM['crowd'], (768, 520, 1.02), (760, 470, 1.24), U('crowd', t), sh=plus((0, -16 * b_), jolt(t, t0, 26, .3, 21), hand(t, 6)))[0]
def S_bai_shout(t, t0): x, y = PT.get('bai_shout', (820, 420)); img, M = mv(IM['bai_shout'], (768, 480, 1.0), (x, y, 1.26), U('bai_shout', t), sh=plus(jolt(t, t0, 34, .35, 22), hand(t, 7))); return fl(img, t, .45, 22, *pt(M, x, y), (.6, .7))       # 9
def S_flick(t, t0): x, y = PT.get('flick', (760, 330)); return lead(wcam('flick', (768, 512, 1.0), (x, y + 60, 1.3), ease_out((t - t0) / .5), plus(jolt(t, t0 + .06, 20, .25, 23), hand(t, 7)))[0], t, .45, 23)
def S_twitch(t, t0):                                                           # one centimetre, seen by Lantern
    gx, gy = PT.get('guard_glove', (820, 200)); k = t >= T.TW; img, M = mv(IM['pov_guard'], (757, 320, 1.75), (gx - 30, gy + 20, 2.7), ease_io(U('twitch', t)), sh=plus(jolt(t, T.TW, 20, .18, 24), hand(t, 4))); w_ = PT.get('guard_box', [52, 62]); a, b = pt(M, gx - w_[0], gy - w_[1]), pt(M, gx + w_[0], gy + w_[1]); o = 26 * (1 - ease_out((t - T.TW) / .15))
    return pov(brackets(img, a[0] - o, a[1] - o, b[0] + o, b[1] + o, 1.0 if int((t - T.TW) / .12) % 2 == 0 or t > T.TW + .5 else .3) if k else img)
def S_wait(t, t0): return talk('ready', t, (768, 420, 1.3), (768, 380, 1.62), '10', sh=hand(t, 2.5))[0]                                                      # 10
def S_ghost_jab(t, t0): img, M = mv(IM['pov_guard'], (840, 304, 1.74), (840, 298, 1.88), U('ghost_jab', t), sh=hand(t, 9)); return pov(ghost(img, view(IM['pov_jab'], 768, 500, 1.10, sh=hand(t, 9))[1], 'pov_jab', clamp01((t - t0) / .08), t))
def S_slip(t, t0):
    j = plus(jolt(t, t0, 34, .3, 25), hand(t, 7)); img = standcam('slip', t, 1.16, j, -3 * (1 - U('slip', t)))[0] if 'slip' in STANDIN else wcam('slip', *PT['slip_cam'], ease_out(U('slip', t)), j)[0]; return lead(img, t, .7, 25)
def S_lg_shout(t, t0): x, y = PT.get('lg_shout', (768, 440)); img, M = mv(IM['lg_shout'], (x, y - 15, 1.35), (x, y, 1.55), ease_in(U('lg_shout', t)), sh=plus(jolt(t, t0, 34, .35, 26), hand(t, 8))); return fl(img, t, .7, 26, *pt(M, x, y), (.5, .6))
def S_counter(t, t0):
    x, y = PT['counter']; f = int(round((t - t0) * FPS))
    if f <= 1: return np.ones((H, W, 3), np.float32) if f == 0 else 1 - invert_impact(wcam('counter', (x + 160, 460, 1.1), (x + 160, 460, 1.1), 0)[0])
    return whit('counter', t, t0, (x + 210, 480, 1.0), (x + 90, y + 90, 1.45), (x, y), 180, amp=84, seed=27, d=1.10, s=330, neg=False)
def S_turned(t, t0): return standcam('turned', t, 1.18, hand(t, 2.5))[0] if 'turned' in STANDIN else mv(IM['turned'], *PT['turned_cam'], U('turned', t), sh=hand(t, 2.5))[0]       # 11
def S_nod(t, t0): d = 30 * ease_io((t - T.NODT) / .28) - 18 * ease_io((t - T.NODT - .35) / .4); return mv(IM['nod'], (768, 440, 1.08), (*PT.get('nod', (768, 380)), 1.24), U('nod', t), sh=plus((0, d), hand(t, 2.5)))[0]
def S_lg_oh(t, t0): return talk('lg_oh', t, (768, 440, 1.02), (*PT.get('lg_oh', (768, 400)), 1.28), '12', sh=hand(t, 2.5))[0]                                 # 12
def S_pov_red(t, t0):
    k = clamp01((t - t0) / .12) * (.72 + .28 * math.cos((t - t0) * 17)); g = t - T.GH13; img, M = mv(IM['pov_guard'], (757, 330, 1.65), (830, 300, 1.95), ease_in(U('pov_red', t)), sh=plus(jolt(t, t0 + .03, 16, .3, 28), hand(t, 7)))
    if g >= 0: img = ghost(img, view(IM['pov_hook'], 768, 500, 1.10, sh=hand(t, 7))[1], 'pov_hook', clamp01(g / .08), t, (1.0, .36, .24))
    return card_in(pov(red_side(img, k)), HUDRIB, t, T.HUD12, (1560, 634))
def S_arm(t, t0): j = plus((0, 5 * math.sin(t * 60)), hand(t, 4)); return red_side(standcam('arm', t, 1.15, j)[0] if 'arm' in STANDIN else mv(IM['arm'], *PT['arm_cam'], U('arm', t), sh=j)[0], 0)      # 13
def fly(im, x, y, w, ang):
    """the real glasses (ref/lantern_glasses.png) as one rigid cut-out, with the red band loose between the temple tips."""
    h_, w_ = GLS_.shape[:2]; k = w / w_; c, s = math.cos(math.radians(ang)) * k, math.sin(math.radians(ang)) * k; M = np.float32([[c, -s, x - c * w_ / 2 + s * h_ / 2], [s, c, y - s * w_ / 2 - c * h_ / 2]]); lay = cv2.GaussianBlur(GLS_, (0, 0), max(.01, .35 / k)); lay = cv2.warpAffine(np.dstack([lay[..., :3] * lay[..., 3:], lay[..., 3]]), M, (im.shape[1], im.shape[0]))
    a_, b_ = M @ np.float32([95, 385, 1]), M @ np.float32([612, 385, 1]); q = M @ np.float32([360, 620, 1]); p = [((1 - u) ** 2 * a_ + 2 * u * (1 - u) * q + u * u * b_) for u in np.linspace(0, 1, 25)]; m = np.zeros(im.shape[:2], np.float32); cv2.polylines(m, [np.int32(np.float32(p) * 16)], False, 1.0, 2, cv2.LINE_AA, 4); m = cv2.GaussianBlur(m, (0, 0), .7)
    im = im * (1 - m[..., None]) + np.float32([.62, .10, .10]) * m[..., None]; return im * (1 - lay[..., 3:]) + lay[..., :3]
def S_hook_rib(t, t0):
    x, y = PT['hook_rib']; u = (twos(t) - t0) / .95; IM['rib_fly'] = fly(IM['hook_rib'], 1150 + 190 * ease_out(u), 130 - 190 * u + 200 * u * u, 128, -25 + 190 * u); rlib._W.pop(('rib_fly', 142, 142), None); return whit('rib_fly', t, t0, (x + 60, 500, 1.0), (x + 130, y - 20, 1.38), (x, y), -15, z=.16, amp=95, seed=29, d=shot_end('hook_rib') - t0, s=230)
def S_catch(t, t0): j = plus(jolt(t, t0 + .16, 24, .25, 30), hand(t, 5)); return standcam('catch', t, 1.12, j)[0] if 'catch' in STANDIN else mv(IM['catch'], *PT['catch_cam'], ease_out(U('catch', t)), sh=j)[0]
def S_enough(t, t0): x, y = PT.get('enough', (768, 400)); j = jolt(t, L['14'] + wt('14', '他'), 26, .3, 32); img, M = mv(IM['enough'], (768, 470, 1.0), (x, y, 1.36), U('enough', t), sh=plus(j, jolt(t, t0, 40, .4, 31), hand(t, 8))); return fl(img, t, .45, 31, *pt(M, x, y), (.6, .7))      # 14
def S_lg_down(t, t0): j = plus((0, 7 * math.sin(t * 23) * (1 if t > t0 + .7 else 0)), jolt(t, t0 + 1.24, 26, .3, 33), hand(t, 4)); return standcam('lg_down', t, 1.16, j)[0] if 'lg_down' in STANDIN else mv(IM['lg_down'], *PT['lg_down_cam'], U('lg_down', t), sh=j)[0]
def S_shou(t, t0): return talk('shou', t, (768, 480, 1.0), (*PT.get('shou', (768, 420)), 1.26), '15', sh=hand(t, 3))[0]                                       # 15
def _hair(im):                                                                 # one onlooker was drawn with a shaved head: he would read as 石脸, so he gets hair
    r_ = np.random.default_rng(4); p_ = [(557 + 44 * r_.uniform(.96, 1.07) * math.cos(a), 728 + 50 * r_.uniform(.96, 1.07) * math.sin(a)) for i, a in enumerate(np.linspace(math.pi * .93, math.pi * 2.07, 31))]
    m = np.zeros(im.shape[:2], np.float32); cv2.fillPoly(m, [np.int32(p_)], 1.0, cv2.LINE_AA); return im * (1 - m[..., None]) + np.float32([.055, .04, .05]) * m[..., None]
IM['redroof'] = _hair(IM['redroof'])
def _red():
    q = PT.get('sheet'); s = IM['redroof']
    if not q: return s, s
    b = cv2.GaussianBlur(s, (0, 0), 1.5); pm = np.zeros(s.shape[:2], np.uint8); cv2.fillPoly(pm, [np.int32(q)], 1); per = (b.mean(2) < PT.get('sheet_dark', .22)) & (pm > 0); per[:int(min(q[2][1], q[3][1]) - 200)] = False
    per = cv2.morphologyEx(per.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)) > 0
    on = ui8.on_cloth(s, ui8.sheet_screen(**ui8.SHEET['6.16'], viewers='500万'), q, per); g = s.mean(2, keepdims=True); off = np.clip(g * np.float32([.55, .62, .95]) * .8, 0, 1); off = ui8.on_cloth(off, ui8.sheet_screen(rows=[], viewers='500万'), q, per); return on, off
RON, ROFF = _red()
def _nored(a): r_ = a[..., :1]; k = np.clip((r_ - .15) / .1, 0, 1); return a * (1 - k) + np.concatenate([r_ * .93, np.maximum(a[..., 1:2], r_ / 1.58), np.maximum(a[..., 2:], r_ / 2.35)], 2) * k
for k in ('shou', 'shou_o'): IM[k] = _nored(IM[k])      # row 15 comes before the sheet turns red: the drawn red light on him is taken out
def _redlit(a): u = np.linspace(1, 0, a.shape[1], dtype=np.float32)[None, :, None]; l = a.mean(2, keepdims=True); b = a * (1 - .30) + l * np.float32([1.30, .66, .5]) * .30; return np.clip(b * np.float32([1.02, .66, .60]) + l * np.float32([.34, .02, .01]) * (.25 + .75 * u), 0, 1)
for k in ('bai_walk', 'bai_walk_o'): IM[k] = _redlit(IM[k])      # row 17: the roof is red by now
def S_redroof(t, t0):                                                          # 16: blue night, then everything is red at once
    k = t >= t0 + .20; x, y = PT.get('red_c', (776, 420)); img = mv(RON if k else ROFF, (768, 380, 1.18), (x, y, 1.42), U('redroof', t), sh=plus(jolt(t, t0 + .20, 36, .4, 34), hand(t, 3)))[0]; return img * (1 + .10 * math.sin((t - t0) * 12)) if k else img
def S_load(t, t0): return mv(IM['load'], (1024, 318, 1.5), (*PT.get('load', (1024, 440)), 1.58), ease_in(U('load', t)), sh=plus(jolt(t, t0 + .04, 46, .4, 35), hand(t, 6)))[0]
def S_bai_walk(t, t0): s_ = (0, -14 * abs(math.sin((t - t0) * math.pi / .38)) * (1 if t < t0 + 1.0 else .4)); return talk('bai_walk', t, (768, 434, 1.0), (*PT.get('bai_walk', (640, 318)), 1.4), '17', sh=plus(s_, hand(t, 3)))[0]      # 17
def S_load2(t, t0): x, y = PT.get('load2', (1080, 590)); img, M = mv(IM['load'], (1030, 440, 1.6), (x, y, 2.5), ease_in(U('load2', t)), sh=plus(jolt(t, t0, 20, .4, 36), hand(t, 9))); return fl(img, t, .5, 36, *pt(M, x, y), (.5, .6))
def S_fistlens(t, t0): f = int(round((t - t0) * FPS)); x, y = PT.get('fistlens', (1050, 520)); z = 1.0 + .22 * f; img, M = view(IM['fistlens'], lerp(768, x, min(1, f / 4)), lerp(500, y, min(1, f / 4)), z, sh=jolt(t, t0, 30, .4, 37)); return fl(img, t, .8, 37, *pt(M, x, y), (.42, .5))      # five frames, then the film is cut: scene 7 opens on the contact
FN = {k[2:]: v for k, v in list(globals().items()) if k.startswith('S_')}
def frame(t): name, t0 = shot_at(t); return finish(np.clip(FN[name](t, t0), 0, 1))
if __name__ == '__main__':
    out = sys.argv[1]
    if STANDIN: print('STAND-INS:', ' '.join(sorted(STANDIN)))
    if '--preview' in sys.argv:
        for i, t in enumerate(float(x) for x in sys.argv[sys.argv.index('--preview') + 1].split(',')): Image.fromarray((np.clip(frame(t), 0, 1) * 255).astype(np.uint8)).save(f'{out}_{i:02d}_{t:.2f}.jpg', quality=88)
        sys.exit()
    nf = int(round(T_END * FPS))
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-tune', 'animation', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(nf):
        p.stdin.write((np.clip(frame(i / FPS), 0, 1) * 255 + 0.5).astype(np.uint8).tobytes())
        if i % 240 == 0: print('frame', i, '/', nf, shot_at(i / FPS)[0], flush=True)
    p.stdin.close(); p.wait(); print('wrote', out); sys.exit(p.returncode)
