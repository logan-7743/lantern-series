# Shared anime FX helpers (copied from ep-alpaca/anime-ep/scripts/fx.py; fonts extended for ep01 scene 1): camera on held drawings, focus/speed lines, sparkles,
# sweat drop, vein mark, impact frames, droplets, vignette, finish.  Plus new episode FX at the bottom.
import math
import numpy as np, cv2
from times import FPS
W, H = 1920, 1080
# ------------------------------------------------------------------ helpers
def clamp01(x): return min(max(x, 0.0), 1.0)
def smooth(u): u = clamp01(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp01(u); return 1 - (1 - u) ** 3
def ease_io(u): u = clamp01(u); return 0.5 - 0.5 * math.cos(math.pi * u)
def back_out(u, s=2.2): u = clamp01(u) - 1; return u * u * ((s + 1) * u + s) + 1
def lerp(a, b, u): return a + (b - a) * u
def fr(t): return int(round(t * FPS))
def twos(t): f = int(math.floor(t * FPS + 1e-6)); return (f - f % 2) / FPS

def view(src, cx, cy, zoom=1.0, rot=0.0, sh=(0.0, 0.0)):
    """camera on a held drawing: zoom 1 = drawing width fills the frame. returns (frame, M source->screen)."""
    h, w = src.shape[:2]
    k = W / w * zoom
    cx = min(max(cx, W / 2 / k), w - W / 2 / k); cy = min(max(cy, H / 2 / k), h - H / 2 / k)
    c, s = math.cos(math.radians(rot)) * k, math.sin(math.radians(rot)) * k
    M = np.array([[c, -s, W / 2 - c * cx + s * cy + sh[0]], [s, c, H / 2 - s * cx - c * cy + sh[1]]], np.float32)
    out = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    return out, M
def pt(M, x, y): return (M[0, 0] * x + M[0, 1] * y + M[0, 2], M[1, 0] * x + M[1, 1] * y + M[1, 2])

def shake(t, t0, amp, dur, seed=0, f=30.0):
    if t < t0 or t > t0 + dur: return (0.0, 0.0)
    u = (t - t0) / dur; e = (1 - u) ** 2 * amp
    ft = twos(t) if amp < 30 else t
    r = np.random.default_rng(int(ft * 1000) + seed)
    return (float(r.uniform(-1, 1) * e), float(r.uniform(-1, 1) * e))

def over(img, rgb, a):
    a = a[..., None] if a.ndim == 2 else a
    return img * (1 - a) + rgb * a

def focus_lines(t, n=110, inner=(0.62, 0.48), col=(1, 1, 1), alpha=0.85, seed=0, width=(3, 11), cx=W / 2, cy=H / 2):
    """manga focus lines (shuchusen), redrawn on twos."""
    r = np.random.default_rng(seed * 997 + fr(twos(t)))
    m = np.zeros((H // 2, W // 2), np.float32)
    R = math.hypot(W, H)
    for _ in range(n):
        th = r.uniform(0, 2 * math.pi)
        e = r.uniform(1.0, 1.35)
        x0 = cx / 2 + math.cos(th) * inner[0] * W / 2 * e; y0 = cy / 2 + math.sin(th) * inner[1] * H / 2 * e
        x1 = cx / 2 + math.cos(th) * R; y1 = cy / 2 + math.sin(th) * R
        wd = r.uniform(*width) / 2
        nx, ny = -math.sin(th) * wd, math.cos(th) * wd
        cv2.fillConvexPoly(m, np.array([[x0, y0], [x1 + nx, y1 + ny], [x1 - nx, y1 - ny]], np.int32), 1.0, cv2.LINE_AA)
    m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 0.6), (W, H)) * alpha
    return m, np.array(col, np.float32)

def speed_lines_h(t, n=60, alpha=0.7, seed=3, col=(1, 1, 1)):
    r = np.random.default_rng(seed * 31 + fr(twos(t)))
    m = np.zeros((H, W), np.float32)
    for _ in range(n):
        y = r.uniform(0, H); x0 = r.uniform(-200, W); ln = r.uniform(200, 900); th = r.uniform(1, 4)
        cv2.line(m, (int(x0), int(y)), (int(x0 + ln), int(y)), 1.0, int(th), cv2.LINE_AA)
    return cv2.GaussianBlur(m, (0, 0), 0.8) * alpha, np.array(col, np.float32)

def star(m, x, y, s, rot=0.0):
    """four-point sparkle star into mask m."""
    pts = []
    for i in range(8):
        a = rot + i * math.pi / 4
        rr = s if i % 2 == 0 else s * 0.16
        pts.append([x + math.cos(a) * rr, y + math.sin(a) * rr])
    cv2.fillPoly(m, [np.array(pts, np.int32)], 1.0, cv2.LINE_AA)

def sparkles(img, t, n=26, seed=5, area=(0, 0, W, H), smin=14, smax=46, col=(1, 1, 1)):
    r = np.random.default_rng(seed)
    m = np.zeros((H, W), np.float32)
    for i in range(n):
        x, y = r.uniform(area[0], area[2]), r.uniform(area[1], area[3])
        ph, per = r.uniform(0, 1), r.uniform(0.6, 1.2)
        u = ((twos(t) / per) + ph) % 1.0
        s = math.sin(math.pi * u) ** 2 * r.uniform(smin, smax)
        if s > 2: star(m, x, y, s, r.uniform(0, 0.3))
    glow = cv2.GaussianBlur(m, (0, 0), 6) * 0.8
    img = over(img, np.array([1, 0.92, 0.96], np.float32), np.clip(glow, 0, 1))
    return over(img, np.array(col, np.float32), np.clip(m, 0, 1))

def sweat_drop(img, x, y, s, a=1.0):
    """classic anime sweat drop (teardrop, pale blue, dark outline, white highlight)."""
    m = np.zeros((H, W), np.float32); o = np.zeros((H, W), np.float32); hi = np.zeros((H, W), np.float32)
    poly = []
    for i in range(41):
        th = math.pi * i / 40
        poly.append([x + math.cos(th + math.pi) * s * 0.55 * -1, y + s * 0.55 + math.sin(th) * s * 0.55])
    poly = [[x, y - s * 0.9]] + [[x + s * 0.55 * math.cos(th), y + s * 0.5 + s * 0.55 * math.sin(th)] for th in np.linspace(-0.35, math.pi + 0.35, 40)]
    p = np.array(poly, np.int32)
    cv2.fillPoly(m, [p], 1.0, cv2.LINE_AA)
    cv2.polylines(o, [p], True, 1.0, max(2, int(s * 0.07)), cv2.LINE_AA)
    cv2.ellipse(hi, (int(x - s * 0.18), int(y + s * 0.45)), (max(1, int(s * 0.09)), max(1, int(s * 0.2))), 20, 0, 360, 1.0, -1, cv2.LINE_AA)
    img = over(img, np.array([0.72, 0.88, 1.0], np.float32), m * a * 0.92)
    img = over(img, np.array([0.18, 0.32, 0.55], np.float32), o * a)
    return over(img, np.array([1, 1, 1], np.float32), hi * a)

def vein(img, x, y, s, a=1.0, rot=0.0):
    """cross-popping vein mark: four curved brackets."""
    m = np.zeros((H, W), np.float32)
    th = max(3, int(s * 0.12))
    for q in range(4):
        ang = rot + q * 90 + 45
        cxq = x + math.cos(math.radians(ang)) * s * 0.98
        cyq = y + math.sin(math.radians(ang)) * s * 0.98
        cv2.ellipse(m, (int(cxq), int(cyq)), (int(s * 0.62), int(s * 0.62)), ang + 180, -24, 24, 1.0, th, cv2.LINE_AA)
    ol = np.clip(cv2.dilate(m, np.ones((5, 5), np.uint8)) - m, 0, 1)
    img = over(img, np.array([0.1, 0.0, 0.05], np.float32), cv2.GaussianBlur(m, (0, 0), 3) * 0.45 * a)
    img = over(img, np.array([0.35, 0.0, 0.05], np.float32), ol * a)
    return over(img, np.array([0.95, 0.15, 0.18], np.float32), m * a)

def emph_marks(img, x, y, s, t, a=1.0, col=(0.25, 0.12, 0.08)):
    """three short 'excited' strokes radiating from a point (on twos jitter)."""
    m = np.zeros((H, W), np.float32)
    j = 1 + 0.08 * ((fr(twos(t)) // 2) % 2)
    for ang in (-60, -30, 0):
        c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        cv2.line(m, (int(x + c * s * 0.5 * j), int(y + sn * s * 0.5 * j)), (int(x + c * s * 1.1 * j), int(y + sn * s * 1.1 * j)), 1.0, max(3, int(s * 0.09)), cv2.LINE_AA)
    return over(img, np.array(col, np.float32), m * a)

def invert_impact(img):
    """black/white high-contrast inverted impact frame."""
    g = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    e = cv2.GaussianBlur(g, (0, 0), 3.0)
    b = cv2.medianBlur(((e > np.percentile(e, 52)) * 255).astype(np.uint8), 7).astype(np.float32) / 255
    ink = 1 - b
    edges = np.clip(np.abs(cv2.Laplacian(e, cv2.CV_32F, ksize=3)) * 6, 0, 1)
    out = np.clip(ink * 0.95 + edges * 0.0, 0, 1)
    out = np.where(edges > 0.5, 0.0, out)
    return np.dstack([out, out * 0.96, out * 1.0])

def droplets(img, t, t0, n=160, seed=9, origin=(760, 560), M=None):
    """procedural sneeze droplets streaking toward screen-left (motion-blurred streaks)."""
    u = t - t0
    if u < 0 or u > 0.9: return img
    ox, oy = pt(M, *origin) if M is not None else origin
    r = np.random.default_rng(seed)
    m = np.zeros((H, W), np.float32)
    for i in range(n):
        ang = math.radians(180 + r.normal(0, 16)); sp = r.uniform(1800, 4200); d0 = r.uniform(0, 0.12)
        uu = u - d0
        if uu <= 0: continue
        dist = sp * (1 - math.exp(-uu * 2.2)) / 2.2
        x = ox + math.cos(ang) * dist; y = oy + math.sin(ang) * dist + 300 * uu * uu
        vx = math.cos(ang) * sp * math.exp(-uu * 2.2) / FPS * 0.6
        rad = r.uniform(2, 8)
        cv2.line(m, (int(x), int(y)), (int(x - vx), int(y)), 1.0, max(1, int(rad)), cv2.LINE_AA)
    fade = 1 - clamp01((u - 0.55) / 0.35)
    img = over(img, np.array([0.85, 0.95, 1.0], np.float32), cv2.GaussianBlur(m, (0, 0), 1.0) * 0.9 * fade)
    return img

def vignette(img, s=0.35, col=(0, 0, 0)):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a = np.clip((r - 0.55) / 0.8, 0, 1) ** 1.5 * s
    return over(img, np.array(col, np.float32), a)
_VIG = {}
def vig(img, s, col=(0, 0, 0)):
    key = (round(s, 3), col)
    if key not in _VIG:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        _VIG[key] = (np.clip((r - 0.5) / 0.8, 0, 1) ** 1.5 * s)
    return over(img, np.array(col, np.float32), _VIG[key])

def finish(img):
    img = np.clip(img, 0, 1)
    bl = cv2.GaussianBlur(img, (0, 0), 1.1)
    img = np.clip(img + (img - bl) * 0.45, 0, 1)                          # restore line crispness after upscaling
    lum = img.max(2, keepdims=True)
    glow = cv2.GaussianBlur(np.clip(img - 0.78, 0, 1) * (lum > 0.78), (0, 0), 18)
    return np.clip(img + glow * 0.35, 0, 1)


# ================================================================== new episode FX
from PIL import Image, ImageDraw, ImageFont
FONT = {'song': ('/System/Library/Fonts/Supplemental/Songti.ttc', 1),
        'kai': ('/System/Library/AssetsV2/com_apple_MobileAsset_Font8/88d6cc32a907955efa1d014207889413890573be.asset/AssetData/Kaiti.ttc', 0),
        'hei': ('/System/Library/Fonts/STHeiti Medium.ttc', 0),
        'heavy': ('/System/Library/AssetsV2/com_apple_MobileAsset_Font8/f14049099a04e570b893c01d9a4cd71f87c9e8d8.asset/AssetData/Lantinghei.ttc', 2),
        'demi': ('/System/Library/AssetsV2/com_apple_MobileAsset_Font8/f14049099a04e570b893c01d9a4cd71f87c9e8d8.asset/AssetData/Lantinghei.ttc', 0),
        'hira': ('/System/Library/Fonts/Hiragino Sans GB.ttc', 2),
        'hiral': ('/System/Library/Fonts/Hiragino Sans GB.ttc', 0),
        'yuan': ('/System/Library/AssetsV2/com_apple_MobileAsset_Font8/4a418d1fa4860652a3241e8ee457806c8557fc64.asset/AssetData/Yuanti.ttc', 2)}
def font(k, s): p, i = FONT[k]; return ImageFont.truetype(p, s, index=i)

def rgba_layer(draw_fn, size=(W, H)):
    im = Image.new('RGBA', size, (0, 0, 0, 0)); draw_fn(im, ImageDraw.Draw(im))
    return np.array(im).astype(np.float32) / 255
def comp(img, lay, a=1.0, dx=0, dy=0, scale=1.0, cx=W / 2, cy=H / 2):
    """composite an RGBA float layer (screen sized) with opacity / offset / scale about (cx, cy)."""
    if a <= 0.001: return img
    if scale != 1.0 or dx or dy:
        M = np.array([[scale, 0, cx - scale * cx + dx], [0, scale, cy - scale * cy + dy]], np.float32)
        lay = cv2.warpAffine(lay, M, (W, H), flags=cv2.INTER_LINEAR)
    al = lay[..., 3:4] * a
    return img * (1 - al) + lay[..., :3] * al

def text_c(d, xy, s, f, fill, stroke=0, sfill=(0, 0, 0, 0), anchor='mm'):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sfill)

def shadowed(items):
    """items: (text, font key, size, (x, y), rgba) -> RGBA layer with a soft drop shadow."""
    def dr(im, d):
        for s, fk, sz, xy, col in items: text_c(d, xy, s, font(fk, sz), col)
    lay = rgba_layer(dr)
    sh = cv2.GaussianBlur(lay[..., 3], (0, 0), 6)
    out = np.zeros_like(lay); out[..., 3] = np.clip(sh * 0.85, 0, 1)
    out[..., :3] = lay[..., :3] * lay[..., 3:4]
    a = lay[..., 3:4]
    res = np.zeros_like(lay)
    res[..., 3] = np.clip(a[..., 0] + out[..., 3] * (1 - a[..., 0]), 0, 1)
    res[..., :3] = (lay[..., :3] * a + np.array([0.05, 0.03, 0.02]) * out[..., 3:4] * (1 - a)) / np.maximum(res[..., 3:4], 1e-4)
    return res

def snow(img, t, n=140, seed=1, alpha=0.75, speed=60, size=(1.5, 4.5)):
    """soft falling snow (an FX layer over the held background)."""
    r = np.random.default_rng(seed)
    m = np.zeros((H, W), np.float32)
    tb = twos(t)
    for i in range(n):
        x0, y0 = r.uniform(0, W), r.uniform(0, H); sp = r.uniform(0.5, 1.4) * speed; s = r.uniform(*size)
        ph = r.uniform(0, 6.28)
        x = (x0 + 18 * math.sin(tb * 0.9 + ph)) % W; y = (y0 + sp * tb) % H
        cv2.circle(m, (int(x), int(y)), max(1, int(s)), 1.0, -1, cv2.LINE_AA)
    m = cv2.GaussianBlur(m, (0, 0), 1.1)
    return over(img, np.array([1, 1, 1], np.float32), np.clip(m * alpha, 0, 1))

def steam(img, t, x, y, w=60, h=170, a=0.35, seed=0):
    """two curling steam wisps rising from (x, y) in screen space, redrawn on twos."""
    m = np.zeros((H, W), np.float32); tb = twos(t)
    for k in range(2):
        pts = []
        for i in range(24):
            u = i / 23
            xx = x + (k - 0.5) * w * 0.5 + math.sin(u * 5 + tb * 2.2 + k * 2 + seed) * w * 0.35 * u
            pts.append([xx, y - u * h])
        cv2.polylines(m, [np.array(pts, np.int32)], False, 1.0, 9, cv2.LINE_AA)
    m = cv2.GaussianBlur(m, (0, 0), 7)
    yy = np.arange(H, dtype=np.float32)[:, None]
    fade = np.clip(1 - np.abs(yy - (y - h / 2)) / (h / 2), 0, 1)
    return over(img, np.array([1, 1, 1], np.float32), np.clip(m * fade * a * 2.0, 0, 1))

def heart_poly(cx, cy, s, rot=0.0):
    pts = []
    for i in range(48):
        th = 2 * math.pi * i / 48
        x = 16 * math.sin(th) ** 3; y = -(13 * math.cos(th) - 5 * math.cos(2 * th) - 2 * math.cos(3 * th) - math.cos(4 * th))
        c, s_ = math.cos(rot), math.sin(rot)
        pts.append([cx + (x * c - y * s_) * s / 16, cy + (x * s_ + y * c) * s / 16])
    return np.array(pts, np.int32)
def floating_hearts(img, t, mask, n=22, seed=4, cols=((1, 0.45, 0.6), (1, 0.62, 0.72), (0.95, 0.3, 0.45))):
    """hearts drifting up, only over the (background) mask."""
    r = np.random.default_rng(seed); tb = twos(t)
    ms = [np.zeros((H, W), np.float32) for _ in cols]; hi = np.zeros((H, W), np.float32)
    for i in range(n):
        x0 = r.uniform(0, W); sp = r.uniform(50, 120); s = r.uniform(18, 52); ph = r.uniform(0, 1)
        y = H + 80 - ((tb * sp + ph * (H + 160)) % (H + 160))
        x = x0 + 22 * math.sin(tb * 1.6 + i)
        cv2.fillPoly(ms[i % len(cols)], [heart_poly(x, y, s, 0.15 * math.sin(tb * 2 + i))], 1.0, cv2.LINE_AA)
        cv2.circle(hi, (int(x - s * 0.35), int(y - s * 0.25)), max(1, int(s * 0.14)), 1.0, -1, cv2.LINE_AA)
    for m, c in zip(ms, cols): img = over(img, np.array(c, np.float32), m * mask * 0.85)
    return over(img, np.ones(3, np.float32), hi * mask * 0.7)

def petals(img, t, mask, n=26, seed=8):
    r = np.random.default_rng(seed); tb = twos(t); m = np.zeros((H, W), np.float32)
    for i in range(n):
        x0, y0 = r.uniform(0, W), r.uniform(0, H); vx, vy = r.uniform(-60, -20), r.uniform(40, 90); s = r.uniform(10, 22)
        x = (x0 + vx * tb + 30 * math.sin(tb * 1.3 + i)) % W; y = (y0 + vy * tb) % H
        cv2.ellipse(m, (int(x), int(y)), (int(s), int(s * 0.55)), (tb * 90 + i * 40) % 360, 0, 360, 1.0, -1, cv2.LINE_AA)
    return over(img, np.array([1, 0.78, 0.84], np.float32), m * mask * 0.9)

def bg_mask_from_key(img, fn, close=9, blur=6):
    """background mask = pixels passing fn(img) that are connected to the image border."""
    m = fn(img).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab = cv2.connectedComponents(m)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    keep = np.isin(lab, list(border)).astype(np.float32)
    keep = cv2.erode(keep, np.ones((close, close), np.uint8))
    return cv2.GaussianBlur(keep, (0, 0), blur)

def cloud_bubble(cx, cy, rx, ry, seed=3):
    """thought-bubble outline: a ring of overlapping circles around an ellipse. returns (fill mask, outline mask) at screen size."""
    r = np.random.default_rng(seed)
    fill = np.zeros((H, W), np.float32)
    cv2.ellipse(fill, (int(cx), int(cy)), (int(rx), int(ry)), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
    nb = 14
    for i in range(nb):
        th = 2 * math.pi * i / nb + r.uniform(-0.08, 0.08)
        rr = r.uniform(0.26, 0.34) * min(rx, ry)
        cv2.circle(fill, (int(cx + math.cos(th) * rx * 0.92), int(cy + math.sin(th) * ry * 0.92)), int(rr), 1.0, -1, cv2.LINE_AA)
    out = np.clip(cv2.dilate(fill, np.ones((9, 9), np.uint8)) - fill, 0, 1)
    return fill, out

def bubble_dots(cx, cy, s):
    f = np.zeros((H, W), np.float32); cv2.circle(f, (int(cx), int(cy)), int(s), 1.0, -1, cv2.LINE_AA)
    o = np.clip(cv2.dilate(f, np.ones((7, 7), np.uint8)) - f, 0, 1)
    return f, o

def qmark(img, x, y, s, a=1.0, col=(0.2, 0.35, 0.75)):
    lay = rgba_layer(lambda im, d: text_c(d, (x, y), '?', font('hei', int(s)), (int(col[0] * 255), int(col[1] * 255), int(col[2] * 255), 255), stroke=6, sfill=(255, 255, 255, 255)))
    return comp(img, lay, a)

def gloom_lines(img, t, t0, seed=21, col=(0.06, 0.07, 0.2), a=0.55, avoid=(620, 1340)):
    r = np.random.default_rng(seed); m = np.zeros((H, W), np.float32)
    for i in range(26):
        x = r.uniform(0, W); ln = r.uniform(150, 520); sp = r.uniform(20, 60)
        if avoid[0] < x < avoid[1]: ln *= 0.35
        y1 = (ln + sp * (twos(t) - t0)) % (ln + 200)
        cv2.line(m, (int(x), 0), (int(x), int(min(y1, ln))), 1.0, int(r.uniform(2, 5)), cv2.LINE_AA)
    return over(img, np.array(col, np.float32), m * a)

def flash(img, a, col=(1, 1, 1)):
    if a <= 0: return img
    return img * (1 - a) + np.array(col, np.float32) * a
