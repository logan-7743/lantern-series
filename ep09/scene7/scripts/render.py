# Ep09 scene 7 renderer (真可爱, script rows 1-17).  Helpers copied from ep08/scene7; cards, tone marks, HUD, poster and wet writing from ep09/ref/scripts/ui9.py.
# Held drawings + camera moves, hard cuts, mouth flaps on twos.  丝雨 wears the glasses: one HUD, on her point of view (row 6).   usage: render.py OUT_clean.mp4 [--preview t1,t2,...] [--bili]
import sys, os, math, subprocess, json
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from fx import *     # noqa
from lib3 import *   # noqa
sys.path.insert(0, E + 'ref/scripts')
import ui9
BILI = False                     # the milder version: nothing changes in this scene
BILI = BILI or '--bili' in sys.argv

def rd(p): return np.array(Image.open(p).convert('RGB')).astype(np.float32) / 255
def patch_on(img, k):
    if not os.path.exists(G + f'layers/{k}.png'): return img
    p = np.array(Image.open(G + f'layers/{k}.png')).astype(np.float32) / 255
    x, y = map(int, open(G + f'layers/{k}.txt').read().split())
    out = img.copy(); reg = out[y:y + p.shape[0], x:x + p.shape[1]]; a = p[..., 3:4]
    out[y:y + p.shape[0], x:x + p.shape[1]] = reg * (1 - a) + p[..., :3] * a
    return out
def lids(key, t, *ids, sfx='_o'):
    for lid in ids:
        if flap(lid, t) and key + sfx in IM: return IM[key + sfx]
    return IM[key]
def U(name, t, a=None, b=None):
    """progress through a shot (or through a..b inside it).  Linear: an eased move stands still at both ends, and nothing in the chase may stand still."""
    a = shot_start(name) if a is None else a; b = shot_end(name) if b is None else b; return clamp01((t - a) / max(0.05, b - a))
def mv(src, a, b, u, sh=(0, 0)): return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), sh=sh)
def card_in(img, card, t, t0, xy, a=1.0):
    if t < t0: return img
    k = back_out(clamp01((t - t0) / 0.22))
    return comp(img, card, min(1, k * 1.5) * a, scale=0.9 + 0.1 * k, cx=xy[0], cy=xy[1])
def jolt(t, t0, amp, dur=0.35, seed=1): return shake(t, t0, amp, dur, seed)
def plus(*s): return (sum(x[0] for x in s), sum(x[1] for x in s))
def hand(t, a=9.0): return (a * (math.sin(t * 5.1) + 0.6 * math.sin(t * 11.3 + 1)), a * (0.8 * math.sin(t * 6.7 + 2) + 0.5 * math.sin(t * 13.9)))
def ease_in(u): u = clamp01(u); return 0.35 * u + 0.65 * u * u
def fl(img, t, a, seed, cx=960, cy=460, inner=(0.92, 0.86), col=(1, 1, 1)):
    m_, c_ = focus_lines(t, alpha=a, seed=seed, inner=inner, cx=cx, cy=cy, col=col); return over(img, c_, m_)
def burst(img, x, y, t, t0, s=260, seed=1, d=0.3, col=(1.0, 0.96, 0.82)):
    """the contact mark: a jagged star at the measured contact point, gone in a third of a second."""
    u = (t - t0) / d
    if not 0 <= u <= 1: return img
    r = np.random.default_rng(seed * 31 + fr(twos(t))); n = 11; pts = []; k = s * (0.75 + 0.5 * u)
    for i in range(2 * n):
        a = math.pi * i / n + r.uniform(-.1, .1); rr = k * (r.uniform(0.75, 1.25) if i % 2 == 0 else 0.34); pts.append([x + math.cos(a) * rr, y + math.sin(a) * rr * 0.86])
    m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [np.array(pts, np.int32)], 1.0, cv2.LINE_AA)
    h_ = np.zeros((H, W), np.float32); cv2.fillPoly(h_, [np.array([[x + (p[0] - x) * (0.5 + 0.5 * u), y + (p[1] - y) * (0.5 + 0.5 * u)] for p in pts], np.int32)], 1.0, cv2.LINE_AA)
    ring = np.clip(m - h_, 0, 1); return over(img, np.array(col, np.float32), ring * (1 - u) ** 0.5)
def spray(img, x, y, t, t0, ang, n=46, seed=2, d=0.6, sp=1500, col=(0.93, 0.97, 1.0)):
    """sweat knocked off by a hit, thrown along ang (degrees)."""
    u = t - t0
    if not 0 <= u <= d: return img
    r = np.random.default_rng(seed); m = np.zeros((H, W), np.float32)
    for _ in range(n):
        a = math.radians(ang + r.normal(0, 24)); v = r.uniform(0.25, 1.0) * sp; k = (1 - math.exp(-u * 4)) / 4; px, py = x + math.cos(a) * v * k * 1.6, y + math.sin(a) * v * k * 1.6 + 900 * u * u
        L_ = v * math.exp(-u * 4) * 0.03; cv2.line(m, (int(px), int(py)), (int(px - math.cos(a) * L_), int(py - math.sin(a) * L_)), 1.0, int(r.integers(2, 6)), cv2.LINE_AA)
    return over(img, np.array(col, np.float32), m * (1 - u / d) ** 0.6)

SRCN = {'stop': 'stop2', 'cross': 'cross2'}
KEYS = ['K1', 'K2', 'K3', 'K4', 'knee', 'tl_stand', 'log_shut', 'log_open', 'siyu', 'faceoff', 'slip', 'dip', 'inside', 'tap', 'trip', 'fall', 'land', 'witness', 'tl_sky', 'log_back', 'window', 'bai', 'bai_hand', 'stop', 'cross', 'tl_end']
IM = {}
for k in KEYS:
    p = next((G + n + '.png' for n in (f'layers/key_{k}', SRCN.get(k, k)) if os.path.exists(G + n + '.png')), None)
    if p is None: print('MISSING', k); IM[k] = np.full((1024, 1536, 3), .35, np.float32); continue
    IM[k] = rd(p)
for k, p in (('inside', 'insTL_open'), ('trip', 'tripTL_open'), ('trip', 'tripMO_open')): IM[k] = patch_on(IM[k], p)          # her face: no smile in the one, eyes a little wider in the other
for k in KEYS: IM[k + '_o'] = patch_on(IM[k], k + '_open') if os.path.exists(G + f'layers/{k}_open.png') else IM[k]
IM['tl_end_s'] = patch_on(IM['tl_end'], 'smile_open')                                                 # two millimetres
CFG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cams.py'); exec(open(CFG).read())          # cameras and measured points, one place
DATE = ui9.date_layer(ui9.DATES['7.1']); CARD_EAR = ui9.card_layer(**ui9.CARDS['7.2'], x=AT['ear'][0], y=AT['ear'][1]); CARD_ZKA = ui9.card_layer(**ui9.CARDS['7.5'], x=AT['zka'][0], y=AT['zka'][1]); CARD_KL = ui9.card_layer(**ui9.CARDS['7.16'], x=AT['kl'][0], y=AT['kl'][1])
HUD100 = ui9.hud_layer(**ui9.HUD['7.6'], at=AT['hud'])
def mid(lay): ys, xs = np.where(lay[..., 3] > .02); return ((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2)
def ff(t, t0): return int(round((t - t0) * FPS))
def slow(t, a=1.0): return (a * 2.6 * math.sin(t * 1.9), a * 2.0 * math.sin(t * 1.5 + 1))
def cam(k, name, t, sh=(0, 0), key=None, ease=lambda u: u, rot=0.0, z=0.0):
    a, b = CAM[name]; u = ease(U(name, t)); return view(IM[key or k], lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) + z, rot=rot, sh=sh)
def say(k, t, *ids): return k + '_o' if any(flap(i, t) for i in ids) else k
def hitjolt(t, t0, amp=13):
    """the whole frame, dead in four frames: down, up, down, still."""
    n = ff(t, t0); return (0, 0) if n < 0 or n > 3 else ((.35 * amp, -.5 * amp, .2 * amp, 0)[n], (amp, -.6 * amp, .3 * amp, 0)[n])
def mark(img, M, pts, t, t0, t1, off=None, w=26):
    """a gold tone mark along the path of the fist (her head, for the third tone): drawn from t0, complete on the contact at t1."""
    if t < t0 - 1e-6 or (off and t > off): return img
    u = clamp01((t - t0 + 1 / FPS) / max(1e-6, t1 - t0 + 1 / FPS)); return comp(img, ui9.tone_path_layer([pt(M, *p) for p in pts], u, w=w, fade=1 if not off else clamp01((off - t) / .12)))
def vapour(img, M, x, y, t, t0, ang, s=1.0, a=.30, d=1.1):
    """breath in cold air: a small soft cloud that leaves the mouth, spreads and is gone.  A picture, not a sound."""
    u = (t - t0) / d
    if not 0 <= u <= 1: return img
    k = M[0, 0]; r = np.random.default_rng(int(t0 * 97)); m = np.zeros((H // 4, W // 4), np.float32); x, y = pt(M, x, y)
    for i in range(9):
        o = r.normal(0, 1, 2); far = (40 + 150 * ease_out(u)) * (.35 + .1 * i) * s * k; px = x + math.cos(math.radians(ang)) * far + o[0] * 20 * s * k * (.4 + u); py = y + math.sin(math.radians(ang)) * far + o[1] * 15 * s * k * (.4 + u) - 26 * u * u * k
        cv2.circle(m, (int(px / 4), int(py / 4)), max(2, int((9 + 34 * u) * s * k / 4)), 1.0, -1, cv2.LINE_AA)
    m = cv2.resize(cv2.GaussianBlur(m, (0, 0), (2.5 + 5 * u) * k * s), (W, H)); return over(img, np.array([.80, .86, .96], np.float32), np.clip(m, 0, 1) * a * min(1, u / .08) * (1 - u) ** 1.2)
def leaf(img, x, y, s, rot, flip, sh):
    """one persimmon leaf: opaque, with a vein and a hard shadow on the mat when it lies there."""
    th = np.linspace(0, math.pi, 14); o = [(-math.cos(a), .62 * math.sin(a) ** .8 * (1 - .25 * math.cos(a))) for a in th] + [(math.cos(a), -.62 * math.sin(a) ** .8 * (1 + .25 * math.cos(a))) for a in th]; c, sn = math.cos(rot), math.sin(rot)
    P = lambda a, b: (x + (a * c - b * flip * sn) * s, y + (a * sn + b * flip * c) * s); pts = np.array([P(*q_) for q_ in o], np.int32); out = (np.clip(img, 0, 1) * 255).astype(np.uint8).copy()
    if sh > 0: m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [pts + np.array([int(5 + 26 * (1 - sh)), int(7 + 30 * (1 - sh))])], 255, cv2.LINE_AA); g = cv2.GaussianBlur(m, (0, 0), 2 + 9 * (1 - sh)).astype(np.float32)[..., None] / 255; out = (out * (1 - .45 * sh * g)).astype(np.uint8)
    cv2.fillPoly(out, [pts], (196, 92, 34), cv2.LINE_AA); cv2.polylines(out, [pts], True, (82, 34, 14), 2, cv2.LINE_AA); cv2.line(out, tuple(int(v) for v in P(-.95, 0)), tuple(int(v) for v in P(1.25, 0)), (110, 48, 18), 2, cv2.LINE_AA); return out.astype(np.float32) / 255

# ------------------------------------------------------------------ row 1: the combination, hit 38
def S_jab1(t, t0): img, M = cam('K1', 'jab1', t, hitjolt(t, T1, 7)); return mark(img, M, MK['K1'], t, 0, T1)
def S_dip1(t, t0): img, M = cam('K3', 'dip1', t); return mark(img, M, MK['K3'], t, t0, D1)
def S_over1(t, t0):
    w_ = clamp01((t - t0) / (H1 - t0)); n = ff(t, H1); z = -.10 * (1 - w_) ** 2 if n < 0 else 0
    img, M = cam('K4', 'over1', t if n < 0 or n > 3 else H1, hitjolt(t, H1), z=z); img = mark(img, M, MK['K4'], t, t0, H1)
    return invert_impact(img) if n == 1 else img
def S_knee(t, t0):
    img, M = cam('knee', 'knee', t, plus(slow(t), (0, 5 * math.sin((t - t0) * 5.2) * math.exp(-(t - t0) * .4)), jolt(t, t0 + .06, 9, .25, 3))); img = vapour(vapour(img, M, *PT['knee'], t, t0 + .55, PA['knee']), M, *PT['knee'], t, t0 + 1.25, PA['knee']); return card_in(img, DATE, t, t0 + .12, mid(DATE))
def S_stand(t, t0):                                                                                                                                        # 2
    img, M = cam('tl_stand', 'stand', t, slow(t), key=say('tl_stand', t, '02')); img = vapour(img, M, *PT['stand'], t, L['02'] + .1, PA['stand'], .8, .22)
    return card_in(img, CARD_EAR, t, CARD2, mid(CARD_EAR)) if t >= CARD2 else (comp(img, DATE) if t < CARD2 - .25 else img)
def S_shut(t, t0):                                                                                                                                         # 3: he listens; the dark closes in
    sh = plus(slow(t, .7), *(hitjolt(t, h_, a_) for h_, a_ in ((q(C2), 3), (q(C2 + 2 * B), 8)))); img, M = cam('log_shut', 'shut', t, sh); u = clamp01((t - t0 - .3) / 2.0); img = vig(img, .25 + .55 * u); return comp(img, CARD_EAR, clamp01((CARD2_END - t) / .1)) if t < CARD2_END else img
def S_marks(t, t0):
    k = [C3, C3 + B, C3 + 2 * B]; n = sum(t >= x - .17 for x in k); img = np.zeros((H, W, 3), np.float32)
    if not n: return img
    return comp(img, ui9.tone_row_layer(n, y=500, t=clamp01((t - k[n - 1] + .17 + 1 / FPS) / .20)), dy=hitjolt(t, q(k[2]), 11)[1], scale=1 + .13 * U('marks', t), cy=500)
def S_lips(t, t0): img, M = cam('log_shut', 'lips', t, slow(t, .8), key=say('log_shut', t, '04')); return vapour(vapour(vig(img, .6), M, *PT['shut'], t, L['04'] + .45, PA['shut'], .8, .16), M, *PT['shut'], t, L['04'] + 1.55, PA['shut'], .8, .16)      # 4
def S_open(t, t0): return cam('log_open', 'open', t, slow(t), key=say('log_open', t, '05'), ease=ease_out)[0]                                                 # 5
def S_row(t, t0):
    n = sum(t >= x - .10 for x in WT); img = np.zeros((H, W, 3), np.float32)
    if not n: return img
    return comp(img, ui9.tone_row_layer(n, hanzi='真可爱', y=450, t=clamp01((t - WT[n - 1] + .10 + 1 / FPS) / .16)), scale=1 + .05 * U('row', t), cy=500)
def S_open2(t, t0): return card_in(cam('log_open', 'open2', t, plus(slow(t), hitjolt(t, t0, 8)))[0], CARD_ZKA, t, t0 + .06, mid(CARD_ZKA))
def S_siyu(t, t0): return cam('siyu', 'siyu', t, plus(slow(t), jolt(t, t0, 10, .25, 6)), key=say('siyu', t, '06'))[0]                                          # 6
def S_pov(t, t0):
    img, M = cam('faceoff', 'pov', t, slow(t, 1.3)); d_ = t - t0; img = vapour(vapour(img, M, *PT['povT'], t, t0 + .5, 10, .5, .22), M, *PT['povL'], t, t0 + .9, 170, .5, .26); return comp(img, HUD100, min(1, d_ / .12) * (.55 if .16 < d_ < .24 else 1)) if d_ > .04 else img
# ------------------------------------------------------------------ rows 7 to 10: half speed, then everything
def S_jab2(t, t0): img, M = cam('K1', 'jab2', t); return mark(img, M, MK['K1'], t, t0, T7)
def S_slip(t, t0): u = U('slip', t); img, M = cam('slip', 'slip', t, plus(hitjolt(t, T7, 8), hand(t, 3)), ease=ease_out); img = fl(img, t, .34 * (1 - u) ** 2, 7, 1060, 400, (.95, .9)); return mark(img, M, MK['slip'], t, t0 - 1, t0 - .5)
def S_dip2(t, t0): img, M = cam('dip', 'dip2', t, plus((0, 26 * (ease_out((t - t0) / .22) - 1)), slow(t, .7))); return mark(img, M, MK['dip'], t, t0, T8)
def S_over2(t, t0): img, M = cam('K4', 'over2', t, ease=ease_in); return mark(img, M, MK['K4'], t, t0, t0 + .20)
def S_inside(t, t0):                                                                                                                                       # 9: contact on frame 0, white on frame 1, then he is inside it
    n = ff(t, t0); u = U('inside', t)
    if n == 1: return np.ones((H, W, 3), np.float32)
    img, M = cam('inside', 'inside', t if n > 3 else t0, plus(hitjolt(t, t0), hand(t, 3) if n > 3 else (0, 0)), key='inside_o' if n >= 2 and t < end('09') + .10 else 'inside'); x, y = pt(M, *PT['inside']); return fl(img, t, .42 * (1 - u) ** 1.5, 9, x, y, (.98, .95)) if n > 1 else img
def S_touch(t, t0): u = U('touch', t); return cam('tap', 'touch', t, plus(hitjolt(t, q(TAPT), 4), slow(t)), ease=ease_out)[0]                                  # 10: one hand, one knee
def S_trip(t, t0): u = U('trip', t); return cam('trip', 'trip', t, plus(hand(t, 5), hitjolt(t, t0, 9)), rot=-3.2 * ease_in(u), ease=ease_in)[0]
def S_fall(t, t0): u = U('fall', t); return cam('fall', 'fall', t, rot=-5 * u, ease=ease_in)[0]
# ------------------------------------------------------------------ rows 11 to 13: nobody breathes
def S_land(t, t0):
    n = ff(t, t0); img, M = cam('land', 'land', t if n > 3 else t0, hitjolt(t, t0, 14)); k = M[0, 0]
    for i, (lx, ly, td, tl, r0) in enumerate(LEAVES):
        u = (twos(t) - t0 - td) / tl
        if u < 0: continue
        v = clamp01(u); sw = (1 - v) * 95 * math.sin(v * 7 + i * 1.7); x, y = pt(M, lx + sw + (1 - v) * 60, ly + (1 - v) * 40 * math.cos(v * 6 + i)); img = leaf(img, x, y, 17 * k * (1 + 1.5 * (1 - v)), r0 + (1 - v) * 4.5 * (1 if i % 2 else -1), .62 + .38 * abs(math.cos((1 - v) * 9 + i)), v ** 2 if v < 1 else 1)
    return img
def S_wit(t, t0): return cam('witness', 'wit', t, slow(t, .5))[0]
def S_sky(t, t0): img, M = cam('tl_sky', 'sky', t, slow(t, .8), key=say('tl_sky', t, '12')); return vapour(img, M, *PT['sky'], t, L['12'] + .15, PA['sky'], .9, .20)            # 12
def S_back(t, t0): d_ = t - t0; img, M = cam('log_back', 'back', t, plus(slow(t), (0, 5 * abs(math.sin(d_ * 6.5)) * (1 if d_ < 1.2 else .3))), key=say('log_back', t, '13')); return vapour(img, M, *PT['back'], t, L['13'] + .6, PA['back'], .8, .22)      # 13
def S_win(t, t0): d_ = t - t0; return cam('window', 'win', t, plus(slow(t), (0, -9 * abs(math.sin(d_ * 7.3)) * math.exp(-d_ * 1.6))))[0]
# ------------------------------------------------------------------ rows 14 and 15
BARE = IM['bai'].copy(); IM['bai'] = ui9.on_paper(IM['bai'], ui9.poster_paper(), POSTER_BAI); IM['bai_o'] = ui9.on_paper(IM['bai_o'], ui9.poster_paper(), POSTER_BAI)
def S_bai(t, t0): img, M = cam('bai', 'bai', t, slow(t), key=say('bai', t, '14')); return vapour(img, M, *PT['bai'], t, L['14'] + .2, PA['bai'], .7, .18)                # 14
def _wall():
    """the poster close: real poster pixels on plaster taken from the same drawing, under the same bulb."""
    x0, y0, x1, y1 = PLASTER; w = cv2.resize(BARE[y0:y1, x0:x1], (1536, 1024), interpolation=cv2.INTER_CUBIC); yy, xx = np.mgrid[0:1024, 0:1536].astype(np.float32); w = np.clip(w / max(.05, w.mean()) * .46, 0, 1) * np.array([1.10, 1.0, .86], np.float32); ph = 1120; pw = ph * 900 / 1340; cx, cy = 790, 640
    P = ((cx - pw / 2, cy - ph / 2 + 6), (cx + pw / 2, cy - ph / 2 - 5), (cx + pw / 2 + 4, cy + ph / 2), (cx - pw / 2 + 3, cy + ph / 2 + 8)); s_ = np.zeros((1024, 1536), np.float32); cv2.fillPoly(s_, [np.array([(a + 10, b + 13) for a, b in P], np.int32)], 1.0); w = w * (1 - .5 * cv2.GaussianBlur(s_, (0, 0), 8)[..., None])
    pp = ui9.poster_paper(); h_, w_ = pp.shape[:2]; big = cv2.GaussianBlur(pp.astype(np.float32), (0, 0), .6); Mw = cv2.getPerspectiveTransform(np.float32([[0, 0], [w_, 0], [w_, h_], [0, h_]]), np.float32(P)); pw_ = cv2.warpPerspective(big, Mw, (1536, 1024), flags=cv2.INTER_AREA); mk = np.zeros((1024, 1536), np.float32); cv2.fillPoly(mk, [np.array(P, np.int32)], 1.0, cv2.LINE_AA)
    g = w.mean(2); grain = np.clip(1 + .25 * (g / np.maximum(.03, cv2.GaussianBlur(g, (0, 0), 14)) - 1), .9, 1.08); pw_ = pw_ * grain[..., None] * np.array([.90, .80, .66], np.float32); w = w * (1 - mk[..., None]) + pw_ * mk[..., None]
    return np.clip(w * (1.10 - .50 * np.clip(np.hypot((xx - 760) / 1000, (yy - 180) / 900), 0, 1))[..., None], 0, 1)
IM['wall'] = _wall()
def S_post(t, t0): return cam('wall', 'post', t, slow(t))[0]
_WW = {}
def wet(n, w):
    """ui9.wet_writing, but the thumb takes the whole of 爱: a smear as tall as the character, dragged left to right, and nothing of it can be read afterwards."""
    a = 1 - ui9.wet_writing(n, 0)[..., 0]
    if w <= 0: return np.repeat(1 - a[..., None], 3, 2)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32); x = 775 + 440 * w; r = np.random.default_rng(5)
    ns = lambda k: (lambda z: z / z.std())(cv2.GaussianBlur(r.normal(0, 1, a.shape).astype(np.float32), (0, 0), k * 1.6, sigmaY=k)); wob = ns(16)
    d_ = ((np.abs(xx - 1000) / 208) ** 3 + (np.abs(yy - 232) / 214) ** 3) ** (1 / 3) + .05 * wob; blob = np.clip((1.0 - d_) / .10, 0, 1); edge = np.clip((x - xx + 14 * wob) / 24, 0, 1); m = blob * edge
    return np.repeat(1 - np.maximum(a * (1 - m), m * np.clip(.27 + .06 * ns(7), .1, .5))[..., None], 3, 2)
def wrote(n, w):
    k = (n, round(w, 2))
    if k not in _WW: _WW[k] = ui9.on_paper(IM['bai_hand'], wet(n, w), WRITE, stroke=True, ink=.62) if n else IM['bai_hand']
    return _WW[k]
def S_hand(t, t0):                                                                                                                                         # 15
    n = sum(t >= x for x in WR); w = clamp01((twos(t) - WIPE[0]) / (WIPE[1] - WIPE[0])); a, b = CAM['hand']; u = U('hand', t); return mv(wrote(n, w), a, b, u, sh=slow(t))[0]
# ------------------------------------------------------------------ rows 16 and 17: one tone, one punch
def S_again(t, t0): img, M = cam('faceoff', 'again', t, slow(t)); return img
def S_jab3(t, t0): img, M = cam('K1', 'jab3', t, hitjolt(t, T16, 7), key=say('K1', t, '16a')); return mark(img, M, MK['K1'], t, t0, T16)
def S_dip3(t, t0): img, M = cam('K3', 'dip3', t, key=say('K3', t, '16b')); return mark(img, M, MK['K3'], t, t0, T17)
def S_up(t, t0): img, M = cam('K2', 'up', t, ease=ease_in); return mark(img, M, MK['K2'], t, t0 + .04, TS - 1 / FPS)
def S_stop(t, t0): img, M = cam('stop', 'stop', t); return mark(img, M, MK['stop'], t, t0 - 1, t0 - .5)
def S_cross(t, t0): d_ = t - t0; img, M = cam('cross', 'cross', t, (1.6 * math.sin(d_ * 41) * math.exp(-d_ * .7), 5 * math.exp(-((d_ - 1.3) / .09) ** 2))); return card_in(img, CARD_KL, t, CARD16, mid(CARD_KL))
def S_smile(t, t0): return cam('tl_end', 'smile', t, slow(t, .7), key='tl_end_s' if t >= SM else say('tl_end', t, '17'))[0]
FN = {k[2:]: v for k, v in list(globals().items()) if k.startswith('S_')}
NOFIN = ('marks', 'row')
def frame(t):
    name, t0 = shot_at(t); img = np.clip(FN[name](t, t0), 0, 1); return img if name in NOFIN else finish(img)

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
