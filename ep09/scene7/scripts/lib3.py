# Helpers copied from ep01/scene6/scripts/lib3.py (originally scene7 render.py).
import math
import numpy as np, cv2
from PIL import Image, ImageDraw
from times import *  # noqa
from fx import *     # noqa
GOLDC = np.array([1.0, 0.8, 0.35], np.float32)
GOLD = (255, 205, 90, 255); CREAM = (255, 248, 235, 255); DARK = (45, 30, 25, 255); MID = (110, 80, 65, 255)
OPEN_V = {1, 2, 3, 4, 5, 8, 9, 10, 11, 12, 13}
def _bin_alpha(m, edge=0.8): return cv2.GaussianBlur(m.astype(np.float32), (0, 0), edge)[..., None]
def draw_src(img, fn):
    im = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).convert('RGBA')
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); fn(ImageDraw.Draw(lay))
    return np.array(Image.alpha_composite(im, lay).convert('RGB')).astype(np.float32) / 255
def _van_text(img):
    """专业疏通下水道 painted on the van's blank side panel, shaded by the panel's own lighting."""
    lay = Image.new('L', (1536, 1024), 0); d = ImageDraw.Draw(lay)
    d.text((866, 486), '专业疏通下水道', font=font('heavy', 60), fill=255, anchor='mm')
    d.text((866, 566), '24小时上门  ·  不通不收费', font=font('hei', 30), fill=255, anchor='mm')
    m = cv2.GaussianBlur(np.array(lay).astype(np.float32) / 255, (0, 0), 0.7)[..., None]
    lum = cv2.GaussianBlur(img.mean(2), (0, 0), 8)[..., None] / 0.82
    ink = np.array([0.12, 0.32, 0.7], np.float32) * np.clip(lum, 0.5, 1.1)
    return img * (1 - m) + ink * m
def flap(lid, t):
    if lid is None or lid not in L: return False
    v = J[lid]['visemes']; tl = twos(t) - L[lid]
    if tl < 0 or tl > speech_end(lid) + 0.05: return False
    cur = 0
    for ts, vid in v:
        if ts <= tl: cur = vid
        else: break
    n = int(round(twos(t) * FPS)) // 2
    if cur in (0, 21): return False
    if cur in OPEN_V: return n % 3 != 2
    return n % 2 == 0
def card_layer(lines, x, y, w, h, accent=(255, 150, 180)):
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 20, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 20, fill=(255, 250, 242, 238))
        d.rounded_rectangle([x, y, x + 16, y + h], 8, fill=accent + (255,))
        for s, fk, sz, col, dx, dy in lines: d.text((x + 40 + dx, y + dy), s, font=font(fk, sz), fill=col)
    return rgba_layer(dr)
def hud_layer(lines, x, y, w, h, col=(255, 205, 90), bg=(20, 14, 8)):
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 14, fill=bg + (200,), outline=col + (255,), width=3)
        for (sx, sy) in ((x - 8, y - 8), (x + w + 8, y - 8), (x - 8, y + h + 8), (x + w + 8, y + h + 8)):
            dx = 30 if sx < x else -30; dy = 30 if sy < y else -30
            d.line([(sx, sy), (sx + dx, sy)], fill=col + (255,), width=4); d.line([(sx, sy), (sx, sy + dy)], fill=col + (255,), width=4)
        for s, fk, sz, c, dy in lines: d.text((x + 28, y + dy), s, font=font(fk, sz), fill=c)
    return rgba_layer(dr)
def draw_lantern(d, cx, cy, s, col, w=6, tilt=0.0):
    """Lantern AI logo: a paper-lantern outline with ribs, caps and a tassel."""
    def P(x, y):
        c, sn = math.cos(tilt), math.sin(tilt)
        return (cx + x * c - y * sn, cy + x * sn + y * c)
    body = [P(s * 0.5 * math.sin(math.pi * (0.1 + 0.8 * v)) * (1 if k == 0 else -1), -s * 0.45 + v * s * 0.9) for k in (0, 1) for v in (np.linspace(0, 1, 30) if k == 0 else np.linspace(1, 0, 30))]
    d.line(body + [body[0]], fill=col, width=w, joint='curve')
    for f in (-0.55, -0.2, 0.2, 0.55):
        d.line([P(s * 0.5 * f * math.sin(math.pi * (0.1 + 0.8 * v)), -s * 0.45 + v * s * 0.9) for v in np.linspace(0, 1, 20)], fill=col, width=max(2, w // 2))
    d.line([P(-s * 0.18, -s * 0.5), P(s * 0.18, -s * 0.5)], fill=col, width=w * 2)
    d.line([P(-s * 0.18, s * 0.5), P(s * 0.18, s * 0.5)], fill=col, width=w * 2)
    d.line([P(0, s * 0.52), P(0, s * 0.72)], fill=col, width=w)
def paste(img, rgb, a, x, y, scale=1.0, rot=0.0):
    """rigid cutout composite at (x, y) = centre (scale / rotation about the centre)."""
    h, w = rgb.shape[:2]
    M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, scale); M[0, 2] += x - w / 2; M[1, 2] += y - h / 2
    r = cv2.warpAffine(rgb, M, (W, H), flags=cv2.INTER_LINEAR)
    al = cv2.warpAffine(a[..., 0] if a.ndim == 3 else a, M, (W, H), flags=cv2.INTER_LINEAR)[..., None]
    return img * (1 - al) + r * al
def _cup():
    S = 4; w, h = 64 * S, 96 * S
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    body = [(8 * S, 18 * S), (56 * S, 18 * S), (50 * S, 92 * S), (14 * S, 92 * S)]
    d.polygon(body, fill=(222, 220, 214, 255), outline=(40, 36, 34, 255), width=2 * S)
    d.polygon([(40 * S, 20 * S), (54 * S, 20 * S), (49 * S, 90 * S), (38 * S, 90 * S)], fill=(190, 188, 184, 255))
    d.line([(14 * S, 26 * S), (17 * S, 86 * S)], fill=(250, 250, 248, 255), width=3 * S)
    d.rounded_rectangle([3 * S, 8 * S, 61 * S, 20 * S], 4 * S, fill=(176, 176, 182, 255), outline=(40, 36, 34, 255), width=2 * S)
    d.rounded_rectangle([10 * S, 2 * S, 54 * S, 10 * S], 3 * S, fill=(200, 200, 206, 255), outline=(40, 36, 34, 255), width=2 * S)
    im = im.resize((64, 96), Image.LANCZOS); a = np.array(im).astype(np.float32) / 255
    return a[..., :3], _bin_alpha(a[..., 3] > 0.5, 0.7)
def holo_layer(t, cx, cy, s, a=1.0, flare=0.0):
    """gold wireframe lantern hologram rising from (cx, cy) (screen px), height ~ s. (from scene 2)"""
    m = np.zeros((H, W), np.float32); beam = np.zeros((H, W), np.float32)
    top = cy - s
    cv2.fillPoly(beam, [np.array([[cx - 14, cy], [cx + 14, cy], [cx + s * 0.42, top + s * 0.1], [cx - s * 0.42, top + s * 0.1]], np.int32)], 1.0)
    rot = twos(t) * 1.6; rx, ry = s * 0.32, s * 0.07; cyc = top + s * 0.45
    for i in range(7):
        ph = rot + i * math.pi / 7; pts = []
        for k in range(25):
            v = k / 24; yv = cyc - s * 0.32 + v * s * 0.64
            r = rx * math.sin(math.pi * (0.12 + 0.76 * v)) * 1.05
            pts.append([cx + r * math.cos(ph), yv + ry * 0.4 * math.sin(ph)])
        cv2.polylines(m, [np.array(pts, np.int32)], False, 0.85, 2, cv2.LINE_AA)
    for k in range(6):
        v = (k + 0.5) / 6; yv = cyc - s * 0.32 + v * s * 0.64
        r = rx * math.sin(math.pi * (0.12 + 0.76 * v)) * 1.05
        cv2.ellipse(m, (int(cx), int(yv)), (int(r), int(max(2, ry * 0.5))), 0, 0, 360, 0.9, 2, cv2.LINE_AA)
    cv2.ellipse(m, (int(cx), int(cyc - s * 0.34)), (int(rx * 0.4), int(ry * 0.3)), 0, 0, 360, 1.0, 3, cv2.LINE_AA)
    cv2.ellipse(m, (int(cx), int(cyc + s * 0.34)), (int(rx * 0.4), int(ry * 0.3)), 0, 0, 360, 1.0, 3, cv2.LINE_AA)
    yy = (twos(t) * 0.8) % 1.0
    cv2.line(m, (int(cx - rx * 1.2), int(cyc - s * 0.32 + yy * s * 0.64)), (int(cx + rx * 1.2), int(cyc - s * 0.32 + yy * s * 0.64)), 1.0, 2, cv2.LINE_AA)
    beam = cv2.GaussianBlur(beam, (0, 0), 18) * (0.22 + 0.4 * flare)
    glow = cv2.GaussianBlur(m, (0, 0), 6) * 1.2
    return np.clip((m + glow) * a * (1 + 1.5 * flare) + beam * a, 0, 1)
def shell(img, x, y, s, rot):
    """a black-and-white striped sunflower seed shell (opaque)."""
    m = np.zeros((H, W), np.float32); st = np.zeros_like(m)
    cv2.ellipse(m, (int(x), int(y)), (max(2, int(s)), max(1, int(s * 0.45))), rot, 0, 360, 1.0, -1, cv2.LINE_AA)
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    for f in (-0.18, 0.18):
        cv2.line(st, (int(x - c * s * 0.8 - sn * s * f), int(y - sn * s * 0.8 + c * s * f)), (int(x + c * s * 0.8 - sn * s * f), int(y + sn * s * 0.8 + c * s * f)), 1.0, max(1, int(s * 0.12)), cv2.LINE_AA)
    img = over(img, np.array([0.08, 0.08, 0.09], np.float32), m)
    return over(img, np.array([0.85, 0.85, 0.8], np.float32), st * m)
def shell_arc(img, t, t0, p0, p1, h, dur, s, seed=0):
    u = (t - t0) / dur
    if u < 0: return img
    u = min(u, 1.0)
    x = lerp(p0[0], p1[0], u); y = lerp(p0[1], p1[1], u) - h * 4 * u * (1 - u)
    return shell(img, x, y, s, (seed * 50 + 720 * u * (1 if u < 1 else 0)) % 360)
def monitors(img, M, t):
    """blank van monitors get scanlines + live audio waveforms (screen-only change)."""
    rects = [(532, 84, 684, 190), (698, 84, 860, 190), (872, 84, 1030, 190), (532, 206, 684, 306), (698, 206, 860, 306), (872, 206, 1030, 306)]
    m = np.zeros((H, W), np.float32); r = np.random.default_rng(fr(twos(t)))
    for i, (x0, y0, x1, y1) in enumerate(rects):
        if i in (1, 4):
            pts = []
            for k in range(40):
                xx = x0 + 10 + (x1 - x0 - 20) * k / 39
                yy = (y0 + y1) / 2 + (y1 - y0) * 0.3 * math.sin(k * 0.9 + twos(t) * 9 + i) * r.uniform(0.2, 1)
                pts.append(pt(M, xx, yy))
            cv2.polylines(m, [np.array(pts, np.int32)], False, 1.0, 2, cv2.LINE_AA)
        elif i == 2:
            sx, sy = pt(M, x0 + 18, y0 + 18)
            if int(t * 1.5) % 2 == 0: cv2.circle(m, (int(sx), int(sy)), 6, 1.0, -1, cv2.LINE_AA)
    return over(img, np.array([0.75, 0.95, 1.0], np.float32), m * 0.9)
def sparkle_glint(img, x, y, t, t0, s=60):
    u = (t - t0) / 0.45
    if u < 0 or u > 1: return img
    m = np.zeros((H, W), np.float32); star(m, x, y, s * math.sin(math.pi * u), 0.3)
    img = over(img, np.array([1, 0.95, 0.8], np.float32), cv2.GaussianBlur(m, (0, 0), 6) * 0.8)
    return over(img, np.ones(3, np.float32), m)
def splash_brown(img, t, t0, ox, oy, n=36, seed=4, s=1.0):
    u = t - t0
    if u < 0 or u > 0.55: return img
    r = np.random.default_rng(seed); m = np.zeros((H, W), np.float32)
    for i in range(n):
        ang = math.radians(-90 + r.normal(0, 55)); sp = r.uniform(400, 1100) * s
        x = ox + math.cos(ang) * sp * u; y = oy + math.sin(ang) * sp * u + 2200 * u * u
        if y > oy + 20: continue
        cv2.circle(m, (int(x), int(y)), int(r.uniform(4, 11) * s), 1.0, -1, cv2.LINE_AA)
    img = over(img, np.array([0.25, 0.13, 0.06], np.float32), cv2.dilate(m, np.ones((3, 3), np.uint8)))
    return over(img, np.array([0.55, 0.33, 0.16], np.float32), cv2.GaussianBlur(m, (0, 0), 0.7))
def puddle(img, ox, oy, k, s=1.0):
    if k <= 0: return img
    m = np.zeros((H, W), np.float32); rg = np.random.default_rng(3)
    rx, ry = 190 * s * ease_out(k), 46 * s * ease_out(k)
    cv2.ellipse(m, (int(ox), int(oy)), (int(rx), int(ry)), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
    for i in range(6):
        a = rg.uniform(0, 2 * math.pi)
        cv2.circle(m, (int(ox + math.cos(a) * rx * 0.9), int(oy + math.sin(a) * ry * 0.9)), int(rg.uniform(18, 34) * s * ease_out(k)), 1.0, -1, cv2.LINE_AA)
    img = over(img, np.array([0.22, 0.11, 0.05], np.float32), cv2.GaussianBlur(m, (0, 0), 1.0) * 0.95)
    hi = np.zeros_like(m); cv2.ellipse(hi, (int(ox - rx * 0.3), int(oy - ry * 0.2)), (int(rx * 0.3), int(ry * 0.15)), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
    return over(img, np.array([0.7, 0.5, 0.35], np.float32), cv2.GaussianBlur(hi, (0, 0), 3) * m * 0.6)
def grain(img, t, a=0.06):
    r = np.random.default_rng(fr(twos(t)) + 77)
    n = cv2.resize(r.normal(0, 1, (H // 3, W // 3)).astype(np.float32), (W, H))
    return np.clip(img + n[..., None] * a, 0, 1)
