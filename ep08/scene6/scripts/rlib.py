# Ep08 scene 6: camera, impact and Lantern-view helpers, copied unchanged from ep07/scene5/scripts/render.py (the parts this scene uses).
import os, math
import numpy as np, cv2
from PIL import Image, ImageDraw
from times import S3, G, L, BT, FPS, shot_start, shot_end, shot_at
from fx import *     # noqa
from lib3 import GOLD, GOLDC, draw_lantern, flap
IM = {}; STATUS = None
def rd(p): return np.array(Image.open(p).convert('RGB')).astype(np.float32) / 255
def patch_on(img, k):
    if not os.path.exists(G + f'layers/{k}.png'): return img
    p = np.array(Image.open(G + f'layers/{k}.png')).astype(np.float32) / 255
    x, y = map(int, open(G + f'layers/{k}.txt').read().split())
    out = img.copy(); reg = out[y:y + p.shape[0], x:x + p.shape[1]]; a = p[..., 3:4]
    out[y:y + p.shape[0], x:x + p.shape[1]] = reg * (1 - a) + p[..., :3] * a
    return out
def widen(img, l, r): return cv2.copyMakeBorder(img, 0, 0, l, r, cv2.BORDER_REFLECT)     # 3:2 drawing -> room at the sides, so that no head or foot is cropped
def lids(key, t, *ids, sfx='_o'):
    for lid in ids:
        if flap(lid, t): return IM[key + sfx]
    return IM[key]
def U(name, t, a=None, b=None):
    """progress through a shot (or through a..b inside it).  Linear: an eased move stands still at both ends, and nothing in the chase may stand still."""
    a = shot_start(name) if a is None else a; b = shot_end(name) if b is None else b; return clamp01((t - a) / max(0.05, b - a))
def mv(src, a, b, u, sh=(0, 0)): return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), sh=sh)
def card_in(img, card, t, t0, xy, a=1.0):
    if t < t0: return img
    k = back_out(clamp01((t - t0) / 0.22))
    return comp(img, card, min(1, k * 1.5) * a, scale=0.9 + 0.1 * k, cx=xy[0], cy=xy[1])
def dot(d, x, y, r, col): d.ellipse([x - r, y - r, x + r, y + r], fill=col)
def glow_layer(img, lay, a=1.0, g=0.5):
    al = lay[..., 3] * a
    img = np.clip(img + cv2.GaussianBlur(al, (0, 0), 9)[..., None] * GOLDC * g * 0.5, 0, 1)
    return comp(img, lay, a)
def _lensv():
    m = Image.new('L', (W, H), 255); ImageDraw.Draw(m).rounded_rectangle([20, 20, W - 20, H - 20], 150, fill=0)
    return cv2.GaussianBlur(np.array(m).astype(np.float32) / 255, (0, 0), 40)[..., None] * 0.75
LENSV = _lensv()
def _povlay():
    def dr(im, d):
        for (x, y, dx, dy) in ((34, 34, 1, 1), (W - 34, 34, -1, 1), (34, H - 34, 1, -1), (W - 34, H - 34, -1, -1)):
            d.line([(x, y), (x + 84 * dx, y)], fill=GOLD, width=6); d.line([(x, y), (x, y + 84 * dy)], fill=GOLD, width=6)
        draw_lantern(d, 92, 104, 60, GOLD, 4)
        d.text((136, 78), '灯', font=font('hira', 40), fill=GOLD); dot(d, 194, 104, 5, GOLD); d.text((212, 78), 'LANTERN', font=font('hira', 40), fill=GOLD)
    return rgba_layer(dr)
POVLAY = _povlay()
def pov(img, a=1.0, status=True):
    """through the glasses: soft dark lens edge, gold corner ticks, the lantern mark top-left, the status corner bottom-left."""
    img = img * (1 - LENSV)
    img = comp(img, POVLAY, a)
    return glow_layer(img, STATUS, a, 0.5) if status else img
def brackets(img, x0, y0, x1, y1, a=1.0, ln=46, col=GOLDC, th=5):
    m = np.zeros((H, W), np.float32)
    for (x, y, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        cv2.line(m, (int(x), int(y)), (int(x + sx * ln), int(y)), 1.0, th, cv2.LINE_AA); cv2.line(m, (int(x), int(y)), (int(x), int(y + sy * ln)), 1.0, th, cv2.LINE_AA)
    img = img * (1 - np.clip(cv2.GaussianBlur(m, (0, 0), 7) * 2.2, 0, .75)[..., None] * a)                  # a dark halo first: gold does not show on a white canvas
    return over(np.clip(img + (cv2.GaussianBlur(m, (0, 0), 5) * 0.5)[..., None] * col * a, 0, 1), np.array([1.0, .78, .25], np.float32), m * a)
def jolt(t, t0, amp, dur=0.35, seed=1): return shake(t, t0, amp, dur, seed)
def plus(*s): return (sum(x[0] for x in s), sum(x[1] for x in s))
def hand(t, a=9.0): return (a * (math.sin(t * 5.1) + 0.6 * math.sin(t * 11.3 + 1)), a * (0.8 * math.sin(t * 6.7 + 2) + 0.5 * math.sin(t * 13.9)))
def beat(t, a=10.0): p = (t % BT) / BT; return (0.0, a * math.exp(-p * 5) * (1 if int(t / BT + 1e-6) % 2 == 0 else -0.6))
def heavy_blur(img): return cv2.GaussianBlur(img, (0, 0), 28, borderType=cv2.BORDER_REFLECT)
def ease_in(u): u = clamp01(u); return 0.35 * u + 0.65 * u * u
def fl(img, t, a, seed, cx=960, cy=460, inner=(0.92, 0.86), col=(1, 1, 1)):
    m_, c_ = focus_lines(t, alpha=a, seed=seed, inner=inner, cx=cx, cy=cy, col=col); return over(img, c_, m_)
def gold_glint(img, x, y, t, t0, s, d=0.55):
    u = (t - t0) / d
    if not 0 <= u <= 1: return img
    m = np.zeros((H, W), np.float32); star(m, x, y, s * math.sin(math.pi * u), 0.3); img = over(img, np.array([1.0, 0.7, 0.15], np.float32), cv2.GaussianBlur(m, (0, 0), 7) * 0.9)
    return over(img, np.array([1.0, 0.85, 0.35], np.float32), m)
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
def hit_shot(k, t, t0, a, b, p, ang, z=0.12, amp=44, seed=1, d=0.5, lines=0.7, s=250, sweat=True):
    """a landed strike: two frames of black and white, then the camera thrown back from the contact and pushed in again."""
    f = int(round((t - t0) * FPS)); u = clamp01((t - t0) / max(.05, d)); w_ = 1 - ease_out((t - t0) / 0.22)
    img, M = view(IM[k], lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) + z * w_, rot=2.2 * w_ * (1 if ang > 90 else -1), sh=plus(jolt(t, t0, amp, 0.4, seed), hand(t, 5)))
    x, y = pt(M, *p)
    if f == 0: return burst(invert_impact(img), x, y, t, t0, s * 1.5, seed, 0.3, (1, 1, 1))
    if f == 1: return 1 - invert_impact(img)
    img = fl(img, t, lines * (1 - 0.6 * u), seed + 20, x, y, (0.5, 0.56)); img = burst(img, x, y, t, t0 + 2 / FPS, s, seed)
    return spray(img, x, y, t, t0 + 1 / FPS, ang, seed=seed) if sweat else img
def full(name, l=142, r=142):
    if (name, l, r) not in _W:
        w_ = widen(IM[name], l, r)
        for side, y0, y1, r0, r1 in SMOOTH.get(name, []):                                 # a hand near the edge would be mirrored: continue the background instead
            X_ = slice(0, l + 2) if side == 'l' else slice(w_.shape[1] - r - 2, w_.shape[1]); st = w_[:, X_].copy()
            if y0 < 0:                                                            # against the plain wall: paint the mirrored hand out from what is round it
                q_ = np.linspace(0, 1, r1 - r0)[:, None, None]; k = st.copy(); k[r0:r1] = st[r0 - 4:r0].mean(0)[None] * (1 - q_) + st[r1:r1 + 4].mean(0)[None] * q_; k = cv2.GaussianBlur(k, (0, 0), 4)
                if y1: xw = np.clip((np.arange(st.shape[1]) - y1) / 18, 0, 1)[None, :, None]; k = st * (1 - xw) + k * xw                 # y1 = how far from the seam the figure starts (the lamp at the seam stays)
            else:                                                                 # across the floor line: continue the edge column
                col = IM[name][:, :4].mean(1) if side == 'l' else IM[name][:, -4:].mean(1); k = np.repeat(cv2.GaussianBlur(col[:, None], (0, 0), 3), st.shape[1], 1)
            f_ = np.clip((np.arange(st.shape[0]) - r0) / 40, 0, 1) if y0 >= 0 else np.clip(np.minimum(np.arange(st.shape[0]) - r0 + 8, r1 + 8 - np.arange(st.shape[0])) / 8, 0, 1)
            w_[:, X_] = st * (1 - f_[:, None, None]) + k * f_[:, None, None]
        _W[(name, l, r)] = w_
    return _W[(name, l, r)]
_W = {}; SMOOTH = {}
# whole-body drawings: zoom 1 of the widened plate shows the full height (1820 x 1024); points are given in the drawing's own px and shifted by the added margin
def wcam(name, a, b, u, sh=(0, 0), l=142, r=142, rot=0.0):
    s_ = full(name, l, r); z0 = s_.shape[1] / 1820; f = lambda c: (c[0] + l, c[1], c[2] * z0)
    a, b = f(a), f(b); img, M = view(s_, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), rot=rot, sh=sh); return img, lambda x, y: pt(M, x + l, y)
def whit(name, t, t0, a, b, p, ang, z=0.12, amp=44, seed=1, d=0.5, lines=0.7, s=250, sweat=True, l=142, r=142, neg=True):
    """hit_shot for a whole-body drawing: two frames of black and white, then the camera thrown back from the contact."""
    f = int(round((t - t0) * FPS)); u = clamp01((t - t0) / max(.05, d)); w_ = 1 - ease_out((t - t0) / 0.22)
    a2 = (a[0], a[1], a[2] + z * w_); b2 = (b[0], b[1], b[2] + z * w_); img, Q = wcam(name, a2, b2, u, plus(jolt(t, t0, amp, 0.4, seed), hand(t, 5)), l, r); x, y = Q(*p)
    if neg and f == 0: return burst(invert_impact(img), x, y, t, t0, s * 1.5, seed, 0.3, (1, 1, 1))
    if neg and f == 1: return 1 - invert_impact(img)
    img = fl(img, t, lines * (1 - 0.6 * u), seed + 20, x, y, (0.5, 0.56)); img = burst(img, x, y, t, t0 + 2 / FPS, s, seed); return spray(img, x, y, t, t0 + 1 / FPS, ang, seed=seed) if sweat else img
def arcs(img, pts, t, t0, d=0.32, w=26, col=(1, 1, 1), a=0.85):
    """the path of a kick: a white crescent along pts (screen px), its tail catching up with its head."""
    u = (t - t0) / d
    if not 0 <= u <= 1: return img
    n = len(pts) - 1; i0, i1 = u * u * n, min(1, u * 2.2) * n
    if i1 - i0 < .5: return img
    P_ = lambda v: (lerp(pts[int(v)][0], pts[min(n, int(v) + 1)][0], v % 1), lerp(pts[int(v)][1], pts[min(n, int(v) + 1)][1], v % 1)); m = np.zeros((H, W), np.float32); up, lo = [], []
    for k in range(25):
        v = i0 + (i1 - i0) * k / 24; x, y = P_(v); x2, y2 = P_(min(n, v + .05)); x1, y1 = P_(max(0, v - .05)); L_ = math.hypot(x2 - x1, y2 - y1) + 1e-6; ww = w * math.sin(math.pi * (k / 24) ** 1.6); up.append([x + (y2 - y1) / L_ * ww, y - (x2 - x1) / L_ * ww]); lo.append([x - (y2 - y1) / L_ * ww * .3, y + (x2 - x1) / L_ * ww * .3])
    cv2.fillPoly(m, [np.array(up + lo[::-1], np.int32)], 1.0, cv2.LINE_AA); return over(img, np.array(col, np.float32), m * a * (1 - u ** 3))
def lead(img, t, a, seed, d=1, low=True):                                                 # horizontal rush lines at the top and bottom of the frame, clear of the bodies
    r = np.random.default_rng(seed * 77 + fr(twos(t))); m = np.zeros((H, W), np.float32)
    for _ in range(30):
        y = r.uniform(0, 90) if r.uniform() < .5 or not low else r.uniform(H - 120, H); x = r.uniform(-300, W); ln = r.uniform(300, 1100); w_ = r.uniform(1.5, 5); p = [[x, y], [x + ln * .5, y - w_], [x + ln, y], [x + ln * .5, y + w_]]; cv2.fillConvexPoly(m, np.array(p, np.int32), 1.0, cv2.LINE_AA)
    return over(img, np.ones(3, np.float32), m * a)
def dust(img, x, y, t, t0, w=900, seed=3, d=0.9, n=34):
    """canvas dust thrown out along the floor by a landing: small opaque white puffs, low and wide."""
    u = (t - t0) / d
    if not 0 <= u <= 1: return img
    r = np.random.default_rng(seed); m = np.zeros((H, W), np.float32)
    for _ in range(n):
        s_ = r.choice([-1, 1]); v = r.uniform(.3, 1); px = x + s_ * w * (r.uniform(.05, .45) + .6 * ease_out(u) * v); py = y - r.uniform(0, 130) * ease_out(u) * v + 40 * u * u; cv2.circle(m, (int(px), int(py)), int(r.uniform(4, 13) * (1 - u) + 1), 1.0, -1, cv2.LINE_AA)
    return over(img, np.array([.93, .94, .96], np.float32), cv2.GaussianBlur(m, (0, 0), 3.5) * .75)
# ------------------------------------------------------------------ measured points (source px of each drawing)
def zoomc(img, z, x, y): return cv2.warpAffine(img, np.float32([[z, 0, x * (1 - z)], [0, z, y * (1 - z)]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)