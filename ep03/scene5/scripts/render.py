# Ep03 scene 5 renderer ("After": script rows 1-20 + end card).  Copied from ep02/scene3/scripts/render.py, same pipeline:
# held key drawings + camera moves, mouth flaps on twos from aligned masked-edit patches, code-drawn FX / cards / HUD / cheque / phone screen.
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
def patch_on(img, k, d=None):
    d = d or G
    p = np.array(Image.open(d + f'layers/{k}.png')).astype(np.float32) / 255
    x, y = map(int, open(d + f'layers/{k}.txt').read().split())
    out = img.copy(); reg = out[y:y + p.shape[0], x:x + p.shape[1]]; a = p[..., 3:4]
    out[y:y + p.shape[0], x:x + p.shape[1]] = reg * (1 - a) + p[..., :3] * a
    return out

KEYS = ['wide_est', 'logan_nog', 'shou_give', 'logan_on', 'shou_thumb', 'ramp_run', 'pocket', 'logan_phone', 'rex_car', 'siyu_scooter', 'siyu_see',
        'siyu_tissue', 'logan_tissue', 'hands_pov', 'stand', 'ramp_backs']
IM = {k: rd(G + k + '.png') for k in KEYS}
OPEN = {'logan_on': 'on_open', 'logan_phone': 'lphone_open', 'rex_car': 'rex_open', 'stand': 'stand_sclosed'}   # 丝雨's mouth in the two-shot is a tiny profile on the edge of her face: held, no patch
for k, pk in OPEN.items():
    IM[k + '_o'] = patch_on(IM[k], pk) if os.path.exists(G + f'layers/{pk}.png') else IM[k]
# stand is drawn with 丝雨's mouth OPEN and Logan's closed.  stand_o = she closed (rest); stand_lo = she closed + he open.
IM['stand_lo'] = patch_on(IM['stand_o'], 'stand_lopen') if os.path.exists(G + 'layers/stand_lopen.png') else IM['stand_o']
def talk(key, lid, t):
    return IM[key + '_o'] if flap(lid, t) else IM[key]
def U(name, t): return ease_io((t - shot_start(name)) / max(0.05, shot_end(name) - shot_start(name)))
def card_in(img, card, t, t0, xy, a=1.0):
    if t < t0: return img
    k = back_out(clamp01((t - t0) / 0.22))
    return comp(img, card, min(1, k * 1.5) * a, scale=0.9 + 0.1 * k, cx=xy[0], cy=xy[1])
def dot(d, x, y, r, col): d.ellipse([x - r, y - r, x + r, y + r], fill=col)
def _check(d, x, y, s, col=(60, 170, 90, 255), w=10):
    d.line([(x, y + s * 0.5), (x + s * 0.38, y + s * 0.88), (x + s, y)], fill=col, width=w, joint='curve')
def _cross(d, x, y, s, col=(215, 60, 50, 255), w=10):
    d.line([(x, y), (x + s, y + s)], fill=col, width=w); d.line([(x + s, y), (x, y + s)], fill=col, width=w)

def pair_card(x, y, w, good, good_py, good_en, bad, bad_py, bad_en, gsz=120, bsz=84):
    h = 340
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 36, y + 22), good, font=font('heavy', gsz), fill=(220, 160, 30, 255))
        tx = x + 36 + d.textlength(good, font=font('heavy', gsz)) + 26
        d.text((tx, y + 36), good_py, font=font('song', 50), fill=DARK)
        d.text((tx, y + 100), good_en, font=font('song', 34), fill=MID)
        _check(d, x + w - 92, y + 38, 58)
        d.line([(x + 30, y + 186), (x + w - 30, y + 186)], fill=(225, 215, 200, 255), width=3)
        grey = (150, 140, 135, 255)
        d.text((x + 36, y + 206), bad, font=font('heavy', bsz), fill=grey)
        bw = d.textlength(bad, font=font('heavy', bsz)); tx = x + 36 + bw + 26
        d.line([(x + 30, y + 206 + bsz * 0.62), (x + 42 + bw, y + 206 + bsz * 0.62)], fill=(215, 60, 50, 255), width=7)
        d.text((tx, y + 212), bad_py, font=font('song', 42), fill=grey)
        d.text((tx, y + 266), bad_en, font=font('song', 32), fill=grey)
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
def fx_text(img, s, x, y, sz, a=1.0, col=(255, 255, 255, 255), edge=(40, 25, 20, 255), rot=0.0, fk='heavy'):
    def dr(im, d): d.text((x, y), s, font=font(fk, sz), fill=col, anchor='mm', stroke_width=max(4, sz // 14), stroke_fill=edge)
    lay = rgba_layer(dr)
    if rot:
        M = cv2.getRotationMatrix2D((x, y), rot, 1.0); lay = cv2.warpAffine(lay, M, (W, H), flags=cv2.INTER_LINEAR)
    return comp(img, lay, a)

CARDG_XY, CARDH_XY = (430, 205), (1500, 198); UM_PT = None; THUMB_PT = (300, 300); RING_PT = (300, 600); POCK_PT = (1200, 300); BUZZ_PT = None
def two_card(x, y, w, a, a_py, a_en, b, b_py, b_en, sz=88):
    """two words that sound almost alike, side by side in meaning (no tick / cross: both are correct words)."""
    h = 330
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        for i, (han, py, en) in enumerate(((a, a_py, a_en), (b, b_py, b_en))):
            yy = y + 30 + i * 156
            d.text((x + 36, yy), han, font=font('heavy', sz), fill=(220, 160, 30, 255))
            tx = x + 36 + d.textlength(han, font=font('heavy', sz)) + 28
            d.text((tx, yy + 2), py, font=font('song', 42), fill=DARK); d.text((tx, yy + 58), en, font=font('song', 34), fill=MID)
        d.line([(x + 30, y + 166), (x + w - 30, y + 166)], fill=(225, 215, 200, 255), width=3)
    return rgba_layer(dr)
CARD_G = two_card(30, 36, 620, '眼镜', 'yǎnjìng  (4th tone)', 'glasses', '眼睛', 'yǎnjing  (no tone)', 'eyes')
CARD_HUAI = pair_card(1120, 28, 760, '坏了', 'huài le', 'broken (things)', '死了', 'sǐ le', 'dead (people, animals)', gsz=104, bsz=84)
CARD_ZT = word_card(1010, 300, 840, '暂停', 'zàntíng', 'to pause, put on hold', hsz=108, h=190)

# ------------------------------------------------------------------ phones drawn in code (the whole handset, not a drawing): call screens and the message
UW, UH = 704, 1446
def _ui(draw_fn, bg):
    im = Image.new('RGB', (UW, UH), bg); draw_fn(im, ImageDraw.Draw(im)); return im
def _handset(s, col, rot):
    im = Image.new('RGBA', (s * 2, s * 2), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.arc([s * 0.45, s * 0.7, s * 1.55, s * 1.9], 200, 340, fill=col, width=int(s * 0.2))
    dd.rounded_rectangle([s * 0.36, s * 0.86, s * 0.74, s * 1.2], 8, fill=col); dd.rounded_rectangle([s * 1.26, s * 0.86, s * 1.64, s * 1.2], 8, fill=col)
    return im.rotate(rot, resample=Image.BICUBIC)
def _boss(im, d, t, ring=True):
    """caller card: a plain grey contact silhouette (no photo) and the name 老板."""
    for y in range(0, UH, 4): d.rectangle([0, y, UW, y + 4], fill=(22 + y // 70, 24 + y // 60, 30 + y // 44))
    pul = 0.5 + 0.5 * math.sin(twos(t) * 9) if ring else 0
    cy = 250
    if ring: d.ellipse([UW / 2 - 130 - 24 * pul, cy - 130 - 24 * pul, UW / 2 + 130 + 24 * pul, cy + 130 + 24 * pul], outline=(120, 200, 140), width=5)
    d.ellipse([UW / 2 - 130, cy - 130, UW / 2 + 130, cy + 130], fill=(92, 98, 112))
    d.ellipse([UW / 2 - 44, cy - 78, UW / 2 + 44, cy + 10], fill=(160, 166, 180))
    d.pieslice([UW / 2 - 92, cy + 22, UW / 2 + 92, cy + 190], 180, 360, fill=(160, 166, 180))
    d.text((UW / 2, 500), '老板', font=font('heavy', 150), fill=(255, 255, 255), anchor='mm')
def ui_call(t):
    def dr(im, d):
        _boss(im, d, t)
        f = font('hei', 60); w_ = d.textlength('来电', font=f); x0 = UW / 2 - (w_ + 90) / 2
        d.text((x0, 640), '来电', font=f, fill=(200, 205, 220), anchor='lm')
        for i in range(3):
            if i <= int(twos(t) * 3) % 3: d.ellipse([x0 + w_ + 22 + i * 26 - 6, 652, x0 + w_ + 22 + i * 26 + 6, 664], fill=(200, 205, 220))
        for cx_, col, rot in ((190, (225, 70, 70), 0), (UW - 190, (70, 185, 120), 135)):
            d.ellipse([cx_ - 92, 800, cx_ + 92, 984], fill=col)
            hs = _handset(70, (255, 255, 255, 255), rot); im.paste(hs, (int(cx_ - 70), 892 - 78), hs)
    return _ui(dr, (24, 26, 34))
def ui_speaker(t, level, t0):
    def dr(im, d):
        _boss(im, d, t, ring=False)
        f = font('hei', 56); wa, wb = d.textlength('通话中', font=f), d.textlength('免提', font=f); x0 = UW / 2 - (wa + wb + 70) / 2
        d.text((x0, 632), '通话中', font=f, fill=(200, 205, 220), anchor='lm')
        dot(d, x0 + wa + 35, 634, 8, (120, 200, 140))
        d.text((x0 + wa + 70, 632), '免提', font=f, fill=(120, 200, 140), anchor='lm')
        sec = max(0, int(t - t0)); d.text((UW / 2, 716), f'00:{sec:02d}', font=font('hira', 48), fill=(170, 176, 196), anchor='mm')
        r = np.random.default_rng(int(twos(t) * 24)); n = 13
        for i in range(n):                                      # voice meter: moves only while he talks
            hgt = 8 + level * (12 + 30 * r.uniform(0.2, 1.0) * math.sin(math.pi * (i + 0.5) / n))
            x = UW / 2 + (i - (n - 1) / 2) * 34
            d.rounded_rectangle([x - 10, 808 - hgt, x + 10, 808 + hgt], 10, fill=(120, 200, 140) if level > 0.1 else (90, 96, 120))
        cx_, cy_ = UW / 2 - 150, 960
        d.ellipse([cx_ - 92, cy_ - 92, cx_ + 92, cy_ + 92], fill=(120, 200, 140))
        d.polygon([(cx_ - 46, cy_ - 16), (cx_ - 20, cy_ - 16), (cx_ + 8, cy_ - 42), (cx_ + 8, cy_ + 42), (cx_ - 20, cy_ + 16), (cx_ - 46, cy_ + 16)], fill=(30, 34, 30))
        for k in (0, 1): d.arc([cx_ - 6 - 22 * k, cy_ - 30 - 22 * k, cx_ + 34 + 22 * k, cy_ + 30 + 22 * k], -50, 50, fill=(30, 34, 30), width=8)
        cx2 = UW / 2 + 150
        d.ellipse([cx2 - 92, cy_ - 92, cx2 + 92, cy_ + 92], fill=(225, 70, 70)); hs = _handset(70, (255, 255, 255, 255), 0); im.paste(hs, (int(cx2 - 70), int(cy_ - 78)), hs)
    return _ui(dr, (24, 26, 34))
def ui_ended(secs):
    def dr(im, d):
        _boss(im, d, 0, ring=False)
        d.text((UW / 2, 636), '通话结束', font=font('hei', 60), fill=(230, 120, 110), anchor='mm')
        d.text((UW / 2, 716), f'00:{secs:02d}', font=font('hira', 48), fill=(150, 156, 176), anchor='mm')
    im = _ui(dr, (24, 26, 34)); return Image.eval(im, lambda v: int(v * 0.8))
MSG_LINES = ['合同先暂停。', '对不起，有人给我', '打了电话。']       # the script's exact text: 合同先暂停。对不起，有人给我打了电话。
def ui_msg(k):
    """a plain chat screen (no real app's look): the contact 雷总 and one incoming bubble.  k = 0..1 bubble pop."""
    def dr(im, d):
        d.rectangle([0, 0, UW, 150], fill=(246, 246, 248)); d.line([(0, 150), (UW, 150)], fill=(214, 214, 220), width=2)
        d.line([(52, 60), (30, 84), (52, 108)], fill=(60, 60, 70), width=6, joint='curve')
        d.text((UW / 2, 84), '雷总', font=font('heavy', 58), fill=(30, 30, 36), anchor='mm')
        for i in range(3): d.ellipse([UW - 96 + i * 22, 78, UW - 84 + i * 22, 90], fill=(60, 60, 70))
        d.text((UW / 2, 214), '星期五 晚上', font=font('hei', 32), fill=(150, 150, 160), anchor='mm')
        if k > 0:
            f = font('hei', 54); lh = 78; bw = int(max(d.textlength(s_, font=f) for s_ in MSG_LINES)) + 64; bh = lh * len(MSG_LINES) + 44
            x0, y0 = 150, 280 + int((1 - k) * 30)
            d.rounded_rectangle([34, y0, 126, y0 + 92], 16, fill=(150, 60, 50)); d.text((80, y0 + 46), '雷', font=font('heavy', 58), fill=(255, 240, 225), anchor='mm')
            d.polygon([(x0 - 14, y0 + 46), (x0 + 4, y0 + 30), (x0 + 4, y0 + 62)], fill=(255, 255, 255))
            d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 22, fill=(255, 255, 255))
            for i, s_ in enumerate(MSG_LINES): d.text((x0 + 32, y0 + 22 + i * lh), s_, font=f, fill=(24, 24, 30))
        d.rectangle([0, UH - 330, UW, UH], fill=(246, 246, 248)); d.rounded_rectangle([40, UH - 290, UW - 150, UH - 210], 16, fill=(255, 255, 255), outline=(214, 214, 220), width=2)
    return _ui(dr, (236, 236, 240))
_PH_A = None
def phone_over(bg, ui, cx, top, wpx, rot=0.0, dy=0.0):
    """the handset (black body, rounded screen) drawn opaque over a background; (cx, top) = top-centre of the body on screen, wpx = body width."""
    global _PH_A
    bw, bh = UW + 44, UH + 44
    body = Image.new('RGB', (bw, bh), (12, 12, 14)); body.paste(ui, (22, 22))
    d = ImageDraw.Draw(body); d.rounded_rectangle([0, 0, bw - 1, bh - 1], 84, outline=(70, 72, 80), width=5)
    if _PH_A is None:
        m = Image.new('L', (bw, bh), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, bw - 1, bh - 1], 84, fill=255)
        sm = Image.new('L', (bw, bh), 255); ImageDraw.Draw(sm).rounded_rectangle([22, 22, bw - 23, bh - 23], 64, fill=0)     # bezel = everything outside the rounded screen
        _PH_A = (np.array(m).astype(np.float32) / 255, np.array(sm).astype(np.float32) / 255)
    b = np.array(body).astype(np.float32) / 255; b = b * (1 - _PH_A[1][..., None]) + np.array([0.05, 0.05, 0.06], np.float32) * _PH_A[1][..., None]
    k = wpx / bw
    Mx = cv2.getRotationMatrix2D((bw / 2, 0), rot, k); Mx[0, 2] += cx - bw / 2; Mx[1, 2] += top + dy
    lay = cv2.warpAffine(b, Mx, (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR); a = cv2.warpAffine(_PH_A[0], Mx, (W, H), flags=cv2.INTER_LINEAR)
    shd = cv2.GaussianBlur(np.roll(np.roll(a, 18, 0), 14, 1), (0, 0), 16)[..., None] * 0.65
    out = bg * (1 - shd); a = a[..., None]
    return out * (1 - a) + lay * a

# ------------------------------------------------------------------ 丝雨's REC indicator (top right).  On from her first frame; it goes OUT at REC_OUT and never comes back.
def rec_pill(img, t, t_on, frozen=None):
    """frozen = None: recording (red dot, running timer).  frozen = time the dot went out: grey ring, grey letters, the timer stopped."""
    x, y, w, h = 1510, 54, 350, 84
    out_t = frozen
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 42, fill=(10, 10, 12, 170))
        sec = int((out_t if out_t is not None else t) - t_on) + 7
        if out_t is None:
            r = 17 + 1.5 * math.sin(twos(t) * 6)
            d.ellipse([x + 44 - r, y + h / 2 - r, x + 44 + r, y + h / 2 + r], fill=(235, 45, 40, 255))
            col = (255, 255, 255, 255)
        else:
            d.ellipse([x + 44 - 16, y + h / 2 - 16, x + 44 + 16, y + h / 2 + 16], outline=(120, 120, 126, 255), width=4)
            col = (130, 130, 136, 255)
        d.text((x + 76, y + h / 2), 'REC', font=font('heavy', 40), fill=col, anchor='lm')
        d.text((x + w - 26, y + h / 2), f'00:{sec:02d}', font=font('hira', 34), fill=col, anchor='rm')
    img = comp(img, rgba_layer(dr), 1.0)
    if out_t is not None and 0 <= t - out_t < 0.3:      # the dot going out: one shrinking ring where it was
        u = (t - out_t) / 0.3; m = np.zeros((H, W), np.float32)
        cv2.circle(m, (x + 44, int(y + h / 2)), int(36 * (1 - u) + 16), 1.0, 3, cv2.LINE_AA)
        img = over(img, np.array([1, 0.35, 0.3], np.float32), m * (1 - u))
    return img
def viewfinder(img, t):
    """what her phone sees: thin white corner marks and a centre cross (the REC pill is added by the caller)."""
    m = np.zeros((H, W), np.float32); x0, y0, x1, y1 = 70, 60, W - 70, H - 280; ln = 70
    for (x, y, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        cv2.line(m, (x, y), (x + sx * ln, y), 1.0, 4, cv2.LINE_AA); cv2.line(m, (x, y), (x, y + sy * ln), 1.0, 4, cv2.LINE_AA)
    cx, cy = W // 2, (y0 + y1) // 2
    cv2.line(m, (cx - 22, cy), (cx + 22, cy), 1.0, 2, cv2.LINE_AA); cv2.line(m, (cx, cy - 22), (cx, cy + 22), 1.0, 2, cv2.LINE_AA)
    return over(img, np.ones(3, np.float32), m * 0.85)

# ------------------------------------------------------------------ the one gold thing in the scene: a glint crossing one lens (row 17)
LENS = [(900, 500), (1100, 500), (1100, 620), (900, 620)]     # lens polygon in hands_pov (source px); measured in cams.py
def glint(img, M, t):
    u = (t - GLINT) / 0.6
    if u < 0 or u > 1.25: return img
    poly = np.array([pt(M, x, y) for x, y in LENS], np.float32)
    lm = np.zeros((H, W), np.float32); cv2.fillPoly(lm, [poly.astype(np.int32)], 1.0, cv2.LINE_AA)
    x0, x1 = poly[:, 0].min(), poly[:, 0].max(); y0, y1 = poly[:, 1].min(), poly[:, 1].max(); wd = x1 - x0
    m = np.zeros((H, W), np.float32)
    if u <= 1:
        xc = x0 - 0.2 * wd + 1.4 * wd * smooth(u); sl = 0.45 * (y1 - y0)
        for off, th, a in ((0, max(5, int(wd * 0.09)), 1.0), (wd * 0.14, max(2, int(wd * 0.03)), 0.7)):
            cv2.line(m, (int(xc + off + sl), int(y0 - 10)), (int(xc + off - sl), int(y1 + 10)), a, th, cv2.LINE_AA)
        m = cv2.GaussianBlur(m, (0, 0), 1.5) * lm
        img = np.clip(img + (m * 0.95 + cv2.GaussianBlur(m, (0, 0), 7) * 0.5 * lm)[..., None] * GOLDC, 0, 1)
    if 0.75 <= u <= 1.25:                                   # it leaves the lens with one small gold star on the far rim
        k = (u - 0.75) / 0.5; s_ = np.zeros((H, W), np.float32); star(s_, x1 - wd * 0.08, y0 + (y1 - y0) * 0.22, 46 * math.sin(math.pi * k), 0.0)
        img = np.clip(img + (s_ + cv2.GaussianBlur(s_, (0, 0), 5) * 0.8)[..., None] * GOLDC, 0, 1)
    return img
def zzz(img, x, y, t, a=1.0):
    """three small drifting Zs (asleep)."""
    for i in range(3):
        ph = ((twos(t) * 0.55 + i / 3) % 1.0)
        img = fx_text(img, 'Z', x + 60 * ph + 26 * i, y - 150 * ph, int(34 + 30 * ph), a=a * math.sin(math.pi * ph) * 0.9, col=(235, 240, 255, 255), edge=(20, 24, 40, 255), rot=-12)
    return img
def white_glint(img, x, y, t, t0, s=60):
    u = (t - t0) / 0.45
    if u < 0 or u > 1: return img
    m = np.zeros((H, W), np.float32); star(m, x, y, s * math.sin(math.pi * u), 0.3)
    img = over(img, np.array([0.9, 0.95, 1.0], np.float32), cv2.GaussianBlur(m, (0, 0), 6) * 0.7)
    return over(img, np.ones(3, np.float32), m)

# ------------------------------------------------------------------ camera table (source px: centre x, centre y, zoom); tuned on the drawings in cams.py
C = dict(
    wide=((768, 512, 1.0), (800, 520, 1.07)), log=((768, 440, 1.1), (768, 420, 1.18)), give=((768, 512, 1.0), (768, 540, 1.08)),
    on=((800, 460, 1.05), (810, 440, 1.14)), um=((768, 300, 1.7), (768, 295, 1.76)), on2=((810, 440, 1.14), (815, 430, 1.2)),
    thumb=((520, 400, 1.5), (520, 395, 1.55)), grab=((768, 512, 1.0), (790, 512, 1.05)), run=((768, 512, 1.0), (900, 480, 1.12)),
    pock=((768, 512, 1.0), (850, 470, 1.12)), l8=((768, 430, 1.1), (768, 410, 1.18)), asleep=((500, 600, 1.35), (480, 600, 1.42)),
    rex=((768, 440, 1.05), (800, 400, 1.16)), lis=((768, 380, 1.3), (768, 350, 1.45)), scoot=((768, 512, 1.0), (740, 480, 1.1)),
    pov=((768, 420, 1.15), (768, 420, 1.15)), see=((700, 420, 1.15), (690, 380, 1.3)), tis=((768, 512, 1.0), (790, 490, 1.07)),
    lt=((720, 480, 1.05), (715, 470, 1.1)), puck=((420, 520, 1.6), (420, 520, 1.68)), s14=((1000, 400, 1.3), (1010, 390, 1.37)),
    lt15=((715, 470, 1.1), (705, 455, 1.2)), s16=((800, 480, 1.1), (840, 460, 1.18)), p17=((420, 520, 1.6), (440, 520, 1.6)),
    g17=((768, 512, 1.0), (1000, 520, 1.45)), st=((768, 470, 1.0), (760, 440, 1.08)), grin=((560, 330, 1.7), (560, 325, 1.76)),
    back=((768, 512, 1.06), (768, 470, 1.0)))
ZZ_PT = (300, 520); PROUD_PT = (1050, 250); PH_BG = 'pocket'
_cp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cams.py')
if os.path.exists(_cp): exec(open(_cp).read())
def cam(name, t, key, lid=None, sh=(0, 0), ease=True, img=None, cn=None):
    a, b = C[cn or name]
    u = U(name, t) if ease else (t - shot_start(name)) / (shot_end(name) - shot_start(name))
    src = img if img is not None else (talk(key, lid, t) if lid else IM[key])
    return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), sh=sh)
def mv(src, a, b, u, sh=(0, 0)):
    return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), sh=sh)
def lids(key, t, *ids):
    for lid in ids:
        if flap(lid, t): return IM[key + '_o']
    return IM[key]

# ------------------------------------------------------------------ shots
def S_wide(t, t0):
    img, M = cam('wide', t, 'wide_est'); return vig(img, 0.3)
def S_log(t, t0):
    img, M = cam('log', t, 'logan_nog'); return vig(img, 0.3)
def S_gh(t, t0):
    img, M = cam('gh', t, 'shou_give'); return vig(img, 0.35)
def S_give(t, t0):
    # not a cut: the camera pulls back and up from the glasses to the man holding them (0.5 s), then drifts
    u = smooth(clamp01((t - t0) / 0.5)); a, b, c = C['gh'][1], C['give'][0], C['give'][1]; v = U('give', t)
    img, M = mv(IM['shou_give'], [lerp(a[i], b[i], u) for i in range(3)], c, v if u >= 1 else 0)
    img = vig(img, 0.35 * (1 - u)) if u < 1 else img
    return card_in(img, CARD_G, t, CARDG, CARDG_XY)
def _cardg(img, t): return comp(img, CARD_G, 1.0) if t < CARDG_END else img
def S_on(t, t0):
    img, M = cam('on', t, 'logan_on', img=lids('logan_on', t, '03a')); return _cardg(img, t)
def S_um(t, t0):
    img, M = cam('um', t, 'shou_give'); return _cardg(sweat_drop(img, *pt(M, *UM_PT), 30 * M[0, 0], 1.0) if UM_PT else img, t)
def S_on2(t, t0):
    img, M = cam('on2', t, 'logan_on', img=lids('logan_on', t, '03c'))
    return _cardg(img, t)
def S_thumb(t, t0):
    tt = t - t0
    img, M = cam('thumb', t, 'shou_thumb')
    return white_glint(img, *pt(M, *THUMB_PT), t, t0 + 0.12, 60)
def S_grab(t, t0):
    u = smooth(clamp01((t - t0) / 0.16)); a, b, c = C['thumb'][1], C['grab'][0], C['grab'][1]      # not a cut: a snap pull-out as 胖哥's hand lands
    img, M = mv(IM['shou_thumb'], [lerp(a[i], b[i], u) for i in range(3)], c, U('grab', t) if u >= 1 else 0, sh=shake(t, t0 + 0.1, 16, 0.4, 5))
    if t - t0 < 0.6: m_, c_ = focus_lines(t, alpha=0.35, seed=9, inner=(0.9, 0.85), col=(1, 1, 1)); img = over(img, c_, m_)
    return img
def S_run(t, t0):
    img, M = cam('run', t, 'ramp_run')
    if RING_T <= t: img = emph_marks(img, *pt(M, *RING_PT), 70, t, 0.9, col=(1, 1, 1)) if ((t - RING_T) % 1.0) < 0.55 else img
    return vig(img, 0.3)
def S_pock(t, t0):
    tt = t - t0; on = ((t - RING_T) % 1.0) < 0.55
    buzz = (math.sin(twos(t) * 60) * 4, 0) if on else (0, 0)
    img, M = cam('pock', t, 'pocket', sh=buzz)
    if on: img = emph_marks(img, *pt(M, *POCK_PT), 80, t, 1.0, col=(1, 1, 1))
    return img
_PBG = {}
def _pbg(key, cx=768, cy=512, z=1.15, dark=0.42):
    if key not in _PBG: _PBG[key] = view(cv2.GaussianBlur(IM[key], (0, 0), 16) * dark, cx, cy, z)[0]
    return _PBG[key]
def _lvl(lid, t):
    if lid not in L: return 0.0
    tl = t - L[lid]
    return 1.0 if 0 <= tl <= speech_end(lid) and flap(lid, t) else (0.35 if 0 <= tl <= speech_end(lid) else 0.0)
PH_X, PH_TOP, PH_W = 960, 30, 556      # sized so the buttons sit above the caption band
def S_phr(t, t0):
    """insert, drawn in code: 大山's phone in the dark.  老板 is calling; at ANS it is answered on speaker and Rex's first line plays."""
    tt = t - t0
    if t < ANS:
        on = ((t - RING_T) % 1.0) < 0.55
        img = phone_over(_pbg(PH_BG), ui_call(t), PH_X + (math.sin(twos(t) * 60) * 4 if on else 0), PH_TOP + (1 - back_out(clamp01(tt / 0.25), 1.2)) * 500, PH_W, -2.0)
    else:
        img = phone_over(_pbg(PH_BG), ui_speaker(t, _lvl('07', t), ANS), PH_X, PH_TOP, PH_W * (1 + 0.012 * clamp01((t - ANS) / 2.5)), -2.0)
    return img
def S_ph9(t, t0):
    u = (t - t0) / (shot_end('ph9') - t0)
    return phone_over(_pbg(PH_BG), ui_speaker(t, _lvl('09a', t), ANS), PH_X, PH_TOP - 6 * u, PH_W * (1.012 + 0.012 * u), -2.0)
def S_hung(t, t0):
    return phone_over(_pbg(PH_BG), ui_ended(int(CLICK - ANS)), PH_X, PH_TOP - 6, PH_W * 1.024, -2.0)
def S_l8(t, t0):
    img, M = cam('l8', t, 'logan_phone', lid='08'); return vig(img, 0.3)
def S_asleep(t, t0):
    img, M = cam('asleep', t, 'ramp_run')
    return vig(zzz(img, *pt(M, *ZZ_PT), t), 0.35)
def S_rex(t, t0):
    bump = (0, math.sin(twos(t) * 11) * 2.0 + math.sin(twos(t) * 4.3) * 1.5)          # the car is moving: a small road shudder of the whole frame
    u = smooth(clamp01((t - t0 - 0.55) / 0.85)); v = clamp01((t - t0 - 1.4) / max(0.1, shot_end('rex') - t0 - 1.4))      # hold on the cap, tilt up to him, then a slow push
    a, b, c = C['rex_cap'], C['rex'][0], C['rex'][1]; p = [lerp(lerp(a[i], b[i], u), c[i], ease_io(v) if u >= 1 else 0) for i in range(3)]
    img, M = view(talk('rex_car', '09b', t), p[0], p[1], p[2], sh=bump)
    k = ((t - t0) * 0.55) % 1.0; xx = np.arange(W, dtype=np.float32)[None, :]      # a streetlight passing over the cabin (light level only)
    sw = np.exp(-((xx - (W * 1.4 - k * W * 1.8)) / 260) ** 2) * 0.16
    img = np.clip(img * (1 + sw[..., None] * np.array([1.0, 0.8, 0.55], np.float32)), 0, 1)
    return vig(img, 0.4)
def S_lis(t, t0):
    img, M = cam('lis', t, 'logan_phone'); return vig(img, 0.42)
def S_scoot(t, t0):
    tt = t - t0
    img, M = cam('scoot', t, 'siyu_scooter', sh=shake(t, t0, 18, 0.5, 4))
    if tt < 0.5: m_, c_ = speed_lines_h(t, n=26, alpha=0.3 * (1 - tt / 0.5), seed=7); img = over(img, c_, m_)
    return rec_pill(img, t, SCOOT0)
def S_pov(t, t0):
    hand = (math.sin(twos(t) * 7) * 5, math.cos(twos(t) * 5) * 4)
    img, M = cam('pov', t, 'logan_phone', sh=hand)
    img = vig(img * np.array([0.94, 0.98, 1.04], np.float32), 0.5)
    return rec_pill(viewfinder(img, t), t, SCOOT0)
def S_see(t, t0):
    u = smooth(clamp01((t - t0 - 0.35) / 0.55)); a, b = C['see']        # her face, then down with the phone as she lowers it (the tilt ends just before the dot goes out)
    img, M = view(IM['siyu_see'], lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u))
    return rec_pill(img, t, SCOOT0, frozen=REC_OUT if t >= REC_OUT else None)
def S_tis(t, t0):
    img, M = cam('tis', t, 'siyu_tissue'); return img
def S_lt(t, t0):
    img, M = cam('lt', t, 'logan_tissue'); return img
def S_puck(t, t0):
    img, M = cam('puck', t, 'hands_pov'); return vig(img, 0.45)
def S_s14(t, t0):
    img, M = cam('s14', t, 'siyu_tissue')
    return card_in(img, CARD_HUAI, t, CARDH, CARDH_XY)
def S_lt15(t, t0):
    img, M = cam('lt15', t, 'logan_tissue')
    return card_in(img, CARD_HUAI, t, CARDH + 0.1, CARDH_XY) if t < CARDH_END else img
def S_wd15(t, t0):
    img, M = cam('wd15', t, 'siyu_tissue'); return img
def S_bz(t, t0):
    on = (BUZZ <= t < BUZZ + 0.42) or (BUZZ + 0.6 <= t < BUZZ + 1.02)
    img, M = cam('bz', t, 'siyu_tissue', sh=(math.sin(twos(t) * 60) * 4, 0) if on else (0, 0))
    if on: img = emph_marks(img, *pt(M, *BUZZ_PT), 70, t, 1.0, col=(1, 1, 1))
    return img
def S_msg(t, t0):
    tt = t - t0
    k = back_out(clamp01((t - BUB) / 0.22), 1.6) if t >= BUB else 0
    img = phone_over(_pbg('siyu_tissue', 900, 500, 1.2, 0.36), ui_msg(k), 520, 60 + (1 - back_out(clamp01(tt / 0.25), 1.2)) * 500, 600 * (1 + 0.012 * clamp01(tt / 4)), 2.0)
    yy = np.arange(H, dtype=np.float32)[:, None, None]; img = img * (1 - 0.72 * np.clip((yy - 760) / 200, 0, 1))      # the frame falls to dark under the bubble, so the caption is readable over the white screen
    return card_in(img, CARD_ZT, t, CARDZ, (1430, 395))
def S_p17(t, t0):
    img, M = cam('p17', t, 'hands_pov'); return vig(img, 0.45)
def S_g17(t, t0):
    # not a cut: his eyes go from the puck in his left hand across to the glasses in his right (a pan), then a slow push on the lens
    u = smooth(clamp01((t - t0) / 0.9)); a, b, c = C['p17'][1], C['g17'][0], C['g17'][1]; v = ease_io(clamp01((t - t0 - 0.9) / max(0.1, shot_end('g17') - t0 - 0.9)))
    img, M = mv(IM['hands_pov'], [lerp(a[i], b[i], u) for i in range(3)], c, v if u >= 1 else 0)
    return vig(glint(img, M, t), 0.45)
def S_st(t, t0):
    img, M = cam('st', t, 'stand', img=IM['stand'] if flap('18', t) else IM['stand_o']); return img
def S_grin(t, t0):
    u = smooth(clamp01((t - t0) / 0.7)); a, b, c = C['st'][1], C['grin'][0], C['grin'][1]              # not a cut: a push in on him
    img, M = mv(IM['stand_lo'] if flap('19', t) else IM['stand_o'], [lerp(a[i], b[i], u) for i in range(3)], c, U('grin', t) if u >= 1 else 0); return img
def S_back(t, t0):
    bob = (0, abs(math.sin(twos(t - t0) * math.pi / 0.62)) * 3)
    img, M = cam('back', t, 'ramp_backs', sh=bob, ease=False); return vig(img, 0.35)
BLACK = np.zeros((H, W, 3), np.float32)
TITLE = shadowed([('未完待续……', 'kai', 110, (W / 2, H * 0.4), CREAM),
                  ('第4集：《没人要》', 'heavy', 84, (W / 2, H * 0.58), (255, 205, 90, 255)),
                  ('To be continued…  Episode 4: "Nobody Wants Us"', 'song', 40, (W / 2, H * 0.69), (225, 225, 230, 255))])
WORDS = [('星期五', 'xīngqīwǔ', 'Friday'), ('卖', 'mài', 'to sell'), ('帽子', 'màozi', 'hat'), ('秤', 'chèng', 'a scale'), ('拿', 'ná', 'to take, to hold'),
         ('不客气', 'bú kèqi', "you're welcome"), ('看得见', 'kàn de jiàn', 'can see'),
         ('关注', 'guānzhù', 'to follow'), ('废物', 'fèiwu', 'useless trash'), ('上面', 'shàngmiàn', 'above, on top'), ('轮到', 'lúndào', "(someone's) turn"),
         ('流血', 'liúxuè', 'to bleed'), ('耳光', 'ěrguāng', 'a slap in the face'), ('左', 'zuǒ', 'left'),
         ('右', 'yòu', 'right'), ('蛋', 'dàn', 'egg; slang: balls'), ('摔跤', 'shuāijiāo', 'wrestling'), ('拿背', 'ná bèi', 'to take the back'),
         ('裸绞', 'luǒjiǎo', 'rear naked choke'), ('认输', 'rènshū', 'give up, tap out'), ('听懂', 'tīngdǒng', 'to understand (by ear)'),
         ('眼镜', 'yǎnjìng', 'glasses'), ('眼睛', 'yǎnjing', 'eyes'), ('坏了', 'huài le', 'broken (things)'), ('死了', 'sǐ le', 'dead (people, animals)'),
         ('完蛋', 'wándàn', 'done for, screwed'), ('暂停', 'zàntíng', 'to pause, put on hold'), ('医院', 'yīyuàn', 'hospital')]      # every gold word of the episode, scenes 1-5 in order
def mk_endcard(k):
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im, 'RGBA')
    for y in range(H): d.line([(0, y), (W, y)], fill=(int(16 + 10 * y / H), int(18 + 12 * y / H), int(34 + 26 * y / H), 255))
    d.text((W / 2 - 40, 92), '第3集', font=font('heavy', 66), fill=(255, 205, 90, 255), anchor='rm'); d.ellipse([W / 2 - 8, 84, W / 2 + 8, 100], fill=(255, 205, 90, 255))
    d.text((W / 2 + 40, 92), '金色词汇', font=font('heavy', 66), fill=(255, 205, 90, 255), anchor='lm')
    d.text((W / 2, 156), 'Episode 3 · gold words', font=font('song', 36), fill=(210, 210, 225, 255), anchor='mm')
    for i, (zh, py, en) in enumerate(WORDS):
        if i >= k: break
        x = 42 + (i // 7) * 462; y = 222 + (i % 7) * 116
        d.rounded_rectangle([x, y, x + 446, y + 102], 18, fill=(255, 250, 242, 30), outline=(230, 180, 70, 160), width=2)
        d.text((x + 20, y + 51), zh, font=font('heavy', 54), fill=(255, 205, 90, 255), anchor='lm')
        tx = x + 20 + max(118, d.textlength(zh, font=font('heavy', 54))) + 18
        d.text((tx, y + 32), py, font=font('song', 36), fill=(245, 245, 250, 255), anchor='lm')
        d.text((tx, y + 72), en, font=font('song', 25), fill=(200, 205, 225, 255), anchor='lm')
    return np.array(im).astype(np.float32) / 255
ENDCARDS = [mk_endcard(k) for k in range(len(WORDS) + 1)]
def S_title(t, t0): return comp(BLACK.copy(), TITLE, smooth((t - t0 - 0.15) / 0.5))
def S_endc(t, t0):
    k = min(len(WORDS), int((t - t0 - 0.25) / 0.1) + 1) if t - t0 > 0.25 else 0
    img = ENDCARDS[k]
    img = sparkles(img.copy(), t, 10, 41, (60, 200, 1860, 1040), 6, 16, (1, 0.85, 0.45)) if k == len(WORDS) else img
    return img * (1 - smooth((t - (TITLE0 - 0.3)) / 0.3))

FN = {'wide': S_wide, 'log': S_log, 'gh': S_gh, 'give': S_give, 'on': S_on, 'um': S_um, 'on2': S_on2, 'thumb': S_thumb, 'grab': S_grab, 'run': S_run, 'pock': S_pock,
      'phr': S_phr, 'l8': S_l8, 'asleep': S_asleep, 'ph9': S_ph9, 'rex': S_rex, 'lis': S_lis, 'hung': S_hung, 'scoot': S_scoot, 'pov': S_pov, 'see': S_see,
      'tis': S_tis, 'lt': S_lt, 'puck': S_puck, 's14': S_s14, 'lt15': S_lt15, 'wd15': S_wd15, 'bz': S_bz, 'msg': S_msg, 'p17': S_p17, 'g17': S_g17, 'st': S_st,
      'grin': S_grin, 'back': S_back, 'black': lambda t, t0: BLACK, 'title': S_title, 'endc': S_endc}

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
