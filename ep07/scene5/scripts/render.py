# Ep07 scene 5 renderer (地图, script rows 1-21).  Camera, HUD, impact and wall helpers copied from scene4/scripts/render.py; clock, wall screen, 打断 card and blood from ep07/ref/scripts/ui7.py.
# Held drawings + camera moves, hard cuts, mouth flaps on twos, impact frames, code HUD.  The gold ghosts are the line art of a second drawing of the same view.
# HUD shots are all 丝雨's view.  Logan's own view (row 12) is a bare blur with 陆野's face sharp in it: no HUD, no status corner, no clock.   usage: render.py OUT_clean.mp4 [--preview t1,t2,...] [--bili]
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

KEYS = ['si_fist', 'si_throw', 'si_map', 'si_hair', 'lg_hear', 'lg_think', 'duck', 'duck_close', 'ly_what', 'gh_left', 'parry7', 'straight', 'teeth', 'ly_human', 'dive', 'hands', 'bai_smile', 'pov_ly', 'whisper',
        'over1', 'over2', 'ly_cry', 'lg_no', 'shove', 'pov_charge', 'ly_charge', 'level', 'hop', 'bai_foot', 'hook', 'fall', 'down']
FILES = {'lock': 'lock', 'single': 'single', 'pov_m': 'pov_m', 'gh_high': 'gh_high', 'beam': 'beam'}      # copies: cand/bodylock_C, cand/single_D, scene4 pov_m + gh_high, ref/prev_beam_ep06
ALT = json.load(open(S3 + 'scripts/alt.json')) if os.path.exists(S3 + 'scripts/alt.json') else {}      # key -> the drawing that is used instead of the first try
MIRROR = ('level',)                                                              # drawn with the wrong leg; nothing in it reads backwards
IM = {}
def kfile(k):
    for p in (G + f'layers/key_{k}.png', G + ALT.get(k, k) + '.png'):
        if os.path.exists(p): return p
for k in KEYS + list(FILES):
    p = kfile(k)
    if p is None: print('MISSING', k); IM[k] = rd(G + 'lock.png') * 0.6 + 0.2; continue
    IM[k] = rd(p)
    if ALT.get(k, k) in MIRROR and 'layers' not in p: IM[k] = IM[k][:, ::-1].copy()
BLOOD = json.load(open(S3 + 'scripts/blood.json')) if os.path.exists(S3 + 'scripts/blood.json') else {}   # his LEFT nostril, measured on zoomed crops (source px): (x, y), length, lean, width
for k, (xy, ln, lean, wd) in BLOOD.items(): IM[k] = ui7.blood(IM[k], tuple(xy), ln, lean, wd, on=not BILI)
def hoop(img, x, y, rx, ry, ang=0):
    """陆野's silver hoop where a drawing left it out (left ear): a small ring, dark edge, light silver core."""
    S_ = 8; h = 4 * max(rx, ry); x0, y0 = int(x - h), int(y - h); n = int(2 * h); lay = Image.new('L', (n * S_, n * S_)); core = np.zeros((n * S_, n * S_), np.uint8); edge = core.copy(); c = (int((x - x0) * S_), int((y - y0) * S_)); ax = (int(rx * S_), int(ry * S_))
    cv2.ellipse(edge, c, ax, ang, 0, 360, 255, int(3.6 * S_)); cv2.ellipse(core, c, ax, ang, 0, 360, 255, int(1.9 * S_))
    e, k = [cv2.resize(m, (n, n), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255 for m in (edge, core)]; out = img.copy(); r = out[y0:y0 + n, x0:x0 + n]; r = r * (1 - e) + np.array([.16, .14, .16], np.float32) * e; out[y0:y0 + n, x0:x0 + n] = r * (1 - k) + np.array([.80, .80, .84], np.float32) * k; return out
if os.path.exists(G + 'down.png'): IM['down'] = hoop(IM['down'], 1194, 713, 5, 8, 0)
PATCH = ['si_fist', 'si_throw', 'ly_what', 'pov_ly', 'whisper', 'over1', 'over2', 'ly_cry', 'hop']
for k in PATCH: IM[k + '_o'] = patch_on(IM[k], {'over2': 'over1'}.get(k, k) + '_open')          # over2 is an edit of over1: same mouth, same place
IM['whisper_h'] = patch_on(IM['whisper'], 'whisper_half_open'); IM['whisper'], IM['whisper_o'] = IM['whisper_o'], IM['whisper']          # that one is drawn open and patched closed
def widen(img, l, r): return cv2.copyMakeBorder(img, 0, 0, l, r, cv2.BORDER_REFLECT)     # 3:2 drawing -> room at the sides, so that no head or foot is cropped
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
    img = img * (1 - np.clip(cv2.GaussianBlur(m, (0, 0), 7) * 2.2, 0, .75)[..., None] * a)                  # a dark halo first: gold does not show on a white canvas
    return over(np.clip(img + (cv2.GaussianBlur(m, (0, 0), 5) * 0.5)[..., None] * col * a, 0, 1), np.array([1.0, .78, .25], np.float32), m * a)
def leader(img, p0, p1, a=1.0):
    m = np.zeros((H, W), np.float32); cv2.line(m, (int(p0[0]), int(p0[1])), (int(p1[0]), int(p1[1])), 1.0, 4, cv2.LINE_AA); cv2.circle(m, (int(p0[0]), int(p0[1])), 9, 1.0, -1, cv2.LINE_AA)
    return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 4) * 0.7)[..., None] * GOLDC * a, 0, 1)


def ghost_art(k):
    """the gold prediction: the line art and a faint fill of 陆野 in the second drawing, only where the two drawings differ."""
    a, b = IM['pov_m'], IM[k]; d = cv2.GaussianBlur(np.abs(a - b).max(2), (0, 0), 3) > 0.07; d[:, 760:] = False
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
GH = {k: ghost_art(k) for k in ('gh_high', 'gh_left')}
_x = 455; _g = GH['gh_left']; GH['gh_left'] = cv2.warpAffine(_g, np.float32([[-1, 0, 2 * _x], [0, 1, 0]]), (_g.shape[1], _g.shape[0]))      # drawn with his right arm up: the line art is turned over about his own middle, so the prediction is a LEFT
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
def wall_glow(k, t, viewers, quad, person, numeral=None, clock=None, a=0.9):
    """the giant screen behind people: only its lit letters are added to the dark painted screen, so there is no box edge; figures (person mask) stay in front."""
    c = np.array(ui7.wall_content(viewers, numeral=numeral)); im = Image.fromarray((c[..., :3] * 255).astype(np.uint8))
    if clock: ImageDraw.Draw(im).text((800, 420), clock, font=ui7.F(400), fill=(150, 230, 200), anchor='mm')
    c = np.array(im).astype(np.float32) / 255; h, w = IM[k].shape[:2]; M = cv2.getPerspectiveTransform(np.float32([[0, 0], [1600, 0], [1600, 1018], [0, 1018]]), np.float32(quad)); c = cv2.warpPerspective(c, M, (w, h), flags=cv2.INTER_AREA)
    al = np.clip((c.max(2) - .2) / .35, 0, 1) * (1 - cv2.GaussianBlur(person.astype(np.float32), (0, 0), .8)) * a; return over(np.clip(IM[k] + (cv2.GaussianBlur(al, (0, 0), 14) * .10)[..., None], 0, 1), c, al)
def _person(k, thr=0.30):
    """everything that is not the flat dark screen (figures, floor), for writing on the wall behind people."""
    a = IM[k]; g = cv2.GaussianBlur(a, (0, 0), 2); bgc = np.median(a[60:300, 600:900].reshape(-1, 3), 0); d = np.abs(g - bgc).max(2) > 0.10; return cv2.dilate(d.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
# ------------------------------------------------------------------ this scene's graphics
CR, HR = (200, 45, 35, 255), (255, 110, 85, 255)
def code_card(x=60, y=120, w=700):
    """row 9: the code.  Three pairs, and what Lantern makes of it."""
    rows = [('地图', '低头', 'duck'), ('面', '上面', 'above'), ('胸毛', '抱住', 'get chest to chest')]; h = 640
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110)); d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 246), outline=(230, 180, 70, 255), width=5)
        for i, (a, b, en) in enumerate(rows):
            cy = y + 62 + i * 160; d.text((x + 40, cy), a, font=font('heavy', 84), fill=GOLDT, anchor='lm')
            for dy in (-10, 10): d.line([(x + 250, cy + dy), (x + 300, cy + dy)], fill=DARK, width=7)
            d.text((x + 345, cy), b, font=font('heavy', 84), fill=DARK, anchor='lm'); d.text((x + 345, cy + 68), en, font=font('song', 40), fill=MID, anchor='lm')
            if i < 2: d.line([(x + 30, y + 156 + i * 160), (x + w - 30, y + 156 + i * 160)], fill=(225, 215, 200, 255), width=3)
        yy = y + 512; d.rounded_rectangle([x + 24, yy, x + w - 24, yy + 106], 14, fill=(20, 14, 8, 244), outline=HR, width=4); draw_lantern(d, x + 74, yy + 50, 56, HR, 4)
        cx = x + 122; f = font('heavy', 54); d.text((cx, yy + 53), '灯', font=f, fill=HR, anchor='lm'); cx += d.textlength('灯', font=f); dot(d, cx + 16, yy + 41, 6, HR); dot(d, cx + 16, yy + 69, 6, HR); d.text((cx + 38, yy + 53), '无法翻译', font=f, fill=HR, anchor='lm')
        d.text((x + w - 44, yy + 53), 'cannot translate', font=font('song', 27), fill=(255, 190, 175, 255), anchor='rm')
    return rgba_layer(dr)
CARD_CODE = code_card(); CC = (410, 440)
def leg_card(x=60, y=430, w=690, h=390):
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110)); d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 246), outline=(230, 180, 70, 255), width=5)
        for i, (han, py, en, col) in enumerate((('抱腿', 'bào tuǐ', '= grab the leg', GOLDT), ('退', 'tuì', '= retreat', (120, 112, 108, 255)))):
            cy = y + 82 + i * 148; d.text((x + 34, cy), han, font=font('heavy', 100), fill=col, anchor='lm'); d.text((x + 264, cy - 30), py, font=font('song', 46), fill=DARK, anchor='lm'); d.text((x + 264, cy + 30), en, font=font('song', 38), fill=MID, anchor='lm')
            _check(d, x + w - 110, cy - 34, 66) if i == 0 else _cross(d, x + w - 104, cy - 28, 56)
        d.line([(x + 30, y + 156), (x + w - 30, y + 156)], fill=(225, 215, 200, 255), width=3); d.line([(x + 30, y + 306), (x + w - 30, y + 306)], fill=(225, 215, 200, 255), width=3)
        d.text((x + 34, y + 348), '第1集', font=font('hei', 40), fill=MID, anchor='lm'); d.text((x + 170, y + 349), 'Episode 1', font=font('song', 34), fill=MID, anchor='lm')
    return rgba_layer(dr)
CARD_LEG = leg_card(); CL = (405, 625)
HUD_HIGH = P(700, 640, 580, [[('pct', '高扫腿'), ('dot',), ('c', '0.4秒', (255, 110, 85))]], 'high round kick · 0.4 s'.replace(' · ', '   '), sz=70, rh=92)
HUD_LEFT = P(700, 640, 670, [['上面', ('dot',), ('pct', '左拳'), ('dot',), ('c', '0.4秒', (255, 110, 85))]], 'from above   left fist   0.4 s', sz=70, rh=92)
HUD_LEG = P(1010, 560, 330, [[('pct', '抱腿')]], 'grab the leg', sz=96, rh=112)
def counter(t, x=60, y=560, w=620):
    """真的听懂: 6 -> 7 (ticks at TICK14).  A show graphic on a neutral shot, same look as scene 4 row 6."""
    h = 140; on = t >= TICK14
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 18, fill=(14, 12, 16, 232), outline=(235, 230, 220, 255), width=3); g_ = (200, 192, 180, 255)
        f = font('heavy', 70); cy = y + 54; cx = x + 28; d.text((cx, cy), '真的听懂', font=f, fill=TXT, anchor='lm'); cx += d.textlength('真的听懂', font=f); dot(d, cx + 14, cy - 16, 7, TXT); dot(d, cx + 14, cy + 18, 7, TXT); cx += 48
        d.text((cx, cy), '6', font=f, fill=(190, 180, 165, 255) if on else TXT, anchor='lm'); cx += 58
        if on:
            d.line([(cx, cy), (cx + 56, cy)], fill=TXT, width=7); d.line([(cx + 38, cy - 17), (cx + 58, cy), (cx + 38, cy + 17)], fill=TXT, width=7, joint='curve'); cx += 86
            k = back_out(clamp01((t - TICK14) / 0.2)); d.text((cx + 22, cy), '7', font=font('heavy', int(70 + 28 * k)), fill=(120, 230, 150, 255), anchor='mm')
        d.text((x + 28, y + 114), 'really understood', font=font('song', 30), fill=g_, anchor='lm')
    return rgba_layer(dr)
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
_W = {}; SMOOTH = {'dive': [('l', 0, 0, 800, 1024)], 'shove': [('l', -1, 0, 322, 450), ('r', 0, 0, 760, 1024)], 'fall': [('r', -1, 0, 592, 748), ('r', -1, 62, 440, 600), ('l', 0, 0, 600, 1024)], 'down': [('l', 0, 0, 690, 1024)]}    # (side, rows to bridge, rows to replace)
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
PT = dict(json.load(open(S3 + 'scripts/points.json')))
# ------------------------------------------------------------------ shots.  Cameras: (centre x, centre y, zoom) in source px.
CENT = (768, 512)
def c_(k, d=(768, 470)): return PT.get(k, d)
def S_si_fist(t, t0):                                                          # 1
    x, y = c_('si_fist'); img, M = mv(lids('si_fist', t, '01'), (x, y, 1.06), (x, y - 14, 1.16), U('si_fist', t), sh=plus(jolt(t, t0, 16, .35, 1), hand(t, 4))); return rec(glint(img, M, 'si_fist', t), t)
def glint(img, M, k, t):
    """gold light running over both lenses (points measured on the drawing)."""
    for i, p in enumerate(PT.get(k + '_lens', [])): img = gold_glint(img, *pt(M, *p), t, shot_start('si_fist') + .12 + .1 * i, 46, .5); img = gold_glint(img, *pt(M, *p), t, FIST2 + .3 + .1 * i, 60, .55)
    return img
def S_pov_glance(t, t0):                                                       # "he" = 陆野, listening
    img, M = mv(IM['pov_m'], (560, 420, 1.5), (500, 380, 1.95), ease_io(U('pov_glance', t)), sh=plus(beat(t, 6), hand(t, 7))); return pov(img)
def S_si_fist2(t, t0): x, y = c_('si_fist'); img, M = mv(IM['si_fist'], (x, y - 20, 1.3), (x, y - 40, 1.46), U('si_fist2', t), sh=hand(t, 4)); return rec(glint(img, M, 'si_fist', t), t)
def S_si_throw(t, t0):                                                         # 2
    img, M = mv(lids('si_throw', t, '02'), (768, 560, 1.02), (768, 440, 1.24), ease_out((t - t0) / (shot_end('si_throw') - t0)), sh=plus(jolt(t, t0 + .04, 26, .35, 2), hand(t, 5))); return rec(img, t)
def S_pov_high(t, t0):                                                         # 3: the gold leg is already at head height
    img, M = mv(IM['pov_m'], (768, 432, 1.0), (735, 440, 1.10), U('pov_high', t), sh=plus(jolt(t, t0, 14, .3, 3), hand(t, 9))); img = ghost_on(img, M, 'gh_high', clamp01((t - t0) / .10), t); return card_in(pov(img), HUD_HIGH, t, t0 + 0.06, (1150, 712))
def shout(k, t, t0, a, b, p, seed, amp=34): img, M = mv(IM[k], a, b, U(shot_at(t)[0], t), sh=plus(jolt(t, t0, amp, .35, seed), jolt(t, t0 + .14, amp * .5, .5, seed + 1), hand(t, 9))); x, y = pt(M, *p); return rec(fl(img, t, .55, seed, x, y, (.56, .66)), t)
def S_si_map(t, t0): x, y = c_('si_map_mouth'); return shout('si_map', t, t0, (x, y - 40, 1.30), (x, y - 20, 1.52), (x, y), 4)
def S_si_mian(t, t0):                                                          # 6: twice, and a jolt on each
    x, y = c_('si_map_mouth'); j = jolt(t, L['06'] + wt('06', '面', 1), 34, .35, 6); img, M = mv(IM['si_map'], (768, 500, 1.04), (x, y - 30, 1.22), U('si_mian', t), sh=plus(j, jolt(t, t0, 30, .35, 5), hand(t, 9))); return rec(fl(img, t, .55, 5, *pt(M, x, y), (.56, .66)), t)
def S_lg_hear(t, t0): x, y = c_('lg_hear'); return rec(fl(mv(IM['lg_hear'], (x, y, 1.1), (x, y, 1.42), U('lg_hear', t), sh=plus(jolt(t, t0, 20, .25, 7), hand(t, 6)))[0], t, .35, 7, 960, 460, (.8, .8)), t)
def S_beam(t, t0): u = U('beam', t); return fl(mv(IM['beam'], (800, 170, 1.25), (800, 130, 2.0), u * u, sh=hand(t, 14))[0], t, .6, 8, 960, 420, (.5, .5))          # Episode 6, a quarter of a second
def S_lg_hear2(t, t0): x, y = c_('lg_hear'); return rec(fl(mv(IM['lg_hear'], (x, y, 1.42), (x, y + 60, 1.62), U('lg_hear2', t), sh=hand(t, 6))[0], t, .5, 9, 960, 460, (.7, .7)), t)
def S_duck(t, t0):                                                             # 4
    f = int(round((t - t0) * FPS)); u = clamp01((t - t0) / (shot_end('duck') - t0)); w_ = 1 - ease_out((t - t0) / .3); img, Q = wcam('duck', (768 - 40 * w_, 512, 1.0 + .16 * w_), (740, 440, 1.16), ease_in(u), plus(jolt(t, t0, 46, .4, 10), hand(t, 6)), rot=-3.0 * w_)
    if f == 0: return 1 - invert_impact(img)
    img = lead(img, t, .75 * (1 - .5 * u), 10, -1); return rec(img, t)
def S_duck_close(t, t0): img, M = mv(IM['duck_close'], (790, 505, 1.0), (650, 560, 1.12), ease_out((t - t0) / .6), sh=plus(jolt(t, t0, 34, .35, 11), hand(t, 6))); return rec(lead(img, t, .5, 11, -1, low=False), t)
def S_ly_what(t, t0): return rec(mv(lids('ly_what', t, '05'), (768, 480, 1.0), (840, 440, 1.2), U('ly_what', t), sh=plus(jolt(t, t0, 22, .3, 12), beat(t, 8), hand(t, 5)))[0], t)           # 5
def comments(t, viewers, txt, times, cam0, cam1, name, seed):
    n = sum(t >= c for c in times); c = ui7.wall_content(viewers, txt[:n], clock=ctxt(t)); j = (0, 0)
    for x in times: j = plus(j, jolt(t, x, 10, .2, seed))
    return wall_frame(c, cam0, cam1, U(name, t), sh=plus(j, hand(t, 3)))
def S_wall_a(t, t0): return comments(t, '300万', ['哪有地图？？', '主播在导航吗'], CMTA, (1470, 560, 1.24), (1440, 530, 1.4), 'wall_a', 13)
def S_pov_left(t, t0):                                                         # 6
    img, M = mv(IM['pov_m'], (740, 450, 1.0), (640, 400, 1.3), U('pov_left', t), sh=plus(jolt(t, t0, 14, .3, 14), hand(t, 9))); img = ghost_on(img, M, 'gh_left', clamp01((t - t0) / .10), t); return card_in(pov(img), HUD_LEFT, t, t0 + 0.06, (1150, 712))
def S_parry7(t, t0): x, y = PT['parry7']; return rec(hit_shot('parry7', t, t0, (x + 20, y + 130, 1.5), (x + 60, y + 170, 1.2), (x, y), 20, amp=48, seed=15, d=.7), t)                      # 7
def S_straight(t, t0): x, y = PT['straight']; return rec(hit_shot('straight', t, t0, (x - 170, y + 110, 1.34), (x - 330, y + 190, 1.05), (x, y), -20, amp=74, seed=16, d=.95, s=340), t)
def S_teeth(t, t0): return rec(mv(IM['teeth'], (960, 390, 1.32), (700, 505, 1.03), ease_io(U('teeth', t)), sh=plus(jolt(t, t0, 26, .4, 17), hand(t, 9)))[0], t)                           # his face, then down to the elbow on the rib
def S_ly_human(t, t0): x, y = c_('ly_human_mouth'); img, M = mv(IM['ly_human'], (768, 470, 1.04), (x, y + 20, 1.3), U('ly_human', t), sh=plus(jolt(t, L['08'], 30, .5, 18), hand(t, 9))); return rec(fl(img, t, .45, 18, *pt(M, x, y), (.56, .66)), t)       # 8
def S_si_hair(t, t0): x, y = c_('si_hair_mouth'); return shout('si_hair', t, t0, (768, 500, 1.0), (x, y, 1.42), (x, y), 19, 46)                                                    # 9
def S_lg_think(t, t0): x, y = c_('lg_think'); return rec(mv(IM['lg_think'], (x, y, 1.12), (x, y, 1.26), U('lg_think', t), sh=hand(t, 3))[0], t)
def S_dive(t, t0): u = U('dive', t); return rec(lead(wcam('dive', (700, 512, 1.0), (800, 430, 1.3), ease_in(u), hand(t, 9))[0], t, .7, 20, 1), t)
def S_lock(t, t0):                                                             # 10: they hit, sway and strain; the card stands clear of them on the left
    f = int(round((t - t0) * FPS)); u = clamp01((t - t0) / (shot_end('lock') - t0)); tt_ = t - t0; s_ = (15 * math.sin(tt_ * 3.1), 6 * math.sin(tt_ * 6.2 + 1))
    img, Q = wcam('lock', (LCX, 512, 1.0 + .10 * (1 - ease_out(tt_ / .25))), (LCX - 25, 494, 1.05), u, plus(jolt(t, t0, 62, .45, 21), jolt(t, t0 + 1.35, 20, .3, 22), jolt(t, t0 + 2.6, 22, .3, 23), s_), l=360, r=0, rot=.7 * math.sin(tt_ * 1.9))
    x, y = Q(820, 300)
    if f == 0: return burst(invert_impact(img), x, y, t, t0, 420, 21, .3, (1, 1, 1))
    if f == 1: return 1 - invert_impact(img)
    return card_in(rec(img, t) if t < CARD9 else img, CARD_CODE, t, CARD9, CC)
LCX = 700
def S_hands(t, t0): x, y = c_('hands'); return rec(fl(mv(IM['hands'], (x, y, 1.0), (x, y, 1.3), ease_out((t - t0) / .8), sh=plus(jolt(t, t0 + .02, 24, .3, 24), hand(t, 6)))[0], t, .3, 24, 960, 540, (.8, .8)), t)
def S_wall_d(t, t0): return comments(t, '300万', ['他们在跳舞？', '老板：打。'], CMTD, (1470, 560, 1.24), (1440, 530, 1.4), 'wall_d', 25)                                      # 11
def S_bai_smile(t, t0): return rec(mv(IM['bai_smile'], (768, 480, 1.04), (800, 420, 1.26), U('bai_smile', t), sh=hand(t, 3))[0], t)
def S_pov_ly(t, t0):                                                           # 12: his own eyes: everything is a blur except the face
    img, M = mv(lids('pov_ly', t, '12'), (768, 575, 1.0), (768, 590, 1.14), U('pov_ly', t), sh=(9 * math.sin(t * 2.3), 7 * math.sin(t * 3.1 + 1))); x, y, rx, ry = PT['pov_ly_face']; X, Y = pt(M, x, y); k = M[0, 0]
    d = np.sqrt(((XX - X) / (rx * k)) ** 2 + ((YY - Y) / (ry * k)) ** 2); m = np.clip((1.32 - d) / .32, 0, 1)[..., None]; m = m * m * (3 - 2 * m); return heavy_blur(img) * (1 - m) + img * m
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
def whisper_mouth(t):                                                          # he talks the whole time: open, half, closed, two frames each (one syllable is about six frames); half open before and after
    a = L['12'] + wt('12', '打断'); n = int(round((twos(t) - a) * FPS)) // 2; return IM['whisper_h'] if twos(t) < a or twos(t) > end('12') else IM[('whisper_o', 'whisper_h', 'whisper')[n % 3]]
def S_whisper(t, t0): return rec(mv(whisper_mouth(t), (768, 500, 1.05), (800, 490, 1.2), U('whisper', t), sh=(6 * math.sin(t * 2.3), 5 * math.sin(t * 3.1)))[0], t)
def S_over1(t, t0): return rec(mv(lids('over1', t, '13'), (768, 460, 1.0), (850, 420, 1.16), U('over1', t), sh=(6 * math.sin(t * 2.3), 5 * math.sin(t * 3.1)))[0], t)       # 13
def S_over2(t, t0):                                                            # 14
    u = U('over2', t); img, M = mv(lids('over2', t, '14'), (850, 420, 1.16), (720, 440, 1.02), ease_io(clamp01((CARD14 - t0 + .1) and (t - (CARD14 - .32)) / .34)), sh=plus(jolt(t, t0, 18, .3, 26), (6 * math.sin(t * 2.3), 5 * math.sin(t * 3.1)))); img = zoomc(img, 1 + .05 * clamp01((t - CARD14) / 2.9), 1330, 420)
    if t < CARD14: return rec(img, t)
    img = card_in(img, ui7.daduan_card(x=50, y=150, second=clamp01((t - WR0) / (WR1 - WR0))), t, CARD14, (450, 315)); return card_in(img, counter(t), t, CARD14 + .12, (370, 630))
def zoomc(img, z, x, y): return cv2.warpAffine(img, np.float32([[z, 0, x * (1 - z)], [0, z, y * (1 - z)]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
def S_ly_cry(t, t0): return rec(mv(lids('ly_cry', t, '15'), (768, 470, 1.04), (780, 440, 1.24), U('ly_cry', t), sh=(6 * math.sin(t * 2.3), 5 * math.sin(t * 3.1)))[0], t)       # 15
def S_lg_no(t, t0): x, y = c_('lg_no_mouth'); img, M = mv(IM['lg_no'], (768, 470, 1.0), (820, 460, 1.2), U('lg_no', t), sh=plus(jolt(t, t0, 44, .45, 27), jolt(t, t0 + .3, 26, .4, 28), hand(t, 9))); return rec(fl(img, t, .6, 27, *pt(M, x, y), (.5, .6)), t)           # 16
def S_shove(t, t0): return rec(lead(whit('shove', t, t0, (730, 470, 1.04), (700, 500, 1.0), PT['shove'], 180, z=.05, amp=56, seed=29, d=.8, lines=.45, s=230), t, .6, 29, -1), t)                            # 17
def S_si_tui(t, t0): x, y = c_('si_hair_mouth'); j = jolt(t, L['17'] + wt('17', '退', 1), 36, .35, 31); img, M = mv(IM['si_hair'], (x + 60, y + 30, 1.3), (x - 30, y + 20, 1.5), U('si_tui', t), sh=plus(j, jolt(t, t0, 36, .35, 30), hand(t, 9)), ); return rec(fl(img, t, .55, 30, *pt(M, x, y), (.56, .66)), t)
def S_pov_charge(t, t0):
    k = ('chg',); _W.setdefault(k, widen(IM['pov_charge'], 215, 0)); g = 215                  # room on the left: his front leg stands clear of the status corner
    img, M = mv(_W[k], (768, 592, 1.0), (735, 600, 1.12), ease_in(U('pov_charge', t)), sh=hand(t, 7)); x0, y0, x1, y1 = PT['charge_leg']; a, b = pt(M, x0 + g, y0), pt(M, x1 + g, y1); on = int((t - t0) / .16) % 2 == 0
    img = brackets(img, a[0], a[1], b[0], b[1], 1.0 if on else .35); img = pov(img); return card_in(img, HUD_LEG, t, t0 + .04, (1175, 650)) if on else img
def S_ly_charge(t, t0): x, y = c_('ly_charge'); return rec(fl(mv(IM['ly_charge'], (768, 480, 1.0), (x, y, 1.6), ease_in(U('ly_charge', t)), sh=hand(t, 20))[0], t, .75, 32, 960, 440, (.55, .55)), t)             # 18
def S_level(t, t0): return rec(fl(mv(IM['level'], (768, 470, 1.0), (720, 400, 1.3), ease_in(U('level', t)), sh=plus(jolt(t, t0, 40, .4, 33), hand(t, 9)))[0], t, .5, 33, 900, 460, (.62, .62)), t)                 # 19
def S_single(t, t0):
    tt_ = t - t0; hopj = (0, -20 * abs(math.sin((tt_ - .5) * math.pi / (BT * 2))) if tt_ > .5 else 0); img = whit('single', t, t0, (740, 512, 1.0), (760, 505, 1.05), PT['single'], 200, amp=72, seed=34, d=shot_end('single') - t0, lines=.4 * (1 - clamp01(tt_ / .6)), s=360) if tt_ < .6 else wcam('single', (740, 512, 1.0), (760, 505, 1.05), tt_ / (shot_end('single') - t0), plus(hand(t, 5), hopj))[0]
    return card_in(rec(img, t), CARD_LEG, t, CARD19, CL)
def S_hop(t, t0):                                                              # 20: he hops, and the lights hop with him
    p = ((t - t0) / BT) % 1.0; h_ = -58 * math.sin(math.pi * p) if p < .8 else 10 * math.sin(math.pi * (p - .8) / .2); return rec(mv(lids('hop', t, '20'), (700, 400, 1.08), (680, 390, 1.2), U('hop', t), sh=plus((8 * math.sin(t * 9), h_), hand(t, 3)))[0], t)
def S_bai_foot(t, t0):                                                         # 21: down his body to the foot
    u = ease_io(clamp01((t - t0 - .15) / .75)); x, y = PT['bai_foot']; img, M = mv(IM['bai_foot'], (PT['bai_face'][0], PT['bai_face'][1] + 60, 1.5), (x - 40, y - 60, 1.75), u, sh=hand(t, 2.5)); return rec(arcs(img, [pt(M, *q_) for q_ in PT['bai_arc']], t, t0 + .55, .5, 12, (1, .82, .35)), t)
def S_hook(t, t0): x, y = PT['hook']; return rec(hit_shot('hook', t, t0 + 1 / FPS if t > t0 + .02 else t0, (x + 30, y - 120, 1.5), (x + 110, y - 150, 1.22), (x, y), 200, amp=60, seed=35, d=.5, s=300, sweat=False), t)
def S_fall(t, t0): u = U('fall', t); return rec(lead(wcam('fall', (768, 490, 1.0), (775, 520, 1.09), ease_in(u), hand(t, 12), rot=2.5 * u)[0], t, .8, 36, 1), t)
def S_down(t, t0):                                                             # the canvas jumps
    tt_ = t - t0; f = int(round(tt_ * FPS)); b = 70 * math.exp(-tt_ * 5.5) * math.cos(tt_ * 34); u = tt_ / (T_END - t0); img, Q = wcam('down', (768, 540, 1.0 + .10 * math.exp(-tt_ * 9)), (900, 580, 1.2), ease_io(u), (jolt(t, t0, 40, .5, 37)[0], b)); x, y = Q(*PT['down'])
    if f == 0: return burst(invert_impact(img), x, y, t, t0, 620, 37, .3, (1, 1, 1))
    if f == 1: return 1 - invert_impact(img)
    return rec(dust(img, x, y, t, t0 + 1 / FPS), t)
NOFIN = ('wall_a', 'wall_d', 'pov_ly')
FN = {k[2:]: v for k, v in list(globals().items()) if k.startswith('S_')}
def frame(t):
    name, t0 = shot_at(t); img = np.clip(FN[name](t, t0), 0, 1)
    if name not in NOFIN: img = finish(img)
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
