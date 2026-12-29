# Ep05 scene 2 renderer ("微辣", the hotpot restaurant: script rows 1-21).  Pipeline copied from ep04/scene5/scripts/render.py (HUD panel, POV frame,
# phone, cards); the status corner follows ep04/scene4 (ep05/ref/README.md), the counter ep04/scene2.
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


KEYS = ['wide', 'boss_arms', 'two_a', 'boss_lean', 'logan_pinch', 'pot', 'boss_tip', 'chop_handoff', 'boss_count', 'logan_thumb', 'pov_food', 'logan_lump',
        'logan_eat', 'logan_red', 'logan_drink', 'boss_laugh', 'boss_film', 'wrist', 'stomach', 'logan_blank']
IM = {}
for k in KEYS:
    if not os.path.exists(G + k + '.png'): print('MISSING KEY', k)
    IM[k] = rd(G + (k if os.path.exists(G + k + '.png') else 'pot') + '.png')
OPEN = {'boss_arms': 'arms_open', 'boss_count': 'count_open', 'logan_thumb': 'thumb_open', 'logan_lump': 'lump_open'}
for k, pk in OPEN.items(): IM[k + '_o'] = patch_on(IM[k], pk)
IM['two_a_o'] = patch_on(IM['two_a'], 'hurt_open')                      # row 3: Logan's mouth (丝雨's is behind the menu on purpose)
IM['boss_lean_o'] = patch_on(IM['boss_lean'], 'lean_open')              # row 5: Logan's mouth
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

GOLDT = (220, 160, 30, 255); GREYT = (150, 140, 135, 255)
def lie_card(x, y, w=820):
    """row 8: 微辣 wēi là = "mild" · 在四川 = a lie.  Under it the three levels: 微辣 · 中辣 · 特辣 (dots drawn as shapes)."""
    h = 330
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 246), outline=(230, 180, 70, 255), width=5)
        d.text((x + 34, y + 76), '微辣', font=font('heavy', 108), fill=GOLDT, anchor='lm')
        tx = x + 34 + d.textlength('微辣', font=font('heavy', 108)) + 26
        d.text((tx, y + 50), 'wēi là', font=font('song', 48), fill=DARK, anchor='lm')
        d.text((tx, y + 110), '= "mild"', font=font('song', 36), fill=MID, anchor='lm')
        f = font('hei', 46); cx = x + 36; yy = y + 186
        d.text((cx, yy), '在四川', font=f, fill=DARK, anchor='lm'); cx += d.textlength('在四川', font=f) + 18
        d.text((cx, yy + 2), '=', font=font('song', 46), fill=DARK, anchor='lm'); cx += 44
        d.text((cx, yy + 2), 'a lie', font=font('song', 50), fill=(205, 50, 40, 255), anchor='lm')
        d.text((x + w - 36, yy + 4), 'in Sichuan', font=font('song', 30), fill=MID, anchor='rm')
        d.line([(x + 30, y + 228), (x + w - 30, y + 228)], fill=(225, 215, 200, 255), width=3)
        f2 = font('heavy', 46); cx = x + 30; yy = y + 278
        for i_, (s_, en, c_) in enumerate((('微辣', 'mild', GOLDT), ('中辣', 'medium', DARK), ('特辣', 'extra hot', (205, 50, 40, 255)))):
            if i_: dot(d, cx + 16, yy + 2, 6, MID); cx += 34
            d.text((cx, yy), s_, font=f2, fill=c_, anchor='lm'); cx += d.textlength(s_, font=f2) + 10
            d.text((cx, yy + 4), en, font=font('song', 28), fill=MID, anchor='lm'); cx += d.textlength(en, font=font('song', 28)) + 12
    return rgba_layer(dr)
def dip_card(x, y, w=860):
    """row 18: 油碟 yóudié = dipping oil · 蘸 zhàn = to dip ✓ / 喝 hē = to drink ✗"""
    h = 330
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 246), outline=(230, 180, 70, 255), width=5)
        d.text((x + 34, y + 76), '油碟', font=font('heavy', 108), fill=GOLDT, anchor='lm')
        tx = x + 34 + d.textlength('油碟', font=font('heavy', 108)) + 26
        d.text((tx, y + 50), 'yóudié', font=font('song', 48), fill=DARK, anchor='lm')
        d.text((tx, y + 110), 'dipping oil', font=font('song', 36), fill=MID, anchor='lm')
        d.line([(x + 30, y + 152), (x + w - 30, y + 152)], fill=(225, 215, 200, 255), width=3)
        for i_, (zh, py, en, ok) in enumerate((('蘸', 'zhàn', 'to dip', True), ('喝', 'hē', 'to drink', False))):
            yy = y + 198 + i_ * 82; col = GOLDT if ok else GREYT
            d.text((x + 36, yy), zh, font=font('heavy', 68), fill=col, anchor='lm')
            if not ok: d.line([(x + 30, yy + 4), (x + 112, yy + 4)], fill=(215, 60, 50, 255), width=6)
            d.text((x + 130, yy + 2), py, font=font('song', 42), fill=DARK if ok else GREYT, anchor='lm')
            d.text((x + 300, yy + 4), en, font=font('song', 34), fill=MID if ok else GREYT, anchor='lm')
            if ok: _check(d, x + w - 96, yy - 28, 52)
            else: _cross(d, x + w - 92, yy - 22, 44)
    return rgba_layer(dr)
def mk_listen(fake, real=2):
    """假装听懂: N / 真的听懂: 2, the series counter with its second line (ep04 scene 2 look; colons drawn as dots)."""
    def dr(im, d):
        x, y, w, h = LX, LY, 600, 214
        d.rounded_rectangle([x + 5, y + 7, x + w + 5, y + h + 7], 22, fill=(10, 5, 5, 120))
        d.rounded_rectangle([x, y, x + w, y + h], 22, fill=(40, 30, 60, 235), outline=(255, 205, 90, 255), width=4)
        f = font('hira', 52)
        for i, (lab, n, en, col) in enumerate((('假装听懂', fake, 'pretended to understand', (255, 205, 90, 255)), ('真的听懂', real, 'really understood', (200, 190, 215, 255)))):
            yy = y + 12 + i * 100
            d.text((x + 28, yy + 4), lab, font=f, fill=(255, 245, 230, 255))
            cx_ = x + 28 + d.textlength(lab, font=f) + 20
            dot(d, cx_, yy + 22, 6, (255, 245, 230, 255)); dot(d, cx_, yy + 48, 6, (255, 245, 230, 255))
            if n != '': d.text((cx_ + 30, yy - 8), str(n), font=font('heavy', 80), fill=col)
            d.text((x + 28, yy + 66), en, font=font('song', 25), fill=(220, 210, 235, 255))
        d.line([(x + 24, y + 108), (x + w - 24, y + 108)], fill=(120, 105, 150, 255), width=2)
    return rgba_layer(dr)
LX, LY = 56, 40
def _num5():
    def dr(im, d):
        f = font('hira', 52); cx_ = LX + 28 + d.textlength('假装听懂', font=f) + 20
        d.text((cx_ + 30, LY + 12 - 8), '5', font=font('heavy', 80), fill=(255, 205, 90, 255))
    return rgba_layer(dr)
LISTEN4, LISTEN_BOX, NUM5 = mk_listen(4), mk_listen(''), _num5()
def counter(img, t, t0):
    k = back_out(clamp01((t - t0) / 0.22)); a = min(1, k * 1.5); sc = 0.9 + 0.1 * k; c0 = (LX + 300, LY + 107)
    if t < t0: return img
    if t < TICK: return comp(img, LISTEN4, a, scale=sc, cx=c0[0], cy=c0[1])
    img = comp(img, LISTEN_BOX, 1.0)
    k2 = back_out(clamp01((t - TICK) / 0.25), 3.0)
    img = comp(img, NUM5, 1.0, scale=0.6 + 0.4 * k2, cx=LX + 330, cy=LY + 50)
    return sparkle_glint(img, LX + 380, LY + 30, t, TICK + 0.05, 60)
CARD_SHA = pair_card(20, 30, 780, '啥子', 'sházi', '"what" (Sichuan dialect) = 什么', '傻子', 'shǎzi', 'idiot (rude)', gsz=104, bsz=80)
CARD_LIE = lie_card(44, 700, 730)
CARD_ZH = word_card(1010, 150, 850, '正好', 'zhènghǎo', 'exactly, just right', hsz=108, h=190)
CARD_BZ = word_card(1080, 150, 780, '不准', 'bù zhǔn', 'not allowed', hsz=108, h=190)
CARD_YD = dip_card(1000, 170)
CARD_BS = word_card(990, 170, 870, '巴适', 'bāshì', 'lovely, just right (Sichuan)', hsz=108, h=190)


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

HG = (255, 205, 90)
def tagp(x, y, w, zh_a, zh_b, en, sz=50):
    """a HUD tag with one row: 脑花 · 猪的脑子 and an English line under it."""
    return P(x, y, w, [[zh_a, ('dot',), zh_b]], en, sz=sz, rh=78)
def hud7(n):
    """row 7, building: 微 wēi = tiny, micro / 微辣 = 一点点辣 / 安全 ✓   (pinyin and English in the serif face, like the cards)"""
    x, y, w = 60, 180, 850; rows = 3; rh = 86; h = 28 + rows * rh + 8
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 14, fill=(20, 14, 8, 224), outline=HG + (255,), width=3)
        for (sx, sy) in ((x - 8, y - 8), (x + w + 8, y - 8), (x - 8, y + h + 8), (x + w + 8, y + h + 8)):
            dx = 30 if sx < x else -30; dy = 30 if sy < y else -30
            d.line([(sx, sy), (sx + dx, sy)], fill=HG + (255,), width=4); d.line([(sx, sy), (sx, sy + dy)], fill=HG + (255,), width=4)
        f = font('heavy', 56); fs_ = font('song', 46); cy = y + 24 + rh / 2
        draw_lantern(d, x + 54, cy, 54, HG + (255,), 4)
        if n >= 1:
            cx = x + 104
            d.text((cx, cy), '微', font=f, fill=TXT, anchor='lm'); cx += d.textlength('微', font=f) + 16
            d.text((cx, cy + 2), 'wēi', font=fs_, fill=HG + (255,), anchor='lm'); cx += d.textlength('wēi', font=fs_) + 18
            d.text((cx, cy + 2), '=', font=fs_, fill=TXT, anchor='lm'); cx += 44
            d.text((cx, cy + 2), 'tiny, micro', font=fs_, fill=TXT, anchor='lm')
        if n >= 2:
            cx = x + 104; cy2 = cy + rh
            d.text((cx, cy2), '微辣', font=f, fill=TXT, anchor='lm'); cx += d.textlength('微辣', font=f) + 18
            d.text((cx, cy2 + 2), '=', font=fs_, fill=TXT, anchor='lm'); cx += 44
            d.text((cx, cy2), '一点点辣', font=f, fill=TXT, anchor='lm'); cx += d.textlength('一点点辣', font=f) + 18
            d.text((cx, cy2 + 6), 'a tiny bit spicy', font=font('song', 30), fill=(215, 200, 170, 255), anchor='lm')
        if n >= 3:
            cx = x + 104; cy3 = cy + 2 * rh
            d.text((cx, cy3), '安全', font=f, fill=(140, 235, 150, 255), anchor='lm'); cx += d.textlength('安全', font=f) + 10
            _check(d, cx + 12, cy3 - 28, 52, (110, 220, 130, 255), 9)
            d.text((cx + 96, cy3 + 6), 'safe', font=font('song', 34), fill=(215, 200, 170, 255), anchor='lm')
    return rgba_layer(dr)
HUD7L = [None] + [hud7(n) for n in (1, 2, 3)]
TAGS = [tagp(60, 170, 600, '脑花', '猪的脑子', 'nǎohuā  ·  pig brain'), tagp(990, 620, 620, '毛肚', '牛的胃', 'máodù  ·  tripe: a cow\'s stomach'),
        tagp(1230, 150, 640, '鸭肠', '鸭的肠子', 'yācháng  ·  duck intestine')]
HUD17 = P(520, 250, 880, [['体温', ('colon',), '上升'], ['建议', ('colon',), '牛奶', ('dot',), '别喝水']], 'body temp: rising  ·  advice: milk  ·  do NOT drink water', sz=60, rh=92, icon=True)
HUD21 = P(960, 150, 900, [['肚子', ('dot',), '预测', ('colon',), '明天'], ['麻烦', ('dot',), ('pct', '100%')]], 'stomach  ·  forecast: tomorrow  ·  trouble  ·  100%', sz=58, rh=90, icon=True)

# status corner, bottom left of every "his POV" shot: 钱够：6天 · 签证：45天  (geometry of ep04 scene 4: x=64, y=742, h=76; lantern icon first; colon and dot drawn as shapes)
def status_layer(q='6', v='45'):
    x, y, hgt = 64, 742, 76; f = font('heavy', 46)
    segs = ['钱够', 'colon', q, '天', 'dot', '签证', 'colon', v, '天']
    def dr(im, d):
        wtot = 84
        for s_ in segs: wtot += 30 if s_ == 'colon' else (48 if s_ == 'dot' else d.textlength(s_, font=f) + 2)
        d.rounded_rectangle([x, y, x + wtot + 26, y + hgt], 12, fill=(20, 14, 8, 215), outline=GOLD, width=3)
        draw_lantern(d, x + 44, y + hgt / 2 - 3, 40, GOLD, 3); cx = x + 84
        for s_ in segs:
            if s_ == 'colon': dot(d, cx + 12, y + hgt / 2 - 11, 5, TXT); dot(d, cx + 12, y + hgt / 2 + 13, 5, TXT); cx += 30
            elif s_ == 'dot': dot(d, cx + 24, y + hgt / 2 + 1, 6, GOLD); cx += 48
            else: d.text((cx, y + hgt / 2), s_, font=f, fill=GOLD if s_.isdigit() else TXT, anchor='lm'); cx += d.textlength(s_, font=f) + 2
    return rgba_layer(dr)
STATUS = status_layer()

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
    """丝雨's phone is on the tripod and recording from REC_ON to the end of the scene."""
    if t < REC_ON: return img
    x, y, w, h = 1510, 54, 350, 84
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 42, fill=(10, 10, 12, 170))
        r = 17 + 1.5 * math.sin(twos(t) * 6)
        d.ellipse([x + 44 - r, y + h / 2 - r, x + 44 + r, y + h / 2 + r], fill=(235, 45, 40, 255))
        d.text((x + 76, y + h / 2), 'REC', font=font('heavy', 40), fill=(255, 255, 255, 255), anchor='lm')
        s_ = int(t - REC_ON); d.text((x + w - 26, y + h / 2), f'{s_ // 60:02d}:{s_ % 60:02d}', font=font('hira', 34), fill=(255, 255, 255, 255), anchor='rm')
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


# ------------------------------------------------------------------ the sign over the hatch: 辣不死火锅, mapped into the banner's four measured corners (source px of wide.png)
SIGN_QUAD = [(299, 187), (449, 187), (449, 237), (299, 237)]       # TL TR BR BL of the blank red banner above the serving hatch
def bake_sign(img, quad, text='辣不死火锅'):
    cw, ch = 900, 180
    lay = Image.new('L', (cw, ch), 0); d = ImageDraw.Draw(lay); f = font('heavy', 132)
    tw = d.textlength(text, font=f); gap = (cw - 60 - tw) / (len(text) - 1); x = 30
    for c_ in text: d.text((x, ch / 2 - 4), c_, font=f, fill=255, anchor='lm'); x += d.textlength(c_, font=f) + gap
    m = np.array(lay).astype(np.float32) / 255
    Hm = cv2.getPerspectiveTransform(np.float32([(0, 0), (cw, 0), (cw, ch), (0, ch)]), np.float32(quad))
    h, w = img.shape[:2]
    a = cv2.warpPerspective(m, Hm, (w, h), flags=cv2.INTER_AREA)
    tz = img[181:216, 344:380]; tm = (tz[..., 0] > np.median(img[215:238, 300:448, 0]) + 0.13).astype(np.float32)      # the lantern's tassel hangs in front of the lettering
    a[181:216, 344:380] *= 1 - cv2.dilate(tm, np.ones((3, 3), np.uint8))
    sh = cv2.GaussianBlur(np.roll(np.roll(a, 2, 0), 2, 1), (0, 0), 1.2)                           # a small cast shadow: the letters sit on the cloth
    lum = np.clip(cv2.GaussianBlur(img.mean(2), (0, 0), 6) / 0.33, 0.6, 1.25)[..., None]           # shaded by the banner's own light
    out = img * (1 - 0.55 * sh[..., None])
    ink = np.array([1.0, 0.84, 0.42], np.float32) * lum
    return np.clip(out * (1 - a[..., None]) + ink * a[..., None], 0, 1)
IM['wide'] = bake_sign(IM['wide'], SIGN_QUAD)

# ------------------------------------------------------------------ the menu (drawn in code: his POV, row 7) and the contract on her phone (rows 9, 19)
MW, MH = 760, 1000
def chilli(d, x, y, s, col=(200, 40, 30, 255)):
    """one small chilli pepper, drawn as a shape."""
    d.polygon([(x, y), (x + s * 0.34, y - s * 0.12), (x + s * 0.95, y + s * 0.5), (x + s * 1.05, y + s * 0.95), (x + s * 0.55, y + s * 0.7), (x + s * 0.1, y + s * 0.3)], fill=col)
    d.line([(x + s * 0.12, y + s * 0.02), (x - s * 0.08, y - s * 0.3)], fill=(60, 120, 50, 255), width=max(2, int(s * 0.12)))
def menu_img(hl):
    im = Image.new('RGB', (MW, MH), (246, 236, 214)); d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle([0, 0, MW, 150], fill=(150, 30, 26)); d.rectangle([14, 14, MW - 14, MH - 14], outline=(150, 30, 26), width=5)
    d.text((MW / 2, 76), '辣不死火锅', font=font('heavy', 82), fill=(255, 226, 150), anchor='mm')
    d.text((70, 226), '锅底', font=font('heavy', 62), fill=(60, 30, 22), anchor='lm'); d.text((216, 232), 'soup base', font=font('song', 34), fill=(130, 100, 84), anchor='lm')
    d.text((70, 308), '红汤牛油锅', font=font('hei', 56), fill=(60, 30, 22), anchor='lm')
    d.line([(60, 372), (MW - 60, 372)], fill=(190, 160, 130), width=3)
    d.text((70, 440), '辣度', font=font('heavy', 62), fill=(60, 30, 22), anchor='lm'); d.text((216, 446), 'how spicy', font=font('song', 34), fill=(130, 100, 84), anchor='lm')
    for i, (zh, n) in enumerate((('微辣', 3), ('中辣', 5), ('特辣', 8))):
        y = 556 + i * 132
        if i == 0 and hl > 0:
            a = int(255 * hl); d.rounded_rectangle([46, y - 58, MW - 46, y + 58], 16, fill=(255, 205, 90, int(70 * hl)), outline=(230, 160, 30, a), width=6)
        d.text((80, y), zh, font=font('heavy', 84), fill=(60, 30, 22), anchor='lm')
        for k in range(n): chilli(d, 300 + k * 50, y - 16, 38)
    return np.array(im).astype(np.float32) / 255
MENUS = [menu_img(0.0), menu_img(1.0)]
_MA = np.ones((MH, MW), np.float32)
def sheet_over(bg, rgb, cx, cy, wpx, rot=0.0):
    """a flat rigid card (the menu) over a background, with a soft drop shadow."""
    h, w = rgb.shape[:2]; k = wpx / w
    Mx = cv2.getRotationMatrix2D((w / 2, h / 2), rot, k); Mx[0, 2] += cx - w / 2; Mx[1, 2] += cy - h / 2
    lay = cv2.warpAffine(rgb, Mx, (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR); a = cv2.warpAffine(_MA[:h, :w], Mx, (W, H), flags=cv2.INTER_LINEAR)
    shd = cv2.GaussianBlur(np.roll(np.roll(a, 20, 0), 14, 1), (0, 0), 18)[..., None] * 0.6
    out = bg * (1 - shd); a = a[..., None]
    return out * (1 - a) + lay * a
UW, UH = 704, 1446
def ui_contract(hl=0.0, strike=0.0):
    """her phone: the sponsor's contract.  合同 · 包吃包住两晚 · 一条视频《耳光哥挑战特辣》 · 播放过10万，再给 ¥2,000"""
    ink, grey, red = (24, 24, 30), (120, 120, 132), (214, 44, 38)
    im = Image.new('RGB', (UW, UH), (242, 242, 246)); d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle([0, 0, UW, 150], fill=(250, 250, 252)); d.line([(0, 150), (UW, 150)], fill=(220, 220, 226), width=2)
    d.line([(52, 60), (30, 84), (52, 108)], fill=(60, 60, 70), width=6, joint='curve')
    d.text((UW / 2, 84), '合同', font=font('heavy', 58), fill=ink, anchor='mm')
    d.text((UW / 2, 206), '辣不死火锅（成都）', font=font('hei', 40), fill=grey, anchor='mm')
    d.rounded_rectangle([34, 256, UW - 34, 1130], 22, fill=(255, 255, 255), outline=(214, 214, 222), width=2)
    def bullet(y): d.ellipse([64, y - 9, 82, y + 9], fill=(214, 150, 40))
    y = 340; bullet(y); d.text((104, y), '包吃包住两晚', font=font('hei', 58), fill=ink, anchor='lm')
    d.text((104, y + 58), 'bed and food, two nights', font=font('song', 30), fill=grey, anchor='lm')
    y = 520; bullet(y); d.text((104, y), '一条视频', font=font('hei', 58), fill=ink, anchor='lm')
    f = font('heavy', 54); cx = 96; yy = y + 82
    for s_, c_ in (('《耳光哥挑战', ink), ('特辣', red if hl > 0 else ink), ('》', ink)):
        if s_ == '特辣' and hl > 0:
            tw = d.textlength(s_, font=f); d.rounded_rectangle([cx - 6, yy - 40, cx + tw + 6, yy + 40], 10, fill=(255, 220, 90, int(150 * hl)))
        d.text((cx, yy), s_, font=f, fill=c_, anchor='lm'); cx += d.textlength(s_, font=f)
    d.text((104, yy + 62), 'one video: "Slap Bro vs. EXTRA HOT"', font=font('song', 30), fill=grey, anchor='lm')
    y = 800; bullet(y); d.text((104, y), '播放过10万', font=font('hei', 58), fill=ink, anchor='lm')
    d.line([(104 + d.textlength('播放过10万', font=font('hei', 58)) + 10, y + 12), (104 + d.textlength('播放过10万', font=font('hei', 58)) + 4, y + 30)], fill=ink, width=5)   # the comma, as a stroke
    f2 = font('heavy', 66); yy = y + 96; colm = (30, 140, 80) if strike <= 0 else grey
    d.text((104, yy), '再给', font=f2, fill=colm, anchor='lm'); yx = 104 + d.textlength('再给', font=f2) + 22
    d.line([(yx, yy - 24), (yx + 17, yy - 2), (yx + 34, yy - 24)], fill=colm, width=8, joint='curve'); d.line([(yx + 17, yy - 4), (yx + 17, yy + 26)], fill=colm, width=8)   # the yuan sign, as strokes
    d.line([(yx + 3, yy + 2), (yx + 31, yy + 2)], fill=colm, width=6); d.line([(yx + 3, yy + 13), (yx + 31, yy + 13)], fill=colm, width=6)
    d.text((yx + 44, yy), '2,000', font=f2, fill=colm, anchor='lm'); tw = yx + 44 + d.textlength('2,000', font=f2) - 104
    if strike > 0:
        x1 = 92 + (tw + 24) * strike
        d.line([(92, yy + 8), (x1, yy - 6)], fill=red, width=12); d.line([(92, yy + 24), (max(92, x1 - 30), yy + 12)], fill=red, width=7)
    d.text((104, yy + 66), 'over 100k views: ¥2,000 more', font=font('song', 30), fill=grey, anchor='lm')
    return im

# ------------------------------------------------------------------ shots.  Cameras: (centre x, centre y, zoom) in source px of the 1536x1024 drawings.
def lens_tint(img, M, polys, col, a=0.5, bars=0, t=0.0):
    """coloured light on the lenses, inside the measured lens shapes only (additive)."""
    for pi, pl in enumerate(polys):
        q = np.array([pt(M, x, y) for x, y in pl], np.int32); m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [q], 1.0, cv2.LINE_AA)
        img = np.clip(img + cv2.GaussianBlur(m, (0, 0), 4)[..., None] * np.array(col, np.float32) * a, 0, 1)
        if bars: img = lens_hud(img, M, pl, t, 0.8, bars)
    return img
def day_card(img, t, t0, cx=960, y=830):
    a = smooth((t - t0 - 0.3) / 0.35) * (1 - smooth((t - (BOSS0 - 0.4)) / 0.3))
    if a <= 0: return img
    def dr(im, d):
        f = font('kai', 124); parts = ('星期五', '晚上', '成都'); ws = [d.textlength(p_, font=f) for p_ in parts]; tot = sum(ws) + 90 * 2; x0 = cx - tot / 2
        for i_, (p_, w_) in enumerate(zip(parts, ws)):
            d.text((x0, y), p_, font=f, fill=CREAM, anchor='lm'); x0 += w_
            if i_ < 2: dot(d, x0 + 45, y + 6, 11, GOLD); x0 += 90
        d.text((cx - 250, y + 104), 'Friday', font=font('song', 44), fill=(235, 228, 215, 255), anchor='mm'); dot(d, cx - 150, y + 106, 5, (235, 228, 215, 255))
        d.text((cx - 60, y + 104), 'night', font=font('song', 44), fill=(235, 228, 215, 255), anchor='mm'); dot(d, cx + 24, y + 106, 5, (235, 228, 215, 255))
        d.text((cx + 160, y + 104), 'Chengdu', font=font('song', 44), fill=(235, 228, 215, 255), anchor='mm')
    lay = rgba_layer(dr); sh = cv2.GaussianBlur(lay[..., 3], (0, 0), 10)
    img = img * (1 - np.clip(sh * 0.9, 0, 1)[..., None] * a)
    return comp(img, lay, a)
def steam_many(img, t, pts, a=0.3, h=200, w=70):
    for i, (x, y) in enumerate(pts): img = steam(img, t, x, y, w, h, a, seed=i * 3)
    return img
C = {  # cameras, filled from the drawings
    'est': ((768, 520, 1.0), (760, 540, 1.07)),
    'boss': ((768, 400, 1.12), (768, 380, 1.18)),
    'hurt': ((500, 330, 1.5), (510, 322, 1.58)),
    'siyu4': ((1100, 425, 1.75), (1098, 421, 1.8)),
    'log4': ((510, 322, 1.62), (520, 312, 1.74)),
    'leana': ((500, 430, 1.75), (500, 420, 1.85)),
    'leanb': ((768, 512, 1.0), (776, 508, 1.04)),
    'pinch': ((768, 512, 1.0), (750, 500, 1.06)),
    'red': ((600, 480, 1.06), (590, 466, 1.13)),
    'pot': ((768, 540, 1.25), (768, 520, 1.08)),
    'tip': ((768, 512, 1.0), (800, 470, 1.1)),
    'hand': ((768, 500, 1.0), (700, 470, 1.14)),
    'count': ((670, 390, 1.1), (676, 384, 1.16)),
    'blank': ((800, 335, 1.5), (802, 330, 1.58)),
    'thumb': ((640, 512, 1.0), (636, 502, 1.05)),
    'food': ((768, 512, 1.0), (790, 500, 1.05)),
    'lump': ((768, 500, 1.05), (768, 490, 1.12)),
    'eat': ((768, 500, 1.1), (768, 500, 1.16)),
    'redf': ((768, 480, 1.25), (768, 500, 1.05)),
    'drink': ((768, 512, 1.0), (768, 480, 1.1)),
    'laugh': ((768, 512, 1.0), (740, 520, 1.07)),
    'film': ((700, 430, 1.1), (690, 420, 1.16)),
    'film2': ((690, 420, 1.16), (680, 410, 1.24)),
    'wrist': ((700, 386, 1.42), (704, 381, 1.48)),
    'stom': ((768, 512, 1.05), (768, 520, 1.14)),
    'pov21': ((768, 512, 1.06), (768, 500, 1.12)),
}
LENS = {'logan_pinch': [[(474, 381), (597, 373), (598, 438), (545, 461), (493, 459), (476, 420)], [(663, 367), (797, 347), (801, 410), (778, 432), (720, 438), (680, 430), (664, 400)]],
        'logan_lump': [[(553, 357), (692, 347), (699, 364), (697, 420), (640, 451), (590, 455), (567, 430)], [(771, 341), (941, 323), (944, 380), (929, 411), (880, 427), (810, 431), (779, 400)]]}
def cam(name, t, sh=(0, 0), key=None, src=None):
    a, b = C[name]; return mv(src if src is not None else IM[key], a, b, U(name, t), sh=sh)
def S_est(t, t0):
    img, M = cam('est', t, key='wide')
    img = steam_many(img, t, [pt(M, 90, 420), pt(M, 350, 430), pt(M, 720, 440)], 0.18, 150, 60)
    return day_card(img, t, t0)
def S_boss(t, t0):
    tt = t - t0
    img, M = cam('boss', t, src=lids('boss_arms', t, '02'), sh=shake(t, t0, 10, 0.25, 2))
    if tt < 0.4: m_, c_ = focus_lines(t, alpha=0.3 * (1 - tt / 0.4), seed=2, inner=(0.92, 0.9)); img = over(img, c_, m_)
    return sparkle_glint(img, *pt(M, 212, 95), t, t0 + 0.35, 70)
def S_hurt(t, t0):
    img, M = cam('hurt', t, src=IM['two_a_o'] if flap('03', t) else IM['two_a']); return img
def S_siyu4(t, t0):
    img, M = cam('siyu4', t, key='two_a')
    return card_in(img, CARD_SHA, t, CARDS, (410, 200))
def S_log4(t, t0):
    img, M = cam('log4', t, key='two_a')
    return gloom_lines(img, t, t0, a=0.4, avoid=(500, 1300))
def S_leana(t, t0):
    img, M = cam('leana', t, src=IM['boss_lean_o'] if flap('05', t) else IM['boss_lean']); return img
def S_leanb(t, t0):
    """one camera move, not a cut: the close framing of row 5 snaps back to show who is standing over him (same drawing)."""
    tt = t - t0; a_, b_ = C['leana'][1], C['leanb'][0]
    if tt < 0.4:
        img, M = mv(IM['boss_lean'], a_, b_, ease_out(clamp01(tt / 0.4)))
    else: img, M = cam('leanb', t, key='boss_lean')
    return img
def S_menu(t, t0):
    tt = t - t0
    bg = blurred('boss_lean', (900, 700, 1.5), 14, 0.5)
    hl = 1 if t >= HUD7T[1] else 0
    img = sheet_over(bg, MENUS[hl], 1440 - 6 * clamp01(tt / 4), 500 + (1 - back_out(clamp01(tt / 0.25), 1.2)) * 400, 520 * (1 + 0.02 * clamp01(tt / 4)), 2.5)
    img = pov(img)
    n = 3 if t >= HUD7T[2] else 2 if t >= HUD7T[1] else 1 if t >= HUD7T[0] else 0
    if n: img = comp(img, HUD7L[n], 1.0)
    if 0 <= t - HUD7T[2] < 0.25: img = flash(img, 0.14 * (1 - (t - HUD7T[2]) / 0.25), (0.6, 1.0, 0.6))
    return img
def S_pinch(t, t0):
    img, M = cam('pinch', t, key='logan_pinch')
    img = lens_tint(img, M, LENS['logan_pinch'], GOLDC, 0.16, bars=3, t=t)
    return sparkles(img, t, 6, 31, (1100, 150, 1450, 480), 10, 26, (1, 0.95, 0.75))
def S_pot(t, t0):
    tt = t - t0; f = int(round(tt * FPS))
    a, b = C['pot']; img, M = mv(IM['pot'], a, b, ease_out(clamp01(tt / 0.4)), sh=shake(t, t0, 46, 0.5, 9))
    if f < 2: return invert_impact(img)
    if tt < 0.5: m_, c_ = focus_lines(t, alpha=0.55 * (1 - tt / 0.5), seed=6, inner=(0.8, 0.75)); img = over(img, c_, m_)
    img = steam_many(img, t, [pt(M, 640, 420), pt(M, 800, 400), pt(M, 900, 440)], 0.3, 260, 90)
    k = back_out(clamp01((tt - 0.08) / 0.18))
    return fx_text(img, '咚！', 1560, 300, int(240 * (0.6 + 0.4 * k)), a=min(1, k * 1.5), col=(255, 225, 120, 255), edge=(70, 15, 10, 255), rot=-10)
def redglow(img, a=0.3):
    """the pot is on the table now: red light from below."""
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None] ** 2.2
    return np.clip(img * (1 - 0.25 * a * yy) + np.array([0.9, 0.12, 0.05], np.float32) * yy * a, 0, 1)
def S_red(t, t0):
    tt = t - t0
    img, M = cam('red', t, key='logan_pinch')
    k = smooth(tt / 0.35)
    img = redglow(img, 0.42 * k)
    img = lens_tint(img, M, LENS['logan_pinch'], (1.0, 0.12, 0.06), 0.62 * k)
    img = steam_many(img, t, [(500, 1080), (980, 1100), (1400, 1080)], 0.22 * k, 420, 120)
    return card_in(img, CARD_LIE, t, CARDL, (409, 865))
def S_phone(t, t0):
    tt = t - t0
    bg = redglow(blurred('logan_pinch', C['red'][1], 16, 0.4), 0.3)
    hl = smooth((t - HL9) / 0.15)
    img = phone_over(bg, ui_contract(hl), 380, 12 + (1 - back_out(clamp01(tt / 0.25), 1.2)) * 500, 640 * (1 + 0.012 * clamp01(tt / 3)), -2.0)
    return img
def S_tip(t, t0):
    img, M = cam('tip', t, key='boss_tip', sh=shake(t, t0 + 0.3, 6, 1.4, 4))
    return steam_many(img, t, [pt(M, 560, 800), pt(M, 900, 800)], 0.22, 240, 90)
def S_hand(t, t0):
    img, M = cam('hand', t, key='chop_handoff')
    img = sparkle_glint(img, *pt(M, 620, 450), t, t0 + 0.45, 50)
    return card_in(img, CARD_ZH, t, CARDZ, (1435, 245))
def S_count(t, t0):
    img, M = cam('count', t, src=lids('boss_count', t, '12'))
    return card_in(img, CARD_BZ, t, CARDB, (1470, 245))
def S_blank(t, t0):
    img, M = cam('blank', t, key='logan_blank')
    return comp(img, CARD_BZ, 1.0)
def S_thumb(t, t0):
    img, M = cam('thumb', t, src=lids('logan_thumb', t, '13'))
    return counter(img, t, t0 + 0.12)
FOODPT = [(745, 218), (1425, 575), (1268, 322)]; FOODR = [(112, 132), (150, 125), (160, 92)]       # the lump, the tripe, the coil (source px of pov_food.png)
def S_food(t, t0):
    img, M = cam('food', t, key='pov_food', sh=(math.sin(twos(t) * 3) * 2, math.cos(twos(t) * 2.4) * 2))
    img = steam_many(img, t, [pt(M, 700, 700), pt(M, 900, 720)], 0.18, 300, 100)
    img = pov(img)
    for i, tg in enumerate(TAG):
        if t < tg: continue
        sx, sy = pt(M, *FOODPT[i]); rx_, ry_ = FOODR[i][0] * M[0][0], FOODR[i][1] * M[0][0]
        img = brackets(img, sx - rx_, sy - ry_, sx + rx_, sy + ry_, a=min(1, (t - tg) / 0.15))
        img = card_in(img, TAGS[i], t, tg, TAGXY[i])
        if t - tg < 0.2: img = flash(img, 0.08 * (1 - (t - tg) / 0.2), (1.0, 0.85, 0.4))
    return img
TAGXY = [(360, 240), (1300, 690), (1550, 220)]
def S_lump(t, t0):
    img, M = cam('lump', t, src=lids('logan_lump', t, '15'))
    img = redglow(img, 0.22)
    img = lens_tint(img, M, LENS['logan_lump'], GOLDC, 0.22, bars=3, t=t)
    return steam_many(img, t, [(420, 1090), (1500, 1100)], 0.16, 380, 110)
def S_eat(t, t0):
    img, M = cam('eat', t, key='logan_eat')
    img = redglow(img, 0.22)
    return steam_many(img, t, [(420, 1090), (1500, 1100)], 0.16, 380, 110)
def S_redf(t, t0):
    tt = t - t0; f = int(round(tt * FPS))
    a, b = C['redf']; img, M = mv(IM['logan_red'], a, b, ease_out(clamp01(tt / 0.45)), sh=shake(t, t0, 30, 0.7, 5))
    if f < 2: return flash(img, 0.75, (1.0, 0.15, 0.05))
    if tt < 0.6: m_, c_ = focus_lines(t, alpha=0.5 * (1 - tt / 0.6), seed=3, inner=(0.85, 0.8), col=(1, 0.9, 0.8)); img = over(img, c_, m_)
    hx, hy = pt(M, *HEAD_TOP)
    img = steam_many(img, t, [(hx - 190, hy + 40), (hx - 60, hy), (hx + 70, hy), (hx + 200, hy + 40)], 0.5 * smooth(tt / 0.3), 330, 100)
    return img
HEAD_TOP = (768, 140)
def S_fog(t, t0):
    tt = t - t0
    img = blurred('pov_food', (760, 480, 1.1), 26, 1.0).copy()
    img = img * 0.42 + np.array([0.93, 0.92, 0.9], np.float32) * 0.58                       # everything a white blur
    r = np.random.default_rng(5); m = np.zeros((H // 4, W // 4), np.float32)
    for i in range(14): cv2.circle(m, (int(r.uniform(0, W / 4)), int(r.uniform(0, H / 4))), int(r.uniform(40, 110)), float(r.uniform(0.2, 0.6)), -1)
    m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 30), (W, H)); dx = int(twos(t) * 14) % W
    img = np.clip(img + np.roll(m, dx, 1)[..., None] * 0.16, 0, 1)
    img = pov(img)
    img = card_in(img, HUD17, t, HUD17_T, (960, 380))
    return img
HUD17_T = HUD17_T0 = None
def S_drink(t, t0):
    img, M = cam('drink', t, key='logan_drink', sh=shake(t, t0, 12, 0.3, 4))
    img = steam_many(img, t, [(300, 1090), (1560, 1100)], 0.16, 380, 110)
    return img
def S_laugh(t, t0):
    bounce = (0.0, -9.0 * abs(math.sin((twos(t) - t0) * 11)))
    img, M = cam('laugh', t, key='boss_laugh', sh=bounce)
    for i in range(3):
        sx, sy = pt(M, *LAUGH_HEAD); img = emph_marks(img, sx + 70 + i * 6, sy - 60, 70, t + i * 0.08, 0.85, col=(1, 1, 1))
    return card_in(img, CARD_YD, t, CARDY, (1430, 335))
LAUGH_HEAD = (580, 290)
def S_film(t, t0):
    img, M = cam('film', t, key='boss_film'); return img
def S_strike(t, t0):
    tt = t - t0
    bg = blurred('boss_film', C['film'][1], 16, 0.35)
    k = ease_out(clamp01((t - STRIKE_T) / 0.3))
    img = phone_over(bg, ui_contract(1.0, k if t >= STRIKE_T else 0.0), 380, -110 - 8 * clamp01(tt / 1.5), 700, -2.0)
    if 0 <= t - STRIKE_T < 0.3: img = flash(img, 0.12 * (1 - (t - STRIKE_T) / 0.3), (1.0, 0.2, 0.15))
    return img
def S_film2(t, t0):
    img, M = cam('film2', t, key='boss_film')
    img = sparkles(img, t, 8, 12, (1000, 380, 1850, 760), 10, 28, (1, 0.95, 0.75))
    return card_in(img, CARD_BS, t, CARDBS, (1425, 265))
def S_wrist(t, t0):
    img, M = cam('wrist', t, key='wrist', sh=shake(t, t0, 16, 0.3, 4))
    if t - t0 < 0.3:
        sx, sy = pt(M, *GRIP); m = np.zeros((H, W), np.float32); star(m, sx, sy, 90 * math.sin(math.pi * clamp01((t - t0) / 0.3)), 0.4); img = over(img, np.ones(3, np.float32), m * 0.9)
    return steam_many(img, t, [(700, 1100), (1150, 1110)], 0.2, 300, 110)
GRIP = (690, 490)
def S_stom(t, t0):
    tt = t - t0
    img, M = cam('stom', t, key='stomach', sh=(0, 3 * math.sin((twos(t) - GURGLE) * 22) * (1 if GURGLE <= t < GURGLE + 1.6 else 0)))
    if GURGLE <= t < GURGLE + 1.6:                          # the gurgle, shown: wobble rings round the hand
        sx, sy = pt(M, *BELLY); m = np.zeros((H, W), np.float32); u = ((twos(t) - GURGLE) * 2.2) % 1.0
        for k_ in range(3):
            rr = 150 + 130 * ((u + k_ / 3) % 1.0); cv2.ellipse(m, (int(sx), int(sy)), (int(rr * 1.25), int(rr * 0.8)), 0, 200, 340, 1 - ((u + k_ / 3) % 1.0), 6, cv2.LINE_AA)
            cv2.ellipse(m, (int(sx), int(sy)), (int(rr * 1.25), int(rr * 0.8)), 0, 20, 160, 1 - ((u + k_ / 3) % 1.0), 6, cv2.LINE_AA)
        img = over(img, np.ones(3, np.float32), cv2.GaussianBlur(m, (0, 0), 1.2) * 0.8)
    return img
BELLY = (800, 520)
def S_pov21(t, t0):
    img, M = cam('pov21', t, key='pot')
    img = steam_many(img, t, [pt(M, 640, 420), pt(M, 800, 400), pt(M, 900, 440)], 0.3, 260, 90)
    img = pov(img)
    img = card_in(img, HUD21, t, HUD21_T, (1410, 270))
    if 0 <= t - HUD21_T < 0.25: img = flash(img, 0.1 * (1 - (t - HUD21_T) / 0.25), (1.0, 0.85, 0.4))
    return img
import times as _T
HUD17_T = _T.HUD17; HUD21_T = _T.HUD21; HUD7T = (_T.HUD7, _T.HUD7B, _T.HUD7C)

FN = {'est': S_est, 'boss': S_boss, 'hurt': S_hurt, 'siyu4': S_siyu4, 'log4': S_log4, 'leana': S_leana, 'leanb': S_leanb, 'menu': S_menu, 'pinch': S_pinch,
      'pot': S_pot, 'red': S_red, 'phone': S_phone, 'tip': S_tip, 'hand': S_hand, 'count': S_count, 'blank': S_blank, 'thumb': S_thumb, 'food': S_food,
      'lump': S_lump, 'eat': S_eat, 'redf': S_redf, 'fog': S_fog, 'drink': S_drink, 'laugh': S_laugh, 'film': S_film, 'strike': S_strike, 'film2': S_film2,
      'wrist': S_wrist, 'stom': S_stom, 'pov21': S_pov21}

def frame(t):
    name, t0 = shot_at(t)
    img = FN[name](t, t0)
    out = finish(rec_pill(img, t)) * smooth(min(1.0, t / 0.5 + 0.2))        # short lift at the very start; hard cut at the end (scene 3 opens on its own card)
    return out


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
