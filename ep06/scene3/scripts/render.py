# Ep06 scene 3 renderer ("低头", the chase up the steps: script rows 1-25).  Helpers copied from ep05/scene3/scripts/render.py.
# Held key drawings + camera moves, hard cuts, mouth flaps on twos from aligned masked-edit patches, code-drawn FX / cards / HUD / phone.
# Logan's own view is a bare heavy blur (BLUR sigma 28 px on the whole opaque frame): no HUD, no status corner, no ping.
# usage: render.py OUT_clean.mp4 [--preview t1,t2,...]
import sys, os, math, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from fx import *     # noqa
from lib3 import *   # noqa
from lib3 import _bin_alpha

def rd(p): return np.array(Image.open(p).convert('RGB')).astype(np.float32) / 255
def patch_on(img, k):
    if not os.path.exists(G + f'layers/{k}.png'): return img
    p = np.array(Image.open(G + f'layers/{k}.png')).astype(np.float32) / 255
    x, y = map(int, open(G + f'layers/{k}.txt').read().split())
    out = img.copy(); reg = out[y:y + p.shape[0], x:x + p.shape[1]]; a = p[..., 3:4]
    out[y:y + p.shape[0], x:x + p.shape[1]] = reg * (1 - a) + p[..., :3] * a
    return out

KEYS = ['wide1', 'mpov', 'net_miss', 'net_logan', 'sorry', 'give', 'left', 'flight_bun', 'beam_low', 'turn', 'bonk', 'logan_on_back', 'bai_back', 'tielan', 'sway', 'sprawl', 'oh', 'pat', 'finger', 'roof',
        'run17', 'duck', 'shou_beam', 'luye_show', 'leap', 'landed', 'luye_face', 'arrive', 'down', 'scream', 'station', 'dive', 'shut']
def key(k): p = G + f'layers/key_{k}.png'; return rd(p if os.path.exists(p) else G + k + '.png')
IM = {k: key(k) for k in KEYS}
for k in KEYS:
    if os.path.exists(G + f'layers/{k}_open.png'): IM[k + '_o'] = patch_on(IM[k], k + '_open')
SET = rd(E + 'ref/set_steps.png')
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
def _check(d, x, y, s, col=(60, 170, 90, 255), w=10):
    d.line([(x, y + s * 0.5), (x + s * 0.38, y + s * 0.88), (x + s, y)], fill=col, width=w, joint='curve')
def _cross(d, x, y, s, col=(215, 60, 50, 255), w=10):
    d.line([(x, y), (x + s, y + s)], fill=col, width=w); d.line([(x + s, y), (x, y + s)], fill=col, width=w)
def fx_text(img, s, x, y, sz, a=1.0, col=(255, 255, 255, 255), edge=(40, 25, 20, 255), rot=0.0, fk='heavy'):
    def dr(im, d): d.text((x, y), s, font=font(fk, sz), fill=col, anchor='mm', stroke_width=max(4, sz // 14), stroke_fill=edge)
    lay = rgba_layer(dr)
    if rot:
        M = cv2.getRotationMatrix2D((x, y), rot, 1.0); lay = cv2.warpAffine(lay, M, (W, H), flags=cv2.INTER_LINEAR)
    return comp(img, lay, a)

# ------------------------------------------------------------------ cards (cream, gold edge: same look as ep03 / ep04)
GOLDT = (220, 160, 30, 255); GREY = (150, 140, 135, 255)
def word_card(x, y, w, han, py, en, hsz=112, h=190):
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 34, y + h / 2 - 4), han, font=font('heavy', hsz), fill=GOLDT, anchor='lm')
        tx = x + 34 + d.textlength(han, font=font('heavy', hsz)) + 28
        d.text((tx, y + h / 2 - 34), py, font=font('song', 50), fill=DARK, anchor='lm')
        d.text((tx, y + h / 2 + 34), en, font=font('song', 34), fill=MID, anchor='lm')
    return rgba_layer(dr)

# ------------------------------------------------------------------ Lantern HUD (dark panel, gold outline, corner ticks; text in code)
TXT = (255, 240, 200, 255); RED = (255, 110, 85); HTXT = (255, 240, 200, 255)
def panel(x, y, w, rows, en=None, col=(255, 205, 90), sz=56, rh=80, icon=False):
    """rows: list of rows; a row is a list of items: str, ('dot',), ('colon',), ('c', str, rgb), ('pct', str), ('check',), ('cross',), ('q', str)."""
    h = 24 + len(rows) * rh + (46 if en else 6)
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 14, fill=(20, 14, 8, 224), outline=col + (255,), width=3)
        for (sx, sy) in ((x - 8, y - 8), (x + w + 8, y - 8), (x - 8, y + h + 8), (x + w + 8, y + h + 8)):
            dx = 30 if sx < x else -30; dy = 30 if sy < y else -30
            d.line([(sx, sy), (sx + dx, sy)], fill=col + (255,), width=4); d.line([(sx, sy), (sx, sy + dy)], fill=col + (255,), width=4)
        f = font('heavy', sz); cy = y + 22 + rh / 2
        for r_i, row in enumerate(rows):
            cx = x + 30
            if icon and r_i == 0: draw_lantern(d, x + 56, cy, 56, col + (255,), 4); cx = x + 108
            for it in row:
                if isinstance(it, str): d.text((cx, cy), it, font=f, fill=TXT, anchor='lm'); cx += d.textlength(it, font=f)
                elif it[0] == 'dot': dot(d, cx + 26, cy + 2, 7, col + (255,)); cx += 52
                elif it[0] == 'colon': dot(d, cx + 16, cy - 13, 6, TXT); dot(d, cx + 16, cy + 15, 6, TXT); cx += 36
                elif it[0] == 'c': d.text((cx, cy), it[1], font=f, fill=tuple(it[2]) + (255,), anchor='lm'); cx += d.textlength(it[1], font=f)
                elif it[0] == 'pct': d.text((cx, cy), it[1], font=f, fill=col + (255,), anchor='lm'); cx += d.textlength(it[1], font=f)
                elif it[0] == 'check': _check(d, cx + 22, cy - 26, 50, (110, 220, 130, 255), 9); cx += 86
                elif it[0] == 'cross': _cross(d, cx + 22, cy - 22, 44, (255, 110, 85, 255), 9); cx += 80
                elif it[0] == 'q':                                             # a quoted word: the quote marks are drawn as shapes
                    for k_ in (0, 1): d.line([(cx + 8 + k_ * 12, cy - sz * 0.42), (cx + 4 + k_ * 12, cy - sz * 0.18)], fill=TXT, width=5)
                    cx += 30; d.text((cx, cy), it[1], font=f, fill=col + (255,), anchor='lm'); cx += d.textlength(it[1], font=f) + 6
                    for k_ in (0, 1): d.line([(cx + 8 + k_ * 12, cy - sz * 0.42), (cx + 4 + k_ * 12, cy - sz * 0.18)], fill=TXT, width=5)
                    cx += 34
            cy += rh
        if en: d.text((x + 30, y + h - 30), en, font=font('song', 30), fill=(215, 200, 170, 255), anchor='lm')
    return rgba_layer(dr), h
def P(*a, **k): return panel(*a, **k)[0]
def glow_layer(img, lay, a=1.0, g=0.5):
    al = lay[..., 3] * a
    img = np.clip(img + cv2.GaussianBlur(al, (0, 0), 9)[..., None] * GOLDC * g * 0.5, 0, 1)
    return comp(img, lay, a)
def _status():
    """status corner, bottom left, above the caption band: 钱够：3天 · 签证：43天  (geometry of ep05: x=64, y=742, height 76)."""
    segs = ['钱够', 'colon', '3', '天', 'dot', '签证', 'colon', '43', '天']
    x, y, hgt = 64, 742, 76; f = font('heavy', 46)
    def dr(im, d):
        wtot = 84
        for s_ in segs: wtot += 30 if s_ == 'colon' else (48 if s_ == 'dot' else d.textlength(s_, font=f) + 2)
        d.rounded_rectangle([x, y, x + wtot + 26, y + hgt], 12, fill=(20, 14, 8, 215), outline=GOLD, width=3)
        draw_lantern(d, x + 44, y + hgt / 2 - 3, 40, GOLD, 3); cx = x + 84
        for s_ in segs:
            if s_ == 'colon': dot(d, cx + 12, y + hgt / 2 - 11, 5, HTXT); dot(d, cx + 12, y + hgt / 2 + 13, 5, HTXT); cx += 30
            elif s_ == 'dot': dot(d, cx + 24, y + hgt / 2 + 1, 6, GOLD); cx += 48
            else: d.text((cx, y + hgt / 2), s_, font=f, fill=GOLD if s_.isdigit() else HTXT, anchor='lm'); cx += d.textlength(s_, font=f) + 2
    return rgba_layer(dr)
STATUS = _status()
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
LIVE0 = -5.0                                                                 # her live clock ran 5 s in scene 2
def rec_pill(img, t, live=False):
    """her phone's corner mark on shots that are HER picture: live since scene 2 row 23."""
    x, y, w, h = 1510, 54, 350, 84
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 42, fill=(215, 40, 45, 235) if live else (10, 10, 12, 170))
        r = 17 + 1.5 * math.sin(twos(t) * 6)
        d.ellipse([x + 44 - r, y + h / 2 - r, x + 44 + r, y + h / 2 + r], fill=(255, 255, 255, 255) if live else (235, 45, 40, 255))
        if live: d.text((x + 82, y + h / 2), '直播', font=font('heavy', 46), fill=(255, 255, 255, 255), anchor='lm')
        else: d.text((x + 76, y + h / 2), 'REC', font=font('heavy', 40), fill=(255, 255, 255, 255), anchor='lm')
        tt_ = int(t - LIVE0) if live else int(t)
        d.text((x + w - 26, y + h / 2), f'{tt_ // 60:02d}:{tt_ % 60:02d}', font=font('hira', 34), fill=(255, 255, 255, 255), anchor='rm')
    return comp(img, rgba_layer(dr), 1.0)
def brackets(img, x0, y0, x1, y1, a=1.0, ln=46, col=GOLDC, th=5):
    m = np.zeros((H, W), np.float32)
    for (x, y, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        cv2.line(m, (int(x), int(y)), (int(x + sx * ln), int(y)), 1.0, th, cv2.LINE_AA); cv2.line(m, (int(x), int(y)), (int(x), int(y + sy * ln)), 1.0, th, cv2.LINE_AA)
    return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 5) * 0.8)[..., None] * col * a, 0, 1)
def leader(img, p0, p1, a=1.0):
    m = np.zeros((H, W), np.float32); cv2.line(m, (int(p0[0]), int(p0[1])), (int(p1[0]), int(p1[1])), 1.0, 4, cv2.LINE_AA); cv2.circle(m, (int(p0[0]), int(p0[1])), 9, 1.0, -1, cv2.LINE_AA)
    return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 4) * 0.7)[..., None] * GOLDC * a, 0, 1)

# ------------------------------------------------------------------ this scene's cards
def duo_card(x, y, w=830, rh=112):
    """row 10: 低头 dī tóu = duck your head (tick) / 地图 dìtú = a map (cross)."""
    h = 2 * rh + 14
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 248), outline=(230, 180, 70, 255), width=5)
        for i, (han, py, en, ok) in enumerate((('低头', 'dī tóu', '= duck your head', True), ('地图', 'dìtú', '= a map', False))):
            cy = y + 8 + rh * (i + 0.5)
            if i: d.line([(x + 30, cy - rh / 2), (x + w - 30, cy - rh / 2)], fill=(225, 215, 200, 255), width=3)
            d.text((x + 32, cy), han, font=font('heavy', 84), fill=GOLDT if ok else GREY, anchor='lm')
            d.text((x + 226, cy), py, font=font('song', 56), fill=DARK, anchor='lm'); d.text((x + 410, cy + 2), en, font=font('song', 40), fill=MID, anchor='lm')
            if ok: _check(d, x + w - 84, cy - 26, 52)
            else: _cross(d, x + w - 80, cy - 21, 42)
    return rgba_layer(dr)
def ear_card(x, y, w=500, h=190):
    """a word he caught with no glasses: plain WHITE card, a small ear drawn beside the word, never gold."""
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 120))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 255, 255, 252), outline=(70, 70, 76, 255), width=4)
        ex, ey = x + 74, y + h / 2; ink = (45, 45, 50, 255)
        def cur(pts, wd=7):                                                  # a smooth curve through the points
            P_ = np.array(pts, float); out = []
            for i in range(len(P_) - 1):
                p0, p1, p2, p3 = P_[max(i - 1, 0)], P_[i], P_[i + 1], P_[min(i + 2, len(P_) - 1)]
                for u in np.linspace(0, 1, 10): out.append(tuple(0.5 * ((2 * p1) + (p2 - p0) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (3 * p1 - p0 - 3 * p2 + p3) * u ** 3)))
            d.line(out, fill=ink, width=wd, joint='curve')
        cur([(ex - 34, ey - 8), (ex - 30, ey - 42), (ex, ey - 58), (ex + 30, ey - 42), (ex + 33, ey - 8), (ex + 18, ey + 18), (ex + 10, ey + 42), (ex - 10, ey + 56), (ex - 28, ey + 42)])
        cur([(ex - 15, ey - 10), (ex - 11, ey - 30), (ex + 3, ey - 37), (ex + 14, ey - 24), (ex + 12, ey - 6), (ex - 2, ey + 6), (ex - 4, ey + 22)], 6)
        d.text((x + 142, ey), '低头', font=font('heavy', 112), fill=(35, 35, 40, 255), anchor='lm'); _check(d, x + w - 98, ey - 32, 62, w=12)
    return rgba_layer(dr)
def counter(t, x, y, w=560):
    """假装听懂: 6, and under it 真的听懂: 3 → 4 (ticks at TICK17)."""
    h = 226; on = t >= TICK17
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 18, fill=(14, 12, 16, 226), outline=(235, 230, 220, 255), width=3)
        def colon(cx, cy, r): dot(d, cx + 14, cy - 13, r, TXT); dot(d, cx + 14, cy + 15, r, TXT)
        f2 = font('heavy', 42); cy = y + 40; cx = x + 28; g_ = (200, 192, 180, 255)
        d.text((cx, cy), '假装听懂', font=f2, fill=g_, anchor='lm'); cx += d.textlength('假装听懂', font=f2); colon(cx, cy, 5); d.text((cx + 42, cy), '6', font=f2, fill=TXT, anchor='lm')
        d.text((x + 28, y + 80), 'pretended to understand', font=font('song', 26), fill=g_, anchor='lm'); d.line([(x + 24, y + 102), (x + w - 24, y + 102)], fill=(90, 86, 92, 255), width=2)
        f = font('heavy', 64); cy = y + 146; cx = x + 28
        d.text((cx, cy), '真的听懂', font=f, fill=TXT, anchor='lm'); cx += d.textlength('真的听懂', font=f); colon(cx, cy, 7); cx += 48
        d.text((cx, cy), '3', font=f, fill=(190, 180, 165, 255) if on else TXT, anchor='lm'); cx += 54
        if on:
            d.line([(cx, cy), (cx + 52, cy)], fill=TXT, width=7); d.line([(cx + 34, cy - 17), (cx + 54, cy), (cx + 34, cy + 17)], fill=TXT, width=7, joint='curve'); cx += 80
            k = back_out(clamp01((t - TICK17) / 0.2)); d.text((cx + 22, cy), '4', font=font('heavy', int(64 + 26 * k)), fill=(120, 230, 150, 255), anchor='mm')
        d.text((x + 28, y + 200), 'really understood', font=font('song', 26), fill=g_, anchor='lm')
    return rgba_layer(dr)
def bill_card(x, y, w=770, h=230):
    """row 23: ¥6,800 ×2 = ¥13,600."""
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110)); d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 248), outline=(200, 60, 50, 255), width=5)
        d.text((x + 36, y + 76), '¥6,800', font=font('hira', 70), fill=DARK, anchor='lm'); cx = x + 36 + d.textlength('¥6,800', font=font('hira', 70)) + 26
        d.text((cx, y + 76), '×2', font=font('hira', 84), fill=(200, 45, 40, 255), anchor='lm'); d.text((x + 38, y + 170), '=', font=font('hira', 70), fill=DARK, anchor='lm')
        d.text((x + 110, y + 168), '¥13,600', font=font('hira', 100), fill=(200, 45, 40, 255), anchor='lm'); d.text((x + w - 30, y + 82), 'two ring lights', font=font('song', 30), fill=MID, anchor='rm')
    return rgba_layer(dr)
CARD_D = duo_card(56, 110); CARD_E = ear_card(36, 700); CARD_B = bill_card(36, 730)
HUD_N = P(76, 672, 700, [['下一招', ('colon',), '网', ('dot',), '后面', ('dot',), '0.8秒']], 'next move: net, from behind, 0.8 s', sz=54, rh=70)
HUD_J = P(76, 846, 560, [['建议', ('colon',), ('pct', '跳')]], 'advice: JUMP', sz=100, rh=112)

# ------------------------------------------------------------------ shots.  Cameras: (centre x, centre y, zoom) in source px.
def jolt(t, t0, amp, dur=0.35, seed=1): return shake(t, t0, amp, dur, seed)
def bob(t, amp, f=5.33, ax=0.4): return (amp * ax * math.sin(math.pi * f * twos(t)), -amp * abs(math.sin(math.pi * f * twos(t))))     # a footfall every other eighth note at 160
def heavy_blur(img): return cv2.GaussianBlur(img, (0, 0), 28, borderType=cv2.BORDER_REFLECT)
def gold_glint(img, x, y, t, t0, s, d=0.55):
    u = (t - t0) / d
    if not 0 <= u <= 1: return img
    m = np.zeros((H, W), np.float32); star(m, x, y, s * math.sin(math.pi * u), 0.3); img = over(img, np.array([1.0, 0.7, 0.15], np.float32), cv2.GaussianBlur(m, (0, 0), 7) * 0.9)
    return over(img, np.array([1.0, 0.85, 0.35], np.float32), m)
def ease_in(u): u = clamp01(u); return 0.35 * u + 0.65 * u * u
def fl(img, t, a, seed, cx=960, cy=460, inner=(0.92, 0.86)):
    m_, c_ = focus_lines(t, alpha=a, seed=seed, inner=inner, cx=cx, cy=cy); return over(img, c_, m_)
def back_lines(img, M, t, pts, dx, dy, a=0.75, seed=1):
    """tapered speed lines trailing off a figure: each starts AT a measured point on its trailing edge (source px) and runs away along (dx, dy); redrawn on twos."""
    r = np.random.default_rng(seed * 97 + fr(twos(t))); m = np.zeros((H, W), np.float32)
    for x, y in pts:
        for _ in range(3):
            k = r.uniform(0.6, 1.25); ox, oy = r.uniform(-6, 0), r.uniform(-14, 14); x0, y0 = pt(M, x + ox, y + oy); x1, y1 = pt(M, x + ox + dx * k, y + oy + dy * k); w_ = r.uniform(1.5, 3.4)
            cv2.fillConvexPoly(m, np.array([[x0, y0 - w_], [x0, y0 + w_], [x1, y1]], np.int32), 1.0, cv2.LINE_AA)
    return over(img, np.ones(3, np.float32), cv2.GaussianBlur(m, (0, 0), 0.7) * a)
def S_wide(t, t0):                                                            # 1: the whole line of them, one long push onto the front two
    img, M = mv(IM['wide1'], (768, 440, 1.0), (1030, 310, 1.72), ease_in(U('wide', t)), sh=bob(t, 13))
    return back_lines(img, M, t, [(778, 296), (792, 350), (786, 470), (770, 520)], -120, 62, 0.7, 2)
def S_pov2(t, t0):                                                            # 2: smears for steps, one bouncing grey-brown blob with one tiny gold glint, nothing else
    tt = t - t0; u = tt / 1.88; b = bob(t, 40); img, M = view(SET, 740, lerp(800, 770, u), lerp(2.0, 2.5, u), rot=3.0 * math.sin(2 * math.pi * 2.67 * twos(t)), sh=(b[0] * 1.6, b[1]))
    hop = abs(math.sin(math.pi * tt / 0.47)); bx, by = 960 + 110 * math.sin(tt * 4.2) + b[0], 470 - 170 * hop + b[1]
    m = np.zeros((H, W), np.float32); cv2.ellipse(m, (int(bx), int(by)), (170, 116), -18, 0, 360, 1.0, -1); cv2.circle(m, (int(bx + 140), int(by - 84)), 78, 1.0, -1); cv2.ellipse(m, (int(bx - 130), int(by + 104)), (40, 110), 30, 0, 360, 1.0, -1)
    img = heavy_blur(over(img, np.array([0.44, 0.39, 0.33], np.float32), m)); g_ = np.zeros((H, W), np.float32); cv2.circle(g_, (int(bx + 128), int(by - 92)), 7, 1.0, -1, cv2.LINE_AA)
    img = over(img, np.array([1.0, 0.74, 0.2], np.float32), np.clip(cv2.GaussianBlur(g_, (0, 0), 9) * 2.6, 0, 1)); return over(img, np.array([1.0, 0.9, 0.55], np.float32), cv2.GaussianBlur(g_, (0, 0), 2.5))
def S_mpov(t, t0):                                                            # 3: his glasses, working perfectly for somebody else
    img, M = mv(IM['mpov'], (768, 460, 1.0), (735, 470, 1.13), U('mpov', t), sh=bob(t, 11)); img = pov(img, status=False); z = M[0, 0]
    if t > HUD3:                                                             # the ghost: where the net will be, swinging in from behind him
        k = ease_out((t - HUD3) / 0.25); m = np.zeros((H, W), np.float32); u = ((twos(t) - HUD3) / 0.8) % 1.0
        for i in range(4):
            v = u * (i / 3); a_ = (0.35 + 0.65 * (i / 3)) if i else 0.9; x, y = pt(M, 209 + 210 * v, 406 - 250 * v + 180 * v * v); g_ = np.zeros((H, W), np.float32)
            cv2.ellipse(g_, (int(x), int(y)), (int(150 * z), int(122 * z)), -3 + 20 * v, 0, 360, 1.0, 6 if i in (0, 3) else 3, cv2.LINE_AA); m = np.maximum(m, g_ * a_)
        img = np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 7) * 0.9)[..., None] * GOLDC * k, 0, 1)
    img = card_in(img, HUD_N, t, HUD3, (426, 742)); img = card_in(img, HUD_J, t, ADV3, (356, 928)); return img
def S_net_miss(t, t0): return fl(mv(IM['net_miss'], (720, 390, 1.24), (840, 420, 1.05), ease_out((t - t0) / 1.1), sh=jolt(t, t0 + 0.04, 34, 0.45, 3))[0], t, 0.35, 4, 1050, 330)      # 4
def S_net_logan(t, t0): return mv(IM['net_logan'], (768, 430, 1.04), (775, 370, 1.32), U('net_logan', t), sh=jolt(t, t0, 34, 0.5, 5))[0]
def S_sorry(t, t0):                                                           # 5: the polite half, then a jump cut in on 不是！
    c = L['05'] + wt('05', '不是') - 0.04
    if t < c: return mv(lids('sorry', t, '05'), (820, 430, 1.04), (850, 390, 1.2), U('sorry', t, t0, c), sh=bob(t, 5))[0]
    return mv(lids('sorry', t, '05'), (870, 290, 1.7), (875, 270, 1.95), U('sorry', t, c), sh=jolt(t, c, 24, 0.6, 6))[0]
def S_gpov(t, t0): return heavy_blur(view(IM['sorry'], 880, lerp(432, 375, U('gpov', t)), lerp(1.0, 1.2, U('gpov', t)), sh=(bob(t, 20, 2.667)[0], -bob(t, 20, 2.667)[1]))[0])                                                            # 6
def S_give(t, t0): return mv(lids('give', t, '06'), (680, 460, 1.06), (740, 400, 1.3), U('give', t), sh=jolt(t, t0, 18, 0.35, 7))[0]
def S_left(t, t0): return rec_pill(mv(IM['left'], (800, 480, 1.0), (880, 420, 1.24), U('left', t), sh=bob(t, 6))[0], t, live=True)
def S_flight(t, t0): return mv(IM['flight_bun'], (680, 540, 1.0), (880, 400, 1.48), U('flight', t), sh=bob(t, 16))[0]                                                                 # 7
def S_beam_low(t, t0): return mv(IM['beam_low'], (740, 540, 1.0), (740, 320, 1.5), ease_in((t - t0) / 1.12), sh=bob(t, 18))[0]                                                      # 8
def S_turn(t, t0): return mv(lids('turn', t, '09'), (745, 480, 1.0), (735, 340, 1.4), ease_in((t - t0) / 1.88), sh=bob(t, 16))[0]                                                   # 9
def dong(img, t, t0, x, y, rot, sz=300):
    k = back_out(clamp01((t - t0 + 0.02) / 0.12)); return fx_text(img, '咚', x, y, int(sz * (0.6 + 0.4 * k)), a=1, col=(255, 235, 120, 255), edge=(120, 20, 10, 255), rot=rot)
def S_bonk(t, t0):                                                            # 10: the white frame
    f = int(round((t - t0) * FPS)); img, M = view(IM['bonk'], 760, 430, 1.1 - 0.02 * min(f, 4), sh=jolt(t, t0, 40, 0.38, 8))
    if f < 2: return invert_impact(img)
    img = img * 0.55 + 0.45; hx, hy = pt(M, 596, 190); return dong(fl(img, t, 0.8, 11, hx, hy, (0.72, 0.8)), t, t0 + 2 / FPS, 1530, 330, 8)
def S_on_back(t, t0):                                                         # lands hard, then the camera goes on pushing at the lump
    img, M = mv(IM['logan_on_back'], (768, 560, 1.0), (640, 640, 1.2), U('on_back', t), sh=(jolt(t, t0, 20, 0.5, 9)[0], jolt(t, t0, 48, 0.5, 9)[1])); return card_in(img, CARD_D, t, CARD10, (470, 230))
def S_bai(t, t0): return mv(IM['bai_back'], (768, 500, 1.0), (775, 400, 1.24), U('bai_back', t))[0]
def S_tielan(t, t0): return mv(IM['tielan'], (760, 512, 1.0), (650, 420, 1.2), ease_out((t - t0) / 1.88), sh=jolt(t, t0 + 0.02, 16, 0.3, 10))[0]                                     # 11
def S_sway(t, t0):                                                            # 12
    tt = t - t0; return view(IM['sway'], 757, lerp(470, 390, U('sway', t)), lerp(1.14, 1.34, U('sway', t)), rot=2.4 * math.sin(tt * 5.2), sh=(26 * math.sin(tt * 5.2), 0))[0]
def S_ppov(t, t0):
    u = ease_in((t - t0) / 0.75); b = bob(t, 34); return heavy_blur(view(IM['shou_beam'], lerp(515, 505, u), lerp(470, 408, u), lerp(1.8, 3.4, u), sh=(b[0], -b[1]))[0])
def S_sprawl(t, t0):                                                          # 13: the owner's drawing.  Hit, settle, then one push in on the hold.
    tt = t - t0; f = int(round(tt * FPS)); hit_ = (jolt(t, t0, 12, 0.5, 11)[0], jolt(t, t0, 46, 0.5, 11)[1])
    if tt < 0.6: img, M = mv(IM['sprawl'], (740, 480, 1.2), (760, 500, 1.0), ease_out(tt / 0.6), sh=hit_)
    else: img, M = mv(IM['sprawl'], (760, 500, 1.0), (640, 460, 1.42), (tt - 0.6) / 2.02)
    if f < 2: return invert_impact(img)
    if tt < 0.55: hx, hy = pt(M, 560, 560); img = fl(img, t, 0.75 * (1 - tt / 0.55), 12, hx, hy, (0.72, 0.62))
    return img
def S_oh(t, t0): return mv(lids('oh', t, '14'), (740, 440, 1.0), (640, 342, 1.32), U('oh', t))[0]                                                                                     # 14: one push; the chin stays above the caption
def S_pat(t, t0): return rec_pill(mv(lids('pat', t, '15'), (712, 452, 1.05), (680, 432, 1.15), U('pat', t), sh=(0, 8 * max(0, math.sin(2 * math.pi * 2.667 * twos(t)))))[0], t, live=True)   # 15
def S_finger(t, t0):                                                          # 16: him, then 瘦哥 writing the number down, then him
    a, b = L['16'] + wt('16', '七十八') + 0.5, L['16'] + wt('16', '没', 1) - 0.06
    if t < a: return mv(lids('finger', t, '16'), (700, 645, 1.15), (690, 668, 1.24), U('finger', t, t0, a))[0]
    if t < b: return mv(IM['finger'], (1180, 260, 1.9), (1190, 280, 2.12), U('finger', t, a, b))[0]
    return mv(lids('finger', t, '16'), (690, 715, 1.40), (685, 728, 1.48), U('finger', t, b))[0]
def cob_img(S=3):
    """an eaten corn cob: a pale brown core with rows of empty sockets and a stub of stalk (drawn once, rigid)."""
    w, h = 190 * S, 80 * S; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); ink = (70, 44, 26, 255)
    o_ = [(30 * S, 16 * S), (110 * S, 10 * S), (166 * S, 22 * S), (184 * S, 40 * S), (166 * S, 58 * S), (110 * S, 70 * S), (30 * S, 64 * S), (24 * S, 40 * S)]
    d.rounded_rectangle([4 * S, 30 * S, 40 * S, 50 * S], 6 * S, fill=(150, 160, 92, 255), outline=ink, width=3 * S); d.polygon(o_, fill=(214, 176, 118, 255)); d.line(o_ + [o_[0]], fill=ink, width=3 * S, joint='curve')
    for j, yy in enumerate((22, 34, 46, 58)):
        for i in range(10):
            x = 42 + i * 13 + (j % 2) * 6; r_ = 4.6
            if x > 168 - abs(yy - 40) * 0.7: continue
            c = (246, 206, 84, 255) if (i, j) in ((2, 1), (7, 2), (8, 0)) else (166, 122, 74, 255); d.ellipse([(x - r_) * S, (yy - r_) * S, (x + r_) * S, (yy + r_) * S], fill=c, outline=(120, 82, 46, 255), width=S)
    a = np.array(im.resize((190, 80), Image.LANCZOS)).astype(np.float32) / 255; return a[..., :3], a[..., 3:4]
COB = cob_img()
def S_cob(t, t0):
    img, M = view(IM['pat'], 660, 205, lerp(2.12, 2.3, U('cob', t)), sh=jolt(t, COBHIT, 14, 0.25, 13)); hx, hy = pt(M, 652, 60); tt = twos(t) - COBHIT
    if tt <= 0: u = clamp01((twos(t) - t0) / (COBHIT - t0)); x, y, r = hx - 40 * (1 - u), lerp(-90, hy - 34, u ** 1.4), 40 + 160 * u
    else: x, y, r = hx + 820 * tt, hy - 34 - 520 * tt + 1500 * tt * tt, 200 + 700 * tt
    img = paste(img, COB[0], COB[1], x, y, 1.15, -r)
    return img
def S_roof(t, t0): return mv(IM['roof'], (768, 520, 1.0), (770, 280, 1.7), ease_out((t - t0) / 1.5))[0]
def S_run17(t, t0): return fl(mv(IM['run17'], (760, 490, 1.0), (755, 380, 1.34), ease_in((t - t0) / 0.75), sh=bob(t, 18))[0], t, 0.35, 15, 940, 420)                                      # 17
def S_duck(t, t0):                                                            # through and under: the camera backs off with him, then goes on pushing in
    u = (t - t0) / 0.5; tt = t - t0
    img, M = mv(IM['duck'], (760, 420, 1.16), (768, 480, 1.0), ease_out(u), sh=bob(t, 14)) if u < 1 else mv(IM['duck'], (768, 480, 1.0), (768, 420, 1.27), (tt - 0.5) / 2.5, sh=bob(t, 9))
    img = card_in(img, CARD_E, t, CARD17, (286, 795)); return card_in(img, counter(t, 1330, 690), t, COUNT17, (1610, 803))
def S_bonk2(t, t0):                                                           # 18
    f = int(round((t - t0) * FPS)); img, M = view(IM['shou_beam'], 1010, 330, 1.75 - 0.03 * min(f, 4), sh=jolt(t, t0, 40, 0.38, 16))
    if f < 2: return invert_impact(img)
    hx, hy = pt(M, 1112, 205); return dong(fl(img * 0.55 + 0.45, t, 0.8, 17, hx, hy, (0.72, 0.8)), t, t0 + 2 / FPS, 420, 700, -8)
def S_shou_beam(t, t0): return mv(IM['shou_beam'], (900, 350, 1.27), (700, 440, 1.04), ease_out((t - t0) / 1.88), sh=bob(t, 13))[0]
def S_show(t, t0):                                                            # 19: him, his light, the monkey going over; then close
    c = L['19'] + wt('19', '我') - 0.05
    if t < c: return mv(lids('luye_show', t, '19'), (768, 470, 1.0), (770, 430, 1.16), U('show', t, t0, c))[0]
    return mv(lids('luye_show', t, '19'), (520, 330, 1.9), (530, 310, 2.16), U('show', t, c))[0]
RX, RY, RR = 922, 380, 66
def S_ring_pov(t, t0):                                                        # 20: blur, and one clean white ring at the ring light's real place
    b = bob(t, 22); img, M = view(IM['luye_show'], 900, lerp(430, 410, U('ring_pov', t)), lerp(1.15, 1.9, ease_in((t - t0) / 1.12)), sh=(b[0], b[1])); img = heavy_blur(img * 0.9); x, y = pt(M, RX, RY); r = RR * M[0, 0]
    m = np.zeros((H, W), np.float32); cv2.circle(m, (int(x), int(y)), int(r), 1.0, int(r * 0.2), cv2.LINE_AA); img = np.clip(img + (cv2.GaussianBlur(m, (0, 0), 26) * 0.9 + cv2.GaussianBlur(m, (0, 0), 70) * 0.8)[..., None] * np.array([1.0, 0.98, 0.92], np.float32), 0, 1)
    return over(img, np.array([1.0, 1.0, 0.98], np.float32), cv2.GaussianBlur(m, (0, 0), 1.2))
def S_leap(t, t0): return fl(mv(IM['leap'], (740, 385, 1.24), (880, 400, 1.08), ease_out((t - t0) / 1.12))[0], t, 0.4, 18, 1150, 330)                                                        # 21
def S_landed(t, t0):
    img, M = mv(IM['landed'], (720, 470, 1.0), (880, 400, 1.32), U('landed', t), sh=bob(t, 16)); x, y = pt(M, 1165, 165); return gold_glint(img, x, y, t, t0 + 0.12, 44, 0.8)
def S_luye_face(t, t0): return mv(lids('luye_face', t, '22'), (770, 440, 1.04), (765, 390, 1.34), U('luye_face', t))[0]                                                                      # 22
def S_arrive(t, t0): return fl(mv(IM['arrive'], (640, 420, 1.3), (860, 400, 1.12), ease_out((t - t0) / 0.75), sh=bob(t, 14))[0], t, 0.6, 19, 900, 420)                                      # 23
def S_down(t, t0):
    tt = t - t0; img, M = mv(IM['down'], (820, 440, 1.18), (768, 500, 1.0), ease_out(tt / 0.7), sh=jolt(t, t0, 44, 0.55, 20)) if tt < 0.7 else mv(IM['down'], (768, 500, 1.0), (800, 500, 1.14), (tt - 0.7) / 2.3)
    if int(round(tt * FPS)) < 2: return invert_impact(img)
    return card_in(img, CARD_B, t, CARD23, (421, 845))
def S_scream(t, t0):                                                          # 24: one jump cut in per phrase
    j = jolt(t, L['24'], 20, 3.6, 21); a, b = L['24'] + wt('24', '两个') - 0.04, L['24'] + wt('24', '一万') - 0.04
    if t < a: return mv(IM['scream'], (720, 480, 1.0), (720, 460, 1.1), U('scream', t, t0, a), sh=j)[0]
    if t < b: return mv(IM['scream'], (725, 345, 1.28), (725, 320, 1.38), U('scream', t, a, b), sh=j)[0]
    return mv(IM['scream'], (735, 280, 1.58), (735, 258, 1.72), U('scream', t, b), sh=j)[0]
def S_station(t, t0): return mv(IM['station'], (768, 480, 1.0), (880, 380, 1.42), U('station', t), sh=bob(t, 9))[0]                                                                             # 25
def S_dive(t, t0):
    img, M = mv(IM['dive'], (700, 480, 1.06), (880, 440, 1.3), U('dive', t)); m_, c_ = speed_lines_h(t, n=26, alpha=0.32, seed=7); return over(img, c_, m_)
def S_shut(t, t0): return view(IM['shut'], 880, 440, 1.3, sh=jolt(t, t0, 26, 0.55, 22))[0]                                                                                                     # the same camera, the doors shut, nobody

FN = {'wide': S_wide, 'pov2': S_pov2, 'mpov': S_mpov, 'net_miss': S_net_miss, 'net_logan': S_net_logan, 'sorry': S_sorry, 'gpov': S_gpov, 'give': S_give, 'left': S_left, 'flight': S_flight, 'beam_low': S_beam_low,
      'turn': S_turn, 'bonk': S_bonk, 'on_back': S_on_back, 'bai_back': S_bai, 'tielan': S_tielan, 'sway': S_sway, 'ppov': S_ppov, 'sprawl': S_sprawl, 'oh': S_oh, 'pat': S_pat, 'finger': S_finger, 'cob': S_cob,
      'roof': S_roof, 'run17': S_run17, 'duck': S_duck, 'bonk2': S_bonk2, 'shou_beam': S_shou_beam, 'show': S_show, 'ring_pov': S_ring_pov, 'leap': S_leap, 'landed': S_landed, 'luye_face': S_luye_face,
      'arrive': S_arrive, 'down': S_down, 'scream': S_scream, 'station': S_station, 'dive': S_dive, 'shut': S_shut}

def frame(t):
    name, t0 = shot_at(t); img = FN[name](t, t0)
    if name in ('pov2', 'gpov', 'ppov', 'ring_pov'): return np.clip(img, 0, 1)   # bare: no vignette or finish pass over his view
    return finish(img)                                                       # hard cut in, hard cut out

if __name__ == '__main__':
    out = sys.argv[1]
    if '--preview' in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index('--preview') + 1].split(',')]
        for i, t in enumerate(ts):
            Image.fromarray((np.clip(frame(t), 0, 1) * 255).astype(np.uint8)).save(f'{out}_{i:02d}_{t:.2f}.jpg', quality=88)
        sys.exit()
    nf = int(round(T_END * FPS))
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-tune', 'animation', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out],
                         stdin=subprocess.PIPE)
    for i in range(nf):
        t = i / FPS
        p.stdin.write((np.clip(frame(t), 0, 1) * 255 + 0.5).astype(np.uint8).tobytes())
        if i % 240 == 0: print('frame', i, '/', nf, shot_at(t)[0], flush=True)
    p.stdin.close(); p.wait()
    print('wrote', out)
