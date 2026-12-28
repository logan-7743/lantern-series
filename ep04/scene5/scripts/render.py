# Ep04 scene 5 renderer ("Lantern 眼镜": script rows 1-25 + end card).  Pipeline copied from ep03/scene5/scripts/render.py; the Lantern HUD
# (panel, feed, ghost, brackets) follows ep03/scene2/scripts/render.py.
# held key drawings + camera moves, mouth flaps on twos from aligned masked-edit patches, code-drawn FX / cards / HUD / phone screen / end card.
# Rules from ep01/qc-lessons.md: no warps of drawings, gestures are separate keys joined by hard cuts, overlays are opaque, small punctuation
# drawn as shapes, on-screen text drawn in code.   usage: render.py OUT_clean.mp4 [--preview t1,t2,...]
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

KEYS = ['siyu_door', 'two_shot', 'logan_arms', 'siyu_slipper', 'dodge', 'stance', 'handoff', 'hit', 'floor', 'siyu_holds', 'siyu_wears', 'logan_sit',
        'logan_on', 'siyu_phone', 'palm']
IM = {k: rd(G + k + '.png') for k in KEYS}
IM['room'] = rd(E + 'ref/set_apartment_morning.png')
OPEN = {'siyu_door': 'door_open', 'logan_arms': 'arms_open', 'siyu_holds': 'holds_open', 'siyu_wears': 'wears_open', 'logan_on': 'on_open', 'siyu_phone': 'phone_open'}
for k, pk in OPEN.items(): IM[k + '_o'] = patch_on(IM[k], pk)
IM['siyu_door_roll'] = patch_on(IM['siyu_door'], 'door_eyes')          # row 4: the eye roll (eyes only)
IM['two_shot_c'] = patch_on(IM['two_shot'], 'two_sclosed')            # two_shot is drawn with her mouth OPEN; _c = closed (rest)
def lids(key, t, *ids):
    for lid in ids:
        if flap(lid, t): return IM[key + '_o']
    return IM[key]
def U(name, t): return ease_io((t - shot_start(name)) / max(0.05, shot_end(name) - shot_start(name)))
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

# ------------------------------------------------------------------ cards (cream, gold edge: same look as ep03)
def pair_card(x, y, w, good, good_py, good_en, bad, bad_py, bad_en, gsz=120, bsz=84):
    h = 340
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 36, y + 22), good, font=font('heavy', gsz), fill=(220, 160, 30, 255))
        tx = x + 36 + d.textlength(good, font=font('heavy', gsz)) + 26
        d.text((tx, y + 36), good_py, font=font('song', 46), fill=DARK)
        d.text((tx, y + 104), good_en, font=font('song', 28), fill=MID)
        _check(d, x + w - 92, y + 38, 58)
        d.line([(x + 30, y + 186), (x + w - 30, y + 186)], fill=(225, 215, 200, 255), width=3)
        grey = (150, 140, 135, 255)
        d.text((x + 36, y + 206), bad, font=font('heavy', bsz), fill=grey)
        bw = d.textlength(bad, font=font('heavy', bsz)); tx = x + 36 + bw + 26
        d.line([(x + 30, y + 206 + bsz * 0.62), (x + 42 + bw, y + 206 + bsz * 0.62)], fill=(215, 60, 50, 255), width=7)
        d.text((tx, y + 212), bad_py, font=font('song', 40), fill=grey)
        d.text((tx, y + 266), bad_en, font=font('song', 28), fill=grey)
        _cross(d, x + w - 86, y + 226, 48)
    return rgba_layer(dr)
def word_card(x, y, w, han, py, en, hsz=112, h=190):
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 34, y + h / 2 - 4), han, font=font('heavy', hsz), fill=(220, 160, 30, 255), anchor='lm')
        tx = x + 34 + d.textlength(han, font=font('heavy', hsz)) + 28
        d.text((tx, y + h / 2 - 34), py, font=font('song', 50), fill=DARK, anchor='lm')
        d.text((tx, y + h / 2 + 34), en, font=font('song', 34), fill=MID, anchor='lm')
    return rgba_layer(dr)
def _darrow(d, x0, x1, y, col=(120, 90, 70, 255), w=6):
    d.line([(x0, y), (x1, y)], fill=col, width=w)
    for xx, s in ((x0, 1), (x1, -1)): d.polygon([(xx - 4 * s, y), (xx + 20 * s, y - 14), (xx + 20 * s, y + 14)], fill=col)
def zhai_card(x, y, w=900):
    """row 14: put on / take off.  戴 <-> 摘 (glasses, hats)   穿 <-> 脱 (clothes)   + the rule he has just learned the hard way."""
    h = 500; gold = (220, 160, 30, 255)
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 246), outline=(230, 180, 70, 255), width=5)
        d.text((x + 150, y + 34), 'put on', font=font('song', 30), fill=MID, anchor='mm'); d.text((x + 470, y + 34), 'take off', font=font('song', 30), fill=MID, anchor='mm')
        for i, (a, apy, b, bpy, en) in enumerate((('戴', 'dài', '摘', 'zhāi', 'glasses, hats'), ('穿', 'chuān', '脱', 'tuō', 'clothes, shoes'))):
            yy = y + 112 + i * 124
            d.text((x + 40, yy), a, font=font('heavy', 96), fill=gold, anchor='lm'); d.text((x + 146, yy + 6), apy, font=font('song', 44), fill=DARK, anchor='lm')
            _darrow(d, x + 286, x + 344, yy + 4)
            d.text((x + 372, yy), b, font=font('heavy', 96), fill=gold, anchor='lm'); d.text((x + 478, yy + 6), bpy, font=font('song', 44), fill=DARK, anchor='lm')
            d.text((x + 620, yy + 6), en, font=font('song', 34), fill=MID, anchor='lm')
        d.line([(x + 30, y + 304), (x + w - 30, y + 304)], fill=(225, 215, 200, 255), width=3)
        f = font('hei', 46); cx = x + 40; yy = y + 360
        for s_, c in (('打架要', DARK), ('摘', gold), ('眼镜', DARK)):
            d.text((cx, yy), s_, font=f, fill=c, anchor='lm'); cx += d.textlength(s_, font=f)
        d.ellipse([cx + 5, yy + 8, cx + 19, yy + 22], outline=DARK, width=3)                               # the full stop, as a ring
        cx += 44
        for s_, c in (('摘', gold), ('了眼镜', DARK)):
            d.text((cx, yy), s_, font=f, fill=c, anchor='lm'); cx += d.textlength(s_, font=f)
        d.line([(cx + 6, yy + 16), (cx + 2, yy + 28)], fill=DARK, width=5); cx += 30                     # the comma, as a stroke
        d.text((cx, yy), '没有灯', font=f, fill=DARK, anchor='lm'); cx += d.textlength('没有灯', font=f); d.ellipse([cx + 5, yy + 8, cx + 19, yy + 22], outline=DARK, width=3)
        d.text((x + 40, y + 436), 'In a fight the glasses come off.  Glasses off = no Lantern.', font=font('song', 31), fill=MID, anchor='lm')
    return rgba_layer(dr)
CARD_DAI = pair_card(40, 190, 760, '戴眼镜', 'dài yǎnjìng', '戴 = wear (glasses, hats, watches)', '穿眼镜', 'chuān yǎnjìng', '穿 = wear (clothes, shoes)', gsz=84, bsz=72)
CARD_HAT = word_card(40, 200, 650, '安全帽', 'ānquánmào', 'hard hat', hsz=100, h=190)
CARD_ZHAI = zhai_card(985, 44)
CARD_VISA = word_card(1040, 190, 800, '签证', 'qiānzhèng', 'visa', hsz=108, h=190)
CARD_SUCAI = word_card(1090, 540, 790, '素材', 'sùcái', 'footage, raw material', hsz=104, h=190)

# ------------------------------------------------------------------ Lantern HUD (style of ep03 scene 2: dark panel, gold outline, corner ticks)
TXT = (255, 240, 200, 255); RED = (255, 110, 85)
def hardhat(d, x, y, s):
    """a tiny hard hat (row 7): yellow dome, ridge, brim."""
    yel, ink = (250, 200, 50, 255), (60, 40, 20, 255)
    d.pieslice([x, y - s * 0.62, x + s, y + s * 0.62], 180, 360, fill=yel, outline=ink, width=3)
    d.rounded_rectangle([x - s * 0.12, y - 4, x + s * 1.12, y + s * 0.16], 6, fill=yel, outline=ink, width=3)
    d.rounded_rectangle([x + s * 0.42, y - s * 0.66, x + s * 0.58, y - 2], 4, fill=(255, 225, 110, 255), outline=ink, width=2)
def panel(x, y, w, rows, en=None, col=(255, 205, 90), sz=56, rh=80, icon=False):
    """rows: list of rows; a row is a list of items: str, ('dot',), ('colon',), ('c', str, rgb), ('pct', str), ('check',), ('dash',), ('hat',)."""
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
                elif it[0] == 'dash': d.line([(cx + 8, cy + 2), (cx + 84, cy + 2)], fill=TXT, width=6); cx += 92
                elif it[0] == 'hat': hardhat(d, cx + 22, cy + 16, 62); cx += 100
            cy += rh
        if en: d.text((x + 30, y + h - 30), en, font=font('song', 30), fill=(215, 200, 170, 255), anchor='lm')
    return rgba_layer(dr), h
def P(*a, **k): return panel(*a, **k)[0]
ROW1 = ['刘丝雨', ('dot',), '合伙人']
TAG_A = P(1270, 150, 610, [ROW1, ['预测', ('colon',), '翻白眼', ('dot',), ('pct', '97%')]], 'Liu Siyu · partner · eye-roll 97%', sz=52)     # door shot
TAG_B = P(1180, 150, 610, [ROW1, ['预测', ('colon',), '翻白眼', ('dot',), ('pct', '97%')]], 'Liu Siyu · partner · eye-roll 97%', sz=52)     # closer POV
TAG_OK = P(1180, 150, 610, [ROW1, ['翻白眼', ('check',)]], 'eye-roll: confirmed', sz=52)
TAG_R = P(1200, 170, 610, [ROW1, ['预测', ('colon',), '翻白眼', ('dot',), ('pct', '97%')]], 'Liu Siyu · partner · eye-roll 97%', sz=52)     # rows 22-24
TAG_T = P(1200, 170, 610, [ROW1, ['预测', ('colon',), ('c', '麻烦', RED), ('dot',), ('c', '100%', RED)]], 'prediction: TROUBLE · 100%', sz=52)
_LIST = ['戴', ('colon',), '帽子', ('dot',), '手表', ('dot',), '口罩', ('dot',), '安全', ('dash',)]
_LIST_CUT = (2, 4, 6, 8, 10)                                  # item counts shown after 戴： / 帽子 / 手表 / 口罩 / 安全——
_LIST_EN = ('wear:', 'wear:  hat', 'wear:  hat · watch', 'wear:  hat · watch · face mask', 'wear:  hat · watch · face mask · safety…')
LISTS = [P(1040, 150, 840, [_LIST[:n] if n < 10 else _LIST], en, sz=50, rh=84) for n, en in zip(_LIST_CUT, _LIST_EN)]
LIST_DONE = P(1040, 150, 840, [_LIST[:8] + ['安全帽', ('hat',)]], 'wear:  hat · watch · face mask · HARD HAT', sz=50, rh=84)
HUD_RED = P(1090, 150, 770, [['预测', ('colon',), ('c', '？？？', RED), ('dot',), ('c', '无法预测', RED)]], 'prediction: ???  ·  cannot predict', col=RED, sz=54, rh=84)
_NX = {}
def hud_next(v):
    if v not in _NX: _NX[v] = P(50, 170, 720, [['下一招', ('colon',), '拖鞋'], ['左边', ('dot',), ('pct', v + '秒')]], 'next move: slipper · left side · ' + v + ' s', sz=56, icon=True)
    return _NX[v]

# status corner: 钱够：8天 · 签证：46天   (bottom-left of every through-the-glasses shot)
def status_layer(s=1.0, hl=None):
    f = font('heavy', int(36 * s)); x, h = 44, int(64 * s); y = 836 - h
    segs = [('钱够', 'm'), ('colon', 'm'), ('8天', 'm'), ('dot', None), ('签证', 'v'), ('colon', 'v'), ('46天', 'v')]
    def dr(im, d):
        wd = [(26 * s if a == 'colon' else 42 * s if a == 'dot' else d.textlength(a, font=f)) for a, _ in segs]; w = int(sum(wd) + 44 * s)
        d.rounded_rectangle([x, y, x + w, y + h], int(10 * s), fill=(20, 14, 8, 215), outline=GOLD, width=max(2, int(2 * s)))
        cx = x + 22 * s; cy = y + h / 2
        for (a, g), ww in zip(segs, wd):
            lit = hl is not None and g == hl; c = (255, 255, 235, 255) if lit else ((255, 225, 150, 255) if hl is None else (170, 140, 80, 255))
            if a == 'colon': dot(d, cx + 12 * s, cy - 9 * s, 4 * s, c); dot(d, cx + 12 * s, cy + 9 * s, 4 * s, c)
            elif a == 'dot': dot(d, cx + 21 * s, cy + 1, 5 * s, GOLD)
            else:
                d.text((cx, cy), a, font=f, fill=c, anchor='lm')
                if lit: d.line([(cx, cy + 26 * s), (cx + ww, cy + 26 * s)], fill=GOLD, width=max(3, int(4 * s)))
            cx += ww
    return rgba_layer(dr)
STATUS = status_layer(); STATUS_BIG = {k: status_layer(1.55, k) for k in ('v', 'm')}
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
def pov(img, status=STATUS, a=1.0):
    """through the glasses: soft dark lens edge, gold corner ticks, the lantern icon top-left, the status corner bottom-left."""
    img = img * (1 - LENSV)
    img = comp(img, POVLAY, a)
    return comp(img, status, a) if status is not None else img
def rec_pill(img, t):
    if t < REC_ON: return img
    x, y, w, h = 1510, 54, 350, 84
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 42, fill=(10, 10, 12, 170))
        r = 17 + 1.5 * math.sin(twos(t) * 6)
        d.ellipse([x + 44 - r, y + h / 2 - r, x + 44 + r, y + h / 2 + r], fill=(235, 45, 40, 255))
        d.text((x + 76, y + h / 2), 'REC', font=font('heavy', 40), fill=(255, 255, 255, 255), anchor='lm')
        d.text((x + w - 26, y + h / 2), f'00:{int(t - REC_ON):02d}', font=font('hira', 34), fill=(255, 255, 255, 255), anchor='rm')
    img = comp(img, rgba_layer(dr), 1.0)
    if t - REC_ON < 0.3:
        u = (t - REC_ON) / 0.3; m = np.zeros((H, W), np.float32); cv2.circle(m, (x + 44, int(y + h / 2)), int(16 + 40 * u), 1.0, 3, cv2.LINE_AA)
        img = over(img, np.array([1, 0.35, 0.3], np.float32), m * (1 - u))
    return img

def edges_of(img, mask=None, lo=40, hi=110):
    g = (cv2.cvtColor(np.clip(img, 0, 1), cv2.COLOR_RGB2GRAY) * 255).astype(np.uint8)
    e = cv2.Canny(cv2.GaussianBlur(g, (0, 0), 1.4), lo, hi)
    if mask is not None: e = e * (cv2.dilate(mask.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0)
    return cv2.dilate(e, np.ones((2, 2), np.uint8)).astype(np.float32) / 255
_EC = {}
def lantern_feed(img, key, M, t, rev=None):
    """the Lantern's view of IM[key] (cool dark feed, every line gold).  rev = optional reveal mask (screen): 1 = feed, 0 = the drawing."""
    if key not in _EC: _EC[key] = edges_of(IM[key], None, 30, 90)
    e = cv2.warpAffine(_EC[key], M, (W, H), flags=cv2.INTER_LINEAR)
    feed = (cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)[..., None] * np.array([0.30, 0.42, 0.55], np.float32)) * 2.1 + 0.025
    feed = over(feed, GOLDC, cv2.GaussianBlur(e, (0, 0), 3) * 0.6)
    feed = over(feed, np.array([1.0, 0.92, 0.6], np.float32), e)
    y = int((t * 0.9 % 1.0) * H); m = np.zeros((H, W), np.float32); m[max(0, y - 3):y + 3] = 1
    feed = over(feed, GOLDC, cv2.GaussianBlur(m, (0, 0), 6) * 0.4)
    if rev is None: return np.clip(feed, 0, 1)
    return np.clip(img * (1 - rev[..., None]) + feed * rev[..., None], 0, 1)
def brackets(img, x0, y0, x1, y1, a=1.0, ln=46, col=GOLDC, th=5):
    m = np.zeros((H, W), np.float32)
    for (x, y, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        cv2.line(m, (int(x), int(y)), (int(x + sx * ln), int(y)), 1.0, th, cv2.LINE_AA); cv2.line(m, (int(x), int(y)), (int(x), int(y + sy * ln)), 1.0, th, cv2.LINE_AA)
    return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 5) * 0.8)[..., None] * col * a, 0, 1)

# ------------------------------------------------------------------ cut-outs (GrabCut once, cached in gen/layers/m_*.png)
def gc_mask(key, rect=None, poly=None, name=None, scale=0.5):
    p = G + f'layers/m_{name or key}.png'; os.makedirs(G + 'layers', exist_ok=True)
    if os.path.exists(p) and os.path.getmtime(p) > os.path.getmtime(G + key + '.png'): return (cv2.imread(p, 0) > 127).astype(np.float32)
    im8 = cv2.resize((IM[key] * 255).astype(np.uint8)[..., ::-1], None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    m = np.full(im8.shape[:2], cv2.GC_BGD, np.uint8); bgd = np.zeros((1, 65)); fgd = np.zeros((1, 65))
    if poly is not None:
        pm = np.zeros(im8.shape[:2], np.uint8); cv2.fillPoly(pm, [np.int32(np.array(poly) * scale)], 1)
        m[pm > 0] = cv2.GC_PR_FGD; m[cv2.erode(pm, np.ones((25, 25), np.uint8)) > 0] = cv2.GC_FGD
        cv2.grabCut(im8, m, None, bgd, fgd, 4, cv2.GC_INIT_WITH_MASK)
    else:
        x0, y0, x1, y1 = [int(v * scale) for v in rect]; cv2.grabCut(im8, m, (x0, y0, x1 - x0, y1 - y0), bgd, fgd, 4, cv2.GC_INIT_WITH_RECT)
    mm = ((m == 1) | (m == 3)).astype(np.uint8)
    mm = cv2.morphologyEx(mm, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)); mm = cv2.morphologyEx(mm, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(mm)
    if n > 1: mm = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
    cs, _ = cv2.findContours(mm, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(mm, cs, -1, 1, -1)
    mm = cv2.resize(mm, (IM[key].shape[1], IM[key].shape[0]), interpolation=cv2.INTER_NEAREST)
    cv2.imwrite(p, mm * 255); return mm.astype(np.float32)
M_SIYU = gc_mask('siyu_door', rect=(470, 20, 975, 1023))
def mk_ghost(key, mask):
    ys, xs = np.nonzero(mask); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    return edges_of(IM[key], mask, 30, 90)[y0:y1, x0:x1], mask[y0:y1, x0:x1], IM[key][y0:y1, x0:x1]
def draw_ghost(img, g, cx, cy, height, a=1.0, rot=0.0, flip=False, col=GOLDC, fill=0.2):
    """line-art ghost (edges of a cut-out) centred on (cx, cy), `height` px tall, rotated rigidly."""
    e, m, _ = g
    if flip: e = e[:, ::-1]; m = m[:, ::-1]
    s = height / e.shape[0]; h, w = e.shape
    Mx = cv2.getRotationMatrix2D((w / 2, h / 2), rot, s); Mx[0, 2] += cx - w / 2; Mx[1, 2] += cy - h / 2
    E2 = cv2.warpAffine(np.ascontiguousarray(e), Mx, (W, H), flags=cv2.INTER_LINEAR); M2 = cv2.warpAffine(np.ascontiguousarray(m), Mx, (W, H), flags=cv2.INTER_LINEAR)
    img = over(img, col, M2 * fill * a)
    img = over(img, col, cv2.GaussianBlur(E2, (0, 0), 4) * 0.7 * a)
    return over(img, np.minimum(col * 1.1 + 0.25, 1.0).astype(np.float32), E2 * a)
G_ST = mk_ghost('stance', gc_mask('stance', rect=(150, 10, 1520, 1023)))
G_DG = mk_ghost('dodge', gc_mask('dodge', rect=(280, 30, 1380, 1023)))
G_HT = mk_ghost('hit', gc_mask('hit', rect=(80, 0, 1470, 1023)))
ARM_POLY = [(640, 14), (800, 14), (808, 270), (700, 330), (900, 395), (905, 500), (560, 520), (528, 380), (575, 300), (628, 200)]
def _armmask(): m = np.zeros((1024, 1536), np.uint8); cv2.fillPoly(m, [np.int32(ARM_POLY)], 1); return m.astype(np.float32)
ARM_M = _armmask(); ARM_E = edges_of(IM['siyu_slipper'], ARM_M, 30, 90)
# the flying slipper: the slipper of the impact drawing (hit.png: the same slipper the next cut lands on his face), as a rigid sprite
def _slipper():
    p = G + 'layers/m_slipper.png'
    if os.path.exists(p) and os.path.getmtime(p) > os.path.getmtime(G + 'hit.png'): m = (cv2.imread(p, 0) > 127).astype(np.uint8)
    else:
        im8 = (IM['hit'] * 255).astype(np.uint8)[..., ::-1].copy(); m = np.full(im8.shape[:2], cv2.GC_BGD, np.uint8); bgd = np.zeros((1, 65)); fgd = np.zeros((1, 65))
        cv2.grabCut(im8, m, (660, 285, 300, 600), bgd, fgd, 5, cv2.GC_INIT_WITH_RECT)
        mx, mn = IM['hit'].max(2), IM['hit'].min(2); grey = ((mx - mn) / np.maximum(mx, 1e-3) < 0.2)                # felt grey, not skin
        m = (((m == 1) | (m == 3)) & grey).astype(np.uint8)
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(m)
        m = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8); cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(m, cs, -1, 1, -1)
        cv2.imwrite(p, m * 255)
    ys, xs = np.nonzero(m); x0, x1, y0, y1 = xs.min() - 3, xs.max() + 4, ys.min() - 3, ys.max() + 4
    a = cv2.GaussianBlur(cv2.erode(m[y0:y1, x0:x1], np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 0.8)
    rgb = cv2.resize(IM['hit'][y0:y1, x0:x1], None, fx=0.4, fy=0.4, interpolation=cv2.INTER_AREA); a = cv2.resize(a, None, fx=0.4, fy=0.4, interpolation=cv2.INTER_AREA)
    return np.ascontiguousarray(rgb), np.ascontiguousarray(a)
SLIP_RGB, SLIP_A = _slipper()
def slipper(img, x, y, scale, rot, blur=0):
    rgb, a = SLIP_RGB, SLIP_A
    if blur: rgb = cv2.GaussianBlur(rgb, (0, 0), blur); a = cv2.GaussianBlur(a, (0, 0), blur)
    return paste(img, rgb, a, x, y, scale, rot)
# her palm on the lens: the dark hand of palm.png (luminance key, binary mask), a rigid sprite over the blurred view
def _palm():
    im = IM['palm']; lum = cv2.GaussianBlur(im.mean(2), (0, 0), 3); m = (lum < 0.42).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    m = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8); cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(m, cs, -1, 1, -1)
    return np.clip(im * 1.25 + 0.03, 0, 1), cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2)
PALM_RGB, PALM_A = _palm()
def palm_over(img, dx=0.0, dy=0.0, s=1.3):
    k = W / 1536 * s; M = np.array([[k, 0, W / 2 - k * 768 + dx], [0, k, H / 2 - k * 540 + dy]], np.float32)
    r = cv2.warpAffine(PALM_RGB, M, (W, H), flags=cv2.INTER_LINEAR); a = cv2.warpAffine(PALM_A, M, (W, H), flags=cv2.INTER_LINEAR)[..., None]
    return img * (1 - a) + r * a
def glint(img, M, t, t0, poly, d=0.6, col=GOLDC):
    """a gold glint crossing one lens (source-px polygon)."""
    u = (t - t0) / d
    if u < 0 or u > 1.25: return img
    pl = np.array([pt(M, x, y) for x, y in poly], np.float32)
    lm = np.zeros((H, W), np.float32); cv2.fillPoly(lm, [pl.astype(np.int32)], 1.0, cv2.LINE_AA)
    x0, x1 = pl[:, 0].min(), pl[:, 0].max(); y0, y1 = pl[:, 1].min(), pl[:, 1].max(); wd = x1 - x0
    if u <= 1:
        m = np.zeros((H, W), np.float32); xc = x0 - 0.2 * wd + 1.4 * wd * smooth(u); sl = 0.45 * (y1 - y0)
        for off, th, a in ((0, max(5, int(wd * 0.09)), 1.0), (wd * 0.14, max(2, int(wd * 0.03)), 0.7)):
            cv2.line(m, (int(xc + off + sl), int(y0 - 10)), (int(xc + off - sl), int(y1 + 10)), a, th, cv2.LINE_AA)
        m = cv2.GaussianBlur(m, (0, 0), 1.5) * lm
        img = np.clip(img + (m * 0.95 + cv2.GaussianBlur(m, (0, 0), 7) * 0.5 * lm)[..., None] * col, 0, 1)
    if 0.75 <= u <= 1.25:
        k = (u - 0.75) / 0.5; s_ = np.zeros((H, W), np.float32); star(s_, x1 - wd * 0.08, y0 + (y1 - y0) * 0.22, 40 * math.sin(math.pi * k), 0.0)
        img = np.clip(img + (s_ + cv2.GaussianBlur(s_, (0, 0), 5) * 0.8)[..., None] * col, 0, 1)
    return img
def lens_hud(img, M, poly, t, a=0.5, n=3):
    """what the HUD looks like from outside: a few small gold bars glowing in the outer corner of a lens."""
    pl = np.array([pt(M, x, y) for x, y in poly], np.float32); x0, x1 = pl[:, 0].min(), pl[:, 0].max(); y0, y1 = pl[:, 1].min(), pl[:, 1].max()
    m = np.zeros((H, W), np.float32); r = np.random.default_rng(7)
    for i in range(n):
        yy = y0 + (y1 - y0) * (0.62 + 0.11 * i); ln = (x1 - x0) * r.uniform(0.14, 0.3)
        cv2.line(m, (int(x0 + (x1 - x0) * 0.1), int(yy)), (int(x0 + (x1 - x0) * 0.1 + ln), int(yy)), 1.0, max(2, int((y1 - y0) * 0.028)), cv2.LINE_AA)
    return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 3) * 0.6)[..., None] * GOLDC * a, 0, 1)
LENS_L = [(552, 392), (715, 392), (715, 496), (552, 496)]; LENS_R = [(812, 380), (998, 380), (998, 490), (812, 490)]      # logan_on (viewer's left / right lens)
LENS_S = [(560, 438), (770, 438), (770, 528), (560, 528)]                                                                # siyu_wears, the lens by the module

# ------------------------------------------------------------------ the phone (drawn in code: the whole handset)
UW, UH = 704, 1446
TITLE_LINES = ['《我的合伙人被四个人', '打了。我只拍到一半。》']
def ui_post(t):
    def dr(im, d):
        d.rectangle([0, 0, UW, 150], fill=(250, 250, 252)); d.line([(0, 150), (UW, 150)], fill=(220, 220, 226), width=2)
        d.line([(52, 60), (30, 84), (52, 108)], fill=(60, 60, 70), width=6, joint='curve')
        d.text((UW / 2, 84), '发布视频', font=font('heavy', 54), fill=(30, 30, 36), anchor='mm')
        d.rounded_rectangle([40, 190, UW - 40, 520], 22, fill=(52, 54, 62))                                          # the clip: a plain dark thumbnail
        d.polygon([(UW / 2 - 34, 310), (UW / 2 - 34, 400), (UW / 2 + 46, 355)], fill=(235, 235, 240))
        d.rounded_rectangle([UW - 178, 452, UW - 60, 500], 12, fill=(20, 20, 24)); d.text((UW - 119, 476), '0:47', font=font('hira', 32), fill=(240, 240, 244), anchor='mm')
        d.text((44, 580), '标题', font=font('hei', 34), fill=(140, 140, 150), anchor='lm')
        d.rounded_rectangle([40, 612, UW - 40, 800], 18, fill=(255, 255, 255), outline=(214, 214, 222), width=2)
        for i, s_ in enumerate(TITLE_LINES): d.text((62, 668 + i * 74), s_, font=font('hei', 56), fill=(24, 24, 30), anchor='lm')
        done = t >= POSTED
        bx0, by0, bx1, by1 = 70, 860, UW - 70, 990
        if not done:
            press = TAP <= t < POSTED
            d.rounded_rectangle([bx0, by0, bx1, by1], 65, fill=(200, 50, 60) if press else (238, 64, 76))
            d.text((UW / 2, (by0 + by1) / 2), '发布', font=font('heavy', 68), fill=(255, 255, 255), anchor='mm')
            if press:
                u = (t - TAP) / (POSTED - TAP); r = 30 + 120 * u
                d.ellipse([UW / 2 - r, (by0 + by1) / 2 - r, UW / 2 + r, (by0 + by1) / 2 + r], outline=(255, 255, 255), width=6)
        else:
            d.rounded_rectangle([bx0, by0, bx1, by1], 65, fill=(232, 240, 234), outline=(90, 180, 120), width=4)
            tw = d.textlength('已发布', font=font('heavy', 68)); x0 = UW / 2 - (tw + 80) / 2
            d.text((x0, (by0 + by1) / 2), '已发布', font=font('heavy', 68), fill=(50, 140, 84), anchor='lm')
            _check(d, x0 + tw + 22, (by0 + by1) / 2 - 28, 54, (50, 160, 90), 10)
    im = Image.new('RGB', (UW, UH), (242, 242, 246)); dr(im, ImageDraw.Draw(im)); return im
_PH_A = None
def phone_over(bg, ui, cx, top, wpx, rot=0.0):
    global _PH_A
    bw, bh = UW + 44, UH + 44
    body = Image.new('RGB', (bw, bh), (12, 12, 14)); body.paste(ui, (22, 22))
    ImageDraw.Draw(body).rounded_rectangle([0, 0, bw - 1, bh - 1], 84, outline=(70, 72, 80), width=5)
    if _PH_A is None:
        m = Image.new('L', (bw, bh), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, bw - 1, bh - 1], 84, fill=255)
        sm = Image.new('L', (bw, bh), 255); ImageDraw.Draw(sm).rounded_rectangle([22, 22, bw - 23, bh - 23], 64, fill=0)
        _PH_A = (np.array(m).astype(np.float32) / 255, np.array(sm).astype(np.float32) / 255)
    b = np.array(body).astype(np.float32) / 255; b = b * (1 - _PH_A[1][..., None]) + np.array([0.05, 0.05, 0.06], np.float32) * _PH_A[1][..., None]
    k = wpx / bw
    Mx = cv2.getRotationMatrix2D((bw / 2, 0), rot, k); Mx[0, 2] += cx - bw / 2; Mx[1, 2] += top
    lay = cv2.warpAffine(b, Mx, (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR); a = cv2.warpAffine(_PH_A[0], Mx, (W, H), flags=cv2.INTER_LINEAR)
    shd = cv2.GaussianBlur(np.roll(np.roll(a, 18, 0), 14, 1), (0, 0), 16)[..., None] * 0.65
    out = bg * (1 - shd); a = a[..., None]
    return out * (1 - a) + lay * a
_BL = {}
def blurred(key, c, sig=14, dark=0.6):
    kk = (key, c, sig, dark)
    if kk not in _BL: _BL[kk] = view(cv2.GaussianBlur(IM[key], (0, 0), sig) * dark, *c)[0]
    return _BL[kk]

# ------------------------------------------------------------------ shots.  Cameras: (centre x, centre y, zoom) in source px of the 1536x1024 drawings.
PD = ((738, 332, 1.45), (742, 326, 1.5))                 # his POV of 丝雨 in the doorway, rows 4-7 (one slow drift across the whole run)
def pd_cam(t): return [lerp(PD[0][i], PD[1][i], clamp01((t - ROLL0) / (INN0 - ROLL0))) for i in range(3)]
def day_card(img, t, t0):
    a = smooth((t - t0 - 0.25) / 0.35) * (1 - smooth((t - (DOOR0 - 0.45)) / 0.3))
    if a <= 0: return img
    def dr(im, d):
        f = font('kai', 124); wa, wb = d.textlength('星期四', font=f), d.textlength('早上', font=f); x0 = 1330 - (wa + wb + 90) / 2; y = 330
        d.text((x0, y), '星期四', font=f, fill=CREAM, anchor='lm'); dot(d, x0 + wa + 45, y + 6, 11, GOLD); d.text((x0 + wa + 90, y), '早上', font=f, fill=CREAM, anchor='lm')
        d.text((1330, y + 104), 'Thursday  ·  morning', font=font('song', 44), fill=(235, 228, 215, 255), anchor='mm')
    lay = rgba_layer(dr); sh = cv2.GaussianBlur(lay[..., 3], (0, 0), 8)
    img = img * (1 - np.clip(sh * 0.8, 0, 1)[..., None] * a)
    return comp(img, lay, a)
def S_est(t, t0):
    img, M = mv(IM['room'], (480, 500, 1.6), (480, 480, 1.66), U('est', t))
    for k in (KNOCK, KNOCK + 0.28, KNOCK + 0.56):
        if 0 <= t - k < 0.2: img = emph_marks(img, 1800, 380, 90, t, 0.9, col=(1, 1, 1))
    img = pov(img)
    return day_card(img, t, t0)
def S_door(t, t0):
    tt = t - t0
    img, M = mv(IM['siyu_door'], (760, 512, 1.0), (760, 492, 1.05), U('door', t))
    fm = cv2.warpAffine(M_SIYU, M, (W, H), flags=cv2.INTER_LINEAR)
    wipe = clamp01((t - FILL0) / 0.6); yy = np.arange(H, dtype=np.float32)[:, None]
    rev = fm * (yy > wipe * (H + 40) - 20)                                  # the gold wireframe fills in to her, top to bottom
    if wipe < 1: img = lantern_feed(img, 'siyu_door', M, t, rev=rev.astype(np.float32))
    x0, y0 = pt(M, 520, 30); x1, y1 = pt(M, 940, 1000)
    img = brackets(img, x0, y0, x1, min(y1, 820), a=min(1, tt / 0.2) * (1 - 0.6 * smooth((t - TAG0 - 0.8) / 0.5)))
    img = pov(img)
    return card_in(img, TAG_A, t, TAG0, (1575, 270))
def S_two(t, t0):
    src = IM['two_shot'] if flap('02', t) else IM['two_shot_c']
    img, M = mv(src, (768, 512, 1.0), (750, 420, 1.14), U('two', t))
    return sparkle_glint(img, *pt(M, 492, 160), t, L['02'] + wi('02', 4), 44)
A_W = ((768, 512, 1.0), (768, 496, 1.04)); A_C = ((724, 250, 1.62), (724, 244, 1.7))
def S_arms(t, t0):
    img, M = mv(lids('logan_arms', t, '03'), *A_W, U('arms', t)); return img
def S_arms2(t, t0):
    u = smooth(clamp01((t - t0) / 0.16)); a, b, c = A_W[1], A_C[0], A_C[1]          # not a cut: a snap push-in on the wrong verb
    img, M = mv(lids('logan_arms', t, '03'), [lerp(a[i], b[i], u) for i in range(3)], c, U('arms2', t) if u >= 1 else 0)
    if t - t0 < 0.5: m_, c_ = focus_lines(t, alpha=0.3, seed=9, inner=(0.92, 0.9)); img = over(img, c_, m_)
    return sparkles(img, t, 10, 12, (200, 60, 1720, 760), 10, 30, (1, 0.95, 0.75))
def _pd(t, key='siyu_door', lid=None, sh=(0, 0)):
    src = IM[key + '_o'] if (lid and flap(lid, t)) else IM[key]
    return view(src, *pd_cam(t), sh=sh)
def S_roll(t, t0):
    rolling = ROLL_T <= t < ROLL_T + 0.62
    img, M = view(IM['siyu_door_roll'] if rolling else (IM['siyu_door_o'] if flap('04', t) else IM['siyu_door']), *pd_cam(t))
    img = pov(img)
    if t < TICK: img = comp(img, TAG_B, 1.0)
    else:
        img = comp(img, TAG_OK, 1.0)
        if t - TICK < 0.25: img = flash(img, 0.18 * (1 - (t - TICK) / 0.25), (1.0, 0.85, 0.4))
    return card_in(img, CARD_DAI, t, CARDD, (405, 360))
def _list(img, t):
    n = sum(1 for x in ITEMS if t >= x)
    if t >= HATDONE: return comp(img, LIST_DONE, 1.0)
    return comp(img, LISTS[n - 1], 1.0) if n else img
def S_list(t, t0):
    img, M = _pd(t)
    img = pov(img)
    if t < CARDD_END: img = comp(img, CARD_DAI, 1.0)
    return _list(img, t)
RD = ((770, 540, 1.38), (770, 532, 1.46))
def S_read(t, t0):
    img, M = mv(lids('logan_on', t, '05'), *RD, U('read', t))
    img = lens_hud(img, M, LENS_L, t, 0.55); img = lens_hud(img, M, LENS_R, t, 0.3, 3)
    return img
def S_list2(t, t0):
    img, M = _pd(t, lid='06')
    return _list(pov(img), t)
def S_palm(t, t0):
    u = clamp01((t - t0) / 0.09)                                            # the hand arrives in two frames: big, then flat on the lens
    img, M = _pd(t, sh=shake(t, t0 + 0.08, 14, 0.3, 3))
    img = cv2.GaussianBlur(img, (0, 0), 9) * 0.6
    img = palm_over(img, dx=(1 - u) * 500, dy=(1 - u) * 260, s=1.3 + 0.25 * (1 - u))
    img = img * (0.8 if u >= 1 else 0.9)
    return _list(pov(img), t)
def blush(img, M, a):
    m = np.zeros((H, W), np.float32)
    for x, y in ((678, 214), (740, 214)):
        sx, sy = pt(M, x, y); cv2.ellipse(m, (int(sx), int(sy)), (int(15 * M[0, 0]), int(7 * M[0, 0])), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
    return over(img, np.array([0.95, 0.45, 0.45], np.float32), cv2.GaussianBlur(m, (0, 0), 5) * 0.5 * a)
def S_hat(t, t0):
    u = clamp01((t - t0) / PALM_OFF)
    img, M = _pd(t)
    img = blush(img, M, smooth((t - t0 - 0.2) / 0.3))
    if u < 1:                                                               # the palm slides off, rigid: down and to the right
        bg = img * (0.6 + 0.4 * u)
        img = palm_over(bg, dx=ease_io(u) * 1500, dy=ease_io(u) * 700, s=1.3)
    img = _list(pov(img), t)
    if 0 <= t - HATDONE < 0.25: img = flash(img, 0.15 * (1 - (t - HATDONE) / 0.25), (1.0, 0.85, 0.4))
    return card_in(img, CARD_HAT, t, CARDHAT, (365, 295))
def S_inn(t, t0):
    img, M = mv(lids('logan_on', t, '07'), (585, 545, 1.32), (585, 539, 1.37), U('inn', t))
    img = sparkles(img, t, 6, 31, (1560, 50, 1900, 330), 10, 26, (1, 1, 1))
    return comp(img, CARD_HAT, 1.0) if t >= CARDHAT else img
def S_two8(t, t0):
    src = IM['two_shot'] if flap('08', t) else IM['two_shot_c']
    img, M = mv(src, (930, 430, 1.28), (944, 420, 1.34), U('two8', t)); return img
SL = ((768, 432, 1.0), (784, 432, 1.03))
def _arm_ghost(img, M, k, a):
    """the gold ghost of her arm finishing the throw: her own arm + slipper line art, rotated rigidly about the shoulder."""
    sx, sy = pt(M, 885, 445); ang = 58 * k; s = M[0, 0]
    R = cv2.getRotationMatrix2D((885, 445), ang, 1.0); A3 = np.vstack([M, [0, 0, 1]]) @ np.vstack([R, [0, 0, 1]])
    e = cv2.warpAffine(ARM_E, A3[:2].astype(np.float32), (W, H), flags=cv2.INTER_LINEAR); m = cv2.warpAffine(ARM_M, A3[:2].astype(np.float32), (W, H), flags=cv2.INTER_LINEAR)
    img = over(img, GOLDC, cv2.GaussianBlur(e, (0, 0), 4) * 0.7 * a)
    return over(img, np.array([1.0, 0.95, 0.7], np.float32), e * a)
SLIP_FROM = (720, 150); SLIP_TO = (330, 640)
def _path(img, M, k, a):
    """the predicted flight: a dashed gold arc from her hand to where his LEFT ear is (screen left), and a target ring there."""
    p0 = np.array(pt(M, *SLIP_FROM)); p2 = np.array(SLIP_TO, np.float32); p1 = np.array([p0[0] - 60, p2[1] - 40]); m = np.zeros((H, W), np.float32)
    n = int(40 * k)
    for i in range(0, n, 2):
        u0, u1 = i / 40, (i + 1) / 40
        q = [(1 - u) ** 2 * p0 + 2 * u * (1 - u) * p1 + u * u * p2 for u in (u0, u1)]
        cv2.line(m, tuple(int(v) for v in q[0]), tuple(int(v) for v in q[1]), 1.0, 6, cv2.LINE_AA)
    if k >= 1:
        r = 62 + 6 * math.sin(twos(0) * 9); cv2.circle(m, (int(p2[0]), int(p2[1])), 62, 1.0, 5, cv2.LINE_AA); cv2.circle(m, (int(p2[0]), int(p2[1])), 22, 1.0, 4, cv2.LINE_AA)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): cv2.line(m, (int(p2[0] + dx * 74), int(p2[1] + dy * 74)), (int(p2[0] + dx * 100), int(p2[1] + dy * 100)), 1.0, 5, cv2.LINE_AA)
    return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 5) * 0.8)[..., None] * GOLDC * a, 0, 1)
def _count(t): return f'{max(0.0, min(0.7, THROW - twos(t))):.1f}'
def S_slip(t, t0):
    img, M = mv(IM['siyu_slipper'], *SL, U('slip', t))
    if t >= HUDN:
        k = ease_out(clamp01((twos(t) - HUDN - 0.25) / 0.7)); a = min(1, (t - HUDN) / 0.15)
        img = _arm_ghost(img, M, k, 0.95 * a); img = _path(img, M, clamp01((t - HUDN - 0.3) / 0.6), a)
    img = pov(img)
    return card_in(img, hud_next(_count(t)), t, HUDN, (410, 300))
def S_fly(t, t0):
    u = clamp01((t - t0) / (DODGE0 - FLY0))
    img = blurred('siyu_slipper', SL[1], 10, 0.75).copy()
    m_, c_ = focus_lines(t, n=90, alpha=0.55, seed=4, inner=(0.5, 0.42), cx=SLIP_TO[0] + 200, cy=SLIP_TO[1] - 80); img = over(img, c_, m_)
    p0 = (960 + (SLIP_FROM[0] - SL[1][0]) * 1.29, 540 + (SLIP_FROM[1] - SL[1][1]) * 1.29)
    x = lerp(p0[0], SLIP_TO[0] - 260, u ** 1.3); y = lerp(p0[1], SLIP_TO[1] - 60, u ** 1.3)
    img = slipper(img, x, y, 0.9 + 3.4 * u ** 1.5, 30 + 400 * u, blur=0.6 + 1.6 * u)
    img = pov(img)
    return comp(img, hud_next('0.0'), 1.0)
def S_dodge(t, t0):
    tt = t - t0
    img, M = mv(IM['dodge'], (790, 512, 1.06), (768, 512, 1.0), ease_out(clamp01(tt / 0.3)), sh=shake(t, t0, 26, 0.35, 6))
    if tt < 0.3:
        m = np.zeros((H, W), np.float32); sx, sy = pt(M, 1190, 200); star(m, sx, sy, 170 * math.sin(math.pi * clamp01(tt / 0.3)), 0.4)
        img = over(img, np.ones(3, np.float32), m * 0.9)
        m_, c_ = speed_lines_h(t, n=30, alpha=0.4 * (1 - tt / 0.3), seed=5); img = over(img, c_, m_)
    img = sparkle_glint(img, *pt(M, 1050, 190), t, L['10'] + 0.1, 70)
    return img
def S_stance(t, t0):
    tt = t - t0
    img, M = mv(IM['stance'], (768, 512, 1.0), (800, 500, 1.07), U('stance', t), sh=shake(t, t0, 10, 0.25, 2))
    if tt < 0.3: m_, c_ = focus_lines(t, alpha=0.35 * (1 - tt / 0.3), seed=2, inner=(0.9, 0.88)); img = over(img, c_, m_)
    return sparkle_glint(img, *pt(M, 1440, 500), t, t0 + 0.9, 50)
def S_hand(t, t0):
    img, M = mv(IM['handoff'], (768, 512, 1.0), (960, 500, 1.6), ease_io(clamp01((t - t0 - 0.35) / 1.3)))
    return sparkle_glint(img, *pt(M, 1026, 482), t, t0 + 1.6, 60)
def S_fly2(t, t0):
    u = clamp01((t - t0) / (HIT0 - FLY2_0))
    img = blurred('siyu_slipper', (880, 420, 1.3), 16, 0.8).copy()
    m_, c_ = focus_lines(t, n=120, alpha=0.7, seed=8, inner=(0.36 + 0.3 * u, 0.3 + 0.3 * u)); img = over(img, c_, m_)
    return slipper(img, 960, 500, 0.8 + 6.0 * u ** 1.6, 150 + 210 * u, blur=0.6 + 2.0 * u)
def S_hit(t, t0):
    tt = t - t0; f = int(round(tt * FPS))
    img, M = mv(IM['hit'], (768, 560, 1.22), (768, 540, 1.08), ease_out(clamp01(tt / 0.35)), sh=shake(t, t0, 40, 0.45, 9))
    if f < 2: return invert_impact(img)
    if tt < 0.5: m_, c_ = focus_lines(t, alpha=0.6 * (1 - tt / 0.5), seed=6, inner=(0.75, 0.7)); img = over(img, c_, m_)
    k = back_out(clamp01((tt - 0.08) / 0.18))
    return fx_text(img, '啪！', 1500, 250, int(250 * (0.6 + 0.4 * k)), a=min(1, k * 1.5), col=(255, 235, 120, 255), edge=(60, 20, 10, 255), rot=-12)
def S_floor(t, t0):
    tt = t - t0
    img, M = mv(IM['floor'], (700, 500, 1.0), (680, 480, 1.06), U('floor', t), sh=shake(t, t0, 22, 0.4, 3))
    for i in range(3):                                                      # three small dizzy stars circling over his head
        ang = twos(t) * 5 + i * 2.1; m = np.zeros((H, W), np.float32); sx, sy = pt(M, 420 + 110 * math.cos(ang), 96 + 26 * math.sin(ang))
        star(m, sx, sy, 22, ang); img = over(img, np.array([1.0, 0.9, 0.45], np.float32), m)
    return img
HO = ((330, 560, 2.1), (560, 330, 1.42), (575, 310, 1.5))
def S_holds(t, t0):
    u = smooth(clamp01((t - t0 - 0.8) / 0.55)); a, b, c = HO; v = ease_io(clamp01((t - t0 - 1.35) / max(0.1, shot_end('holds') - t0 - 1.35)))
    img, M = mv(lids('siyu_holds', t, '13'), [lerp(a[i], b[i], u) for i in range(3)], c, v if u >= 1 else 0)   # one move: the glasses in her hand, then up to her face
    return sparkle_glint(img, *pt(M, 380, 548), t, t0 + 0.3, 40)
def S_floor2(t, t0):
    img, M = mv(IM['floor'], (640, 340, 1.3), (640, 330, 1.36), U('floor2', t))
    return card_in(img, CARD_ZHAI, t, CARDZ, (1435, 290))
def S_wears(t, t0):
    img, M = mv(IM['siyu_wears'], (790, 500, 1.0), (790, 490, 1.06), U('wears', t))
    return glint(img, M, t, SCAN_T, LENS_S, 0.5)
def S_hpov(t, t0):
    """her view through his glasses: Logan (on the floor) as a gold wireframe; the forecast ghosts scatter five ways; the HUD goes red."""
    tt = t - t0
    img, M = mv(IM['floor'], (700, 500, 1.02), (700, 490, 1.06), U('hpov', t))
    img = lantern_feed(img, 'floor', M, t)
    if t >= SCAT:
        k = ease_out(clamp01((twos(t) - SCAT) / 0.7)); r = np.random.default_rng(fr(twos(t)) // 3)
        for i, (g, ang, dist, hgt, rot, fl) in enumerate(((G_ST, 200, 560, 420, -12, False), (G_DG, 325, 520, 430, 10, False), (G_HT, 28, 600, 330, 8, False),
                                                           (G_ST, 100, 330, 360, 18, True), (G_DG, 262, 360, 380, -20, True))):
            cx = 800 + math.cos(math.radians(ang)) * dist * k * 1.25; cy = 400 + math.sin(math.radians(ang)) * dist * k * 0.5
            fl_ = 0.35 + 0.65 * (r.uniform() > 0.25)
            img = draw_ghost(img, g, cx, cy, hgt * (0.5 + 0.5 * k), a=0.9 * fl_ * min(1, (t - SCAT) / 0.1), rot=rot * k, flip=fl, col=np.array([1.0, 0.72, 0.3], np.float32), fill=0.12)
    img = pov(img)
    if t >= REDHUD:
        gl = (t - REDHUD) < 0.3 and (fr(t) % 2 == 0)
        img = card_in(img, HUD_RED, t, REDHUD, (1475, 230), a=0.5 if gl else 1.0)
        if (t - REDHUD) < 0.3: img = flash(img, 0.12 * (1 - (t - REDHUD) / 0.3), (1.0, 0.2, 0.15))
    return img
def S_wears2(t, t0):
    img, M = mv(lids('siyu_wears', t, '16'), (790, 520, 1.22), (790, 512, 1.3), U('wears2', t)); return img
def S_hpov2(t, t0):
    """she looks round his room; the only thing the HUD still shows her is the status corner, which she reads out."""
    img, M = mv(IM['room'], (440, 470, 1.75), (520, 500, 1.75), U('hpov2', t))
    img = pov(img, status=None)
    k = back_out(clamp01((t - t0 - 0.15) / 0.25), 1.4)
    hl = 'v' if t < L['17'] + wi('17', 2) - 0.1 else 'm'
    if k < 1: img = comp(img, STATUS, 1.0)
    else: img = comp(img, STATUS_BIG[hl], 1.0)
    return card_in(img, CARD_VISA, t, CARDV, (1440, 285))
def S_sit(t, t0):
    img, M = mv(IM['logan_sit'], (900, 520, 1.0), (1010, 500, 1.13), U('sit', t)); return vig(img, 0.25)
def S_ask(t, t0):
    img, M = mv(lids('siyu_holds', t, '19'), (540, 400, 1.3), (552, 384, 1.37), U('ask', t)); return img
def S_give(t, t0):
    img, M = mv(IM['handoff'], (1010, 520, 1.36), (560, 500, 1.36), ease_io(clamp01((t - t0 - 0.2) / 1.5))); return img
def S_on(t, t0):
    img, M = mv(lids('logan_on', t, '21'), (770, 480, 1.0), (770, 468, 1.08), U('on', t))
    img = glint(img, M, t, BOOT, LENS_L, 0.5); img = glint(img, M, t, BOOT + 0.12, LENS_R, 0.5)
    return img
def S_her(t, t0):
    img, M = mv(lids('siyu_holds', t, '22'), (594, 244, 2.0), (594, 240, 2.08), U('her', t)); return img
def S_post(t, t0):
    tt = t - t0
    bg = blurred('siyu_phone', (700, 480, 1.2), 16, 0.4)
    img = phone_over(bg, ui_post(t), 960, 30 + (1 - back_out(clamp01(tt / 0.25), 1.2)) * 500, 556 * (1 + 0.012 * clamp01(tt / 3)), -2.0)
    if POSTED <= t < POSTED + 0.5: img = sparkles(img, t, 8, 3, (620, 560, 1300, 800), 10, 30, (0.6, 1, 0.7))
    return img
RC = ((620, 430, 1.08), (604, 410, 1.14), (592, 396, 1.2))
def _rec(t, name, a, b, lid):
    hand = (math.sin(twos(t) * 5) * 3, math.cos(twos(t) * 4) * 3)
    img, M = mv(lids('siyu_phone', t, lid), a, b, U(name, t), sh=hand)
    return pov(img), M
def S_rec(t, t0):
    img, M = _rec(t, 'rec', RC[0], RC[1], '23')
    img = card_in(img, TAG_R, t, t0 + 0.2, (1505, 290))
    if 0 <= t - REC_ON < 0.5: img = emph_marks(img, *pt(M, 420, 300), 60, t, 0.9, col=(1, 1, 1))
    return rec_pill(img, t)
def S_log23(t, t0):
    img, M = mv(IM['logan_on'], (770, 530, 1.22), (770, 522, 1.3), U('log23', t))
    img = lens_hud(img, M, LENS_L, t, 0.5); img = lens_hud(img, M, LENS_R, t, 0.28, 3)
    return rec_pill(img, t)
def S_trip(t, t0):
    img, M = _rec(t, 'trip', RC[1], RC[2], '24')
    if t < TAGRW: img = comp(img, TAG_R, 1.0)
    elif t < TAGRW + 0.3:                                                   # the tag rewrites itself: three frames of static, then the new line
        img = comp(img, TAG_R if fr(t) % 2 else TAG_T, 0.55); img = flash(img, 0.08, (1.0, 0.3, 0.2))
    else: img = comp(img, TAG_T, 1.0)
    img = card_in(img, CARD_SUCAI, t, CARDS, (1485, 635))
    return rec_pill(img, t)
def S_ohno(t, t0):
    img, M = mv(lids('logan_on', t, '25'), (770, 570, 1.5), (770, 566, 1.6), U('ohno', t))
    for pl in (LENS_L, LENS_R):                                             # gold on the lenses: the tag, seen from outside
        q = np.array([pt(M, x, y) for x, y in pl], np.int32); m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [q], 1.0, cv2.LINE_AA)
        img = np.clip(img + cv2.GaussianBlur(m, (0, 0), 6)[..., None] * GOLDC * 0.3, 0, 1)
        img = lens_hud(img, M, pl, t, 0.75, 3)
    img = sweat_drop(img, *pt(M, 945, 322), 34 * M[0, 0] / 1.9, smooth((t - t0 - 0.15) / 0.25))
    return rec_pill(img, t)
BLACK = np.zeros((H, W, 3), np.float32)
TITLE = shadowed([('未完待续……', 'kai', 110, (W / 2, H * 0.4), CREAM),
                  ('第5集：《四川》（上）', 'heavy', 84, (W / 2, H * 0.58), (255, 205, 90, 255)),
                  ('To be continued…  Episode 5: "Sichuan" (Part 1)', 'song', 40, (W / 2, H * 0.69), (225, 225, 230, 255))])
WORDS = [('打针', 'dǎzhēn', 'to get a shot'), ('屁股', 'pìgu', 'butt'), ('冰', 'bīng', 'ice'), ('有病', 'yǒu bìng', 'sick; "you\'re nuts"'), ('听懂', 'tīngdǒng', 'to understand (by ear)'),
         ('关心', 'guānxīn', 'to care about'), ('看热闹', 'kàn rènao', 'to watch the drama'), ('帽子', 'màozi', 'hat'), ('免费', 'miǎnfèi', 'free of charge'),
         ('坏了', 'huài le', 'broken'), ('股份', 'gǔfèn', 'shares, equity'), ('没人要', 'méi rén yào', 'nobody wants it'), ('滚', 'gǔn', 'get lost'), ('着火', 'zháohuǒ', 'on fire'),
         ('房租', 'fángzū', 'rent'), ('九', 'jiǔ', 'nine'), ('酒', 'jiǔ', 'alcohol'), ('干杯', 'gānbēi', 'cheers'),
         ('挨打', 'ái dǎ', 'to get beaten up'), ('相信', 'xiāngxìn', 'to believe'), ('吐', 'tù', 'to throw up'), ('脱', 'tuō', 'take off (clothes)'), ('眼镜', 'yǎnjìng', 'glasses'),
         ('客户', 'kèhù', 'client'), ('单程', 'dānchéng', 'one-way'), ('修', 'xiū', 'to fix'), ('修好了', 'xiū hǎo le', 'fixed'),
         ('活了', 'huó le', 'alive'), ('签证', 'qiānzhèng', 'visa'), ('戴', 'dài', 'wear (glasses, hats)'), ('穿', 'chuān', 'wear (clothes)'), ('摘', 'zhāi', 'take off (glasses)'),
         ('拖鞋', 'tuōxié', 'slippers'), ('休息', 'xiūxi', 'to rest'), ('素材', 'sùcái', 'footage, material'), ('城市', 'chéngshì', 'city')]      # every gold word of the episode, scenes 1-5 in order
def mk_endcard(k):
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im, 'RGBA')
    for y in range(H): d.line([(0, y), (W, y)], fill=(int(16 + 10 * y / H), int(18 + 12 * y / H), int(34 + 26 * y / H), 255))
    d.text((W / 2 - 40, 78), '第4集', font=font('heavy', 62), fill=(255, 205, 90, 255), anchor='rm'); d.ellipse([W / 2 - 8, 70, W / 2 + 8, 86], fill=(255, 205, 90, 255))
    d.text((W / 2 + 40, 78), '金色词汇', font=font('heavy', 62), fill=(255, 205, 90, 255), anchor='lm')
    d.text((W / 2, 138), 'Episode 4 · gold words', font=font('song', 34), fill=(210, 210, 225, 255), anchor='mm')
    for i, (zh, py, en) in enumerate(WORDS):
        if i >= k: break
        x = 42 + (i // 9) * 462; y = 184 + (i % 9) * 98
        d.rounded_rectangle([x, y, x + 446, y + 88], 16, fill=(255, 250, 242, 30), outline=(230, 180, 70, 160), width=2)
        d.text((x + 18, y + 44), zh, font=font('heavy', 48), fill=(255, 205, 90, 255), anchor='lm')
        tx = x + 18 + max(104, d.textlength(zh, font=font('heavy', 48))) + 16
        d.text((tx, y + 27), py, font=font('song', 33), fill=(245, 245, 250, 255), anchor='lm')
        d.text((tx, y + 63), en, font=font('song', 24), fill=(200, 205, 225, 255), anchor='lm')
    return np.array(im).astype(np.float32) / 255
ENDCARDS = [mk_endcard(k) for k in range(len(WORDS) + 1)]
def S_title(t, t0): return comp(BLACK.copy(), TITLE, smooth((t - t0 - 0.15) / 0.5))
def S_endc(t, t0):
    k = min(len(WORDS), int((t - t0 - 0.25) / 0.085) + 1) if t - t0 > 0.25 else 0
    img = ENDCARDS[k]
    img = sparkles(img.copy(), t, 10, 41, (60, 200, 1860, 1040), 6, 16, (1, 0.85, 0.45)) if k == len(WORDS) else img
    return img * (1 - smooth((t - (TITLE0 - 0.3)) / 0.3))

FN = {'est': S_est, 'door': S_door, 'two': S_two, 'arms': S_arms, 'arms2': S_arms2, 'roll': S_roll, 'list': S_list, 'read': S_read, 'list2': S_list2, 'palm': S_palm,
      'hat': S_hat, 'inn': S_inn, 'two8': S_two8, 'slip': S_slip, 'fly': S_fly, 'dodge': S_dodge, 'stance': S_stance, 'hand': S_hand, 'fly2': S_fly2, 'hit': S_hit,
      'floor': S_floor, 'holds': S_holds, 'floor2': S_floor2, 'wears': S_wears, 'hpov': S_hpov, 'wears2': S_wears2, 'hpov2': S_hpov2, 'sit': S_sit, 'ask': S_ask,
      'give': S_give, 'on': S_on, 'her': S_her, 'post': S_post, 'rec': S_rec, 'log23': S_log23, 'trip': S_trip, 'ohno': S_ohno,
      'black': lambda t, t0: BLACK, 'title': S_title, 'endc': S_endc}

def frame(t):
    name, t0 = shot_at(t)
    img = FN[name](t, t0)
    if name in ('black', 'title', 'endc'): out = np.clip(img, 0, 1)
    else: out = finish(img) * smooth(min(1.0, t / 0.5 + 0.2))       # short lift at the very start; hard cut to black at BLACK0
    return out * smooth(min(1.0, (T_END - t) / 0.6))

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
