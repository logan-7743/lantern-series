# Ep05 scene 5 renderer ("耳光哥": script rows 1-21 + end card).  Pipeline copied from ep04/scene5/scripts/render.py.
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
UW, UH = 704, 1446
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

# ================================================================== ep05 scene 5: drawings
KEYS = ['door', 'flag', 'luye_phone', 'three', 'siyu_pov', 'luye_back', 'logan_touch', 'two', 'logan_close', 'luye_point', 'logan_fist', 'caps_stop',
        'siyu_shut', 'shoulder', 'logan_dip', 'walkoff', 'spies', 'board', 'siyu_board_flip', 'logan_push']
IM = {k: rd(G + k + '.png') for k in KEYS if os.path.exists(G + k + '.png')}
for k in KEYS:
    if k not in IM: IM[k] = np.full((1024, 1536, 3), 0.35, np.float32); print('MISSING key', k)
OPEN = {'luye_phone': 'lphone_open', 'siyu_pov': 'spov_open', 'luye_back': 'lback_open', 'logan_touch': 'touch_open', 'two': 'two_open',
        'luye_point': 'lpoint_open', 'logan_close': 'lclose_open', 'logan_fist': 'fist_open', 'siyu_shut': 'shut_open', 'siyu_board_flip': 'sboard_open'}
for k, pk in OPEN.items(): IM[k + '_o'] = patch_on(IM[k], pk)
IM['spies_s'] = patch_on(IM['spies'], 'shou_open'); IM['spies_p'] = patch_on(IM['spies'], 'pang_open')

# ------------------------------------------------------------------ cards (cream, gold edge: the series' look)
GOLD_T = (220, 160, 30, 255); GREY_T = (150, 140, 135, 255)
def rows_card(x, y, w, rows, pad=26):
    """rows: dicts {h: big word, py, en, sz, f: font key, ok: True/False/None, grey: bool}; a thin rule between rows."""
    hs = [r.get('rh', r.get('sz', 96) + 62) for r in rows]; h = sum(hs) + pad
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 246), outline=(230, 180, 70, 255), width=5)
        cy = y + pad / 2
        for i, r in enumerate(rows):
            sz = r.get('sz', 96); f = font(r.get('f', 'heavy'), sz); col = GREY_T if r.get('grey') else GOLD_T; my = cy + hs[i] / 2
            d.text((x + 34, my), r['h'], font=f, fill=col, anchor='lm')
            hw = d.textlength(r['h'], font=f); tx = x + 34 + hw + 24
            if r.get('ok') is False: d.line([(x + 28, my + 4), (x + 40 + hw, my + 4)], fill=(215, 60, 50, 255), width=7)
            psz = r.get('psz', 44); esz = r.get('esz', 30)
            if r.get('py'):
                d.text((tx, my - esz * 0.62), r['py'], font=font('song', psz), fill=GREY_T if r.get('grey') else DARK, anchor='lm')
                d.text((tx, my + psz * 0.6), r['en'], font=font('song', esz), fill=GREY_T if r.get('grey') else MID, anchor='lm')
            else: d.text((tx, my), r['en'], font=font('song', r.get('esz', 34)), fill=GREY_T if r.get('grey') else MID, anchor='lm')
            if r.get('ok') is True: _check(d, x + w - 84, my - 28, 52)
            if r.get('ok') is False: _cross(d, x + w - 78, my - 22, 44)
            cy += hs[i]
            if i < len(rows) - 1: d.line([(x + 30, cy), (x + w - 30, cy)], fill=(225, 215, 200, 255), width=3)
    return rgba_layer(dr), (x + w / 2, y + h / 2)
CARD = {}
CARD['hz'] = rows_card(1230, 410, 650, [dict(h='合作', py='hézuò', en='to work together; a collab', sz=104)])
CARD['pei'] = rows_card(606, 64, 500, [dict(h='赔', py='péi', en='to pay for damage', sz=112)])
CARD['deng'] = rows_card(1120, 150, 750, [dict(h='灯', py='dēng', en='a lamp, a light', sz=112), dict(h='', en='…and Lantern\'s name', rh=52, esz=32)])
CARD['md'] = rows_card(1150, 110, 720, [dict(h='名单', py='míngdān', en='a list of names', sz=104)])
def _kk(x, y, w):
    """kick my ass (right) over kiss my ass (wrong): two stacked blocks, narrow enough to sit beside his head."""
    bh = 158; h = bh * 2 + 22
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 246), outline=(230, 180, 70, 255), width=5)
        for i, (en, zh, py, ok) in enumerate((('kick my ass', '揍我一顿', 'zòu wǒ yí dùn', True), ('kiss my ass', '亲我的屁股', 'qīn wǒ de pìgu', False))):
            y0 = y + 11 + i * bh; col = GOLD_T if ok else GREY_T; f = font('hira', 54)
            d.text((x + 30, y0 + 48), en, font=f, fill=col, anchor='lm'); tw = d.textlength(en, font=f)
            if ok: _check(d, x + w - 84, y0 + 20, 52)
            else: d.line([(x + 24, y0 + 52), (x + 36 + tw, y0 + 52)], fill=(215, 60, 50, 255), width=7); _cross(d, x + w - 78, y0 + 26, 44)
            d.text((x + 30, y0 + 116), zh, font=font('heavy', 40), fill=GREY_T if not ok else DARK, anchor='lm')
            d.text((x + 44 + d.textlength(zh, font=font('heavy', 40)), y0 + 118), py, font=font('song', 32), fill=GREY_T if not ok else MID, anchor='lm')
            if i == 0: d.line([(x + 30, y0 + bh), (x + w - 30, y0 + bh)], fill=(225, 215, 200, 255), width=3)
    return rgba_layer(dr), (x + w / 2, y + h / 2)
CARD['kk'] = _kk(1392, 120, 508)
CARD['gan'] = rows_card(1150, 90, 730, [dict(h='敢', py='gǎn', en='to dare  (3rd tone)', sz=116, ok=True),
                                          dict(h='干', py='gàn', en='the F-word  (rude!)', sz=96, ok=False, grey=True),
                                          dict(h='脏话', py='zānghuà', en='swearing, dirty words', sz=64, psz=38, esz=28, rh=104)])
CARD['yd'] = rows_card(1090, 150, 780, [dict(h='要得', py='yàodé', en='okay, deal  (Sichuan)', sz=104)])
def card(img, k, t, t0, a=1.0):
    lay, c = CARD[k]
    return card_in(img, lay, t, t0, c, a)

# ------------------------------------------------------------------ Lantern HUD
HTXT = (255, 240, 200, 255); TXT = HTXT; RED = (255, 110, 85)
def glow_layer(img, lay, a=1.0, g=0.5, col=GOLDC):
    al = lay[..., 3] * a
    img = np.clip(img + cv2.GaussianBlur(al, (0, 0), 9)[..., None] * col * g * 0.5, 0, 1)
    return comp(img, lay, a)
def panel(x, y, w, rows, en=None, col=(255, 205, 90), sz=56, rh=80, icon=False):
    """rows of items: str, ('dot',), ('colon',), ('c', str, rgb), ('pct', str), ('arrow', rgb), ('minus', rgb), ('yen', rgb)."""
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
                elif it[0] == 'colon': c_ = tuple(it[1]) + (255,) if len(it) > 1 else TXT; dot(d, cx + 16, cy - 13, 6, c_); dot(d, cx + 16, cy + 15, 6, c_); cx += 36
                elif it[0] == 'c': d.text((cx, cy), it[1], font=f, fill=tuple(it[2]) + (255,), anchor='lm'); cx += d.textlength(it[1], font=f)
                elif it[0] == 'pct': d.text((cx, cy), it[1], font=f, fill=col + (255,), anchor='lm'); cx += d.textlength(it[1], font=f)
                elif it[0] == 'yen':
                    fy = font('hira', sz); d.text((cx, cy), '¥', font=fy, fill=tuple(it[1]) + (255,), anchor='lm'); cx += d.textlength('¥', font=fy) + 2
                elif it[0] == 'arrow':
                    c_ = tuple(it[1]) + (255,); d.line([(cx + 14, cy + 2), (cx + 62, cy + 2)], fill=c_, width=7)
                    d.polygon([(cx + 80, cy + 2), (cx + 56, cy - 15), (cx + 56, cy + 19)], fill=c_); cx += 96
                elif it[0] == 'minus': d.line([(cx + 4, cy + 2), (cx + 32, cy + 2)], fill=tuple(it[1]) + (255,), width=8); cx += 38
            cy += rh
        if en: d.text((x + 30, y + h - 30), en, font=font('song', 30), fill=(215, 200, 170, 255), anchor='lm')
    return rgba_layer(dr), (x + w / 2, y + h / 2)
def hud(img, pl, t, t0, a=1.0, col=GOLDC):
    if t < t0: return img
    lay, c = pl; k = back_out(clamp01((t - t0) / 0.2))
    al = min(1, k * 1.5) * a
    M2 = np.array([[0.9 + 0.1 * k, 0, c[0] * (0.1 - 0.1 * k)], [0, 0.9 + 0.1 * k, c[1] * (0.1 - 0.1 * k)]], np.float32)
    return glow_layer(img, cv2.warpAffine(lay, M2, (W, H), flags=cv2.INTER_LINEAR) if k < 1 else lay, al, 0.35, col)
REDC = np.array([1.0, 0.43, 0.33], np.float32)
def _status():
    """bottom left, above the caption band: 钱够：5天 · 签证：44天 (same geometry as ep04 scene 4: x 64, y 742, height 76)."""
    segs = [('钱够', 0), ('colon', 0), ('5', 1), ('天', 0), ('dot', 0), ('签证', 0), ('colon', 0), ('44', 1), ('天', 0)]
    x, y, hgt = 64, 742, 76; f = font('heavy', 46)
    def dr(im, d):
        wtot = 84
        for s_, fl in segs: wtot += 30 if s_ == 'colon' else (48 if s_ == 'dot' else d.textlength(s_, font=f) + 2)
        d.rounded_rectangle([x, y, x + wtot + 26, y + hgt], 12, fill=(20, 14, 8, 215), outline=GOLD, width=3)
        draw_lantern(d, x + 44, y + hgt / 2 - 3, 40, GOLD, 3); cx = x + 84
        for s_, fl in segs:
            if s_ == 'colon': dot(d, cx + 12, y + hgt / 2 - 11, 5, HTXT); dot(d, cx + 12, y + hgt / 2 + 13, 5, HTXT); cx += 30
            elif s_ == 'dot': dot(d, cx + 24, y + hgt / 2 + 1, 6, GOLD); cx += 48
            else: d.text((cx, y + hgt / 2), s_, font=f, fill=GOLD if fl else HTXT, anchor='lm'); cx += d.textlength(s_, font=f) + 2
    return rgba_layer(dr)
STATUS = _status()
def pov(img, status=True, a=1.0):
    """through the glasses: soft dark lens edge, gold corner ticks, the lantern icon top-left, the status corner bottom-left."""
    img = img * (1 - LENSV)
    img = comp(img, POVLAY, a)
    return glow_layer(img, STATUS, a, 0.5) if status else img
def rec_dot(img, M, sx, sy, t, s=1.0):
    """the REC light of 丝雨's phone, drawn beside the phone (source px anchor), on from row 3."""
    if t < REC_ON: return img
    x, y = pt(M, sx, sy); w, h = 126 * s, 46 * s
    def dr(im, d):
        d.rounded_rectangle([x, y - h / 2, x + w, y + h / 2], h / 2, fill=(10, 10, 12, 190))
        r = (10 + 1.2 * math.sin(twos(t) * 6)) * s
        d.ellipse([x + 24 * s - r, y - r, x + 24 * s + r, y + r], fill=(235, 45, 40, 255))
        d.text((x + 44 * s, y), 'REC', font=font('heavy', int(27 * s)), fill=(255, 255, 255, 255), anchor='lm')
    img = comp(img, rgba_layer(dr), 1.0)
    if 0 <= t - REC_ON < 0.3:
        u = (t - REC_ON) / 0.3; m = np.zeros((H, W), np.float32); cv2.circle(m, (int(x + 24 * s), int(y)), int(12 + 36 * u), 1.0, 3, cv2.LINE_AA)
        img = over(img, np.array([1, 0.35, 0.3], np.float32), m * (1 - u))
    return img
TAG3_P = panel(1250, 150, 620, [['刘丝雨'], ['预测', ('colon',), '要合作', ('dot',), ('pct', '100%')]], 'Liu Siyu · wants a collab · 100%', sz=52)
SUM_A = panel(60, 420, 410, [[('yen', RED), ('c', '6,800', RED)]], None, col=RED, sz=58, rh=84)
SUM_B = panel(60, 420, 410, [[('yen', RED), ('c', '6,800', RED)], ['钱够', ('colon',), '5天'], [('arrow', RED), ('minus', RED), ('c', '5天？', RED)]], None, col=RED, sz=58, rh=84)
Q19_P = panel(1568, 566, 322, [['预测', ('colon', RED), ('c', '？？？', RED)]], None, col=RED, sz=44, rh=70)

# ------------------------------------------------------------------ the phones (drawn in code)
def _thumb():
    im = cv2.imread(G + 'thumb_ep03s3_logan_sit.png')[..., ::-1].copy()                 # ep03 scene 3 drawing: Logan on the concrete, a handprint on each cheek
    m = np.zeros(im.shape[:2], np.uint8); cv2.rectangle(m, (503, 112), (527, 148), 255, -1)        # no blood in this episode: the nosebleed is painted out
    im = cv2.inpaint(np.ascontiguousarray(im[..., ::-1]), m, 5, cv2.INPAINT_TELEA)[..., ::-1]
    return Image.fromarray(np.ascontiguousarray(im)).crop((150, 0, 768, 348)).resize((704, 396), Image.LANCZOS)
THUMB = _thumb()
V_TITLE = ['《我的合伙人被四个人打了。', '我只拍到一半。》']
def ui_video(t, t0):
    """陆野's phone: 丝雨's video page.  thumbnail, title, 播放 61.2万."""
    im = Image.new('RGB', (UW, UH), (250, 250, 252)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, UW, 130], fill=(18, 18, 22)); im.paste(THUMB, (0, 130))
    d.rectangle([0, 500, UW, 526], fill=(18, 18, 22)); d.rectangle([24, 510, UW - 24, 516], fill=(90, 90, 96)); d.rectangle([24, 510, 24 + int((UW - 48) * 0.42), 516], fill=(238, 64, 76))
    d.polygon([(UW / 2 - 30, 290), (UW / 2 - 30, 370), (UW / 2 + 44, 330)], fill=(255, 255, 255))
    for i, s_ in enumerate(V_TITLE): d.text((30, 586 + i * 70), s_, font=font('hei', 50), fill=(24, 24, 30), anchor='lm')
    # the view count: an eye-less plain "play" triangle, then 播放 61.2万
    y = 760; d.polygon([(34, y - 20), (34, y + 20), (66, y)], fill=(238, 64, 76))
    d.text((84, y), '播放', font=font('heavy', 52), fill=(60, 60, 70), anchor='lm')
    d.text((84 + d.textlength('播放', font=font('heavy', 52)) + 18, y), '61.2万', font=font('heavy', 64), fill=(238, 64, 76), anchor='lm')
    d.line([(30, 830), (UW - 30, 830)], fill=(226, 226, 232), width=2)
    d.ellipse([30, 860, 110, 940], fill=(200, 170, 150)); d.text((130, 900), '刘丝雨', font=font('hei', 44), fill=(40, 40, 48), anchor='lm')
    d.rounded_rectangle([UW - 190, 866, UW - 30, 934], 34, fill=(238, 64, 76)); d.text((UW - 110, 900), '关注', font=font('heavy', 38), fill=(255, 255, 255), anchor='mm')
    for i in range(3): d.rounded_rectangle([30, 990 + i * 70, UW - 30 - 150 * i, 1030 + i * 70], 12, fill=(232, 232, 238))
    return im
def ui_call(t, ended=False):
    """瘦哥's phone: 通话中 · 老板 (no picture), then 通话结束."""
    im = Image.new('RGB', (UW, UH), (16, 18, 24)); d = ImageDraw.Draw(im)
    cx = UW / 2
    d.ellipse([cx - 120, 190, cx + 120, 430], fill=(52, 56, 68)); d.ellipse([cx - 44, 236, cx + 44, 324], fill=(110, 116, 132))
    d.pieslice([cx - 86, 330, cx + 86, 500], 180, 360, fill=(110, 116, 132))
    d.text((cx, 520), '老板', font=font('heavy', 96), fill=(245, 245, 250), anchor='mm')
    if ended:
        d.text((cx, 640), '通话结束', font=font('heavy', 62), fill=(235, 90, 80), anchor='mm')
    else:
        f = font('heavy', 56); tw = d.textlength('通话中', font=f); d.text((cx - 86, 640), '通话中', font=f, fill=(120, 220, 140), anchor='mm')
        sec = 41 + int(max(0, t - CALL0))
        d.text((cx + tw / 2 - 30, 640), f'02:{sec:02d}', font=font('hira', 50), fill=(190, 196, 210), anchor='lm')
        # the voice: a row of bars that moves while Rex speaks
        talk = '17' in L and 0 <= twos(t) - L['17'] <= speech_end('17'); r = np.random.default_rng(int(twos(t) * 24))
        for i in range(21):
            hh = (10 + 70 * r.uniform() * math.sin(math.pi * (i + 0.5) / 21)) if talk else 6
            d.rounded_rectangle([cx - 250 + i * 24, 790 - hh, cx - 250 + i * 24 + 12, 790 + hh], 6, fill=(255, 205, 90))
    col = (90, 92, 100) if ended else (228, 60, 56)
    d.ellipse([cx - 70, 930, cx + 70, 1070], fill=col)
    d.rounded_rectangle([cx - 40, 990, cx + 40, 1012], 10, fill=(255, 255, 255))
    return im

# ------------------------------------------------------------------ the noticeboard: both notices drawn in code, in the board drawing's own pixels
POSTER = (300, 252, 742, 704); SIGN = (806, 252, 1236, 704)
def _monkey(d, cx, cy, s, col=(20, 18, 16, 255)):
    """a plain sitting-monkey silhouette: head with two round ears, body, bent arm, curled tail."""
    d.ellipse([cx - 0.30 * s, cy - 0.10 * s, cx + 0.34 * s, cy + 0.62 * s], fill=col)                          # body
    d.ellipse([cx - 0.36 * s, cy - 0.62 * s, cx + 0.12 * s, cy - 0.14 * s], fill=col)                          # head
    d.ellipse([cx - 0.47 * s, cy - 0.50 * s, cx - 0.29 * s, cy - 0.32 * s], fill=col); d.ellipse([cx + 0.05 * s, cy - 0.50 * s, cx + 0.23 * s, cy - 0.32 * s], fill=col)
    d.ellipse([cx - 0.46 * s, cy - 0.34 * s, cx - 0.16 * s, cy - 0.12 * s], fill=col)                          # muzzle
    d.line([(cx - 0.18 * s, cy + 0.12 * s), (cx - 0.52 * s, cy + 0.30 * s), (cx - 0.40 * s, cy - 0.02 * s)], fill=col, width=int(0.13 * s), joint='curve')   # arm up to its mouth
    d.ellipse([cx - 0.36 * s, cy + 0.42 * s, cx + 0.02 * s, cy + 0.66 * s], fill=col); d.ellipse([cx + 0.02 * s, cy + 0.44 * s, cx + 0.44 * s, cy + 0.66 * s], fill=col)   # haunches / feet
    d.arc([cx + 0.22 * s, cy - 0.30 * s, cx + 0.80 * s, cy + 0.56 * s], -70, 110, fill=col, width=int(0.09 * s))   # tail
    d.arc([cx + 0.50 * s, cy - 0.42 * s, cx + 0.76 * s, cy - 0.16 * s], 90, 380, fill=col, width=int(0.08 * s))
YJ_BOX = [0, 0, 0, 0]
def _notices(base, poster=POSTER, sign=SIGN, raw=False):
    """the day-trip poster (left) and the monkey warning (right), painted flat on the bare planks and lit by the board's own light."""
    h, w = base.shape[:2]; S_ = 2
    lay = Image.new('RGBA', (w * S_, h * S_), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    def F(k, s): return font(k, int(s * S_))
    def X(v): return v * S_
    if poster:
        x0, y0, x1, y1 = poster; pw = x1 - x0
        d.rectangle([X(x0), X(y0), X(x1), X(y1)], fill=(250, 244, 226, 255), outline=(150, 130, 100, 255), width=3)
        d.rectangle([X(x0), X(y0), X(x1), X(y0 + 96)], fill=(46, 120, 84, 255))
        d.text((X(x0 + pw / 2), X(y0 + 48)), '明日发车', font=F('heavy', 62), fill=(255, 250, 235, 255), anchor='mm')
        # a plain mountain: three peaks and a sun
        by = y0 + 300
        d.ellipse([X(x1 - 130), X(y0 + 122), X(x1 - 60), X(y0 + 192)], fill=(240, 150, 60, 255))
        d.polygon([(X(x0 + 30), X(by)), (X(x0 + 150), X(y0 + 150)), (X(x0 + 250), X(by))], fill=(96, 150, 120, 255))
        d.polygon([(X(x0 + 150), X(by)), (X(x0 + 270), X(y0 + 120)), (X(x0 + 400), X(by))], fill=(60, 120, 92, 255))
        d.polygon([(X(x0 + 245), X(y0 + 150)), (X(x0 + 270), X(y0 + 120)), (X(x0 + 296), X(y0 + 150)), (X(x0 + 270), X(y0 + 162))], fill=(245, 245, 240, 255))
        d.text((X(x0 + pw / 2), X(y0 + 346)), '峨眉山一日游', font=F('heavy', 62), fill=(40, 60, 50, 255), anchor='mm')
        fy = F('hira', 78); f9 = F('heavy', 96); wy = d.textlength('¥', font=fy); w9 = d.textlength('98', font=f9); xx = X(x0 + pw / 2) - (wy + w9) / 2
        d.text((xx, X(y0 + 422)), '¥', font=fy, fill=(214, 52, 44, 255), anchor='lm'); d.text((xx + wy, X(y0 + 416)), '98', font=f9, fill=(214, 52, 44, 255), anchor='lm')
        for px, py in ((x0 + 16, y0 + 14), (x1 - 16, y0 + 14), (x0 + 16, y1 - 14), (x1 - 16, y1 - 14)): d.ellipse([X(px - 6), X(py - 6), X(px + 6), X(py + 6)], fill=(170, 60, 50, 255))
    if sign:
        x0, y0, x1, y1 = sign; sw = x1 - x0
        d.rounded_rectangle([X(x0), X(y0), X(x1), X(y1)], X(16), fill=(250, 206, 40, 255), outline=(24, 22, 18, 255), width=X(7))
        cx = x0 + sw / 2
        d.polygon([(X(cx), X(y0 + 26)), (X(cx - 118), X(y0 + 212)), (X(cx + 118), X(y0 + 212))], fill=(250, 206, 40, 255), outline=(24, 22, 18, 255), width=X(7))
        _monkey(d, X(cx - 4), X(y0 + 142), X(92))
        d.text((X(cx), X(y0 + 262)), '小心猴子', font=F('heavy', 76), fill=(24, 22, 18, 255), anchor='mm')
        f1 = F('hei', 40); t1 = '请看好您的'; w1 = d.textlength(t1, font=f1); xx = X(cx) - (w1 + X(22)) / 2
        d.text((xx, X(y0 + 334)), t1, font=f1, fill=(24, 22, 18, 255), anchor='lm')
        for dy in (-10, 10): d.ellipse([xx + w1 + X(8), X(y0 + 334 + dy - 4), xx + w1 + X(16), X(y0 + 334 + dy + 4)], fill=(24, 22, 18, 255))       # the colon, as two dots
        f2 = F('heavy', 54); items = ['食物', '手机', '眼镜']; ws = [d.textlength(s_, font=f2) for s_ in items]; gap = X(40)
        xx = X(cx) - (sum(ws) + gap * 2) / 2; yy = X(y0 + 404)
        for i, s_ in enumerate(items):
            d.text((xx, yy), s_, font=f2, fill=(24, 22, 18, 255), anchor='lm')
            if i == 2: YJ_BOX[:] = [xx / S_ - 8, y0 + 404 - 36, (xx + ws[i]) / S_ + 8, y0 + 404 + 36]
            xx += ws[i]
            if i < 2: d.ellipse([xx + gap / 2 - X(5), yy - X(5), xx + gap / 2 + X(5), yy + X(5)], fill=(24, 22, 18, 255)); xx += gap
    lay = np.array(lay.resize((w, h), Image.LANCZOS)).astype(np.float32) / 255
    if raw: return lay
    a = lay[..., 3:4]
    lum = cv2.GaussianBlur(base.mean(2), (0, 0), 10)[..., None]; shade = np.clip(lum / max(1e-3, float(np.percentile(lum, 80))), 0.55, 1.08)   # the board's own light and leaf shadow
    sh = cv2.GaussianBlur(np.roll(np.roll(a[..., 0], 5, 0), 4, 1), (0, 0), 4)[..., None] * 0.45
    out = base * (1 - sh * (1 - a))
    return out * (1 - a) + lay[..., :3] * shade * a
IM['board_t'] = _notices(IM['board'])

# ------------------------------------------------------------------ small FX
def marks(img, x, y, s, t, a=1.0, col=(1, 1, 1)): return emph_marks(img, x, y, s, t, a, col=col)
def exclaim(img, x, y, s, a=1.0, col=(1.0, 0.86, 0.25)):
    """a drawn '!' (shape, not a glyph) with a dark edge."""
    def dr(im, d):
        d.polygon([(x - s * 0.16, y - s), (x + s * 0.16, y - s), (x + s * 0.07, y + s * 0.2), (x - s * 0.07, y + s * 0.2)], fill=tuple(int(c * 255) for c in col) + (255,), outline=(40, 25, 20, 255))
        d.ellipse([x - s * 0.13, y + s * 0.36, x + s * 0.13, y + s * 0.62], fill=tuple(int(c * 255) for c in col) + (255,), outline=(40, 25, 20, 255))
    return comp(img, rgba_layer(dr), a)
def sound_arcs(img, x, y, s, t, n=3, col=(1.0, 0.85, 0.4), ang=0):
    """little arcs coming off a phone speaker."""
    m = np.zeros((H, W), np.float32); ph = int(twos(t) * 8) % (n + 1)
    for i in range(min(n, ph)): cv2.ellipse(m, (int(x), int(y)), (int(s * (0.5 + 0.4 * i)), int(s * (0.5 + 0.4 * i))), ang, -40, 40, 1.0, 4, cv2.LINE_AA)
    return over(img, np.array(col, np.float32), m)
BLACK = np.zeros((H, W, 3), np.float32)

# ================================================================== code fixes painted into the drawings once, at load
def _src_text(key, s, xy, sz, col, fk='heavy'):
    im = Image.fromarray((IM[key] * 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    d.text(xy, s, font=font(fk, sz), fill=col, anchor='mm'); IM[key] = np.array(im).astype(np.float32) / 255
_src_text('door', '男', (1165, 318), 40, (70, 60, 50))                                  # the plate by the door (all readable text is drawn in code)
def _phone_screen():
    """陆野 shows his phone to the camera: the drawing gave it a blank dark face, so the video page is painted onto it (small, same page as the insert)."""
    ui = ui_video(0, 0).crop((0, 110, UW, 110 + 1230)); a = IM['luye_phone']
    quad = np.float32([[333, 281], [436, 279], [434, 462], [331, 466]])
    Mx = cv2.getPerspectiveTransform(np.float32([[0, 0], [UW, 0], [UW, 1230], [0, 1230]]), quad)
    lay = cv2.warpPerspective(np.array(ui).astype(np.float32) / 255, Mx, (1536, 1024), flags=cv2.INTER_AREA)
    m = np.zeros((1024, 1536), np.float32); cv2.fillConvexPoly(m, quad.astype(np.int32), 1.0, cv2.LINE_AA)
    dark = (a.max(2) < 0.30).astype(np.float32)                                          # only where the phone's own dark face is: fingers stay on top
    m = cv2.GaussianBlur(m * cv2.erode(cv2.dilate(dark, np.ones((5, 5))), np.ones((3, 3))), (0, 0), 0.8)[..., None]
    return a * (1 - m) + lay * 0.92 * m
for _k in ('luye_phone', 'luye_phone_o'):
    pass
_ps = _phone_screen(); _d = _ps - IM['luye_phone']; IM['luye_phone'] = _ps; IM['luye_phone_o'] = np.clip(IM['luye_phone_o'] + _d, 0, 1)
def _sleeve_fix():
    """shoulder insert: the model drew two black stripes on 陆野's cuff; his jacket sleeve is plain white, so they are painted out."""
    a8 = (IM['shoulder'] * 255).astype(np.uint8); reg = np.zeros(a8.shape[:2], np.uint8)
    cv2.fillPoly(reg, [np.int32([[0, 540], [330, 520], [400, 640], [0, 760]])], 255)
    dark = ((a8.max(2) < 120) & (reg > 0)).astype(np.uint8) * 255
    dark = cv2.dilate(dark, np.ones((7, 7), np.uint8))
    return cv2.inpaint(np.ascontiguousarray(a8[..., ::-1]), dark, 6, cv2.INPAINT_TELEA)[..., ::-1].astype(np.float32) / 255
IM['shoulder'] = _sleeve_fix()
def _hinge_fix():
    """logan_close: the model put a gold band on BOTH hinges; the module is only on his right temple (viewer's left), so the other one goes frame-grey."""
    for k in ('logan_close', 'logan_close_o'):
        a = IM[k].copy(); reg = a[362:375, 986:999]; frame = np.array([0.24, 0.25, 0.27], np.float32)
        m = (reg.mean(2, keepdims=True) > 0.3).astype(np.float32)
        a[362:375, 986:999] = reg * (1 - m) + frame * (0.8 + 0.4 * reg.mean(2, keepdims=True)) * m; IM[k] = a
_hinge_fix()
def _ring_crack():
    """walk-off: the ring light on the assistant's back is the broken one: cracks across the tube and a missing bite."""
    im = Image.fromarray((IM['walkoff'] * 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    for pts in ([(596, 428), (604, 440), (598, 447), (610, 458)], [(640, 470), (628, 476), (636, 486), (622, 494)], [(520, 520), (532, 512), (528, 526), (540, 530)]):
        d.line(pts, fill=(40, 40, 44), width=3)
    IM['walkoff'] = np.array(im).astype(np.float32) / 255
_ring_crack()
SB_SIGN = (992, 170, 1470, 672)                                                          # where the monkey sign sits beside her fingertip (source px)
def _sign_on_sb():
    """row 20: the drawing is the mirrored siyu_board (so the phone stays in her RIGHT hand); the monkey sign is the same code-drawn sign as on the
    board, scaled up for the closer view and laid on the bare planks just right of her fingertip (nothing of her overlaps it)."""
    lay = _notices(IM['board'], poster=None, raw=True)[SIGN[1] - 12:SIGN[3] + 12, SIGN[0] - 12:SIGN[2] + 12]
    x0, y0, x1, y1 = SB_SIGN; k = (x1 - x0) / (SIGN[2] - SIGN[0]); lay = cv2.resize(lay, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
    ox, oy = int(x0 - 12 * k), int(y0 - 12 * k)
    for key in ('siyu_board_flip', 'siyu_board_flip_o'):
        base = IM[key]; full = np.zeros(base.shape[:2] + (4,), np.float32)
        h, w = lay.shape[:2]; h = min(h, 1024 - oy); w = min(w, 1536 - ox); full[oy:oy + h, ox:ox + w] = lay[:h, :w]
        a = full[..., 3:4]; lum = cv2.GaussianBlur(base.mean(2), (0, 0), 10)[..., None]; shade = np.clip(lum / max(1e-3, float(np.percentile(lum[150:700, 1000:1500], 70))), 0.6, 1.06)
        sh = cv2.GaussianBlur(np.roll(np.roll(a[..., 0], 6, 0), 5, 1), (0, 0), 5)[..., None] * 0.45
        IM[key] = (base * (1 - sh * (1 - a))) * (1 - a) + full[..., :3] * shade * a
_sign_on_sb()

# ================================================================== shots
def clap_ticks(img, M, t):
    """row 1: small white ticks over the clapping hands, on twos."""
    if t < APPL: return img
    n = fr(twos(t)) // 2
    for i, (x, y) in enumerate(((195, 745), (372, 815), (603, 770), (846, 815), (915, 880), (1150, 820), (1362, 800))):
        if (n + i) % 3 == 0: img = emph_marks(img, *pt(M, x, y - 30), 26, t, 0.9, col=(1, 1, 1))
    return img
def S_door(t, t0):
    img, M = mv(IM['door'], (768, 512, 1.0), (830, 480, 1.1), U('door', t))
    return clap_ticks(img, M, t)
def S_flag(t, t0):
    img, M = mv(IM['flag'], (768, 512, 1.0), (790, 500, 1.07), U('flag', t), sh=shake(t, FLAG0 + 0.45, 8, 0.25, 2)); return img
def S_lp(t, t0):
    img, M = mv(lids('luye_phone', t, '02a'), (600, 300, 1.5), (590, 292, 1.58), U('lp', t)); return img
def S_ph(t, t0):
    tt = t - t0
    bg = blurred('luye_phone', (600, 420, 1.2), 16, 0.4)
    return phone_over(bg, ui_video(t, t0), 960, 30 + (1 - back_out(clamp01(tt / 0.22), 1.2)) * 500, 556 * (1 + 0.012 * clamp01(tt / 2)), -2.0)
def S_lp2(t, t0):
    k = back_out(clamp01((t - t0) / 0.2), 1.6)
    img, M = view(lids('luye_phone', t, '02b'), 540, 330, 1.42 - 0.14 * k)
    if t - t0 < 0.9: img = emph_marks(img, *pt(M, 700, 130), 60, t, 0.9, col=(1, 1, 1))
    return img
def S_three(t, t0):
    img, M = mv(IM['three'], (906, 470, 1.22), (900, 470, 1.26), U('three', t))
    return rec_dot(img, M, 548, 212, t, 0.8)
def S_spov(t, t0):
    hand = (math.sin(twos(t) * 5) * 2, math.cos(twos(t) * 4) * 2)
    img, M = mv(lids('siyu_pov', t, '03'), (868, 400, 1.15), (868, 394, 1.2), U('spov', t), sh=hand)
    img = pov(img)
    img = hud(img, TAG3_P, t, TAG3)
    img = card(img, 'hz', t, CARD_HZ)
    return rec_dot(img, M, 395, 300, t)
def S_lb(t, t0):
    img, M = mv(lids('luye_back', t, '04'), (768, 500, 1.0), (768, 496, 1.04), U('lb', t))
    img = pov(img, status=False)
    return card(img, 'pei', t, CARD_PEI)
RINGC = ((349, 400, 2.2), (352, 398, 2.26))
def _ring(t, name):
    img, M = mv(IM['luye_back'], RINGC[0], RINGC[1], U(name, t))
    return pov(img), M
def S_ring(t, t0):
    img, M = _ring(t, 'ring')
    x0, y0 = pt(M, 172, 212); x1, y1 = pt(M, 328, 362)
    img = brackets(img, x0, max(y0, 26), x1, y1, smooth((t - t0) / 0.2), col=REDC if t >= SUM1 else GOLDC)
    if t < SUM2: img = hud(img, SUM_A, t, SUM1, col=REDC)
    else:
        gl = (t - SUM2) < 0.25 and fr(t) % 2 == 0
        img = glow_layer(img, SUM_B[0], 0.55 if gl else 1.0, 0.35, REDC)
        if t - SUM2 < 0.3: img = flash(img, 0.1 * (1 - (t - SUM2) / 0.3), (1.0, 0.2, 0.15))
    return img
def S_ring2(t, t0):
    img, M = _ring(t, 'ring2')
    x0, y0 = pt(M, 172, 212); x1, y1 = pt(M, 328, 362)
    return brackets(img, x0, max(y0, 26), x1, y1, 1.0)
def S_touch(t, t0):
    img, M = mv(lids('logan_touch', t, '05'), (768, 480, 1.0), (764, 474, 1.03), U('touch', t))
    return sparkle_glint(img, *pt(M, 600, 258), t, L['05'] + wi('05', 2), 44)
def S_touch2(t, t0):
    img, M = mv(lids('logan_touch', t, '05'), (760, 470, 1.06), (756, 466, 1.09), U('touch2', t))
    return card(img, 'deng', t, CARD_DENG)
def S_six(t, t0):
    hand = (math.sin(twos(t) * 5) * 2, math.cos(twos(t) * 4) * 2)
    img, M = mv(lids('siyu_pov', t, '06'), (840, 404, 1.12), (840, 400, 1.15), U('six', t), sh=hand)
    return rec_dot(pov(img), M, 395, 300, t)
def _pad_pov():
    """siyu_pov with 170 px of soft paving added below (mirrored, blurred): her open hand sits at the very bottom of the drawing, under where the caption goes."""
    a = cv2.copyMakeBorder(IM['siyu_pov'], 0, 170, 0, 0, cv2.BORDER_REFLECT)
    bl = cv2.GaussianBlur(a, (0, 0), 14); w = np.clip((np.arange(a.shape[0], dtype=np.float32) - 1010) / 30, 0, 1)[:, None, None]
    return a * (1 - w) + bl * w
SPOV_PAD = _pad_pov()
def S_sixh(t, t0):
    """her other hand, palm up, offering him (the line goes on off-screen)."""
    k = back_out(clamp01((t - t0) / 0.18), 1.4)
    img, M = view(SPOV_PAD, 1130, 812, 1.5 + 0.08 * (1 - k))                   # framed past the drawing's bottom edge so the whole hand clears the caption
    img = pov(img, status=False)
    return emph_marks(img, *pt(M, 1290, 760), 44, t, 0.9, col=(1, 1, 1))
def face_sweat(img, M, xy, s, slide, u, a):
    """a sweat drop ON the face (v2, owner note: the drops floated in the air to the right of his head).  xy = a measured skin point at the temple
    hairline on the drawing (source px, read off a gridded enlargement); size s and the slide down the face are in SOURCE px, so it stays on the skin."""
    x, y = pt(M, xy[0], xy[1] + slide * u)
    return sweat_drop(img, x, y, s * M[0, 0], a)
SWEAT_AT = {'logan_close': (952, 276), 'logan_fist': (808, 128), 'logan_dip': (628, 122)}      # temple skin, viewer's right, just inside the hairline
def S_sixl(t, t0):
    img, M = mv(IM['logan_close'], (790, 470, 1.25), (790, 478, 1.31), U('sixl', t))
    img = gloom_lines(img, t, t0, a=0.4, avoid=(560, 1400))
    return face_sweat(img, M, SWEAT_AT['logan_close'], 27, 15, clamp01((t - t0) / 0.9), smooth((t - t0 - 0.1) / 0.2))
def S_six2(t, t0):
    hand = (math.sin(twos(t) * 5) * 2, math.cos(twos(t) * 4) * 2)
    img, M = mv(lids('siyu_pov', t, '06'), (560, 300, 1.6), (556, 296, 1.66), U('six2', t), sh=hand)
    img = pov(img, status=False)
    if t - t0 < 0.8: img = emph_marks(img, *pt(M, 410, 120), 50, t, 0.9, col=(1, 1, 1))
    return rec_dot(img, M, 395, 300, t)
def S_two(t, t0):
    img, M = mv(lids('two', t, '07'), (560, 330, 1.6), (566, 326, 1.66), U('two', t))
    img = card(img, 'md', t, CARD_MD)
    return rec_dot(img, M, 850, 300, t, 0.9)
def S_pt(t, t0):
    img, M = mv(lids('luye_point', t, '08'), (760, 440, 1.0), (744, 430, 1.06), U('pt', t)); return img
def S_nod(t, t0):
    tt = twos(t) - t0; bob = 0.0
    for tn in (0.1, 0.48):
        u = (tt - tn) / 0.3
        if 0 <= u <= 1: bob = math.sin(math.pi * u) ** 2
    img, M = view(IM['siyu_pov'], 790, 292 - 13 * bob, 1.9)
    return pov(img, status=False)
def S_pt2(t, t0):
    if t < KISS:
        img, M = mv(lids('luye_point', t, '09'), (700, 400, 1.15), (690, 395, 1.2), clamp01((t - t0) / max(0.1, KISS - t0)))
        return img
    k = back_out(clamp01((t - KISS) / 0.16), 1.8)
    img, M = view(lids('luye_point', t, '09'), lerp(690, 585, k), lerp(395, 268, k), lerp(1.2, 2.2, k) + 0.04 * clamp01((t - KISS) / 1.5))
    if t - KISS < 0.7: img = sparkles(img, t, 7, 12, (1050, 180, 1750, 620), 14, 38, (1, 0.95, 0.7))
    return img
def S_lc(t, t0):
    img, M = mv(lids('logan_close', t, '10'), (768, 520, 1.0), (768, 526, 1.0), U('lc', t))
    return card(img, 'kk', t, CARD_KK)
def S_pt3(t, t0):
    img, M = mv(lids('luye_point', t, '11'), (560, 300, 1.6), (566, 292, 1.7), U('pt3', t)); return img
FISTC = dict(a=(768, 432, 1.0), face=(790, 216, 2.0), fist=(1165, 70))
def S_fist(t, t0):
    k = back_out(clamp01((t - t0) / 0.18), 1.6); a = FISTC['a']
    img, M = view(lids('logan_fist', t, '12'), a[0], a[1], a[2] + 0.1 - 0.1 * k, sh=shake(t, L['12'] + 0.16, 14, 0.35, 5))
    if L['12'] <= t < L['12'] + 0.7:
        img = emph_marks(img, *pt(M, FISTC['fist'][0] + 70, FISTC['fist'][1] - 30), 70, t, 0.95, col=(1, 1, 1))
    return img
CAPS_HEADS = [(1055, 372), (1192, 395), (1330, 372)]
def S_caps(t, t0):
    img, M = mv(IM['caps_stop'], (900, 500, 1.15), (990, 490, 1.28), U('caps', t))
    k = back_out(clamp01((t - t0 - 0.05) / 0.16))
    for i, (x, y) in enumerate(CAPS_HEADS):
        if t - t0 > 0.05 + 0.03 * i: img = exclaim(img, *pt(M, x, y), 34 * (0.7 + 0.3 * k))
    return img
def S_shut(t, t0):
    img, M = mv(lids('siyu_shut', t, '13'), (838, 440, 1.1), (838, 434, 1.1), U('shut', t))
    return card(img, 'gan', t, CARD_GAN)
def S_fist2(t, t0):
    f = FISTC['face']
    img, M = mv(IM['logan_fist'], f, (f[0], f[1] + 6, f[2] + 0.06), U('fist2', t))
    return face_sweat(img, M, SWEAT_AT['logan_fist'], 16, 11, clamp01((t - t0) / 1.6), smooth((t - t0 - 0.15) / 0.2))
def S_w14(t, t0):
    img, M = mv(lids('two', t, '14'), (440, 235, 1.9), (446, 230, 1.98), U('w14', t)); return img
def S_slap(t, t0):
    k = ease_out(clamp01((t - SLAP) / 0.2)) if t >= SLAP else 0.0
    img, M = view(IM['shoulder'], 720, 520, 1.14 - 0.12 * k, sh=shake(t, SLAP, 30, 0.45, 7))
    if SLAP <= t < SLAP + 1 / FPS + 1e-4: img = flash(img, 0.55)
    if SLAP <= t < SLAP + 0.5:
        x, y = pt(M, 520, 380); m = np.zeros((H, W), np.float32); j = 1 + 0.1 * ((fr(twos(t)) // 2) % 2)
        for ang in (-150, -115, -80, -45, -10):
            c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            cv2.line(m, (int(x + c * 150 * j), int(y + sn * 150 * j)), (int(x + c * 250 * j), int(y + sn * 250 * j)), 1.0, 9, cv2.LINE_AA)
        img = over(img, np.ones(3, np.float32), m * (1 - clamp01((t - SLAP - 0.3) / 0.2)))
    return img
def S_dip(t, t0):
    tr = (math.sin(fr(twos(t)) * 2.4) * 2.2, math.cos(fr(twos(t)) * 1.7) * 1.6)
    img, M = mv(IM['logan_dip'], (768, 470, 1.0), (768, 476, 1.04), U('dip', t), sh=tr)
    img = face_sweat(img, M, SWEAT_AT['logan_dip'], 18, 9, clamp01((t - t0) / 2.0), smooth((t - t0 - 0.2) / 0.2))
    for i, (x, y) in enumerate(((515, 186), (612, 180))):                      # his eyes water
        img = sparkle_glint(img, *pt(M, x, y), t, t0 + 0.35 + 0.5 * i, 26); img = sparkle_glint(img, *pt(M, x, y), t, SPARK15 + 0.12 * i, 30)
    return card(img, 'yd', t, CARD_YD)
def S_walk(t, t0):
    img, M = mv(IM['walkoff'], (700, 512, 1.1), (790, 512, 1.02), U('walk', t)); return img
def S_spy(t, t0):
    img, M = mv(IM['spies_s'] if flap('16', t) else IM['spies'], (768, 512, 1.0), (930, 450, 1.22), ease_io(clamp01((t - t0) / 1.6))); return img
def _phone_shot(t, t0, ended):
    tt = t - t0; bg = blurred('spies', (1000, 420, 1.3), 16, 0.4)
    return phone_over(bg, ui_call(t, ended), 960, 30 + (1 - back_out(clamp01(tt / 0.2), 1.2)) * 500, 556, -2.0 if not ended else 2.0)
def S_call(t, t0): return _phone_shot(t, t0, False)
def S_hang(t, t0): return _phone_shot(t, t0, True)
def S_write(t, t0):
    img, M = mv(IM['spies'], (921, 560, 1.25), (921, 566, 1.3), U('write', t))
    if 0 <= twos(t) - L['17'] <= speech_end('17'): img = sound_arcs(img, *pt(M, 1255, 330), 46, t)
    n = fr(twos(t)) // 2
    if n % 2 == 0: img = emph_marks(img, *pt(M, 1010, 735), 24, t, 0.9, col=(1, 1, 1))
    return img
def S_pang(t, t0):
    img, M = mv(IM['spies_p'] if flap('18', t) else IM['spies'], (404, 400, 1.9), (410, 404, 1.96), U('pang', t)); return img
# ---- row 19: the noticeboard, through the glasses.  one framing; the HUD looks at the poster, then at the sign
BC = (768, 574, 1.0)
def _mum():
    def dr(im, d):
        x0, y0, x1, y1 = 1150, 24, 1890, 132
        d.rounded_rectangle([x0, y0, x1, y1], 22, fill=(24, 26, 34, 240), outline=(120, 126, 140, 255), width=2)
        d.rounded_rectangle([x0 + 20, y0 + 30, x0 + 68, y0 + 78], 12, fill=(70, 200, 110, 255))                  # a plain message-app tile (no logo)
        d.rounded_rectangle([x0 + 30, y0 + 42, x0 + 58, y0 + 62], 6, fill=(255, 255, 255, 255)); d.polygon([(x0 + 36, y0 + 60), (x0 + 36, y0 + 70), (x0 + 46, y0 + 60)], fill=(255, 255, 255, 255))
        d.text((x0 + 84, y0 + 54), '妈妈', font=font('heavy', 40), fill=(255, 205, 90, 255), anchor='lm')
        f = font('hira', 29); l1, l2 = 'Dad says that $900 fare is good', 'through Sunday. No pressure.'
        assert x0 + 186 + d.textlength(l1, font=f) < x1 - 20, d.textlength(l1, font=f)
        d.text((x0 + 186, y0 + 36), l1, font=f, fill=(240, 240, 245, 255), anchor='lm'); d.text((x0 + 186, y0 + 80), l2, font=f, fill=(240, 240, 245, 255), anchor='lm')
    return rgba_layer(dr)
MUM = _mum()
def _board(t, name):
    img, M = view(IM['board_t'], BC[0], BC[1] - 4 * U(name, t), BC[2])
    return pov(img), M
def S_ba(t, t0):
    img, M = _board(t, 'ba')
    x0, y0 = pt(M, POSTER[0] - 10, POSTER[1] - 10); x1, y1 = pt(M, POSTER[2] + 10, POSTER[3] + 10)
    return brackets(img, x0, y0, x1, y1, smooth((t - t0 - 0.1) / 0.2))
def S_bb(t, t0):
    img, M = _board(t, 'bb')
    x0, y0 = pt(M, SIGN[0] - 10, SIGN[1] - 10); x1, y1 = pt(M, SIGN[2] + 10, SIGN[3] + 10)
    img = brackets(img, x0, y0, x1, y1, smooth((t - t0) / 0.2), col=REDC if t >= Q19 else GOLDC)
    if t >= OUTL:                                                              # the HUD outlines 眼镜 ...
        a0 = pt(M, YJ_BOX[0], YJ_BOX[1]); a1 = pt(M, YJ_BOX[2], YJ_BOX[3]); m = np.zeros((H, W), np.float32)
        cv2.rectangle(m, (int(a0[0]), int(a0[1])), (int(a1[0]), int(a1[1])), 1.0, 5, cv2.LINE_AA)
        k = 1.0 if (t - OUTL > 0.3 or fr(t) % 2 == 0) else 0.4
        img = np.clip(img * (1 - m[..., None] * k) + (m + cv2.GaussianBlur(m, (0, 0), 6) * 0.9)[..., None] * (REDC if t >= Q19 else GOLDC) * k, 0, 1)
    if t >= Q19:                                                               # ... and has no forecast for it
        gl = (t - Q19) < 0.4 and fr(t) % 2 == 0
        img = glow_layer(img, Q19_P[0], 0.45 if gl else 1.0, 0.4, REDC)
        if t - Q19 < 0.4:
            r = np.random.default_rng(fr(t)); y = int(r.uniform(540, 700)); hgt = int(r.uniform(6, 22)); dx = int(r.uniform(-40, 40))
            img[y:y + hgt, 1500:] = np.roll(img[y:y + hgt, 1500:], dx, 1)
            img = flash(img, 0.07, (1.0, 0.2, 0.15))
    if t >= MSG0:
        k = back_out(clamp01((t - MSG0) / 0.25), 1.2)
        img = comp(img, MUM, min(1.0, k * 1.4), dy=int(-150 * (1 - k)))
    return img
SBC = dict(a=(768, 440, 1.0), b=(768, 438, 1.02), rec=(196, 214), finger=(971, 425))
def S_sb(t, t0):
    k = back_out(clamp01((t - t0) / 0.18), 1.4)
    a, b = SBC['a'], SBC['b']; u = U('sb', t)
    img, M = view(lids('siyu_board_flip', t, '20'), lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) + 0.06 * (1 - k))
    img = pov(img)
    if t - t0 < 0.9: img = emph_marks(img, *pt(M, SBC['finger'][0] + 20, SBC['finger'][1] - 40), 46, t, 0.9, col=(1, 1, 1))
    return rec_dot(img, M, SBC['rec'][0], SBC['rec'][1], t) if SBC['rec'][0] else img
def S_lc2(t, t0):
    img, M = mv(lids('logan_close', t, '21'), (790, 540, 1.5), (790, 546, 1.56), U('lc2', t)); return img
PUSHC = dict(a=(768, 470, 1.0), b=(768, 452, 1.1), lens=[(560, 395), (748, 395), (735, 492), (580, 492)], nub=(532, 386))
def S_push(t, t0):
    img, M = mv(IM['logan_push'], PUSHC['a'], PUSHC['b'], U('push', t))
    if PUSHC['lens']: img = glint(img, M, t, GLINT, PUSHC['lens'], 0.5)
    if PUSHC.get('nub'): img = sparkle_glint(img, *pt(M, *PUSHC['nub']), t, GLINT + 0.1, 46)
    return img

# ================================================================== end card
TITLE = shadowed([('未完待续……', 'kai', 110, (W / 2, H * 0.4), CREAM),
                  ('第6集：《四川》（下）', 'heavy', 84, (W / 2, H * 0.58), (255, 205, 90, 255)),
                  ('To be continued…  Episode 6: "Sichuan" (Part 2)', 'song', 40, (W / 2, H * 0.69), (225, 225, 230, 255))])
WORDS = [('座位', 'zuòwèi', 'seat'), ('无座', 'wúzuò', 'no seat (standing)'), ('站', 'zhàn', 'to stand'), ('休息', 'xiūxi', 'to rest'),
         ('素材', 'sùcái', 'footage, material'), ('赞助', 'zànzhù', 'sponsorship'), ('硬座', 'yìngzuò', 'hard seat'), ('四川', 'Sìchuān', 'Sichuan'),
         ('啥子', 'sházi', 'what? (Sichuan)'), ('傻子', 'shǎzi', 'idiot'), ('微辣', 'wēi là', 'mild spicy'), ('特辣', 'tè là', 'extra spicy'),
         ('不准', 'bù zhǔn', 'not allowed'), ('哭', 'kū', 'to cry'), ('正好', 'zhènghǎo', 'just right'), ('巴适', 'bāshì', 'great (Sichuan)'),
         ('熊猫', 'xióngmāo', 'panda'), ('胸毛', 'xiōngmáo', 'chest hair'), ('一只', 'yì zhī', 'one (small animal)'), ('一头', 'yì tóu', 'one (big animal)'),
         ('摸', 'mō', 'to touch, to pet'), ('滚滚', 'gǔngǔn', '"roly-poly" (panda)'), ('有用', 'yǒuyòng', 'useful'), ('没意思', 'méi yìsi', 'boring'),
         ('拉肚子', 'lā dùzi', 'to have the runs'), ('辣', 'là', 'spicy'), ('厕所', 'cèsuǒ', 'toilet'), ('借过', 'jièguò', 'excuse me, coming through'),
         ('跑', 'pǎo', 'to run'), ('躲', 'duǒ', 'to hide'), ('不敢', 'bù gǎn', "don't dare"), ('快', 'kuài', 'fast; hurry'),
         ('合作', 'hézuò', 'to collab'), ('赔', 'péi', 'to pay for damage'), ('灯', 'dēng', 'lamp, light'), ('名单', 'míngdān', 'list of names'),
         ('敢', 'gǎn', 'to dare'), ('要得', 'yàodé', 'okay, deal (Sichuan)'), ('猴子', 'hóuzi', 'monkey'), ('眼镜', 'yǎnjìng', 'glasses')]   # every gold word of the episode, scenes 1-5 in order
assert len(WORDS) == NW
def mk_endcard(k):
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im, 'RGBA')
    for y in range(H): d.line([(0, y), (W, y)], fill=(int(16 + 10 * y / H), int(18 + 12 * y / H), int(34 + 26 * y / H), 255))
    d.text((W / 2 - 40, 70), '第5集', font=font('heavy', 58), fill=(255, 205, 90, 255), anchor='rm'); d.ellipse([W / 2 - 8, 62, W / 2 + 8, 78], fill=(255, 205, 90, 255))
    d.text((W / 2 + 40, 70), '金色词汇', font=font('heavy', 58), fill=(255, 205, 90, 255), anchor='lm')
    d.text((W / 2, 124), 'Episode 5 · gold words', font=font('song', 32), fill=(210, 210, 225, 255), anchor='mm')
    for i, (zh, py, en) in enumerate(WORDS):
        if i >= k: break
        x = 42 + (i // 10) * 462; y = 160 + (i % 10) * 90
        d.rounded_rectangle([x, y, x + 446, y + 82], 16, fill=(255, 250, 242, 30), outline=(230, 180, 70, 160), width=2)
        d.text((x + 16, y + 41), zh, font=font('heavy', 44), fill=(255, 205, 90, 255), anchor='lm')
        tx = x + 16 + max(96, d.textlength(zh, font=font('heavy', 44))) + 14
        d.text((tx, y + 25), py, font=font('song', 31), fill=(245, 245, 250, 255), anchor='lm')
        d.text((tx, y + 59), en, font=font('song', 23), fill=(200, 205, 225, 255), anchor='lm')
    return np.array(im).astype(np.float32) / 255
ENDCARDS = [mk_endcard(k) for k in range(len(WORDS) + 1)]
def S_title(t, t0): return comp(BLACK.copy(), TITLE, smooth((t - t0 - 0.15) / 0.5))
def S_endc(t, t0):
    k = min(len(WORDS), int((t - t0 - 0.25) / 0.075) + 1) if t - t0 > 0.25 else 0
    img = ENDCARDS[k]
    img = sparkles(img.copy(), t, 10, 41, (60, 200, 1860, 1040), 6, 16, (1, 0.85, 0.45)) if k == len(WORDS) else img
    return img * (1 - smooth((t - (TITLE0 - 0.3)) / 0.3))

FN = {'door': S_door, 'flag': S_flag, 'lp': S_lp, 'ph': S_ph, 'lp2': S_lp2, 'three': S_three, 'spov': S_spov, 'lb': S_lb, 'ring': S_ring, 'touch': S_touch,
      'ring2': S_ring2, 'touch2': S_touch2, 'six': S_six, 'sixh': S_sixh, 'sixl': S_sixl, 'six2': S_six2, 'two': S_two, 'pt': S_pt, 'nod': S_nod, 'pt2': S_pt2, 'lc': S_lc,
      'pt3': S_pt3, 'fist': S_fist, 'caps': S_caps, 'shut': S_shut, 'fist2': S_fist2, 'w14': S_w14, 'slap': S_slap, 'dip': S_dip, 'walk': S_walk, 'spy': S_spy,
      'call': S_call, 'write': S_write, 'pang': S_pang, 'hang': S_hang, 'ba': S_ba, 'bb': S_bb, 'sb': S_sb, 'lc2': S_lc2, 'push': S_push,
      'black': lambda t, t0: BLACK, 'title': S_title, 'endc': S_endc}
assert set(FN) == {s[0] for s in SHOTS}, set(FN) ^ {s[0] for s in SHOTS}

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
