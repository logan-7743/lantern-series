# Ep07 scene 4 renderer (听得懂, script rows 1-20).  Camera / card / HUD helpers copied from ep06/scene3/scripts/render.py; clock, wall screen and blood from ep07/ref/scripts/ui7.py.
# Held drawings + camera moves, hard cuts, mouth flaps on twos, impact frames, code HUD.  The gold ghosts are the line art of a second drawing of the same view.
# Logan's own view (row 2) is a bare blur: no HUD, no status corner.  Every HUD shot is 丝雨's view.   usage: render.py OUT_clean.mp4 [--preview t1,t2,...] [--bili]
import sys, os, math, subprocess, json
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from fx import *     # noqa
from lib3 import *   # noqa
from lib3 import _bin_alpha
sys.path.insert(0, E + 'ref/scripts')
import ui7
BILI = '--bili' in sys.argv      # the milder version: no blood, a plain impact star instead of the rib

def rd(p): return np.array(Image.open(p).convert('RGB')).astype(np.float32) / 255
def patch_on(img, k):
    if not os.path.exists(G + f'layers/{k}.png'): return img
    p = np.array(Image.open(G + f'layers/{k}.png')).astype(np.float32) / 255
    x, y = map(int, open(G + f'layers/{k}.txt').read().split())
    out = img.copy(); reg = out[y:y + p.shape[0], x:x + p.shape[1]]; a = p[..., 3:4]
    out[y:y + p.shape[0], x:x + p.shape[1]] = reg * (1 - a) + p[..., :3] * a
    return out

ALT = {'hit_c': 'hit_c_m', 'feet': 'feet2', 'pov_a': 'pov_m', 'hit_b': 'hit_b2', 'check': 'check_m', 'cross': 'cross2', 'chamber': 'chamber2', 'rib': 'rib_m', 'parry': 'parry2', 'hit_a': 'hit_a2', 'hands_up': 'hands_up2', 'bai': 'bai_w', 'si_shout': 'si_shout_m', 'pov_down': 'pov_down_m'}
KEYS = ['wide', 'feet', 'pov_a', 'gh_low', 'gh_high', 'jab_in', 'jab_hit', 'jab_two', 'si_canvas', 'check', 'thumb', 'ly_glove', 'feint', 'parry', 'cross', 'bleed', 'si_shout', 'bai', 'hit_a', 'hit_b', 'hit_c',
        'ly_read', 'hands_up', 'chamber', 'rib', 'air', 'knee', 'pov_down', 'towel', 'knee_face', 'stand']
def kfile(k):
    for n in (f'layers/key_{k}', ALT.get(k, k), k):
        if os.path.exists(G + n + '.png'): return G + n + '.png'
    return None
IM = {}
for k in KEYS:
    p = kfile(k)
    if p is None: print('MISSING', k); IM[k] = rd(G + 'wide.png') * 0.6 + 0.2; continue
    IM[k] = rd(p)
PATCH = ['si_canvas', 'thumb', 'ly_glove', 'si_shout', 'bai', 'towel', 'knee_face']
for k in PATCH: IM[k + '_o'] = patch_on(IM[k], k + '_open')
# blood: his LEFT nostril, measured on 6x crops (source px): (x, y), length, lean, width
BLOOD = json.load(open(S3 + 'scripts/blood.json')) if os.path.exists(S3 + 'scripts/blood.json') else {}
for k, (xy, ln, lean, wd) in BLOOD.items(): IM[k] = ui7.blood(IM[k], tuple(xy), ln, lean, wd, on=not BILI)
if 'knee_face' in BLOOD: xy, ln, lean, wd = BLOOD['knee_face']; IM['knee_face_o'] = ui7.blood(IM['knee_face_o'], tuple(xy), ln * .7, lean, wd, on=not BILI)
SET = rd(E + 'ref/set_ring.png')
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
    """status corner, bottom left, above the caption band: 钱够：0天 · 签证：41天  (geometry of ep05: x=64, y=742, height 76)."""
    segs = ['钱够', 'colon', '0', '天', 'dot', '签证', 'colon', '41', '天']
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
def _rec(on):
    def dr(im, d):
        d.rounded_rectangle([56, 48, 272, 132], 42, fill=(10, 10, 12, 150)); r = 18
        if on: d.ellipse([102 - r, 90 - r, 102 + r, 90 + r], fill=(235, 45, 40, 255))
        d.text((134, 90), 'REC', font=font('heavy', 48), fill=(255, 255, 255, 255), anchor='lm')
    return rgba_layer(dr)
RECS = (_rec(False), _rec(True))
def rec(img, t): return comp(img, RECS[1 if (t % 1.0) < 0.62 else 0])          # her phone on the apron: neutral shots only
def brackets(img, x0, y0, x1, y1, a=1.0, ln=46, col=GOLDC, th=5):
    m = np.zeros((H, W), np.float32)
    for (x, y, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        cv2.line(m, (int(x), int(y)), (int(x + sx * ln), int(y)), 1.0, th, cv2.LINE_AA); cv2.line(m, (int(x), int(y)), (int(x), int(y + sy * ln)), 1.0, th, cv2.LINE_AA)
    return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 5) * 0.8)[..., None] * col * a, 0, 1)
def leader(img, p0, p1, a=1.0):
    m = np.zeros((H, W), np.float32); cv2.line(m, (int(p0[0]), int(p0[1])), (int(p1[0]), int(p1[1])), 1.0, 4, cv2.LINE_AA); cv2.circle(m, (int(p0[0]), int(p0[1])), 9, 1.0, -1, cv2.LINE_AA)
    return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 4) * 0.7)[..., None] * GOLDC * a, 0, 1)


# ------------------------------------------------------------------ this scene's graphics
CARD_T = word_card(990, 635, 880, '扔毛巾', 'rēng máojīn', '= to throw in the towel', hsz=96)
HUD_LOW = P(960, 560, 860, [['下一招', ('colon',), '低扫腿', ('dot',), ('pct', '0.5秒')]], sz=62, rh=84)
HUD_BRK = P(1130, 540, 600, [['他在听', ('c', '你', (255, 110, 85))], ['预测', ('colon',), ('c', '？？', (255, 110, 85))]], "he's listening to YOU", sz=62, rh=80)
HUD_HIGH = P(1080, 560, 640, [['下一招', ('colon',), ('pct', '高扫腿')]], sz=66, rh=88)
HUD_RIB = P(1090, 150, 780, [[('c', '右边', (255, 110, 85)), ('dot',), '肋骨 ×1', ('dot',), ('c', '裂了', (255, 110, 85))]], 'right side · 1 rib · cracked', col=(255, 110, 85), sz=62, rh=84)
def counter(t, x, y, w=620):
    """假装听懂: 7, and under it 真的听懂: 5 -> 6 (ticks at TICK6).  A show graphic on a neutral shot."""
    h = 250; on = t >= TICK6
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 18, fill=(14, 12, 16, 226), outline=(235, 230, 220, 255), width=3)
        def colon(cx, cy, r): dot(d, cx + 14, cy - 13, r, TXT); dot(d, cx + 14, cy + 15, r, TXT)
        f2 = font('heavy', 46); cy = y + 44; cx = x + 28; g_ = (200, 192, 180, 255)
        d.text((cx, cy), '假装听懂', font=f2, fill=g_, anchor='lm'); cx += d.textlength('假装听懂', font=f2); colon(cx, cy, 5); d.text((cx + 42, cy), '7', font=f2, fill=TXT, anchor='lm')
        d.text((x + 28, y + 88), 'pretended to understand', font=font('song', 30), fill=g_, anchor='lm'); d.line([(x + 24, y + 114), (x + w - 24, y + 114)], fill=(90, 86, 92, 255), width=2)
        f = font('heavy', 70); cy = y + 162; cx = x + 28
        d.text((cx, cy), '真的听懂', font=f, fill=TXT, anchor='lm'); cx += d.textlength('真的听懂', font=f); colon(cx, cy, 7); cx += 48
        d.text((cx, cy), '5', font=f, fill=(190, 180, 165, 255) if on else TXT, anchor='lm'); cx += 58
        if on:
            d.line([(cx, cy), (cx + 56, cy)], fill=TXT, width=7); d.line([(cx + 38, cy - 17), (cx + 58, cy), (cx + 38, cy + 17)], fill=TXT, width=7, joint='curve'); cx += 86
            k = back_out(clamp01((t - TICK6) / 0.2)); d.text((cx + 22, cy), '6', font=font('heavy', int(70 + 28 * k)), fill=(120, 230, 150, 255), anchor='mm')
        d.text((x + 28, y + 222), 'really understood', font=font('song', 30), fill=g_, anchor='lm')
    return rgba_layer(dr)
def ghost_art(k):
    """the gold prediction: the line art and a faint fill of 陆野 in the second drawing, only where the two drawings differ."""
    a, b = IM['pov_a'], IM[k]; d = cv2.GaussianBlur(np.abs(a - b).max(2), (0, 0), 3) > 0.07; d[:, 760:] = False
    m = cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n < 2: return np.zeros(a.shape[:2], np.float32)
    m = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
    g = (cv2.cvtColor(b, cv2.COLOR_RGB2GRAY) * 255).astype(np.uint8)
    fig = ((b.max(2) > 0.36) | (cv2.GaussianBlur(cv2.Laplacian(g, cv2.CV_32F), (0, 0), 1) > 40)).astype(np.uint8) * m; fig = cv2.morphologyEx(fig, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    hs = b.max(2) - b.min(2); fig[590:][(hs[590:] < .10)] = 0; fig = cv2.morphologyEx(fig, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))      # no canvas, no floor shadow
    e = cv2.Canny(g, 50, 130).astype(np.float32) / 255 * cv2.dilate(fig, np.ones((7, 7), np.uint8)); e = cv2.dilate(e, np.ones((2, 2), np.uint8))
    o = np.clip(e + 0.13 * cv2.GaussianBlur(fig.astype(np.float32), (0, 0), 1), 0, 1)
    if k == 'gh_low':                                                         # drawn at waist height: the leg's line art is turned down at the hip, so the prediction shows a LOW kick
        lm = np.zeros(o.shape, np.float32); cv2.fillPoly(lm, [np.array([(140, 310), (300, 330), (505, 392), (520, 440), (500, 520), (440, 505), (300, 480), (140, 440)], np.int32)], 1.0)
        R = cv2.getRotationMatrix2D((500, 440), 45, 1.0); o = np.maximum(o * (1 - lm), cv2.warpAffine(o * lm, R, (o.shape[1], o.shape[0]), flags=cv2.INTER_LINEAR))
    return o
GH = {k: ghost_art(k) for k in ('gh_low', 'gh_high')}
def ghost_on(img, M, k, a=1.0, t=0.0, broken=0.0, seed=3):
    g = cv2.warpAffine(GH[k], M, (W, H), flags=cv2.INTER_LINEAR)
    if broken > 0:                                                            # it comes apart in slices
        r = np.random.default_rng(seed * 101 + fr(twos(t))); o = np.zeros_like(g); y = 0
        while y < H:
            h_ = int(r.integers(14, 60)); dx = int(r.normal(0, 170 * broken))
            if r.uniform() > broken * 0.55: o[y:y + h_] = np.roll(g[y:y + h_], dx, 1)
            y += h_
        g = o
    fl_ = 0.88 + 0.12 * math.sin(twos(t) * 40)
    sh = np.clip(cv2.GaussianBlur((g > .05).astype(np.float32), (0, 0), 12), 0, 1); img = img * (1 - 0.62 * sh[..., None] * a)
    img = np.clip(img + (cv2.GaussianBlur(g, (0, 0), 8) * 0.45)[..., None] * GOLDC * a, 0, 1); return over(img, np.array([1.0, 0.80, 0.28], np.float32), np.clip(g * 1.15, 0, 1) * a * fl_)

def wall_frame(content, cam0, cam1, u, sh=(0, 0)):
    """the giant screen as its own shot: the content is drawn at 1600 px and sits on the empty ring set, ropes in front."""
    src = ui7.wall_on(SET2, content, QUAD2); return mv(src, cam0, cam1, u, sh=sh)[0]
SET2 = cv2.resize(SET, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC).clip(0, 1); QUAD2 = tuple((x * 2, y * 2) for x, y in ui7.RING_QUAD)
def ctxt(t): return ui7.clock_text(clock(t))
# ------------------------------------------------------------------ camera feel: a hand-held camera that never rests, and jolts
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
# ------------------------------------------------------------------ shots.  Cameras: (centre x, centre y, zoom) in source px.
def S_wide(t, t0):                                                            # 1: low, long; the clock already running behind them
    src = wall_glow('wide', t, '210万', WQUAD, WPERSON, clock=ctxt(t))
    return rec(mv(src, (768, 512, 1.0), (775, 520, 1.16), ease_in(U('wide', t)), sh=plus(beat(t, 12), hand(t, 5)))[0], t)
WQUAD = ((452, 120), (1052, 120), (1052, 502), (452, 502))
def wall_glow(k, t, viewers, quad, person, numeral=None, clock=None, a=0.9):
    """the giant screen behind people: only its lit letters are added to the dark painted screen, so there is no box edge; figures (person mask) stay in front."""
    c = np.array(ui7.wall_content(viewers, numeral=numeral)); im = Image.fromarray((c[..., :3] * 255).astype(np.uint8))
    if clock: ImageDraw.Draw(im).text((800, 420), clock, font=ui7.F(400), fill=(150, 230, 200), anchor='mm')
    c = np.array(im).astype(np.float32) / 255; h, w = IM[k].shape[:2]; M = cv2.getPerspectiveTransform(np.float32([[0, 0], [1600, 0], [1600, 1018], [0, 1018]]), np.float32(quad)); c = cv2.warpPerspective(c, M, (w, h), flags=cv2.INTER_AREA)
    al = np.clip((c.max(2) - .2) / .35, 0, 1) * (1 - cv2.GaussianBlur(person.astype(np.float32), (0, 0), .8)) * a; return over(np.clip(IM[k] + (cv2.GaussianBlur(al, (0, 0), 14) * .10)[..., None], 0, 1), c, al)
def _person(k, thr=0.30):
    """everything that is not the flat dark screen (figures, floor), for writing on the wall behind people."""
    a = IM[k]; g = cv2.GaussianBlur(a, (0, 0), 2); bgc = np.median(a[60:300, 600:900].reshape(-1, 3), 0); d = np.abs(g - bgc).max(2) > 0.10; return cv2.dilate(d.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
WPERSON = _person('wide')
def S_feet(t, t0): return rec(mv(IM['feet'], (700, 560, 1.0), (850, 600, 1.3), U('feet', t), sh=plus(beat(t, 18), hand(t, 7)))[0], t)
def S_feet2(t, t0): return rec(mv(IM['feet'], (1130, 640, 1.9), (1060, 640, 2.15), U('feet2', t), sh=plus(beat(t, 20), hand(t, 9)))[0], t)
def S_smear(t, t0):                                                           # 2: a silver smear doubles in size
    u = U('smear', t); x, y = SMEAR; z = 1.25 * 2 ** (1.35 * u ** 1.5); b = hand(t, 22)
    img, M = view(IM['pov_a'], lerp(x + 60, x, u), lerp(y + 30, y - 30, u), z * 1.7, rot=3 * math.sin(t * 4.3), sh=b); return heavy_blur(img)
SMEAR = (491, 330)
def S_jab_in(t, t0): u = U('jab_in', t); return rec(fl(mv(IM['jab_in'], (768, 430, 1.05), (560, 340, 1.55), u * u, sh=hand(t, 7))[0], t, 0.25 + 0.5 * u, 3, 560, 330, (0.7, 0.7)), t)      # 3
def S_jab_hit(t, t0): return rec(hit_shot('jab_hit', t, t0, (500, 330, 1.45), (560, 380, 1.22), (330, 180), 215, amp=46, seed=4), t)
def S_jab_two(t, t0): return rec(hit_shot('jab_two', t, t0, (700, 440, 1.32), (640, 400, 1.12), P_JAB2, 210, amp=60, seed=5, d=1.1, s=300), t)
P_JAB2 = (664, 320)
def S_pov_low(t, t0):                                                         # 4: her view.  The gold leg moves before his does
    img, M = mv(IM['pov_a'], (740, 440, 1.03), (730, 455, 1.12), U('pov_low', t), sh=hand(t, 7)); k = clamp01((t - t0 - .08) / .12)
    img = ghost_on(img, M, 'gh_low', k, t); return card_in(pov(img), HUD_LOW, t, t0 + 0.12, (1390, 620))
def S_si_canvas(t, t0): return rec(mv(lids('si_canvas', t, '04'), (768, 520, 1.12), (775, 440, 1.32), U('si_canvas', t), sh=plus(jolt(t, t0, 22, .4, 6), hand(t, 6)))[0], t)
def S_check(t, t0):                                                           # 5: bone on bone, then up the kicker's body to his teeth
    tt_ = t - t0
    if tt_ < 0.85: return rec(hit_shot('check', t, t0, (P_CHK[0] - 30, P_CHK[1] - 60, 1.75), (P_CHK[0] - 60, P_CHK[1] - 110, 1.35), P_CHK, 200, amp=54, seed=7, d=.85, s=300, sweat=False), t)
    u = (tt_ - .85) / max(.1, shot_end('check') - t0 - .85); return rec(mv(IM['check'], (P_CHK[0] - 60, P_CHK[1] - 110, 1.35), (P_TEETH[0] + 150, P_TEETH[1] + 60, 2.0), ease_io(u), sh=hand(t, 6))[0], t)
P_CHK = (868, 534); P_TEETH = (504, 302)
def S_thumb(t, t0):                                                           # 6
    img, M = mv(lids('thumb', t, '06'), (768, 480, 1.0), (790, 450, 1.14), U('thumb', t), sh=hand(t, 5)); img = card_in(rec(img, t), counter(t, *CNT), t, t0 + 0.3, (CNT[0] + 310, CNT[1] + 125)); return img
CNT = (1220, 560)
def S_ly_glove(t, t0): return rec(mv(lids('ly_glove', t, '07'), (768, 470, 1.04), (740, 430, 1.3), U('ly_glove', t), sh=hand(t, 5))[0], t)                       # 7
def S_feint(t, t0): return rec(mv(IM['feint'], (768, 460, 1.02), (700, 420, 1.2), U('feint', t), sh=plus(jolt(t, t0 + .02, 16, .25, 8), hand(t, 6)))[0], t)       # 8
def S_parry(t, t0): u = U('parry', t); return rec(fl(mv(IM['parry'], (820, 440, 1.04), (600, 360, 1.5), ease_in(u), sh=hand(t, 8))[0], t, .15 + .6 * u, 9, 620, 340, (0.7, 0.7)), t)
def S_cross(t, t0): return rec(hit_shot('cross', t, t0, (560, 340, 1.5), (640, 400, 1.18), P_CRS, 215, amp=70, seed=10, d=.75, s=340), t)
P_CRS = (340, 210)
def S_bleed(t, t0): return rec(mv(IM['bleed'], (768, 450, 1.04), (768, 430, 1.3), U('bleed', t), sh=plus(jolt(t, t0, 20, .3, 11), hand(t, 7)))[0], t)
def S_pov_break(t, t0):                                                       # 9: the prediction starts one way, breaks up, starts the other
    img, M = mv(IM['pov_a'], (720, 440, 1.08), (700, 455, 1.18), U('pov_break', t), sh=hand(t, 9))
    if t < BREAK1: img = ghost_on(img, M, 'gh_low', clamp01((t - t0) / .1), t, broken=max(0, 1 - (BREAK1 - t) / .22) * .8)
    elif t < BREAK1 + .16: img = ghost_on(img, M, 'gh_low', .8, t, broken=1.0)
    else: v = (t - BREAK1 - .16) / .3; img = ghost_on(img, M, 'gh_high', .9, t, broken=.25 + .75 * clamp01(v * v))
    return card_in(pov(img), HUD_BRK, t, t0 + 0.08, (1430, 650))
def S_si_shout(t, t0): return rec(mv(lids('si_shout', t, '09'), (768, 480, 1.05), (768, 440, 1.3), U('si_shout', t), sh=plus(jolt(t, t0, 26, .4, 12), hand(t, 9)))[0], t)
def S_bai(t, t0): return rec(mv(lids('bai', t, '10'), (740, 480, 1.0), (840, 440, 1.2), U('bai', t), sh=hand(t, 4))[0], t)                                       # 10
def S_wall_c(t, t0):                                                          # 11
    n = sum(t >= c for c in CMT); c = ui7.wall_content('260万', ['耳光哥顶住！', '教练是对面派来的吧', '铁兰花：右手太低。'][:n], clock=ctxt(t))
    j = (0, 0)
    for x in CMT: j = plus(j, jolt(t, x, 9, .2, 13))
    return wall_frame(c, (1500, 640, 1.42), (1440, 590, 1.66), U('wall_c', t), sh=plus(j, hand(t, 3)))
def S_hit_a(t, t0): return rec(hit_shot('hit_a', t, t0, (600, 340, 1.4), (680, 420, 1.12), P_HA, 200, amp=50, seed=14, d=.54), t)                                  # 12
def S_hit_b(t, t0): return rec(hit_shot('hit_b', t, t0, (930, 440, 1.2), (800, 490, 1.04), P_HB, 20, amp=66, seed=15, d=.7, s=330, sweat=False), t)
def S_hit_c(t, t0): return rec(hit_shot('hit_c', t, t0, (P_HC[0] - 60, P_HC[1] + 80, 1.35), (880, 440, 1.08), P_HC, 330, amp=52, seed=16, d=.9), t)
P_HA = (572, 312); P_HB = (1085, 600); P_HC = (1090, 245)
def rocket(img, x, y, s, t, ang=-14):
    """a flat gold cartoon rocket (code), flame flickering on twos."""
    def dr(im, d):
        R = lambda px, py: (x + s * (px * math.cos(math.radians(ang)) - py * math.sin(math.radians(ang))), y + s * (px * math.sin(math.radians(ang)) + py * math.cos(math.radians(ang)))); ink = (92, 52, 8, 255); w = max(3, int(s * .05))
        f_ = 1.0 + 0.35 * (fr(t) // 2 % 2)
        def pg(p, c): p = [R(*q_) for q_ in p]; d.polygon(p, fill=c); d.line(p + [p[0], p[1]], fill=ink, width=w, joint='curve')
        pg([(-1.0, -.24), (-1.0 - .8 * f_, 0), (-1.0, .24)], (255, 120, 40, 255)); pg([(-1.0, -.12), (-1.0 - .42 * f_, 0), (-1.0, .12)], (255, 226, 120, 255))
        pg([(-1.0, -.3), (-1.3, -.72), (-.55, -.34)], (214, 70, 40, 255)); pg([(-1.0, .3), (-1.3, .72), (-.55, .34)], (214, 70, 40, 255))
        body = [(-1.0, -.32), (.3, -.36), (.75, -.24), (1.15, 0), (.75, .24), (.3, .36), (-1.0, .32)]; pg(body, (255, 205, 80, 255)); pg([(.62, -.29), (.75, -.24), (1.15, 0), (.75, .24), (.62, .29)], (214, 70, 40, 255))
        a, b = R(.12, 0); d.ellipse([a - .19 * s, b - .19 * s, a + .19 * s, b + .19 * s], fill=(235, 246, 250, 255), outline=ink, width=w)
    return comp(img, rgba_layer(dr))
def S_wall_g(t, t0):                                                          # 13: a present
    tt_ = t - t0; g = ('老板', '送出 火箭 ×1', '第9条') if tt_ > 0.45 else None
    img = wall_frame(ui7.wall_content('260万', gift=g, clock=ctxt(t)), (1520, 640, 1.5), (1480, 600, 1.72), U('wall_g', t), sh=plus(jolt(t, t0 + .45, 12, .3, 17), hand(t, 3)))
    u = tt_ / 1.5
    if u < 1.25: img = rocket(img, lerp(-300, 2250, u), lerp(900, 640, u) - 60 * math.sin(u * 3.1), 170, t)
    r = np.random.default_rng(5); m = np.zeros((H, W), np.float32)
    for i in range(26):
        b_ = r.uniform(.2, 1.6); q_ = twos(t) - t0 - b_
        if 0 < q_ < .6: star(m, lerp(-300, 2250, b_ / 1.5) - 230 + r.uniform(-60, 60), lerp(900, 640, b_ / 1.5) + r.uniform(-70, 70) + 120 * q_, 34 * math.sin(math.pi * q_ / .6), .3)
    return over(img, np.array([1, .86, .4], np.float32), m)
def S_ly_read(t, t0): return rec(mv(IM['ly_read'], (768, 470, 1.04), (900, 400, 1.34), U('ly_read', t), sh=hand(t, 4))[0], t)
def S_pov_high(t, t0):                                                        # 14: she sees a HEAD kick, on his left leg
    img, M = mv(IM['pov_a'], (740, 432, 1.03), (730, 432, 1.10), U('pov_high', t), sh=hand(t, 8)); img = ghost_on(img, M, 'gh_high', clamp01((t - t0) / .1), t); return card_in(pov(img), HUD_HIGH, t, t0 + 0.06, (1400, 620))
def S_si_canvas2(t, t0): return rec(mv(lids('si_canvas', t, '14'), (768, 430, 1.35), (775, 400, 1.6), U('si_canvas2', t), sh=plus(jolt(t, t0, 26, .4, 18), hand(t, 8)))[0], t)
def S_hands_up(t, t0):
    img, M = mv(IM['hands_up'], (700, 470, 1.0), (720, 520, 1.18), U('hands_up', t), sh=plus(jolt(t, t0, 20, .25, 19), hand(t, 5))); x, y = pt(M, *P_UP); return rec(gold_glint(img, x, y, t, t0 + .2, 70, .6), t)
P_UP = (490, 160)
def S_chamber(t, t0):                                                         # the knee points at his head ...
    u = U('chamber', t); img, M = mv(IM['chamber'], (768, 512, 1.0), (800, 380, 1.32), ease_in(u), sh=hand(t, 8)); return rec(img, t)
def S_rib(t, t0): return rec(hit_shot('rib', t, t0, (P_RIB[0] + 110, P_RIB[1] + 5, 1.62), (P_RIB[0] + 170, P_RIB[1] + 25, 1.2), P_RIB, 205, amp=80, seed=21, d=.62, s=360, lines=.9), t)      # 15 ... and drops
P_RIB = (478, 345)
def S_bone(t, t0):
    """black; one white rib; a crack runs across it.  Bilibili: a plain white star in the same black."""
    tt_ = t - t0; img = np.zeros((H, W, 3), np.float32) + 0.012; S = 2; z = 1 + 0.07 * tt_ / 1.1; j = plus(jolt(t, t0, 26, .3, 22), jolt(t, CRACK, 34, .35, 23))
    if BILI:
        r = np.random.default_rng(4); n = 13; k = 1 + .10 * tt_; p = [(960 + j[0] + math.cos(math.pi * i / n) * k * (r.uniform(330, 470) if i % 2 == 0 else 150), 520 + j[1] + math.sin(math.pi * i / n) * k * (r.uniform(300, 420) if i % 2 == 0 else 140)) for i in range(2 * n)]
        m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [np.array(p, np.int32)], 1.0, cv2.LINE_AA); return img + m[..., None]
    P_ = lambda x, y: ((960 + (x - 960) * z + j[0]) * S, (540 + (y - 540) * z + j[1]) * S)
    n = 80; mid = []
    for i in range(n + 1): u = i / n; a = math.radians(202 + 128 * u); mid.append((1000 + 760 * math.cos(a), 1000 + 610 * math.sin(a) + 70 * u))
    ctr = 0.47; gap = 9 * clamp01((t - CRACK) / .06) + 6 * clamp01((t - CRACK - .3) / .5)
    im = Image.new('RGB', (W * S, H * S), (3, 3, 3)); d = ImageDraw.Draw(im); up, lo = [], []
    for i in range(n + 1):
        u = i / n; dx, dy = mid[min(n, i + 1)][0] - mid[max(0, i - 1)][0], mid[min(n, i + 1)][1] - mid[max(0, i - 1)][1]; L_ = math.hypot(dx, dy); w_ = 66 - 20 * u + 10 * math.sin(u * 3.1); s_ = gap * (1 if u > ctr else -1); sag = gap * .8 * math.exp(-((u - ctr) / .2) ** 2)
        x, y = mid[i][0] + s_ * dx / L_, mid[i][1] + s_ * dy / L_ + sag; up.append(P_(x + dy / L_ * w_, y - dx / L_ * w_)); lo.append(P_(x - dy / L_ * w_, y + dx / L_ * w_))
    d.polygon(up + lo[::-1], fill=(244, 243, 238)); e0, e1 = mid[0], mid[-1]
    for (ex, ey), r_ in ((e0, 84), (e1, 62)): a, b = P_(ex, ey); d.ellipse([a - r_ * S, b - r_ * S, a + r_ * S, b + r_ * S], fill=(244, 243, 238))
    d.line([((a[0] * .28 + b[0] * .72), (a[1] * .28 + b[1] * .72)) for a, b in zip(up[3:-3], lo[3:-3])], fill=(196, 200, 206), width=20 * S // 2, joint='curve')
    g = clamp01((t - CRACK) / .1)
    if g > 0:                                                                # the crack: a sharp jagged black split, widest at the top, with branches
        k = int(ctr * n); a, b = up[k], lo[k]; dx, dy = b[0] - a[0], b[1] - a[1]; L_ = math.hypot(dx, dy); nx, ny = -dy / L_, dx / L_; Lf, Rt, C_ = [], [], []
        for i, o in enumerate((0, 34, -30, 40, -22, 18, 0)):
            v = -.12 + 1.24 * i / 6 * g; w_ = (24 - 2.4 * i + gap) * S * .5; x, y = a[0] + dx * v + nx * o * S * .9, a[1] + dy * v + ny * o * S * .9; C_.append((x, y)); Lf.append((x - nx * w_, y - ny * w_)); Rt.append((x + nx * w_, y + ny * w_))
        d.polygon(Lf + Rt[::-1], fill=(3, 3, 3)); g2 = clamp01((t - CRACK - .06) / .22)
        for i, sx, l_, dv in ((1, 1, 150, -30), (2, -1, 190, 34), (3, 1, 120, 44), (4, -1, 90, -24)):
            p = C_[i]; q1 = (p[0] + sx * l_ * S * .5 * g2, p[1] + dv * S * g2); q2 = (p[0] + sx * l_ * S * g2, p[1] + dv * S * .4 * g2); d.polygon([(p[0], p[1] - 8 * S), q1, q2, (q1[0], q1[1] + 7 * S), (p[0], p[1] + 8 * S)], fill=(3, 3, 3))
        r = np.random.default_rng(3)
        for i in range(9):                                                   # splinters
            u = clamp01((t - CRACK) / .9); an = r.uniform(-2.6, -.5); ds = (60 + 260 * ease_out(u) * r.uniform(.4, 1)) * S; x, y = a[0] + math.cos(an) * ds, a[1] + math.sin(an) * ds * .7; s_ = r.uniform(4, 11) * S; d.polygon([(x - s_, y), (x, y - s_ * 1.6), (x + s_ * .7, y + s_ * .4)], fill=(235, 234, 228))
    img = np.array(im.resize((W, H), Image.LANCZOS)).astype(np.float32) / 255
    return 1 - img if int(round(tt_ * FPS)) == 0 else img
def S_air(t, t0): return rec(mv(IM['air'], (768, 480, 1.02), (790, 470, 1.22), U('air', t), sh=(2.5 * math.sin(t * 2.1), 2 * math.sin(t * 1.7)))[0], t)               # 16: silence; the camera goes on moving
def S_knee(t, t0):
    tt_ = t - t0
    if tt_ < .22: return rec(view(IM['knee'], 700, lerp(330, 500, ease_out(tt_ / .22)), 1.2, sh=jolt(t, t0 + .08, 30, .3, 24))[0], t)
    return rec(mv(IM['knee'], (700, 500, 1.2), (650, 540, 1.02), (tt_ - .22) / max(.1, shot_end('knee') - t0 - .22), sh=plus(jolt(t, t0 + .08, 30, .3, 24), hand(t, 2.5)))[0], t)
def count_wall(t, cam0, cam1, u):
    p = (t - C0) % 1.0; return wall_frame(ui7.wall_content('260万', numeral=count(t), clock=ctxt(t)), cam0, cam1, u, sh=jolt(t, C0 + int(t - C0 + 1e-6), 14, .25, 25))
def S_count1(t, t0): return count_wall(t, (1556, 750, 1.35), (1556, 710, 1.5), U('count1', t))      # 17
def S_pov_down(t, t0):
    src = wall_glow('pov_down', t, '260万', DQUAD, DPERSON, numeral=count(t))
    img, M = mv(src, (768, 470, 1.04), (770, 440, 1.12), U('pov_down', t), sh=hand(t, 5)); return card_in(pov(img), HUD_RIB, t, t0 + 0.08, (1480, 222))
DQUAD = ((335, 45), (1035, 45), (1035, 464), (335, 464)); DPERSON = _person('pov_down')
TQUAD = ((330, 40), (1206, 40), (1206, 600), (330, 600)); TPERSON = _person('towel')
EYES = None
def twall(t, k): return wall_glow(k, t, '260万', TQUAD, TPERSON, numeral=count(t))
def S_towel(t, t0):                                                           # 18
    k = 'towel_o' if flap('18', t) else 'towel'; img = mv(twall(t, k), (790, 470, 1.04), (800, 440, 1.15), U('towel', t), sh=hand(t, 3))[0]; return card_in(rec(img, t), CARD_T, t, t0, (1430, 730))
def S_ask(t, t0):                                                             # 19: the same picture, over to him; only his eyes have moved
    img = twall(t, 'towel_ask_o' if flap('19', t) else 'towel_ask')
    img = mv(img, (980, 420, 1.45), (1010, 400, 1.6), U('ask', t), sh=hand(t, 2.5))[0]; return rec(img, t)
IM['towel_ask'] = patch_on(IM['towel'], 'towel_eyes'); IM['towel_ask_o'] = patch_on(IM['towel_ask'], 'towel_bai_open')
def S_kf1(t, t0): return rec(mv(lids('knee_face', t, '20a'), (768, 480, 1.04), (768, 470, 1.14), U('kf1', t), sh=hand(t, 3))[0], t)       # 20
def S_eight(t, t0): return count_wall(t, (1556, 710, 1.5), (1556, 690, 1.62), U('eight', t))
def S_kf2(t, t0): return rec(mv(lids('knee_face', t, '20b'), (768, 460, 1.3), (768, 440, 1.44), U('kf2', t), sh=hand(t, 4))[0], t)
def S_stand(t, t0): return rec(mv(IM['stand'], (768, 640, 1.22), (768, 440, 1.02), ease_out((t - t0) / .7), sh=jolt(t, t0, 36, .45, 26))[0] if t - t0 < .7 else mv(IM['stand'], (768, 440, 1.02), (768, 372, 1.22), (t - t0 - .7) / max(.1, T_END - t0 - .7), sh=hand(t, 3))[0], t)
FN = {k[2:]: v for k, v in list(globals().items()) if k.startswith('S_')}
NOCLK = ('bone',)
def frame(t):
    name, t0 = shot_at(t); img = np.clip(FN[name](t, t0), 0, 1)
    if name not in ('smear', 'bone', 'wall_c', 'wall_g', 'count1', 'eight'): img = finish(img)
    return img if name in NOCLK else comp(img, ui7.clock_chip(ctxt(t)))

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
