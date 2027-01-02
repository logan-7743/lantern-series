# Ep09 scene 4 renderer (停 / 疼, script rows 1-16).  Held drawings + camera moves, hard cuts, mouth flaps on twos, one impact frame per heavy hit, code graphics (ep09/ref/scripts/ui9.py).
# Helpers: rlib.py.  Row 4 is the only view through the glasses (丝雨 wears them): gold ghosts and one line of text, no status corner.   usage: render.py OUT_clean.mp4 [--preview t1,t2,...]
BILI = False      # nothing in this scene changes for the milder Bilibili version
import sys, os, math, subprocess, json
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import times as T
from times import S3, G, E, L, BT, FPS, T_END, SHOTS, shot_at, shot_start, shot_end, wt, end
import rlib
from rlib import *   # noqa
sys.path.insert(0, E + 'ref/scripts')
import ui9
# ------------------------------------------------------------------ drawings
KEYS = ['pair', 'tl_talk', 'gloves', 'K1_jab', 'K3_dip', 'K4_overhand', 'lg_hit', 'lg_guard', 'spar', 'lg_grin', 'duck', 'single', 'single_pain', 'siyu', 'hands', 'tl_down', 'squash', 'pull', 'down', 'sky', 'stand', 'sit']
ALT = json.load(open(S3 + 'scripts/alt.json')) if os.path.exists(S3 + 'scripts/alt.json') else {}      # key -> the drawing used instead of the first try
PT = json.load(open(S3 + 'scripts/points.json')) if os.path.exists(S3 + 'scripts/points.json') else {}   # measured points, source px
MISSING = []
def kfile(k):
    for p in (G + f'layers/key_{k}.png', G + ALT.get(k, k) + '.png'):
        if os.path.exists(p): return p
for k in KEYS:
    p = kfile(k)
    if p is None: MISSING.append(k); IM[k] = np.full((1024, 1536, 3), .3, np.float32)
    else: IM[k] = rd(p)
def poster(k, q, blur=0.0, keep=.27):
    """Casey's poster on the house wall, above the mill, behind whoever stands in front of it: nothing darker than the plaster, and nothing inside PT['front'][k], is covered."""
    a = IM[k]; o = ui9.on_paper(a, ui9.poster_paper(), q); m = np.zeros(a.shape[:2], np.float32); cv2.fillPoly(m, [np.int32(np.float32(q) * 16)], 1.0, cv2.LINE_AA, 4)
    for poly in PT.get('front', {}).get(k, []): cv2.fillPoly(m, [np.int32(poly)], 0.0, cv2.LINE_AA)
    if blur: o = cv2.GaussianBlur(o, (0, 0), blur); m = cv2.GaussianBlur(m, (0, 0), blur)
    m = m[..., None]; IM[k] = a * (1 - m) + o * m
def redmark(k, x, y, rx, ry, a=.55):
    im = IM[k]; yy, xx = np.ogrid[0:im.shape[0], 0:im.shape[1]]; m = np.clip(1.2 - np.sqrt(((xx - x) / rx) ** 2 + ((yy - y) / ry) ** 2), 0, 1).astype(np.float32) * a; sk = (im[..., 0] - im[..., 2] > .2) & (im[..., 0] > .5); m = (m * sk)[..., None]; IM[k] = im * (1 - m) + np.clip(im * np.float32([1.08, .58, .56]), 0, 1) * m
redmark('duck', 757, 391, 15, 8)
for k, v in PT.get('poster', {}).items(): poster(k, [tuple(p) for p in v[0]], v[1])
IM['down'] = IM['down'][:, ::-1].copy()      # drawn lying on his RIGHT side: turned over, he lies on his LEFT, the sore rib up (one man, bare wall, nothing readable)
PATCH = ['pair', 'tl_talk', 'lg_grin', 'siyu', 'tl_down', 'squash', 'sky', 'stand']
for k in PATCH: IM[k + '_o'] = patch_on(IM[k], k + '_open')
# ------------------------------------------------------------------ this scene's graphics
def talk(name, t, a, b, *ids, sh=(0, 0), key=None): u = U(name, t); return mv(lids(key or name, t, *ids), a, b, u, sh=sh)
CARD2 = ui9.card_layer(**ui9.CARDS['4.2'], x=70, y=60); CARD7 = ui9.card_layer(**ui9.CARDS['4.7'], x=70, y=60); CARD11 = ui9.card_layer(**ui9.CARDS['4.11'], x=70, y=60)
HUD4 = ui9.hud_layer(**ui9.HUD['4.4'], at=(1130, 150))
def cardc(l): ys, xs = np.where(l[..., 3] > .02); return ((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2)
C2, C7, C11, CH = map(cardc, (CARD2, CARD7, CARD11, HUD4))
def frames(t, t0): return int(round((t - t0) * FPS))
def jerk(t, t0, a, ang):
    """the whole frame thrown along the blow and back, dead in four frames."""
    f = frames(t, t0); k = [0, 1, -.55, .3, -.12][f] if 0 <= f < 5 else 0; return (a * k * math.cos(math.radians(ang)), a * k * math.sin(math.radians(ang)))
def heavy(key, t, t0, a, b, p, ang, d, seed=1, s=300, amp=14):
    """a heavy blow: one impact frame on the contact, two frames of nothing moving, then the frame is thrown and the camera goes back with him."""
    f = frames(t, t0); u = 0 if f < 3 else clamp01((t - t0 - 3 / FPS) / max(.05, d - 3 / FPS)); e = ease_out(u)
    img, M = view(IM[key], lerp(a[0], b[0], e), lerp(a[1], b[1], e), lerp(a[2], b[2], e), sh=plus(jerk(t, t0 + 3 / FPS, amp, ang), hand(t, 5) if f >= 3 else (0, 0))); x, y = pt(M, *p)
    if f == 0: return burst(invert_impact(img), x, y, t, t0, s * 1.4, seed, .3, (1, 1, 1))
    img = fl(img, t if f >= 3 else t0, .75 * (1 - .6 * u), seed + 20, x, y, (.5, .56)); return spray(burst(img, x, y, t, t0 + 1 / FPS, s, seed), x, y, t, t0 + 3 / FPS, ang, seed=seed)
RIB = PT.get('rib', {})
def ribglow(img, M, k, t, a=1.0):
    """the sore rib: a dull red beat on the tape itself, anchored to it."""
    if k not in RIB: return img
    x, y, r = RIB[k]; X_, Y_ = pt(M, x, y); r = r * M[0, 0]; yy, xx = np.ogrid[0:H, 0:W]; m = np.exp(-(((xx - X_) / r) ** 2 + ((yy - Y_) / (r * .8)) ** 2)).astype(np.float32) * a * (.45 + .30 * max(0, math.sin((t % BT) / BT * 2 * math.pi)))
    return img * (1 - m[..., None]) + np.clip(img * np.float32([1.25, .45, .40]) + np.float32([.16, 0, 0]), 0, 1) * m[..., None]
def _sm(p):                                                                    # a closed smooth curve through the measured outline
    p = np.float32(p); n = len(p); o = []
    for i in range(n):
        a, b, c, d = p[i - 1], p[i], p[(i + 1) % n], p[(i + 2) % n]
        for u in (0, .25, .5, .75): o.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return np.int32(o)
def _ghost(k):
    """gold line art of 铁兰 from a drawing of her in the same side view: 'duck' = the jab, 'spar' = her guard."""
    g = (cv2.cvtColor(cv2.GaussianBlur(IM[k], (0, 0), 1), cv2.COLOR_RGB2GRAY) * 255).astype(np.uint8); m = np.zeros(g.shape, np.uint8); q = _sm(PT['outline'][k]); cv2.fillPoly(m, [q], 1); r = np.zeros(g.shape, np.uint8); cv2.polylines(r, [q], True, 255, 4, cv2.LINE_AA)
    e = cv2.Canny(g, 70, 170).astype(np.float32) / 255 * cv2.erode(m, np.ones((13, 13), np.uint8)); return np.clip(np.maximum(cv2.dilate(e, np.ones((2, 2))) * .8, r.astype(np.float32) / 255) + .16 * m, 0, 1).astype(np.float32)
GH = {k: _ghost(k) for k in ('duck', 'spar')}
def ghost(img, M, g3, t):
    """g3 = (which, dx, dy, strength): dx, dy in source px of the wide shot; the jab drawing is a little larger, so it is scaled and set on her head."""
    k, dx, dy, a = g3; A_ = np.vstack([M, [0, 0, 1]]) @ (np.float32([[.86, 0, 1165 - .86 * 1035 + dx], [0, .86, 245 - .86 * 125 + dy], [0, 0, 1]]) if k == 'duck' else np.float32([[1, 0, dx], [0, 1, dy], [0, 0, 1]]))
    g = cv2.warpAffine(GH[k], np.float32(A_[:2]), (W, H), flags=cv2.INTER_LINEAR); c = np.float32([1.0, .80, .28]); s_ = np.clip(cv2.GaussianBlur((g > .05).astype(np.float32), (0, 0), 12), 0, 1); img = img * (1 - .55 * s_[..., None] * a)
    return over(np.clip(img + (cv2.GaussianBlur(g, (0, 0), 8) * .45)[..., None] * c * a, 0, 1), c, np.clip(g * 1.15, 0, 1) * a * (.9 + .1 * math.sin(twos(t) * 37)))
_ps = np.clip(cv2.GaussianBlur((rlib.POVLAY[..., 3] > .2).astype(np.float32), (0, 0), 12) * 1.8, 0, .8)[..., None]
def glasses(img): return pov(img * (1 - _ps), status=False)                      # a soft shadow under the lantern mark: gold does not show on sunlit plaster
# ------------------------------------------------------------------ shots.  Cameras: (centre x, centre y, zoom) in source px
def cam(k, a, b): return PT.get('cam', {}).get(k, (a, b))
def S_pair(t, t0): a, b = cam('pair', (768, 480, 1.0), (800, 430, 1.22)); return talk('pair', t, a, b, '01', sh=hand(t, 2.5))[0]      # 1
def S_tl_talk(t, t0): a, b = cam('tl_talk', (700, 440, 1.0), (760, 380, 1.18)); return card_in(talk('tl_talk', t, a, b, '02', sh=hand(t, 2.5))[0], CARD2, t, T.CARD2, C2)      # 2
def S_gloves(t, t0):
    x, y = PT['gloves']; u = U('gloves', t); img, M = mv(IM['gloves'], (x, y - 60, 1.12), (x, y - 20, 1.42), ease_out(u), sh=plus(jerk(t, t0, 12, 0), beat(t - T.A1, 4), hand(t, 3))); X_, Y_ = pt(M, x, y); return comp(burst(img, X_, Y_, t, t0, 190, 3, .25), CARD2)
def kshot(key, t, t0, name, c, z0, z1, pt_, tight):                              # 3: her move, seen from his place
    z = 1.28 if tight else 1.0; u = ease_in(U(name, t)); img, M = mv(IM[key], (c[0], c[1], z0 * z), (lerp(c[0], pt_[0], .35), lerp(c[1], pt_[1], .35), z1 * z), u, sh=hand(t, 7)); return fl(img, t, .6, 11 + int(t0), *pt(M, *pt_), (.5, .58))
def jab(name, tight): return lambda t, t0: kshot('K1_jab', t, t0, name, (760, 300), 1.75, 2.35, (866, 222), tight)
def dip(name, tight):
    def f(t, t0):
        u = (t - t0) / (shot_end(name) - t0); z = (1.95, 2.25) if not tight else (2.45, 2.85); dy = 90 * math.sin(math.pi * clamp01(u * 1.15)); dx = lerp(-70, 70, ease_io(u)); return lead(mv(IM['K3_dip'], (705 - dx, 400 - dy, z[0]), (705 - dx, 400 - dy, z[1]), u, sh=hand(t, 6))[0], t, .5, 31)
    return f
def over_(name, tight): return lambda t, t0: kshot('K4_overhand', t, t0, name, (700, 270), 1.8, 2.7, (658, 230), tight)
def hit(name, tight):
    def f(t, t0):                                                               # the tap: light, quick, no impact frame
        a, b = PT['hit_cam'][tight]; u = clamp01((t - t0) / (shot_end(name) - t0)); img, M = mv(IM['lg_hit'], a, b, ease_out(u), sh=plus(jerk(t, t0, 10, 180), hand(t, 5))); x, y = pt(M, *PT['lg_hit']); return spray(burst(fl(img, t, .45, 5, x, y, (.55, .6)), x, y, t, t0, 190, 5, .2), x, y, t, t0 + 1 / FPS, 200, n=22, seed=6)
    return f
def guard(name, tight): return lambda t, t0: heavy('lg_guard', t, t0, *PT['guard_cam'][tight], PT['lg_guard'], 150, shot_end(name) - t0, seed=7 + tight)
S_k_jab1, S_k_dip1, S_k_over1, S_lg_hit1, S_lg_guard1 = jab('k_jab1', 0), dip('k_dip1', 0), over_('k_over1', 0), hit('lg_hit1', 0), guard('lg_guard1', 0)
S_k_jab2, S_k_dip2, S_k_over2, S_lg_hit2, S_lg_guard2 = jab('k_jab2', 1), dip('k_dip2', 1), over_('k_over2', 1), hit('lg_hit2', 1), guard('lg_guard2', 1)
S_k_jab3 = jab('k_jab3', 1)
def S_pov(t, t0):                                                              # 4: 丝雨's view.  First the three ghosts, in gold; then the real three
    a, b, c = T.C2
    def wide(u, *gs):
        img, M = mv(IM['spar'], *cam('spar', (760, 420, 1.06), (800, 400, 1.22)), u, sh=hand(t, 5))
        for g in gs: img = ghost(img, M, g, t)
        return img
    u = U('pov', t)
    if t < a:
        k = (t - t0) / (a - t0); i = min(2, int(k * 3)); G3 = (('duck', -95, 0), ('spar', -190, 95), ('spar', -330, 10)); img = wide(u, *[(*G3[j], 1.0 if j == i else .22) for j in range(i + 1)])
    elif t < b - 2 / FPS: img = hit('lg_hit1', 0)(t, a)
    elif t < c - 1e-4: img = wide(u, ('spar', -190, 95, 1.0 if t < c - .2 else .22), ('spar', -330, 10, clamp01((t - c + .2) / .08)))
    else: img = heavy('lg_guard', t, c, *PT['guard_cam'][0], PT['lg_guard'], 150, shot_end('pov') - c, seed=9)
    return card_in(glasses(img), HUD4, t, t0 + 1 / FPS, CH)
def S_lg_grin(t, t0): a, b = cam('lg_grin', (768, 470, 1.05), (768, 400, 1.32)); return talk('lg_grin', t, a, b, '05', sh=plus(jolt(t, t0, 10, .25, 10), hand(t, 5)))[0]      # 5
def S_duck(t, t0):                                                             # 6
    a, b = PT['duck_cam']; img, Q = wcam('duck', a, b, ease_out(U('duck', t)), plus(jerk(t, t0 + 4 / FPS, 12, 90), hand(t, 6)), l=0, r=284); x, y = Q(*PT['duck_fist']); return lead(fl(img, t, .35, 12, x, y, (.6, .7)), t, .6, 12)
def S_single(t, t0):
    x, y = PT['single']; f = frames(t, t0); u = 0 if f < 3 else clamp01((t - t0 - .125) / (shot_end('single') - t0 - .125)); img, Q = wcam('single', (716, 482, 1.13), (778, 455, 1.25), u, plus(jerk(t, t0 + 3 / FPS, 14, 0), beat(t - T.A1, 5) if f > 8 else (0, 0), hand(t, 5) if f > 3 else (0, 0)), l=284, r=0); X_, Y_ = Q(x, y)
    if f == 0: return burst(invert_impact(img), X_, Y_, t, t0, 420, 13, .3, (1, 1, 1))
    return dust(burst(fl(img, t, .6 * (1 - .7 * u), 33, X_, Y_, (.52, .6)), X_, Y_, t, t0 + 1 / FPS, 260, 13), *Q(560, 960), t, t0 + 2 / FPS, 480, 3, .5, 26)
def S_siyu(t, t0):                                                             # 7
    a, b = cam('siyu', (768, 512, 1.0), (880, 430, 1.25)); hop = (0, -20 * abs(math.sin((t - t0) * math.pi / BT))); img, M = talk('siyu', t, a, b, '07', sh=plus(hop, jolt(t, t0, 16, .3, 15), hand(t, 4))); return card_in(fl(img, t, .3, 15, *pt(M, *PT.get('siyu', (900, 380))), (.7, .8)), CARD7, t, T.CARD7, C7)
def S_single_pain(t, t0):                                                      # 8: nobody moves, except for the shaking
    a, b = PT['pain_cam']; img, Q = wcam('single_pain', a, b, U('single_pain', t), plus((2.5 * math.sin(t * 71), 2 * math.sin(t * 83)), hand(t, 3)), l=284, r=0); o = Q(0, 0); k = Q(1, 0)[0] - o[0]; return ribglow(img, np.float32([[k, 0, o[0]], [0, k, o[1]]]), 'single_pain', t)
def S_hands(t, t0):
    x, y = PT['hands']; p = max((ease_out((t - q_) / .12) * (1 - ease_io((t - q_ - .55) / .12)) if t > q_ else 0) for q_ in (T.PULL1, T.PULL2)); u = U('hands', t); img, M = mv(IM['hands'], (x - 60, y, 1.02), (x, y, 1.42), u, sh=plus((7 * p * math.sin(t * 97), 5 * p * math.sin(t * 113)), hand(t, 2.5))); img = ribglow(img, M, 'hands', t, .5 + .5 * p); X_, Y_ = pt(M, x, y); return fl(img, t, .55 * p, 16, X_, Y_, (.45, .55))
def S_tl_down(t, t0): a, b = cam('tl_down', (768, 500, 1.0), (800, 400, 1.2)); return talk('tl_down', t, a, b, '09', sh=hand(t, 2.5))[0]      # 9
def S_squash(t, t0):                                                           # 10
    a, b = cam('squash', (768, 500, 1.02), (768, 480, 1.25)); w_ = [L['10'] + wt('10', *z) for z in (('疼', 0), ('停', 0), ('疼', 1))]; return talk('squash', t, a, b, '10', sh=plus(*[jolt(t, z + .03, 15, .28, 40 + i) for i, z in enumerate(w_)], (2 * math.sin(t * 77), 1.5 * math.sin(t * 91)), hand(t, 3)))[0]
def S_tl_down2(t, t0): a, b = cam('tl_down2', (800, 420, 1.14), (810, 380, 1.32)); return card_in(talk('tl_down2', t, a, b, '11', sh=hand(t, 2.5), key='tl_down')[0], CARD11, t, T.CARD11, C11)      # 11
def S_squash2(t, t0): a, b = cam('squash2', (768, 490, 1.16), (768, 480, 1.4)); return comp(talk('squash2', t, a, b, '12', sh=plus(jolt(t, L['12'] + .25, 20, .3, 44), (2.5 * math.sin(t * 77), 2 * math.sin(t * 91)), hand(t, 4)), key='squash')[0], CARD11)      # 12
def S_pull(t, t0): a, b = PT['pull_cam']; return lead(wcam('pull', a, b, ease_out(U('pull', t)), plus(jerk(t, t0, 12, 0), hand(t, 5)))[0], t, .45 * (1 - U('pull', t)), 17)      # 13
def S_down(t, t0):
    a, b = cam('down', (768, 560, 1.16), (740, 590, 1.0)); img, M = mv(IM['down'], a, b, ease_out(U('down', t)), sh=plus(jerk(t, t0, 14, 90), hand(t, 2))); return img
def S_sky(t, t0): a, b = cam('sky', (768, 470, 1.02), (768, 440, 1.16)); return talk('sky', t, a, b, '14', sh=hand(t, 1.5))[0]      # 14: from here on everything is slow
def S_stand(t, t0): a, b = cam('stand', (768, 560, 1.0), (768, 440, 1.1)); return talk('stand', t, a, b, '15', sh=hand(t, 1.5))[0]      # 15
def S_sky2(t, t0): a, b = cam('sky2', (768, 430, 1.35), (768, 420, 1.55)); return talk('sky2', t, a, b, '16', sh=hand(t, 1.2), key='sky')[0]      # 16
def S_sit(t, t0): a, b = PT.get('sit_cam', [(768, 560, 1.3), (768, 512, 1.0)]); return wcam('sit', a, b, .7 * U('sit', t) + .3 * ease_out(U('sit', t)), hand(t, 1.2))[0]
FN = {k[2:]: v for k, v in list(globals().items()) if k.startswith('S_')}
def frame(t): name, t0 = shot_at(t); return finish(np.clip(FN[name](t, t0), 0, 1))
if __name__ == '__main__':
    out = sys.argv[1]
    if MISSING: print('MISSING:', ' '.join(MISSING)); assert '--preview' in sys.argv
    if '--preview' in sys.argv:
        for i, t in enumerate(float(x) for x in sys.argv[sys.argv.index('--preview') + 1].split(',')): Image.fromarray((np.clip(frame(t), 0, 1) * 255).astype(np.uint8)).save(f'{out}_{i:02d}_{t:.2f}.jpg', quality=88)
        sys.exit()
    nf = int(round(T_END * FPS))
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-tune', 'animation', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(nf):
        p.stdin.write((np.clip(frame(i / FPS), 0, 1) * 255 + 0.5).astype(np.uint8).tobytes())
        if i % 240 == 0: print('frame', i, '/', nf, shot_at(i / FPS)[0], flush=True)
    p.stdin.close(); p.wait(); print('wrote', out); sys.exit(p.returncode)
