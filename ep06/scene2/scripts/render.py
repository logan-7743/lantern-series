# Ep06 scene 2 renderer ("抢", the bridge: script rows 1-23).  Helpers copied from ep05/scene3/scripts/render.py.
# Held key drawings + camera moves, hard cuts, mouth flaps on twos from aligned masked-edit patches, code-drawn FX / cards / HUD / phone.
# From row 10 Logan's own view is a bare heavy blur (BLUR sigma 28 px on the whole opaque frame): no HUD, no status corner, no ping.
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

KEYS = ['wide', 'warden', 'backpack', 'siyu', 'smile', 'lao_pov', 'offer2', 'taken', 'slap', 'glare', 'lao_glare', 'hand1', 'hand2', 'tumble', 'lao_slap', 'pang', 'nosight',
        'kneel', 'shout', 'floor', 'crouch', 'wrong2', 'teach', 'getup', 'three', 'blank', 'thumb2', 'tower1', 'tower2', 'pov3', 'run2', 'chase']
def key(k): p = G + f'layers/key_{k}.png'; return rd(p if os.path.exists(p) else G + k + '.png')
IM = {k: key(k) for k in KEYS}
for k in KEYS:
    if os.path.exists(G + f'layers/{k}_open.png'): IM[k + '_o'] = patch_on(IM[k], k + '_open')
SET = rd(E + 'ref/set_bridge.png')
RBG = rd(G + 'layers/reach_bg.png'); RHAND = np.array(Image.open(G + 'layers/reach_hand.png')).astype(np.float32) / 255
def lids(key, t, *ids, sfx='_o'):
    for lid in ids:
        if flap(lid, t): return IM[key + sfx]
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
REC0 = 85                                                                    # her clip runs on from scene 1 (84.8 s, its counter starts at 0)
def rec_pill(img, t, live=False):
    """her phone's corner mark on shots that are HER picture: REC to row 22, 直播 from row 23."""
    x, y, w, h = 1510, 54, 350, 84
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 42, fill=(215, 40, 45, 235) if live else (10, 10, 12, 170))
        r = 17 + 1.5 * math.sin(twos(t) * 6)
        d.ellipse([x + 44 - r, y + h / 2 - r, x + 44 + r, y + h / 2 + r], fill=(255, 255, 255, 255) if live else (235, 45, 40, 255))
        if live: d.text((x + 82, y + h / 2), '直播', font=font('heavy', 46), fill=(255, 255, 255, 255), anchor='lm')
        else: d.text((x + 76, y + h / 2), 'REC', font=font('heavy', 40), fill=(255, 255, 255, 255), anchor='lm')
        tt_ = int(t - LIVE0) if live else int(t) + REC0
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
def warden_card(x, y, w=800):
    h = 330
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        f = font('heavy', 76); d.text((x + 36, y + 62), '周师傅', font=f, fill=DARK, anchor='lm'); cx = x + 36 + d.textlength('周师傅', font=f)
        dot(d, cx + 34, y + 64, 8, GOLDT); d.text((cx + 66, y + 62), '管猴员', font=f, fill=DARK, anchor='lm')
        d.text((x + 38, y + 128), 'Master Zhou, monkey warden', font=font('song', 34), fill=MID, anchor='lm')
        d.line([(x + 30, y + 164), (x + w - 30, y + 164)], fill=(225, 215, 200, 255), width=3)
        for i, (han, py, en) in enumerate((('抢', 'qiǎng', '= to rob, to snatch'), ('莫', 'mò', ''))):
            cy = y + 208 + i * 74; d.text((x + 36, cy), han, font=font('heavy', 62), fill=GOLDT, anchor='lm')
            d.text((x + 120, cy), py, font=font('song', 44), fill=DARK, anchor='lm'); tx = x + 120 + d.textlength(py, font=font('song', 44)) + 24
            if en: d.text((tx, cy + 2), en, font=font('song', 36), fill=MID, anchor='lm')
            else:
                d.text((tx, cy + 2), '=', font=font('song', 36), fill=MID, anchor='lm'); d.text((tx + 40, cy), '别', font=font('heavy', 52), fill=DARK, anchor='lm')
                d.text((tx + 108, cy + 2), "don't  (Sichuan)", font=font('song', 36), fill=MID, anchor='lm')
    return rgba_layer(dr)
def triple_card(x, y, w=800, rh=92):
    """row 17: 抢 qiǎng = to rob ✓ / 枪 qiāng = a gun ✗ / 墙 qiáng = a wall ✗."""
    h = 3 * rh + 14
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 248), outline=(230, 180, 70, 255), width=5)
        for i, (han, py, en, ok) in enumerate((('抢', 'qiǎng', '= to rob', True), ('枪', 'qiāng', '= a gun', False), ('墙', 'qiáng', '= a wall', False))):
            cy = y + 8 + rh * (i + 0.5)
            if i: d.line([(x + 30, cy - rh / 2), (x + w - 30, cy - rh / 2)], fill=(225, 215, 200, 255), width=3)
            d.text((x + 34, cy), han, font=font('heavy', 76), fill=GOLDT if ok else GREY, anchor='lm')
            d.text((x + 140, cy), py, font=font('song', 56), fill=DARK, anchor='lm'); d.text((x + 330, cy + 2), en, font=font('song', 44), fill=MID, anchor='lm')
            if ok: _check(d, x + w - 92, cy - 26, 52)
            else: _cross(d, x + w - 88, cy - 21, 42)
    return rgba_layer(dr)
def six_card(x, y, w=540):
    h = 262
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 246), outline=(230, 180, 70, 255), width=5)
        d.text((x + 32, y + 76), '老六', font=font('heavy', 100), fill=GOLDT, anchor='lm'); d.text((x + 256, y + 78), 'Lǎo Liù', font=font('song', 54), fill=DARK, anchor='lm')
        d.text((x + 34, y + 166), '= "Number Six"', font=font('song', 40), fill=MID, anchor='lm'); d.text((x + 34, y + 218), '(slang: a sneaky cheat)', font=font('song', 36), fill=MID, anchor='lm')
    return rgba_layer(dr)
def counter(t, x, y, w=700):
    """假装听懂: 5 → 6 (ticks at TICK19), under it 真的听懂: 3."""
    h = 214; n6 = t >= TICK19
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 18, fill=(14, 12, 16, 226), outline=(235, 230, 220, 255), width=3)
        f = font('heavy', 64); cy = y + 66; cx = x + 34
        def colon(cx, cy, r): dot(d, cx + 14, cy - 14, r, TXT); dot(d, cx + 14, cy + 16, r, TXT)
        d.text((cx, cy), '假装听懂', font=f, fill=TXT, anchor='lm'); cx += d.textlength('假装听懂', font=f); colon(cx, cy, 7); cx += 52
        d.text((cx, cy), '5', font=f, fill=(190, 180, 165, 255) if n6 else TXT, anchor='lm'); cx += 58
        if n6:
            d.line([(cx, cy), (cx + 60, cy)], fill=TXT, width=7); d.line([(cx + 40, cy - 18), (cx + 62, cy), (cx + 40, cy + 18)], fill=TXT, width=7, joint='curve'); cx += 92
            k = back_out(clamp01((t - TICK19) / 0.2)); d.text((cx + 24, cy), '6', font=font('heavy', int(64 + 26 * k)), fill=(255, 205, 90, 255), anchor='mm')
        d.text((x + 34, y + 120), 'pretended to understand', font=font('song', 28), fill=(200, 192, 180, 255), anchor='lm')
        f2 = font('heavy', 42); cy = y + 172; cx = x + 34
        d.text((cx, cy), '真的听懂', font=f2, fill=(200, 192, 180, 255), anchor='lm'); cx += d.textlength('真的听懂', font=f2); dot(d, cx + 12, cy - 9, 5, TXT); dot(d, cx + 12, cy + 11, 5, TXT)
        d.text((cx + 34, cy), '3', font=f2, fill=TXT, anchor='lm'); d.text((cx + 80, cy + 2), 'really understood', font=font('song', 28), fill=(200, 192, 180, 255), anchor='lm')
    return rgba_layer(dr)
CARD_W = warden_card(56, 120)
CARD_LIAN = word_card(56, 110, 880, '连……都……', 'lián… dōu…', '= even…', hsz=84, h=180)
CARD_KBQ = word_card(56, 120, 820, '看不清', 'kàn bu qīng', "= can't see clearly", hsz=104, h=190)
CARD_JM = word_card(56, 110, 600, '救命', 'jiùmìng', '= help!', hsz=112, h=190)
CARD_T = triple_card(1070, 548); CARD_6 = six_card(40, 110)
AMB = (255, 205, 90)
HUD4 = P(1010, 150, 850, [['藏酋猴', ('dot',), '公', ('dot',), '25公斤'], ['预测', ('colon',), '？？？']], 'Tibetan macaque · male · 25 kg · prediction: ???', sz=58)
ADV_P = P(1010, 440, 850, [['建议', ('colon',), ('pct', '别看眼睛')]], "advice: don't look at its eyes", sz=84, rh=120)
HUD8 = P(64, 180, 590, [[('c', '你在看它的眼睛', RED), ('cross',)]], 'you are looking at its eyes', col=RED, sz=58, rh=88)
HUD20 = P(1190, 170, 660, [['新用户', ('dot',), '你好！'], ['语言', ('colon',), '？']], 'new user · hello! · language: ?', sz=62, icon=True)
def me_tag(x, y): return P(x, y, 660, [['安守仁', ('dot',), '预测', ('colon',), '？？？']], 'prediction: ???', sz=52)
TAG10 = me_tag(1215, 96); TAG20_P = me_tag(1190, 470)

# ------------------------------------------------------------------ shots.  Cameras: (centre x, centre y, zoom) in source px.
def jolt(t, t0, amp, dur=0.35, seed=1): return shake(t, t0, amp, dur, seed)
def heavy_blur(img): return cv2.GaussianBlur(img, (0, 0), 28, borderType=cv2.BORDER_REFLECT)
def S_wide(t, t0):
    sway = (3 * math.sin(t * 1.3), 4 * math.sin(t * 1.9)); return mv(IM['wide'], (768, 470, 1.0), (760, 440, 1.12), U('wide', t), sh=(sway[0] * 0, 0))[0]
def S_warden(t, t0):
    img, M = mv(lids('warden', t, '02'), (840, 420, 1.12), (860, 400, 1.2), U('warden', t)); return card_in(img, CARD_W, t, CARD2, (456, 285))
def S_backpack(t, t0): return mv(IM['backpack'], (660, 520, 1.12), (640, 520, 1.24), U('backpack', t))[0]
def S_siyu3(t, t0): return mv(lids('siyu', t, '03'), (930, 440, 1.3), (945, 420, 1.42), U('siyu3', t))[0]
def S_smile(t, t0): return rec_pill(mv(IM['smile'], (790, 400, 1.12), (780, 372, 1.24), U('smile', t))[0], t)
LP = ((810, 400, 1.12), (800, 385, 1.2)); LEYES = (596, 190)
def S_pov4(t, t0):
    if t < ADV4: img, M = mv(IM['lao_pov'], *LP, (t - t0) / (ADV4 - t0), sh=jolt(t, THUMP, 26, 0.45, 2))
    else: img, M = mv(IM['lao_pov'], (800, 385, 1.2), (775, 254, 1.74), ((t - ADV4) / (OFFER0 - ADV4)))       # "don't look at its eyes": he looks at its eyes
    img = pov(img)
    ex, ey = pt(M, *LEYES); k = ease_out((t - t0 - 0.25) / 0.35); s = lerp(260, 96, k)
    if t > t0 + 0.25: img = brackets(img, ex - s, ey - s * 0.5, ex + s, ey + s * 0.5, 1.0, 34)
    img = card_in(img, HUD4, t, TAG4, (1435, 250))
    return card_in(img, ADV_P, t, ADV4, (1435, 530))
def gold_glint(img, x, y, t, t0, s):
    u = (t - t0) / 0.55
    if not 0 <= u <= 1: return img
    m = np.zeros((H, W), np.float32); star(m, x, y, s * math.sin(math.pi * u), 0.3); img = over(img, np.array([1.0, 0.7, 0.15], np.float32), cv2.GaussianBlur(m, (0, 0), 7) * 0.9)
    return over(img, np.array([1.0, 0.85, 0.35], np.float32), m)
def S_offer(t, t0):
    img, M = mv(lids('offer2', t, '05'), (780, 430, 1.0), (775, 400, 1.17), U('offer', t))
    if t >= SPARK5:
        sx, sy = pt(M, 990, 470); img = gold_glint(img, sx, sy, t, SPARK5, 60); img = gold_glint(img, sx + 64, sy - 44, t, SPARK5 + 0.12, 30)
    return rec_pill(img, t)
def S_taken(t, t0): return mv(IM['taken'], (384, 300, 2.0), (384, 298, 2.06), U('taken', t), sh=jolt(t, t0, 16, 0.3, 3))[0]
def S_slap(t, t0):
    tt = t - t0; f = int(round(tt * FPS)); img, M = mv(IM['slap'], (720, 440, 1.2), (745, 425, 1.06), 1 - (1 - clamp01(tt / 1.0)) ** 1.6, sh=jolt(t, t0, 40, 0.5, 4))
    if f < 2: return invert_impact(img)
    if tt < 0.6: hx, hy = pt(M, 800, 450); m_, c_ = focus_lines(t, alpha=0.6 * (1 - tt / 0.6), seed=6, inner=(0.75, 0.7), cx=hx, cy=hy); img = over(img, c_, m_)
    if tt < 1.15:
        k = back_out(clamp01((tt - 0.04) / 0.16)); img = fx_text(img, '啪', 1610, 200, int(250 * (0.6 + 0.4 * k)), a=min(1, k * 1.5), col=(255, 235, 120, 255), edge=(120, 20, 10, 255), rot=10)
    return img
def S_mark(t, t0): return mv(IM['hand2'], (1130, 612, 2.3), (1130, 612, 2.42), U('mark', t))[0]      # row 6, close: the print of the hand on HIS LEFT cheek (a crop of the row 9 drawing)
def S_siyu7(t, t0):
    img, M = mv(lids('siyu', t, '07'), (800, 440, 1.06), (850, 400, 1.36), U('siyu7', t)); return card_in(img, CARD_LIAN, t, CARD7, (496, 200))
def S_glare(t, t0): return rec_pill(mv(lids('glare', t, '08'), (640, 455, 1.0), (640, 520, 1.18), (t - t0) / (POV8 - t0), sh=jolt(t, L['08'], 10, 0.5, 5))[0], t)
def S_pov8(t, t0):
    tt = t - t0; a = EYES8 - t0
    if t < EYES8 - 1e-4: img, M = mv(IM['lao_glare'], (768, 440, 1.0), (790, 420, 1.2), tt / a, sh=jolt(t, t0, 30, 0.4, 6))
    else: img, M = mv(IM['lao_glare'], (840, 385, 1.5), (840, 350, 2.0), ((tt - a) / (HAND1 - EYES8)) ** 1.4, sh=jolt(t, EYES8, 34, 0.45, 16))       # in on the eyes and the teeth
    img = pov(img)
    x0, y0 = pt(M, 700, 285); x1, y1 = pt(M, 990, 370); img = brackets(img, x0, y0, x1, y1, 1.0, 40, col=np.array([1.0, 0.3, 0.22], np.float32))
    return card_in(img, HUD8, t, TAG8, (359, 260))
def S_hand1(t, t0):
    u = (t - t0) / (REACH0 - t0); img, M = mv(IM['hand1'], (850, 480, 1.12), (925, 425, 2.35), 0.35 * u + 0.65 * u ** 2.2)       # an accelerating push to the gap between the fingers and the module
    return img
def S_reach(t, t0):
    """the monkey's hand shoots in: ONE rigid cutout on a straight line (never bent), a little motion blur along that line, speed lines; it stops short of the glasses."""
    tt = t - t0; u = clamp01(tt / 0.40); k = 1 - (1 - u) ** 2.2; dx, dy = lerp(430, -60, k), lerp(-255, 48, k)
    img, M = mv(RBG, (760, 440, 1.24), (770, 425, 1.5), tt / (HAND2 - t0)); kz = M[0, 0]
    A = np.float32([[1, 0, dx], [0, 1, dy]]); Mh = M @ np.vstack([A, [0, 0, 1]]).astype(np.float32)
    pm = RHAND.copy(); pm[..., :3] *= pm[..., 3:4]; lay = cv2.warpAffine(pm, Mh, (W, H), flags=cv2.INTER_LINEAR)
    sp = 2.2 * (1 - u) ** 1.2 / 0.40 / FPS; n = int(math.hypot(518 * sp, 347 * sp) * kz * 0.55)
    if n > 3:
        ker = np.zeros((n | 1, n | 1), np.float32); c = n // 2; vx, vy = 0.846 * c, -0.533 * c; cv2.line(ker, (int(c - vx), int(c - vy)), (int(c + vx), int(c + vy)), 1.0, 1); lay = cv2.filter2D(lay, -1, ker / ker.sum())
    img = img * (1 - lay[..., 3:4]) + lay[..., :3]
    m = np.zeros((H, W), np.float32); r = np.random.default_rng(91 + fr(t)); d = np.array([-0.846, 0.533])                         # speed lines along the arm, from the top right corner
    for _ in range(46):
        o = r.uniform(-620, 620); s = r.uniform(-700, 500); p = np.array([1500.0, 250.0]) + o * np.array([0.533, 0.846]) - s * d; ln = r.uniform(250, 800); q = p - d * ln
        if q[0] < 700 and q[1] > 560: continue
        cv2.line(m, (int(p[0]), int(p[1])), (int(q[0]), int(q[1])), 1.0, int(r.uniform(2, 8)), cv2.LINE_AA)
    fm = np.ones((H, W), np.float32); ex, ey = pt(M, 745, 520); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); fm = np.clip(np.hypot((xx - ex) / 560, (yy - ey) / 400) - 0.8, 0, 1)      # the lines stay off his face
    return over(img, np.ones(3, np.float32), cv2.GaussianBlur(m, (0, 0), 0.8) * fm * 0.75)
def S_hand2(t, t0):
    """the grab: two white frames, a whole-frame jolt while the camera is thrown back, then it rips upward with the glasses."""
    tt = t - t0; f = int(round(tt * FPS))
    if f < 2: return np.ones((H, W, 3), np.float32) * (1.0 if f == 0 else 0.97)
    e = 0.62; u = clamp01(tt / 0.3); z = lerp(1.75, 1.22, 1 - (1 - u) ** 2) + 0.42 * max(0, tt - 0.3)
    sx, sy = jolt(t, t0, 95, 0.55, 7); lift = max(0, tt - (TUMB0 - t0 - 0.17)) / 0.17
    img, M = view(IM['hand2'], 790, 430 - 60 * lift, z, rot=5 * math.exp(-tt * 6) * math.sin(tt * 40) - 9 * lift ** 2, sh=(sx, sy + 420 * lift ** 2))
    if lift > 0: img = cv2.blur(img, (1, int(20 + 150 * lift)))
    if tt < 0.4: hx, hy = pt(M, 812, 390); m_, c_ = focus_lines(t, alpha=0.8 * (1 - tt / 0.4), seed=12, inner=(0.62, 0.6), cx=hx, cy=hy); img = over(img, c_, m_)
    return img
def S_tumble(t, t0):
    """the glasses' own view: sky and trees spinning, then his face getting smaller below; the HUD is fixed to the glasses and still running."""
    tt = t - t0; T1 = 0.42
    if tt < T1:
        u = tt / T1; img, M = view(SET, 700, 260, 1.9, rot=-70 + 190 * u)
        k = 41; img = cv2.blur(img, (k, 9)); return pov(img, status=False)
    u = ease_out((tt - T1) / (shot_end('tumble') - t0 - T1)); img, M = view(IM['tumble'], lerp(780, 765, u), lerp(330, 430, u), lerp(2.7, 1.22, u), rot=lerp(48, 7, u))
    img = pov(img, status=False)
    if tt > T1 + 0.5: fx_, fy_ = pt(M, 800, 290); img = leader(img, (fx_ + 40, fy_), (1215, 166), 1.0)
    return card_in(img, TAG10, t, t0 + T1 + 0.5, (1545, 156))
def S_lslap(t, t0):
    tt = t - t0; img, M = mv(IM['lao_slap'], (768, 440, 1.03), (840, 400, 1.24), tt / (PANG0 - t0), sh=(jolt(t, t0, 30, 0.45, 8)[0], abs(jolt(t, t0, 30, 0.45, 8)[1])))
    if int(round(tt * FPS)) < 2: return invert_impact(img)
    if tt < 0.45: hx, hy = pt(M, 1190, 400); m_, c_ = focus_lines(t, alpha=0.5 * (1 - tt / 0.45), seed=3, inner=(0.8, 0.75), cx=hx, cy=hy); img = over(img, c_, m_)
    return img
def S_pang(t, t0): return mv(IM['pang'], (768, 432, 1.0), (768, 575, 1.03), U('pang', t), sh=jolt(t, t0, 14, 0.5, 9))[0]
def S_nosight(t, t0): return rec_pill(mv(lids('nosight', t, '12'), (640, 430, 1.08), (620, 400, 1.2), U('nosight', t))[0], t)
def _glow_siyu():
    """her phone as the small bright rectangle he can still make out."""
    src = IM['siyu'].copy(); q = np.array([[676, 338], [786, 340], [782, 556], [700, 566]], np.int32); m = np.zeros(src.shape[:2], np.float32); cv2.fillPoly(m, [q], 1.0, cv2.LINE_AA)
    return over(src, np.array([1.0, 1.0, 0.96], np.float32), m)
IM['siyu_glow'] = _glow_siyu()
def grope(t, t0, a=1.0): u = t - t0; return (a * 46 * math.sin(u * 2.9), a * 26 * math.sin(u * 4.7 + 0.6))          # his head turning about, looking for an edge
def S_blur(t, t0): return heavy_blur(mv(IM['siyu_glow'], (768, 480, 1.08), (780, 470, 1.2), (t - t0) / 1.75, sh=grope(t, t0))[0])
def S_blur12(t, t0): return card_in(np.clip(heavy_blur(mv(IM['siyu_glow'], (768, 470, 1.08), (800, 455, 1.4), U('blur12', t), sh=grope(t, t0))[0]), 0, 1), CARD_KBQ, t, CARD12, (466, 215))
def S_kneel(t, t0): return mv(lids('kneel', t, '13'), (850, 440, 1.12), (860, 420, 1.24), U('kneel', t))[0]
def S_shout(t, t0): return rec_pill(mv(IM['shout'], (740, 400, 1.12), (735, 385, 1.24), U('shout', t), sh=jolt(t, L['14'], 12, 0.5, 11) if t < L['14'] + 0.6 else jolt(t, L['14'] + wt('14', '猴'), 12, 0.6, 12))[0], t)
def S_floor(t, t0):
    img, M = mv(IM['floor'], (768, 480, 1.0), (768, 450, 1.2), U('floor', t), sh=jolt(t, t0, 16, 0.35, 13)); return card_in(img, CARD_JM, t, CARD14, (356, 205))
def S_crouch(t, t0): return mv(IM['crouch'], (880, 400, 1.16), (900, 370, 1.32), U('crouch', t), sh=jolt(t, L['15'], 8, 0.4, 14))[0]
def S_wrong(t, t0): return rec_pill(mv(lids('wrong2', t, '16'), (800, 420, 1.06), (780, 380, 1.2), U('wrong', t))[0], t)
def S_teach(t, t0): return mv(lids('teach', t, '17'), (740, 410, 1.2), (690, 370, 1.4), U('teach', t))[0]
def S_getup(t, t0): return mv(IM['getup'], (768, 520, 1.06), (768, 500, 1.14), U('getup', t))[0]
def S_teach2(t, t0):
    tt = t - t0; k = ease_io(clamp01(tt / 1.15)); s = max(0, tt - 0.9)                       # "the WALL": down the pole from the rock face to him, then on in
    img, M = view(lids('teach', t, '17'), lerp(1132, 768, k) - 30 * s, lerp(330, 432, k) - 22 * s, lerp(1.95, 1.04, k) + 0.085 * s); return card_in(img, CARD_T, t, CARD17, (1470, 693))
def S_three(t, t0):
    img, M = mv(lids('three', t, '18'), (768, 440, 1.0), (850, 390, 1.26), U('three', t)); return card_in(img, CARD_6, t, CARD18, (310, 241))
def S_blank(t, t0): return mv(IM['blank'], (960, 420, 1.14), (985, 405, 1.32), U('blank', t))[0]
def S_thumb(t, t0):
    img, M = mv(lids('thumb2', t, '19'), (768, 432, 1.0), (820, 415, 1.09), clamp01((t - t0) / (TICK19 + 0.5 - t0)))
    if t > TICK19 + 0.5: img, M = mv(IM['thumb2'], (820, 415, 1.09), (895, 395, 1.32), (t - TICK19 - 0.5) / 1.5)            # over to the monkey he gave it to
    img = rec_pill(img, t)
    return card_in(img, counter(t, 730, 60), t, COUNT19, (1080, 167))
def S_tower1(t, t0):
    img, M = mv(IM['tower1'], (860, 400, 1.15), (900, 340, 1.4), U('tower1', t)); gx, gy = pt(M, 1070, 215); return sparkle_glint(img, gx, gy, t, t0 + 0.7, 70)
def S_tower2(t, t0): return mv(IM['tower2'], (768, 440, 1.05), (768, 330, 1.45), 0.8 * ease_out((t - t0) / 1.2) + 0.2 * (t - t0) / 1.8)[0]
def S_pov20(t, t0):
    tt = t - t0; u = tt / (SI21 - t0); img, M = view(IM['pov3'], lerp(768, 800, u), lerp(432, 470, u), lerp(1.06, 1.3, u), rot=2.6 * math.sin(tt * 2.3), sh=(14 * math.sin(tt * 3.1), 0))       # the monkey tilts its head
    img = pov(img)
    img = card_in(img, HUD20, t, HELLO, (1520, 270))
    if t >= TAG20: fx_, fy_ = pt(M, 800, 445); img = leader(img, (fx_, fy_), (1190, 540), min(1, (t - TAG20) / 0.15)); img = card_in(img, TAG20_P, t, TAG20, (1520, 530))
    return img
def S_siyu21(t, t0): return mv(lids('kneel', t, '21'), (860, 310, 1.45), (885, 275, 1.78), U('siyu21', t))[0]
def bob(t, amp, f=5.33, ax=0.4): return (amp * ax * math.sin(math.pi * f * twos(t)), -amp * abs(math.sin(math.pi * f * twos(t))))     # a footfall every other eighth note at 160
def S_run(t, t0):
    img, M = mv(lids('run2', t, '22'), (760, 420, 1.1), (745, 380, 1.32), U('run', t), sh=bob(t, 14)); tt = t - t0
    m_, c_ = focus_lines(t, alpha=0.4 if tt > 0.2 else 0.7, seed=8, inner=(0.92, 0.86), cx=900, cy=430); return rec_pill(over(img, c_, m_), t)
def S_chase(t, t0):
    img, M = mv(IM['chase'], (700, 500, 1.06), (850, 440, 1.16), U('chase', t), sh=bob(t, 9)); m_, c_ = speed_lines_h(t, n=22, alpha=0.3, seed=5); return over(img, c_, m_)
SW, SH_ = 520, 900                                                           # her phone (code): the live picture is a crop of the chase
def phone_screen(t):
    vw = SW; vh = int(SW * 1080 / 1920 * 1.0)
    sway = bob(t, 8); cx = lerp(900, 960, clamp01((t - PHONE0) / 3.7)); hh = 760; ww = hh * SW / SH_
    M = np.float32([[SW / ww, 0, -(cx - ww / 2) * SW / ww + sway[0]], [0, SH_ / hh, -(80) * SH_ / hh + sway[1]]]); a = cv2.warpAffine(IM['chase'], M, (SW, SH_), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    live = t >= LIVE0; im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).convert('RGBA'); lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(190): d.line([(0, i), (SW, i)], fill=(0, 0, 0, int(190 * (1 - i / 190))))
    if live:
        d.rounded_rectangle([24, 30, 206, 88], 29, fill=(222, 40, 48, 255)); dot(d, 52, 59, 9, (255, 255, 255, 255)); d.text((74, 59), '直播中', font=font('heavy', 38), fill=(255, 255, 255, 255), anchor='lm')
        s_ = '在线 2.3万'; f = font('heavy', 34); w_ = d.textlength(s_, font=f); d.rounded_rectangle([SW - w_ - 64, 32, SW - 24, 86], 27, fill=(0, 0, 0, 130)); d.text((SW - 44, 59), s_, font=f, fill=(255, 255, 255, 255), anchor='rm')
        d.text((SW / 2, 142), '《耳光哥追猴子》', font=font('heavy', 48), fill=(255, 255, 255, 255), anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0, 160))
        r = np.random.default_rng(4)
        for i in range(12):                                                  # small hearts floating up the right edge
            t1 = LIVE0 + 0.35 + i * 0.27; u = (twos(t) - t1) / 1.6
            if 0 < u < 1: d.polygon([tuple(p) for p in heart_poly(SW - 70 + 26 * math.sin(u * 7 + i), SH_ - 60 - 420 * u, 22 + 10 * r.uniform())], fill=[(255, 92, 120, 230), (255, 180, 90, 230), (255, 255, 255, 230)][i % 3])
    else:
        d.rounded_rectangle([24, 30, 190, 88], 29, fill=(10, 10, 12, 190)); dot(d, 54, 59, 11, (235, 45, 40, 255)); d.text((78, 59), 'REC', font=font('heavy', 38), fill=(255, 255, 255, 255), anchor='lm')
        k = smooth((t - PHONE0 - 0.05) / 0.12)                               # the button she presses
        d.rounded_rectangle([90, SH_ - 170, SW - 90, SH_ - 80], 45, fill=(222, 40, 48, 255)); d.text((SW / 2, SH_ - 125), '开直播', font=font('heavy', 50), fill=(255, 255, 255, 255), anchor='mm')
    return np.array(Image.alpha_composite(im, lay).convert('RGB')).astype(np.float32) / 255
PBG = cv2.GaussianBlur(view(SET, 768, 520, 1.25)[0], (0, 0), 16) * 0.5
def S_phone(t, t0):
    """insert, drawn in code: her phone.  REC flips to 直播 at LIVE0."""
    tt = t - t0; sc = phone_screen(t); pad = 16; PWm, PHm = SW + 2 * pad, SH_ + 2 * pad
    body_ = Image.new('RGBA', (PWm * 2, PHm * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(body_); d.rounded_rectangle([0, 0, PWm * 2 - 1, PHm * 2 - 1], 110, fill=(22, 22, 26, 255), outline=(120, 120, 130, 255), width=5)
    b = np.array(body_.resize((PWm, PHm), Image.LANCZOS)).astype(np.float32) / 255
    mk = Image.new('L', (SW * 2, SH_ * 2), 0); ImageDraw.Draw(mk).rounded_rectangle([0, 0, SW * 2 - 1, SH_ * 2 - 1], 84, fill=255); mk = np.array(mk.resize((SW, SH_), Image.LANCZOS)).astype(np.float32)[..., None] / 255
    reg = b[pad:pad + SH_, pad:pad + SW]; reg[..., :3] = reg[..., :3] * (1 - mk) + sc * mk
    k = back_out(clamp01(tt / 0.25)); sway = bob(t, 5); rot = -3 + 0.8 * math.sin(tt * 3); s = 0.86 + 0.02 * clamp01(tt / 3.7)
    sh_ = np.zeros((H, W), np.float32); cv2.rectangle(sh_, (int(960 - PWm * s / 2), int(440 - PHm * s / 2) + 20), (int(960 + PWm * s / 2) + 14, int(440 + PHm * s / 2) + 26), 1.0, -1)
    img = PBG * (1 - 0.55 * cv2.GaussianBlur(sh_, (0, 0), 26)[..., None]); img = paste(img, b[..., :3], b[..., 3:4], 960 + sway[0], 440 + (1 - k) * 120 + sway[1], s, rot)
    if LIVE0 <= t < LIVE0 + 0.18: img = flash(img, 0.25 * (1 - (t - LIVE0) / 0.18))
    return rec_pill(img, t, live=t >= LIVE0)
def S_siyu_run(t, t0):
    """row 23, "she runs": her live picture, hand-held, on the move after them (no drawing of her running exists)."""
    tt = t - t0; r = 2.2 * math.sin(2 * math.pi * 1.333 * twos(t)); u = tt / (T_END - t0)
    img, M = view(IM['chase'], lerp(980, 1050, u), lerp(325, 280, u), lerp(1.45, 1.6, ease_io(u)), rot=r, sh=bob(t, 34, 2.667)); m_, c_ = focus_lines(t, alpha=0.3, seed=9, inner=(0.95, 0.9), cx=1000, cy=420)
    return rec_pill(over(img, c_, m_), t, live=True)

FN = {'wide': S_wide, 'warden': S_warden, 'backpack': S_backpack, 'siyu3': S_siyu3, 'smile': S_smile, 'pov4': S_pov4, 'offer': S_offer, 'taken': S_taken, 'slap': S_slap, 'mark': S_mark, 'siyu7': S_siyu7,
      'glare': S_glare, 'pov8': S_pov8, 'hand1': S_hand1, 'reach': S_reach, 'hand2': S_hand2, 'tumble': S_tumble, 'blur': S_blur, 'lao_slap': S_lslap, 'pang': S_pang, 'nosight': S_nosight, 'blur12': S_blur12,
      'kneel': S_kneel, 'shout': S_shout, 'floor': S_floor, 'crouch': S_crouch, 'wrong': S_wrong, 'teach': S_teach, 'getup': S_getup, 'teach2': S_teach2, 'three': S_three, 'blank': S_blank,
      'thumb': S_thumb, 'tower1': S_tower1, 'tower2': S_tower2, 'pov20': S_pov20, 'siyu21': S_siyu21, 'run': S_run, 'chase': S_chase, 'phone': S_phone, 'siyu_run': S_siyu_run}

def frame(t):
    name, t0 = shot_at(t)
    img = FN[name](t, t0)
    if name in ('blur', 'blur12'): return np.clip(img, 0, 1)                 # bare: no vignette or finish pass over his view
    return finish(img) * smooth(min(1.0, t / 0.4 + 0.25))             # short lift at the very start; the scene ends on a hard cut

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
