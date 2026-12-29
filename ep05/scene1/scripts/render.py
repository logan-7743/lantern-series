# Ep05 scene 1 renderer ("无座", the slow train: script rows 1-19 + title).  Pipeline copied from ep04/scene5/scripts/render.py.
# held key drawings + camera moves, mouth flaps on twos from aligned masked-edit patches, code-drawn FX / cards / HUD / phone screen / ticket print / title.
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
TXT = (255, 240, 200, 255); RED = (255, 110, 85)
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


# ================================================================== ep05 scene 1
KEYS = ['wide', 'siyu_seat', 'logan_ticket', 'pov_ticket', 'seat5', 'man_eye', 'trolley', 'reads', 'wheel', 'flat', 'hop', 'logan_rest', 'cheek', 'spies',
        'beckon', 'tape', 'wide_end']
IM = {k: (rd(G + k + '.png') if os.path.exists(G + k + '.png') else np.full((1024, 1536, 3), 0.4, np.float32)) for k in KEYS}
OPEN = {'siyu_seat': 'seat_open', 'logan_ticket': 'ticket_open', 'seat5': 'seat5_open', 'trolley': 'trolley_open', 'reads': 'reads_open',
        'logan_rest': 'rest_open', 'cheek': 'cheek_open', 'spies': 'spies_open', 'beckon': 'beckon_open'}
for k, pk in OPEN.items(): IM[k + '_o'] = patch_on(IM[k], pk)
IM['man_shut'] = patch_on(IM['man_eye'], 'man_shut')                   # rows 5 / 7: the same close-up with the eye closed
INK = (52, 44, 60, 255); GOLDT = (220, 160, 30, 255); HTXT = (255, 240, 200, 255)
def arrow(d, x0, x1, y, col, w=6):
    d.line([(x0, y), (x1 - 4, y)], fill=col, width=w); d.polygon([(x1, y), (x1 - 3.2 * w, y - 2.2 * w), (x1 - 3.2 * w, y + 2.2 * w)], fill=col)
def rich(d, x, y, s, fk, sz, fill, dotcol=None, measure=False):
    """left-middle anchored text with the glyphs the heavy font lacks or draws badly: ¥ (other font), − (stroke), · (disc), ： (two discs), → (shape), ✓ ✗ (shapes)."""
    f = font(fk, sz); cx = x; buf = ''
    def flush():
        nonlocal cx, buf
        if buf:
            if not measure: d.text((cx, y), buf, font=f, fill=fill, anchor='lm')
            cx += d.textlength(buf, font=f); buf = ''
    for ch in s:
        if ch in '¥−·：→✓✗':
            flush()
            if ch == '¥':
                fy = font('hira', sz)
                if not measure: d.text((cx, y), ch, font=fy, fill=fill, anchor='lm')
                cx += d.textlength(ch, font=fy)
            elif ch == '−':
                if not measure: d.line([(cx + sz * 0.08, y + sz * 0.02), (cx + sz * 0.5, y + sz * 0.02)], fill=fill, width=max(3, int(sz * 0.1)))
                cx += sz * 0.58
            elif ch == '·':
                if not measure: dot(d, cx + sz * 0.42, y + 2, max(3, sz * 0.11), dotcol or fill)
                cx += sz * 0.84
            elif ch == '：':
                if not measure: dot(d, cx + sz * 0.26, y - sz * 0.2, max(3, sz * 0.09), fill); dot(d, cx + sz * 0.26, y + sz * 0.24, max(3, sz * 0.09), fill)
                cx += sz * 0.6
            elif ch == '→':
                if not measure: arrow(d, cx + sz * 0.12, cx + sz * 0.9, y + 2, fill, max(3, int(sz * 0.09)))
                cx += sz * 1.02
            elif ch == '✓':
                if not measure: _check(d, cx + sz * 0.1, y - sz * 0.42, sz * 0.8, (110, 220, 130, 255), max(5, int(sz * 0.14)))
                cx += sz
            elif ch == '✗':
                if not measure: _cross(d, cx + sz * 0.14, y - sz * 0.34, sz * 0.66, (235, 80, 70, 255), max(5, int(sz * 0.14)))
                cx += sz
        else: buf += ch
    flush(); return cx
def rlen(s, fk, sz): return rich(ImageDraw.Draw(Image.new('RGB', (4, 4))), 0, 0, s, fk, sz, None, measure=True)

# ------------------------------------------------------------------ cards
CARD_WU = pair_card(40, 60, 800, '无座', 'wú zuò', 'no seat (a standing ticket)', '五座', 'wǔ zuò', 'seat five', gsz=104, bsz=80)
def wu_small(x, y, w=540, h=192):
    """the 无座 / 五座 pair card, compact (the two-shot has little free space above the heads)."""
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 20, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 20, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 26, y + 12), '无座', font=font('heavy', 72), fill=(220, 160, 30, 255)); tx = x + 26 + d.textlength('无座', font=font('heavy', 72)) + 20
        d.text((tx, y + 14), 'wú zuò', font=font('song', 38), fill=DARK); d.text((tx, y + 60), 'no seat (standing)', font=font('song', 25), fill=MID)
        _check(d, x + w - 70, y + 24, 44)
        d.line([(x + 22, y + 100), (x + w - 22, y + 100)], fill=(225, 215, 200, 255), width=3)
        grey = (150, 140, 135, 255)
        d.text((x + 26, y + 110), '五座', font=font('heavy', 60), fill=grey); bw = d.textlength('五座', font=font('heavy', 60))
        d.line([(x + 20, y + 110 + 37), (x + 32 + bw, y + 110 + 37)], fill=(215, 60, 50, 255), width=6)
        d.text((tx, y + 110), 'wǔ zuò', font=font('song', 34), fill=grey); d.text((tx, y + 152), 'seat five', font=font('song', 25), fill=grey)
        _cross(d, x + w - 66, y + 124, 38)
    return rgba_layer(dr)
CARD_WUS = wu_small(1350, 22)
def rows_card(x, y, w, rows, hsz=62, rh=88, extra=None):
    """a list card: rows of (hanzi, pinyin, english).  extra = one more row under a rule."""
    n = len(rows) + (1 if extra else 0); h = 30 + n * rh + (14 if extra else 0)
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        hw = max(d.textlength(r[0], font=font('heavy', hsz)) for r in rows + ([extra] if extra else []))
        cy = y + 15 + rh / 2
        for i, (han, py, en) in enumerate(rows + ([extra] if extra else [])):
            if extra and i == len(rows): d.line([(x + 26, cy - rh / 2 + 4), (x + w - 26, cy - rh / 2 + 4)], fill=(225, 215, 200, 255), width=3); cy += 14
            d.text((x + 30, cy - 2), han, font=font('heavy', hsz), fill=GOLDT, anchor='lm')
            d.text((x + 30 + hw + 22, cy - 19), py, font=font('song', int(hsz * 0.56)), fill=DARK, anchor='lm')
            d.text((x + 30 + hw + 22, cy + 21), en, font=font('song', int(hsz * 0.44)), fill=MID, anchor='lm')
            cy += rh
    return rgba_layer(dr)
CARD_ZHAN = rows_card(40, 60, 560, [('站', 'zhàn', 'to stand'), ('坐', 'zuò', 'to sit')], hsz=92, rh=118)
CARD_SPON = rows_card(1010, 250, 860, [('耳光哥', 'Ěrguāng gē', '"Slap Bro"'), ('赞助', 'zànzhù', 'sponsorship'), ('包吃包住', 'bāo chī bāo zhù', 'food and bed included')], hsz=66, rh=96)
CARD_RUAN = rows_card(1286, 70, 600, [('软卧', 'ruǎnwò', 'soft sleeper (a bed)'), ('硬座', 'yìngzuò', 'hard seat'), ('无座', 'wú zuò', 'no seat')], hsz=60, rh=90,
                      extra=('跟踪', 'gēnzōng', 'to tail, to follow'))

# ------------------------------------------------------------------ Lantern HUD
def hud_panel(x, y, w, rows, en=None, col=(255, 205, 90), sz=52, rh=78):
    """dark panel, gold outline, corner ticks (ep03/ep04 look).  rows = list of (text, rgba or None); text goes through rich()."""
    h = 22 + len(rows) * rh + (44 if en else 6)
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 14, fill=(20, 14, 8, 224), outline=col + (255,), width=3)
        for (sx, sy) in ((x - 8, y - 8), (x + w + 8, y - 8), (x - 8, y + h + 8), (x + w + 8, y + h + 8)):
            dx = 30 if sx < x else -30; dy = 30 if sy < y else -30
            d.line([(sx, sy), (sx + dx, sy)], fill=col + (255,), width=4); d.line([(sx, sy), (sx, sy + dy)], fill=col + (255,), width=4)
        cy = y + 20 + rh / 2
        for r_i, (s_, c) in enumerate(rows):
            cx = x + 28
            if r_i == 0: draw_lantern(d, x + 52, cy, 50, col + (255,), 4); cx = x + 98
            rich(d, cx, cy, s_, 'heavy', sz, c or HTXT, dotcol=col + (255,)); cy += rh
        if en: d.text((x + 28, y + h - 28), en, font=font('song', 29), fill=(215, 200, 170, 255), anchor='lm')
    return rgba_layer(dr)
HUD_SPEND = hud_panel(1090, 84, 770, [('支出：火车票 ×2 · ¥690', None)], 'spent: train tickets ×2 · ¥690', sz=52)
HUD_SPY = hud_panel(1300, 110, 580, [('胖哥 · 瘦哥', None), ('见过：车库', None), ('预测：跟踪 · 100%', None)], 'Fat Bro · Thin Bro · seen: the garage · tailing you: 100%'[:44], sz=50)
HUD_SPY = hud_panel(1300, 110, 580, [('胖哥 · 瘦哥', None), ('见过：车库', None), ('预测：跟踪 · 100%', None)], None, sz=50)
def _spy_en():
    def dr(im, d):
        d.rounded_rectangle([1300, 384, 1880, 384 + 128], 12, fill=(20, 14, 8, 224))
        for i, s_ in enumerate(('Fat Bro · Thin Bro', 'seen before: the garage', 'prediction: tailing you · 100%')):
            d.text((1326, 410 + i * 38), s_, font=font('song', 32), fill=(235, 220, 185, 255), anchor='lm')
    return rgba_layer(dr)
SPY_EN = _spy_en()
_ST = {}
def status(q, lit=False):
    """status corner, bottom left (ep05/ref/README geometry: x=64, y=742, h=76): lantern icon + 钱够：N天 · 签证：46天."""
    if (q, lit) in _ST: return _ST[(q, lit)]
    x, y, hgt = 64, 742, 76; f = font('heavy', 46)
    segs = [('钱够', 0), ('colon', 0), (str(q), 1), ('天', 0), ('dot', 0), ('签证', 0), ('colon', 0), ('46', 2), ('天', 0)]
    def dr(im, d):
        wtot = 84
        for s_, fl in segs: wtot += 30 if s_ == 'colon' else (48 if s_ == 'dot' else d.textlength(s_, font=f) + 2)
        d.rounded_rectangle([x, y, x + wtot + 26, y + hgt], 12, fill=(20, 14, 8, 215), outline=GOLD, width=3)
        draw_lantern(d, x + 44, y + hgt / 2 - 3, 40, GOLD, 3); cx = x + 84
        for s_, fl in segs:
            if s_ == 'colon': dot(d, cx + 12, y + hgt / 2 - 11, 5, HTXT); dot(d, cx + 12, y + hgt / 2 + 13, 5, HTXT); cx += 30
            elif s_ == 'dot': dot(d, cx + 24, y + hgt / 2 + 1, 6, GOLD); cx += 48
            else:
                col = (255, 255, 255, 255) if (fl == 1 and lit) else (GOLD if fl else HTXT)
                d.text((cx, y + hgt / 2), s_, font=f, fill=col, anchor='lm')
                if fl == 1: _ST['qx'] = cx + d.textlength(s_, font=f) / 2
                cx += d.textlength(s_, font=f) + 2
    _ST[(q, lit)] = rgba_layer(dr); return _ST[(q, lit)]
def pov(img, st=None, a=1.0):
    """through the glasses: soft dark lens edge, gold corner ticks, the lantern mark top-left, the status corner bottom-left."""
    img = img * (1 - LENSV); img = comp(img, POVLAY, a)
    return comp(img, st, a) if st is not None else img
def rec_pill(img, t):
    if t < REC_ON or t >= ASK0: return img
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
def sway(t, a=2.2): return (math.sin(t * 2.1) * a + math.sin(t * 5.3) * a * 0.3, math.sin(t * 3.4 + 1) * a * 0.6)      # the train: a small whole-frame sway (camera only)
def burst(img, x, y, t, t0, s=150, d=0.32, col=(1, 1, 1), rot=0.3, n=10):
    """a code-drawn impact star: a spiky burst that pops and is gone."""
    u = (t - t0) / d
    if u < 0 or u > 1: return img
    r = s * (0.55 + 0.6 * ease_out(u)); m = np.zeros((H, W), np.float32); pts = []
    for i in range(n * 2):
        a_ = rot + i * math.pi / n; rr = r if i % 2 == 0 else r * 0.46
        pts.append([x + math.cos(a_) * rr, y + math.sin(a_) * rr])
    cv2.fillPoly(m, [np.array(pts, np.int32)], 1.0, cv2.LINE_AA)
    ol = np.clip(cv2.dilate(m, np.ones((9, 9), np.uint8)) - m, 0, 1)
    img = over(img, np.array([0.2, 0.08, 0.05], np.float32), ol); return over(img, np.array(col, np.float32), m)

# ------------------------------------------------------------------ the ticket (drawn in code): 新海 → 成都 · 硬座车厢 · 无座 · ¥345
TW, TH = 1320, 740
def ticket_ink(d, ring=0.0, ink=INK):
    """the printing of the ticket, laid out to stay clear of the lower-left corner (where his thumb is in the POV drawing)."""
    f = font('heavy', 150); y0 = 190
    d.text((90, y0), '新海', font=f, fill=ink, anchor='lm'); arrow(d, 440, 760, y0 + 4, ink, 14); d.text((TW - 90, y0), '成都', font=f, fill=ink, anchor='rm')
    d.line([(90, 300), (TW - 90, 300)], fill=ink[:3] + (150,), width=4)
    d.text((440, 400), '硬座车厢', font=font('hei', 78), fill=ink, anchor='lm')
    d.text((TW - 90, 400), '无座', font=font('heavy', 118), fill=(190, 40, 40, 255), anchor='rm')
    rich(d, 440, 610, '¥345', 'heavy', 104, ink)
    for i in range(9): d.rectangle([TW - 330 + i * 28, 560, TW - 318 + i * 28, 660], fill=ink[:3] + (110,))      # a row of plain bars: decoration, not a code
    if ring > 0:
        wz = d.textlength('无座', font=font('heavy', 118)); cx, cy = TW - 90 - wz / 2, 404; pts = []
        for i in range(int(70 * ring) + 1):
            a_ = -2.2 + i / 70 * 2 * math.pi * 1.08; pts.append((cx + math.cos(a_) * (wz / 2 + 34), cy + math.sin(a_) * 92 + i * 0.12))
        if len(pts) > 1: d.line(pts, fill=(225, 50, 45, 255), width=12, joint='curve')
def ticket_flat(ring=0.0):
    im = Image.new('RGBA', (TW, TH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, TW - 1, TH - 1], 26, fill=(246, 208, 206, 255), outline=(190, 150, 150, 255), width=4)
    d.rounded_rectangle([0, 500, TW - 1, TH - 1], 26, fill=(196, 214, 232, 255)); d.rectangle([0, 500, TW - 1, 540], fill=(196, 214, 232, 255))
    d.rounded_rectangle([0, 0, TW - 1, TH - 1], 26, outline=(170, 140, 145, 255), width=4)
    ticket_ink(d, ring); return np.array(im).astype(np.float32) / 255
_TK = {}
def ticket_sprite(ring):
    k = round(ring, 2)
    if k not in _TK: _TK[k] = ticket_flat(k)
    return _TK[k]
TQ = [(455, 303), (1108, 297), (1142, 663), (515, 690)]            # the blank ticket's four corners in pov_ticket.png (TL, TR, BR, BL), measured
def _pov_ticket():
    lay = Image.new('RGBA', (TW, TH), (0, 0, 0, 0)); ticket_ink(ImageDraw.Draw(lay), 0.0)
    a = np.array(lay).astype(np.float32) / 255
    Mp = cv2.getPerspectiveTransform(np.float32([[0, 0], [TW, 0], [TW, TH], [0, TH]]), np.float32(TQ))
    w = cv2.warpPerspective(a, Mp, (1536, 1024), flags=cv2.INTER_AREA)
    src = IM['pov_ticket']; hsv = cv2.cvtColor(src, cv2.COLOR_RGB2HSV)
    paper = ((src.min(2) > 0.52) & (hsv[..., 1] < 0.36)).astype(np.float32)                  # only on the paper: never on his thumb
    al = w[..., 3:4] * cv2.erode(paper, np.ones((3, 3), np.uint8))[..., None]
    lum = np.clip(cv2.GaussianBlur(src.mean(2), (0, 0), 2)[..., None] / 0.78, 0.6, 1.1)       # the paper's own creases shade the print
    return src * (1 - al) + w[..., :3] * lum * al
IM['pov_ticket_t'] = _pov_ticket()
PLATE = [(1305, 158), (1412, 141), (1414, 178), (1305, 193)]                               # seat5.png: the blank number plate's corners (TL, TR, BR, BL), measured; set below
def _plate5(key, quad):
    S_ = 4; w_, h_ = 300 * S_, 100 * S_
    lay = Image.new('RGBA', (w_, h_), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.text((w_ / 2, h_ / 2 - 4 * S_), '5', font=font('heavy', 84 * S_), fill=(30, 40, 90, 255), anchor='mm')
    a = np.array(lay).astype(np.float32) / 255
    Mp = cv2.getPerspectiveTransform(np.float32([[0, 0], [w_, 0], [w_, h_], [0, h_]]), np.float32(quad))
    w = cv2.warpPerspective(a, Mp, (1536, 1024), flags=cv2.INTER_AREA); src = IM[key]
    lum = np.clip(cv2.GaussianBlur(src.mean(2), (0, 0), 3)[..., None] / 0.8, 0.5, 1.1)
    return src * (1 - w[..., 3:4]) + w[..., :3] * lum * w[..., 3:4]
IM['seat5_n'] = _plate5('seat5', PLATE); IM['seat5_n_o'] = _plate5('seat5_o', PLATE)

# ------------------------------------------------------------------ her phone (drawn in code)
UW, UH = 704, 1446
TITLE_LINES = ['《我的合伙人被四个人', '打了。我只拍到一半。》']
COMMENTS = ['后一半呢？', '这个老外挺能扛', '建议改名：耳光哥', '耳光哥还活着吗？']
COMM_EN = ["Where's the other half?", 'This foreigner can take a beating', 'Suggest a new name: Slap Bro', 'Is Slap Bro still alive?']
def ui_video(t):
    def dr(im, d):
        d.rectangle([0, 0, UW, 120], fill=(250, 250, 252)); d.line([(0, 120), (UW, 120)], fill=(220, 220, 226), width=2)
        d.line([(52, 44), (30, 64), (52, 84)], fill=(60, 60, 70), width=6, joint='curve')
        d.text((UW / 2, 64), '我的视频', font=font('heavy', 46), fill=(30, 30, 36), anchor='mm')
        d.rounded_rectangle([34, 148, UW - 34, 418], 20, fill=(52, 54, 62))
        d.polygon([(UW / 2 - 30, 244), (UW / 2 - 30, 322), (UW / 2 + 40, 283)], fill=(235, 235, 240))
        d.rounded_rectangle([UW - 168, 356, UW - 54, 402], 12, fill=(20, 20, 24)); d.text((UW - 111, 379), '0:47', font=font('hira', 30), fill=(240, 240, 244), anchor='mm')
        for i, s_ in enumerate(TITLE_LINES): d.text((38, 468 + i * 62), s_, font=font('heavy', 48), fill=(24, 24, 30), anchor='lm')
        if t >= STATS:
            k = clamp01((t - STATS) / 0.5); v = 38.6 * ease_out(k)
            d.text((38, 628), '播放', font=font('hei', 40), fill=(120, 120, 132), anchor='lm')
            d.text((130, 626), f'{v:.1f}万', font=font('heavy', 58), fill=(232, 64, 76), anchor='lm')
            d.text((38, 708), '粉丝 本周', font=font('hei', 40), fill=(120, 120, 132), anchor='lm')
            x1 = rich(d, 228, 706, '−2,000', 'heavy', 46, (150, 150, 160))
            d.line([(226, 708), (x1 + 2, 708)], fill=(150, 150, 160), width=4)
            if t >= STATS + 0.55:
                arrow(d, x1 + 14, x1 + 62, 708, (90, 90, 100), 5); d.text((x1 + 76, 704), '+3,100', font=font('heavy', 58), fill=(40, 160, 90), anchor='lm')
        d.line([(0, 764), (UW, 764)], fill=(226, 226, 232), width=2)
        for i, s_ in enumerate(COMMENTS):
            if t < COMM[i]: break
            y = 800 + i * 76
            d.ellipse([34, y - 24, 82, y + 24], fill=[(150, 180, 220), (220, 170, 150), (170, 210, 170), (210, 190, 230)][i])
            hot = '耳光哥' in s_
            if hot: d.rounded_rectangle([94, y - 32, UW - 30, y + 32], 14, fill=(255, 244, 214))
            cx = 106
            for seg in s_.replace('耳光哥', '|耳光哥|').split('|'):
                if not seg: continue
                cx = rich(d, cx, y, seg, 'heavy' if seg == '耳光哥' else 'hei', 44, (214, 60, 50) if seg == '耳光哥' else (30, 30, 36))
    im = Image.new('RGB', (UW, UH), (244, 244, 248)); dr(im, ImageDraw.Draw(im)); return im
MSG_LINES = ['耳光哥来成都吗？', '包吃包住两晚，', '拍一条视频。']
def ui_msg(t):
    def dr(im, d):
        d.rectangle([0, 0, UW, 130], fill=(250, 250, 252)); d.line([(0, 130), (UW, 130)], fill=(220, 220, 226), width=2)
        d.line([(52, 48), (30, 68), (52, 88)], fill=(60, 60, 70), width=6, joint='curve')
        d.text((UW / 2 + 10, 68), '辣不死火锅（成都）', font=font('heavy', 46), fill=(30, 30, 36), anchor='mm')
        d.text((UW / 2, 186), '星期四 23:12', font=font('hei', 28), fill=(160, 160, 170), anchor='mm')
        k = back_out(clamp01((t - MSG0 - 0.25) / 0.25), 1.4)
        if t >= MSG0 + 0.25:
            d.ellipse([28, 236, 108, 316], fill=(200, 50, 40)); d.pieslice([44, 262, 92, 310], 0, 180, fill=(250, 220, 120)); d.line([(40, 284), (96, 284)], fill=(120, 30, 20), width=5)   # a little pot
            x0, y0 = 128, 240; x1 = x0 + int(520 * k); y1 = y0 + int(300 * k)
            d.rounded_rectangle([x0, y0, x1, y1], 26, fill=(255, 255, 255), outline=(218, 218, 226), width=2)
            if k >= 0.98:
                for i, s_ in enumerate(MSG_LINES):
                    cx = x0 + 28
                    for seg in s_.replace('耳光哥', '|耳光哥|').replace('包吃包住', '|包吃包住|').split('|'):
                        if seg: cx = rich(d, cx, y0 + 66 + i * 86, seg, 'heavy' if seg in ('耳光哥', '包吃包住') else 'hei', 56, (214, 60, 50) if seg == '耳光哥' else (24, 24, 30))
        d.rounded_rectangle([24, UH - 420, UW - 24, UH - 340], 40, fill=(255, 255, 255), outline=(214, 214, 222), width=2)
    im = Image.new('RGB', (UW, UH), (236, 238, 242)); dr(im, ImageDraw.Draw(im)); return im
def side_notes(lines, t, times, x=1000, y=250, dy=92, sz=38):
    def dr(im, d):
        for i, s_ in enumerate(lines):
            if t < times[i]: break
            d.text((x, y + i * dy), s_, font=font('song', sz), fill=(255, 248, 235, 255), anchor='lm', stroke_width=4, stroke_fill=(15, 10, 8, 230))
    return rgba_layer(dr)

# ------------------------------------------------------------------ shots.  Cameras: (centre x, centre y, zoom) in source px of the 1536x1024 drawings.
C = {}
def day_card(img, t):
    a = smooth((t - DAY0) / 0.35) * (1 - smooth((t - (SIYU2_0 - 0.4)) / 0.3))
    if a <= 0: return img
    def dr(im, d):
        f = font('kai', 108); cx0 = 1500; y = 212
        wa, wb = d.textlength('星期四', font=f), d.textlength('晚上', font=f); x0 = cx0 - (wa + wb + 80) / 2
        d.text((x0, y), '星期四', font=f, fill=CREAM, anchor='lm'); dot(d, x0 + wa + 40, y + 6, 10, GOLD); d.text((x0 + wa + 80, y), '晚上', font=f, fill=CREAM, anchor='lm')
        f2 = font('kai', 76); y2 = y + 116
        segs = [('新海', None), ('arrow', 70), ('成都', None), ('dot', 60), ('22小时', None)]
        tot = sum((d.textlength(s_, font=f2) if v is None else v) for s_, v in segs); cx = cx0 - tot / 2
        for s_, v in segs:
            if s_ == 'arrow': arrow(d, cx + 10, cx + v - 10, y2 + 4, CREAM, 6); cx += v
            elif s_ == 'dot': dot(d, cx + v / 2, y2 + 4, 8, GOLD); cx += v
            else: d.text((cx, y2), s_, font=f2, fill=CREAM, anchor='lm'); cx += d.textlength(s_, font=f2)
        d.text((cx0, y2 + 82), 'Thursday night  ·  Xinhai to Chengdu  ·  22 hours', font=font('song', 34), fill=(235, 228, 215, 255), anchor='mm')
    lay = rgba_layer(dr); sh = cv2.GaussianBlur(lay[..., 3], (0, 0), 10)
    img = img * (1 - np.clip(sh * 1.3, 0, 0.82)[..., None] * a)
    return comp(img, lay, a)
C['est'] = ((768, 520, 1.0), (768, 512, 1.05))
REC_LED = (72, 572)                                                     # the phone on its tripod in wide.png
def S_est(t, t0):
    img, M = mv(IM['wide'], *C['est'], U('est', t), sh=sway(t))
    if t >= REC_ON and int(twos(t) * 2.5) % 2 == 0:
        x, y = pt(M, *REC_LED); m = np.zeros((H, W), np.float32); cv2.circle(m, (int(x), int(y)), 5, 1.0, -1, cv2.LINE_AA)
        img = over(img, np.array([1.0, 0.2, 0.15], np.float32), np.clip(m + cv2.GaussianBlur(m, (0, 0), 5) * 0.8, 0, 1))
    return rec_pill(day_card(img, t), t)
C['siyu2'] = ((700, 470, 1.15), (708, 466, 1.19)); C['siyu2b'] = ((708, 466, 1.19), (714, 462, 1.22))
def S_siyu2(t, t0):
    img, M = mv(lids('siyu_seat', t, '02'), *C['siyu2'], U('siyu2', t), sh=sway(t)); return rec_pill(img, t)
def S_siyu2b(t, t0):
    img, M = mv(lids('siyu_seat', t, '02'), *C['siyu2b'], U('siyu2b', t), sh=shake(t, t0 - 0.2, 20, 0.5, 4)); return rec_pill(img, t)
C['sleep'] = ((726, 300, 2.0), (726, 296, 2.06))
def zzz(img, t, t0, x, y):
    """three code-drawn Z strokes drifting up (he is asleep)."""
    m = np.zeros((H, W), np.float32)
    for i in range(3):
        u = ((twos(t) - t0) * 0.9 + i * 0.33) % 1.0; s = 26 + 34 * u; xx = x + 70 * u + 16 * math.sin(u * 6 + i); yy = y - 150 * u
        p = np.array([[xx - s / 2, yy - s / 2], [xx + s / 2, yy - s / 2], [xx - s / 2, yy + s / 2], [xx + s / 2, yy + s / 2]], np.int32)
        cv2.polylines(m, [p], False, float(math.sin(math.pi * u) ** 0.6), max(4, int(s * 0.16)), cv2.LINE_AA)
    ol = np.clip(cv2.dilate(m, np.ones((7, 7), np.uint8)) - m, 0, 1)
    img = over(img, np.array([0.1, 0.12, 0.2], np.float32), ol * 0.8); return over(img, np.array([0.9, 0.95, 1.0], np.float32), m)
def S_sleep(t, t0):
    img, M = mv(IM['wide'], *C['sleep'], U('sleep', t), sh=shake(t, JOLT, 30, 0.4, 7) if t >= JOLT else sway(t, 3.5))
    if t < JOLT: img = zzz(img, t, t0, *pt(M, 800, 190))
    else:
        m_, c_ = speed_lines_h(t, n=26, alpha=0.35, seed=5); img = over(img, c_, m_)
    return rec_pill(img, t)
C['ask'] = ((768, 500, 1.0), (790, 480, 1.07))
def S_ask(t, t0):
    img, M = mv(lids('logan_ticket', t, '03'), *C['ask'], U('ask', t), sh=sway(t)); return img
def S_tick(t, t0):
    tt = t - t0
    bg = blurred('pov_ticket', (768, 512, 1.1), 18, 0.45)
    spr = ticket_sprite(clamp01((t - RING) / 0.35) if t >= RING else 0.0)
    k = back_out(clamp01(tt / 0.25), 1.3); s = (0.9 + 0.1 * k) * (1 + 0.012 * tt)
    Mx = cv2.getRotationMatrix2D((TW / 2, TH / 2), 3.0, s); Mx[0, 2] += 960 - TW / 2; Mx[1, 2] += 420 - TH / 2 + (1 - k) * 300
    lay = cv2.warpAffine(spr, Mx, (W, H), flags=cv2.INTER_LINEAR)
    a = (lay[..., 3] > 0.5).astype(np.float32); a = cv2.GaussianBlur(a, (0, 0), 0.8)
    shd = cv2.GaussianBlur(np.roll(np.roll(a, 20, 0), 16, 1), (0, 0), 18)[..., None] * 0.6
    img = bg * (1 - shd); return img * (1 - a[..., None]) + lay[..., :3] * a[..., None]
C['pov'] = ((735, 524, 1.05), (738, 526, 1.07))
def S_pov(t, t0):
    img, M = mv(IM['pov_ticket_t'], *C['pov'], U('pov', t), sh=sway(t, 1.5))
    q = 7 if t >= DEC else 8; lit = DEC <= t < DEC + 0.6
    img = pov(img, status(q, lit))
    img = card_in(img, HUD_SPEND, t, SPEND, (1475, 150))
    if DEC <= t < DEC + 0.9:                                                # −1 lifts off the number as it ticks down
        u = (t - DEC) / 0.9
        def dr(im, d): rich(d, _ST['qx'] - 30, 720 - 54 * ease_out(u), '−1', 'heavy', 50, (255, 120, 90, int(255 * (1 - u ** 2))))
        img = comp(img, rgba_layer(dr), 1.0)
        if u < 0.3: img = flash(img, 0.1 * (1 - u / 0.3), (1.0, 0.5, 0.3))
    return img
C['seat'] = ((768, 512, 1.0), (790, 500, 1.06)); TAPXY = (940, 590)
def S_seat(t, t0):
    img, M = mv(lids('seat5_n', t, '05'), *C['seat'], U('seat', t), sh=shake(t, TAP, 7, 0.25, 3) if t >= TAP else sway(t))
    for k in (TAP, TAP + 0.22):
        if 0 <= t - k < 0.16: img = emph_marks(img, *pt(M, *TAPXY), 70, t, 0.95, col=(1, 1, 1))
    return img
C['eye'] = ((820, 500, 1.08), (870, 492, 1.16)); OPEN_AT = 0.5
def S_eye(t, t0):
    img, M = mv(IM['man_shut'] if t - t0 < OPEN_AT else IM['man_eye'], *C['eye'], U('eye', t), sh=sway(t)); return img
C['trol'] = ((768, 512, 1.0), (768, 440, 1.2))
def S_trol(t, t0):
    img, M = mv(lids('trolley', t, '06', '07'), *C['trol'], ease_io(clamp01((t - t0) / (READS0 - t0))), sh=sway(t)); return img
C['reads'] = ((768, 512, 1.0), (768, 512, 1.0))
def S_reads(t, t0):
    img, M = mv(lids('reads', t, '07'), *C['reads'], U('reads', t), sh=sway(t))
    return card_in(img, CARD_WUS, t, CARDW, (1620, 118))
def S_eye2(t, t0):
    img, M = mv(IM['man_eye'] if t < SHUT else IM['man_shut'], C['eye'][1], (872, 490, 1.2), U('eye2', t), sh=sway(t))
    return comp(img, CARD_WUS, 1.0)
C['wheel'] = ((700, 540, 1.12), (690, 548, 1.2)); TOE = (500, 612)
def S_wheel(t, t0):
    tt = t - t0
    img, M = mv(IM['wheel'], *C['wheel'], ease_out(clamp01(tt / 0.4)), sh=shake(t, t0, 22, 0.4, 5))
    img = burst(img, *pt(M, TOE[0], TOE[1]), t, t0 + 0.02, 120, 0.36, (1, 0.95, 0.6))
    if tt > 0.4:
        for i in range(3):                                                 # pain lines off the toe, redrawn on twos
            if (fr(twos(t)) // 2 + i) % 3: img = emph_marks(img, *pt(M, TOE[0] + 120 + i * 30, TOE[1] - 120 - i * 10), 56, t, 0.9, col=(1, 1, 1))
    return img
C['flat'] = ((768, 470, 1.06), (768, 460, 1.0))
def S_flat(t, t0):
    tt = t - t0
    img, M = mv(IM['flat'], *C['flat'], ease_out(clamp01(tt / 0.35)), sh=shake(t, t0, 28, 0.5, 8) if tt < 0.5 else sway(t))
    if tt < 0.5: m_, c_ = focus_lines(t, alpha=0.5 * (1 - tt / 0.5), seed=6, inner=(0.8, 0.75)); img = over(img, c_, m_)
    return card_in(img, CARD_ZHAN, t, CARDZ, (320, 190))
C['hop'] = ((768, 512, 1.0), (768, 500, 1.05))
def S_hop(t, t0):
    hopy = -abs(math.sin((twos(t) - t0) * math.pi / 0.55)) * 7                # the camera bobs with his hops (whole frame)
    img, M = mv(IM['hop'], *C['hop'], U('hop', t), sh=(sway(t)[0], hopy)); return img
C['rest'] = ((768, 440, 1.12), (768, 430, 1.18)); C['farm'] = ((740, 330, 1.6), (740, 324, 1.7))
def S_rest(t, t0):
    img, M = mv(lids('logan_rest', t, '10'), *C['rest'], U('rest', t), sh=sway(t)); return img
C['mand'] = ((740, 505, 1.2), (748, 501, 1.25))
def S_mand(t, t0):
    img, M = mv(lids('siyu_seat', t, '11'), *C['mand'], U('mand', t), sh=sway(t)); return img
SPK = (960, 250)
def S_farm(t, t0):
    img, M = mv(lids('logan_rest', t, '12'), *C['farm'], U('farm', t), sh=sway(t) if t < BUZZ else shake(t, BUZZ, 5, 0.5, 2, f=40))
    return sparkle_glint(img, *pt(M, *SPK), t, SPARK, 54)
PHX = 315
def S_phone(t, t0):
    tt = t - t0
    bg = blurred('siyu_seat', (760, 480, 1.2), 16, 0.4)
    img = phone_over(bg, ui_video(t), PHX, 24 + (1 - back_out(clamp01(tt / 0.25), 1.2)) * 500, 545 * (1 + 0.01 * clamp01(tt / 4)), -2.0)
    for i in range(4):
        if 0 <= t - COMM[i] < 0.12: img = flash(img, 0.04, (1, 1, 1))
    return comp(img, side_notes(['(her video)  views: 386,000', 'followers this week:  −2,000  →  +3,100'] + COMM_EN, t, [STATS, STATS + 0.55] + COMM, x=760, y=190, dy=96, sz=42), 1.0)
C['cheek'] = ((768, 430, 1.1), (768, 420, 1.18))
def S_cheek(t, t0):
    img, M = mv(lids('cheek', t, '14'), *C['cheek'], U('cheek', t), sh=sway(t)); return img
def S_msg(t, t0):
    tt = t - t0
    bg = blurred('siyu_seat', (760, 480, 1.25), 16, 0.4)
    img = phone_over(bg, ui_msg(t), PHX, 24 + (1 - back_out(clamp01(tt / 0.25), 1.2)) * 500, 545 * (1 + 0.01 * clamp01(tt / 4)), 2.0)
    if t >= MSG0 + 0.6:
        img = comp(img, side_notes(['"Slap Bro, are you coming to Chengdu?', ' Two nights, food and bed included.', ' Shoot one video."'], t, [0, 0, 0], x=1010, y=80, dy=50, sz=38), smooth((t - MSG0 - 0.6) / 0.3))
    return card_in(img, CARD_SPON, t, CARDS, (1440, 400))
C['spov'] = ((900, 470, 1.0), (910, 450, 1.06)); C['spy'] = ((930, 430, 1.22), (940, 424, 1.3))
BOX_F = (400, 170, 800, 770); BOX_T = (690, 170, 1110, 770)                  # 胖哥 / 瘦哥 in spies.png (source px)
GLASS = (397, 78, 1160, 776)                                                # the glass of the door window in spies.png
def _curtain_tex():
    w, h = GLASS[2] - GLASS[0] + 40, GLASS[3] - GLASS[1]
    xx = np.arange(w, dtype=np.float32)[None, :]; yy = np.arange(h, dtype=np.float32)[:, None] / h
    fold = 0.5 + 0.5 * np.sin(xx / 13.0 + 1.2 * np.sin(xx / 47.0) + 0.6 * yy)
    v = 0.62 + 0.3 * fold ** 1.5
    tex = np.dstack([v * 0.56, v * 0.70, v * 0.82]) * (1 - 0.25 * yy)[..., None] * np.ones((h, w, 1), np.float32)
    tex[:, -5:] *= 0.45                                                       # the leading hem
    return tex.astype(np.float32)
CURT_TEX = _curtain_tex()
def curtain(img, M, k):
    """the little curtain drawn across the glass: an opaque cloth panel sliding rigidly from the left, clipped to the window."""
    if k <= 0: return img
    xr = lerp(GLASS[0] + 90, GLASS[2] + 6, k); tw = CURT_TEX.shape[1]
    lay = np.zeros((1024, 1536, 3), np.float32); al = np.zeros((1024, 1536), np.float32)
    x0 = int(xr - tw); sx0 = max(GLASS[0], x0); sx1 = int(min(GLASS[2], xr))
    if sx1 <= sx0: return img
    lay[GLASS[1]:GLASS[3], sx0:sx1] = CURT_TEX[:, sx0 - x0:sx1 - x0]; al[GLASS[1]:GLASS[3], sx0:sx1] = 1.0
    gm = np.zeros((1024, 1536), np.uint8); cv2.rectangle(gm, (GLASS[0], GLASS[1]), (GLASS[2], GLASS[3]), 1, -1)
    al = al * gm
    L2 = cv2.warpAffine(lay, M, (W, H), flags=cv2.INTER_LINEAR); A2 = cv2.warpAffine(al, M, (W, H), flags=cv2.INTER_LINEAR)
    A2 = (A2 > 0.5).astype(np.float32); A2 = cv2.GaussianBlur(A2, (0, 0), 0.8)[..., None]
    return img * (1 - A2) + L2 * A2
def S_spov(t, t0):
    img, M = mv(IM['spies'], *C['spov'], U('spov', t), sh=sway(t, 1.5))
    if t >= BOX:
        a = min(1, (t - BOX) / 0.15)
        for i, b in enumerate((BOX_F, BOX_T)):
            if t >= BOX + i * 0.22:
                x0, y0 = pt(M, b[0], b[1]); x1, y1 = pt(M, b[2], b[3]); img = brackets(img, x0, y0, x1, min(y1, 830), a=a)
    img = pov(img, status(7))
    if t >= TAGS: img = card_in(img, HUD_SPY, t, TAGS, (1590, 240)); img = comp(img, SPY_EN, smooth((t - TAGS - 0.2) / 0.3))
    return img
def S_spy(t, t0):
    img0 = lids('spies', t, '17')
    v, M = mv(img0, *C['spy'], U('spy', t), sh=sway(t, 1.5))
    v = curtain(v, M, ease_io(clamp01((t - CURT) / 0.45)))
    return card_in(v, CARD_RUAN, t, CARDR, (1586, 270))
C['beck'] = ((740, 522, 1.15), (746, 526, 1.18))
def S_beck(t, t0):
    img, M = mv(lids('beckon', t, '18'), *C['beck'], U('beck', t), sh=sway(t)); return img
C['tape'] = ((790, 380, 1.15), (800, 384, 1.24)); NOSE = (740, 500)
def S_tape(t, t0):
    u = clamp01((t - t0) / (RIP - t0))
    img, M = mv(IM['tape'], *C['tape'], u ** 1.5, sh=(math.sin(twos(t) * 40) * 2.5 * u, 0)); return img
def S_rip(t, t0):
    f = int(round((t - t0) * FPS))
    img, M = view(IM['tape'], *C['tape'][1], sh=shake(t, t0, 44, 0.3, 9))
    if f < 2: return invert_impact(img)
    img = flash(img, 0.82, (1, 1, 1))
    m_, c_ = focus_lines(t, n=130, alpha=0.9, seed=3, inner=(0.3, 0.3), col=(0.15, 0.1, 0.1), cx=pt(M, *NOSE)[0], cy=pt(M, *NOSE)[1]); img = over(img, c_, m_)
    return burst(img, *pt(M, *NOSE), t, t0 + 2 / 24, 230, 0.3, (1, 0.95, 0.55), n=12)
C['yell'] = ((768, 440, 1.3), (768, 512, 1.0))
def _title_layer():
    def dr(im, d):
        d.text((W / 2, 400), '第5集：《四川》（上）', font=font('heavy', 150), fill=(255, 205, 90, 255), anchor='mm', stroke_width=12, stroke_fill=(40, 18, 10, 255))
        d.text((W / 2, 540), 'Episode 5 · "Sichuan" (Part 1)', font=font('song', 54), fill=(255, 248, 235, 255), anchor='mm', stroke_width=5, stroke_fill=(30, 15, 10, 255))
    return rgba_layer(dr)
TITLE = _title_layer()
def S_yell(t, t0):
    tt = t - t0
    img, M = mv(IM['wide_end'], *C['yell'], ease_out(clamp01(tt / 0.45)), sh=shake(t, t0, 30, 0.6, 4) if t < TITLE0 else shake(t, TITLE0, 24, 0.4, 6))
    if tt < 0.6: m_, c_ = focus_lines(t, alpha=0.55 * (1 - tt / 0.6), seed=11, inner=(0.7, 0.66)); img = over(img, c_, m_)
    if t >= TITLE0:
        k = clamp01((t - TITLE0) / 0.16)
        img = img * (1 - 0.55 * smooth((t - TITLE0) / 0.3))
        img = comp(img, TITLE, min(1, k * 2), scale=2.2 - 1.2 * ease_out(k), cx=W / 2, cy=440)
        if t - TITLE0 < 0.2: img = flash(img, 0.5 * (1 - (t - TITLE0) / 0.2), (1, 0.95, 0.8))
    return img

FN = {'est': S_est, 'siyu2': S_siyu2, 'sleep': S_sleep, 'siyu2b': S_siyu2b, 'ask': S_ask, 'tick': S_tick, 'pov': S_pov, 'seat': S_seat, 'eye': S_eye, 'trol': S_trol,
      'reads': S_reads, 'eye2': S_eye2, 'wheel': S_wheel, 'flat': S_flat, 'hop': S_hop, 'rest': S_rest, 'mand': S_mand, 'farm': S_farm, 'phone': S_phone,
      'cheek': S_cheek, 'msg': S_msg, 'spov': S_spov, 'spy': S_spy, 'beck': S_beck, 'tape': S_tape, 'rip': S_rip, 'yell': S_yell}

def frame(t):
    name, t0 = shot_at(t)
    img = FN[name](t, t0)
    out = finish(img) * smooth(min(1.0, t / 0.5 + 0.2))                  # short lift at the very start
    return out * smooth(min(1.0, (T_END - t) / 0.5))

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
