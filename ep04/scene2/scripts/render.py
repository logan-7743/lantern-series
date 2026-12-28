# Ep04 scene 2 renderer ("十家": script rows 1-24).  Pipeline copied from ep03/scene5/scripts/render.py:
# held key drawings + camera moves, mouth flaps on twos from aligned masked-edit patches, and everything readable drawn in code
# (day cards, the money counter, stamps, learner cards, the napkin's writing, the laminated call script, carton and poster lettering).
# Rules (ep01/qc-lessons.md, skills/anime-scene/references/rejection-rules.md): no warps of drawings, gestures are separate drawings joined by hard
# cuts, overlays are opaque, small punctuation is drawn as shapes, moving props are rigid opaque cutouts.   usage: render.py OUT_clean.mp4 [--preview t1,t2,...]
import sys, os, math, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from fx import *     # noqa
from lib3 import *   # noqa
from lib3 import _bin_alpha
REF = E + 'ref/'

def rd(p): return np.array(Image.open(p).convert('RGB')).astype(np.float32) / 255
def patch_on(img, k, d=None):
    d = d or G
    p = np.array(Image.open(d + f'layers/{k}.png')).astype(np.float32) / 255
    x, y = map(int, open(d + f'layers/{k}.txt').read().split())
    out = img.copy(); reg = out[y:y + p.shape[0], x:x + p.shape[1]]; a = p[..., 3:4]
    out[y:y + p.shape[0], x:x + p.shape[1]] = reg * (1 - a) + p[..., :3] * a
    return out

KEYS = ['street', 'nap_hands', 'tript', 'z_wide', 'z_talk', 'z_cap', 'l_hat', 'l_butt', 's_eyes', 'desk_hands', 'pave4', 'g_boss', 'g_logan', 'roll_a', 'roll_b',
        'g_point', 'van_pang', 'van_shou', 'he_wide', 'he_close', 'poster', 'l_bow', 'dusk_backs']
IM = {k: (rd(G + k + '.png') if os.path.exists(G + k + '.png') else np.full((1024, 1536, 3), 0.3, np.float32)) for k in KEYS}
OPEN = {'z_talk': 'zt_open', 'l_hat': 'lhat_open', 'l_butt': 'lb_open', 'g_logan': 'gl_open', 'van_pang': 'vp_open', 'he_close': 'he_open', 'l_bow': 'bow_open'}
def U(name, t): return ease_io((t - shot_start(name)) / max(0.05, shot_end(name) - shot_start(name)))
def card_in(img, card, t, t0, xy, a=1.0, t1=None):
    if t < t0 or (t1 is not None and t >= t1): return img
    k = back_out(clamp01((t - t0) / 0.22))
    return comp(img, card, min(1, k * 1.5) * a, scale=0.9 + 0.1 * k, cx=xy[0], cy=xy[1])
def dot(d, x, y, r, col): d.ellipse([x - r, y - r, x + r, y + r], fill=col)
def _check(d, x, y, s, col=(60, 170, 90, 255), w=10):
    d.line([(x, y + s * 0.5), (x + s * 0.38, y + s * 0.88), (x + s, y)], fill=col, width=w, joint='curve')
def _cross(d, x, y, s, col=(215, 60, 50, 255), w=10):
    d.line([(x, y), (x + s, y + s)], fill=col, width=w); d.line([(x + s, y), (x, y + s)], fill=col, width=w)

# ------------------------------------------------------------------ learner cards (same look as Episodes 1-3)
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
def dots3(img, t, t0, x, y, r=13, gap=56, step=0.3):
    for i in range(3):
        if t < t0 + i * step: break
        cx_ = int(x + i * gap); m = np.zeros((H, W), np.float32); e = np.zeros((H, W), np.float32)
        cv2.circle(e, (cx_, int(y)), r + 5, 1.0, -1, cv2.LINE_AA); cv2.circle(m, (cx_, int(y)), r, 1.0, -1, cv2.LINE_AA)
        img = over(over(img, np.array([0.16, 0.1, 0.08], np.float32), e), np.array([1.0, 0.98, 0.94], np.float32), m)
    return img

# ------------------------------------------------------------------ day cards, counters, stamps
def day_card(parts, en, x=56, y=46):
    """dark plate, gold edge: parts joined by a drawn middle dot; English underneath."""
    f = font('heavy', 76); im0 = Image.new('RGBA', (10, 10)); d0 = ImageDraw.Draw(im0)
    ws = [d0.textlength(p, font=f) for p in parts]; gap = 64; tw = sum(ws) + gap * (len(parts) - 1)
    w = int(max(tw, d0.textlength(en, font=font('song', 36))) + 84); h = 176
    def dr(im, d):
        d.rounded_rectangle([x + 5, y + 7, x + w + 5, y + h + 7], 24, fill=(10, 5, 5, 120))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(30, 22, 14, 240), outline=(255, 205, 90, 255), width=4)
        xx = x + 42
        for i, p in enumerate(parts):
            d.text((xx, y + 62), p, font=f, fill=(255, 244, 220, 255) if i == 0 else (255, 205, 90, 255), anchor='lm'); xx += ws[i]
            if i < len(parts) - 1: dot(d, xx + gap / 2, y + 66, 9, (255, 205, 90, 255)); xx += gap
        d.text((x + 42, y + 134), en, font=font('song', 36), fill=(240, 220, 180, 255), anchor='lm')
    return rgba_layer(dr), (x + w / 2, y + h / 2)
DAY_MON = day_card(['三天后', '星期一'], 'Three days later · Monday')
DAY_TUE = day_card(['星期二', '第4家'], 'Tuesday · gym no. 4')
DAY_WED = day_card(['星期三'], 'Wednesday')
DAY_G7 = day_card(['第7家'], 'Gym no. 7')
DAY_G10 = day_card(['第10家'], 'Gym no. 10')
def day_in(img, dc, t, t0, hold=2.5, dx=0, dy=0):
    lay, c = dc
    if t < t0 or t > t0 + hold: return img
    if dx or dy:
        k = back_out(clamp01((t - t0) / 0.22)); return comp(img, lay, min(1, k * 1.5), dx=dx, dy=dy, scale=0.9 + 0.1 * k, cx=c[0] + dx, cy=c[1] + dy)
    return card_in(img, lay, t, t0, c)
MX, MY, MW, MH = 1436, 40, 428, 118
def mk_money(n):
    """the scene's corner counter: 钱够：N天 (days of money left).  The colon is drawn as two dots."""
    def dr(im, d):
        x, y, w, h = MX, MY, MW, MH
        d.rounded_rectangle([x + 5, y + 7, x + w + 5, y + h + 7], 22, fill=(10, 5, 5, 120))
        d.rounded_rectangle([x, y, x + w, y + h], 22, fill=(40, 30, 60, 235), outline=(255, 205, 90, 255), width=4)
        f = font('hira', 52); d.text((x + 28, y + 16), '钱够', font=f, fill=(255, 245, 230, 255))
        cx_ = x + 28 + d.textlength('钱够', font=f) + 20
        dot(d, cx_, y + 34, 6, (255, 245, 230, 255)); dot(d, cx_, y + 60, 6, (255, 245, 230, 255))
        d.text((cx_ + 26, y + 2), str(n), font=font('heavy', 84), fill=(255, 205, 90, 255))
        nw = d.textlength(str(n), font=font('heavy', 84))
        d.text((cx_ + 34 + nw, y + 16), '天', font=f, fill=(255, 245, 230, 255))
        d.text((x + 28, y + 78), 'days of money left', font=font('song', 26), fill=(220, 210, 235, 255))
    return rgba_layer(dr)
MONEY = {n: mk_money(n) for n in (18, 17, 16)}
def mk_listen(real):
    """假装听懂: 4 / 真的听懂: N, the series counter with its second line (colons drawn as dots)."""
    def dr(im, d):
        x, y, w, h = 56, 40, 600, 214
        d.rounded_rectangle([x + 5, y + 7, x + w + 5, y + h + 7], 22, fill=(10, 5, 5, 120))
        d.rounded_rectangle([x, y, x + w, y + h], 22, fill=(40, 30, 60, 235), outline=(255, 205, 90, 255), width=4)
        f = font('hira', 52)
        for i, (lab, n, en, col) in enumerate((('假装听懂', 4, 'pretended to understand', (200, 190, 215, 255)), ('真的听懂', real, 'really understood', (255, 205, 90, 255)))):
            yy = y + 12 + i * 100
            d.text((x + 28, yy + 4), lab, font=f, fill=(255, 245, 230, 255))
            cx_ = x + 28 + d.textlength(lab, font=f) + 20
            dot(d, cx_, yy + 22, 6, (255, 245, 230, 255)); dot(d, cx_, yy + 48, 6, (255, 245, 230, 255))
            d.text((cx_ + 30, yy - 8), str(n), font=font('heavy', 80), fill=col)
            d.text((x + 28, yy + 66), en, font=font('song', 25), fill=(220, 210, 235, 255))
        d.line([(x + 24, y + 108), (x + w - 24, y + 108)], fill=(120, 105, 150, 255), width=2)
    return rgba_layer(dr)
LISTEN = {1: mk_listen(1), 2: mk_listen(2)}
def mk_stamp(n):
    """a red rubber stamp on an opaque cream label: 第N家 + a cross (the cross is a drawn shape)."""
    s = f'第{n}家'; f = font('heavy', 100); red = (196, 38, 32, 255)
    tw = ImageDraw.Draw(Image.new('RGBA', (10, 10))).textlength(s, font=f); w = int(tw + 24 + 76 + 76); h = 190
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([3, 3, w - 3, h - 3], 26, fill=(255, 247, 232, 255), outline=red, width=10)
    d.rounded_rectangle([20, 20, w - 20, h - 20], 15, outline=red, width=3)
    x0 = (w - (tw + 24 + 76)) / 2
    d.text((x0, h / 2 - 4), s, font=f, fill=red, anchor='lm')
    _cross(d, x0 + tw + 24, 57, 76, col=red, w=17)
    a = np.array(im).astype(np.float32) / 255
    return a[..., :3], _bin_alpha(a[..., 3] > 0.5, 0.8)
STAMPS = {n: mk_stamp(n) for n in (1, 2, 3, 4, 7, 10)}
def stamp_xy(img, x, y, n, t, t0, rot=-7.0, sc=1.0, press=0.085):
    if t < t0: return img
    k = clamp01((t - t0) / press); rgb, a = STAMPS[n]
    return paste(img, rgb, a, x, y, scale=sc * lerp(1.9, 1.0, ease_out(k)), rot=rot)
def stamp_on(img, M, sx, sy, n, t, t0, rot=-7.0, sc=1.0, press=0.085):
    """the stamp lives in the drawing's own space: positioned and scaled by the camera matrix, so it moves with the drawing."""
    if t < t0: return img
    x, y = pt(M, sx, sy)
    return stamp_xy(img, x, y, n, t, t0, rot, sc * M[0, 0] / 1.25, press)
def mk_ten():
    def dr(im, d):
        f = font('heavy', 96); parts = ['十家店', '三天', '没人要']; ws = [d.textlength(p, font=f) for p in parts]; gap = 76
        tw = sum(ws) + 2 * gap; x0 = 960 - tw / 2
        d.rounded_rectangle([x0 - 56, 790, x0 + tw + 56, 1010], 28, fill=(30, 22, 14, 240), outline=(255, 205, 90, 255), width=4)
        xx = x0
        for i, p in enumerate(parts):
            d.text((xx, 872), p, font=f, fill=(255, 244, 220, 255) if i < 2 else (255, 205, 90, 255), anchor='lm'); xx += ws[i]
            if i < 2: dot(d, xx + gap / 2, 876, 10, (255, 205, 90, 255)); xx += gap
        d.text((960, 964), 'Ten gyms. Three days. Nobody wants us.', font=font('song', 40), fill=(240, 220, 180, 255), anchor='mm')
    return rgba_layer(dr)
CARD_TEN = mk_ten()
CARD_GF = pair_card(50, 40, 800, '股份', 'gǔfèn', 'shares, equity', '屁股', 'pìgu', 'butt', gsz=112, bsz=84)
CARD_GUN = pair_card(50, 40, 860, '滚！', 'gǔn', '"get lost!" (rude)', '滚', 'gǔn', 'to roll (a shoulder roll)', gsz=112, bsz=84)
CARD_MRY = word_card(50, 40, 900, '没人要', 'méi rén yào', 'nobody wants it', hsz=104)
CARD_ZH = word_card(50, 40, 760, '着火', 'zháohuǒ', 'to catch fire', hsz=108)
CARD_RE = word_card(50, 40, 1010, '惹不起', 'rě bu qǐ', "can't afford to provoke", hsz=104)
def ccen(card):
    ys, xs = np.where(card[..., 3] > 0.5); return ((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2)
XY = {id(c): ccen(c) for c in (CARD_GF, CARD_GUN, CARD_MRY, CARD_ZH, CARD_RE)}
def card(img, c, t, t0, t1=None, dx=0, dy=0):
    if dx or dy:
        if t < t0 or (t1 is not None and t >= t1): return img
        k = back_out(clamp01((t - t0) / 0.22)); x, y = XY[id(c)]
        return comp(img, c, min(1, k * 1.5), dx=dx, dy=dy, scale=0.9 + 0.1 * k, cx=x, cy=y)
    return card_in(img, c, t, t0, XY[id(c)], t1=t1)

# ------------------------------------------------------------------ text mapped into a quad of a drawing (signs, paper, cardboard): ink follows the surface's own light
def quad_ink(src, quad, cw, ch, draw_fn, strength=1.0, key=None, _cache={}):
    """draw_fn(d) draws RGBA ink on a flat cw x ch canvas; it is mapped into `quad` (TL, TR, BR, BL in source px) and laid opaque-ish on the surface."""
    if key is not None and key in _cache: lay = _cache[key]
    else:
        im = Image.new('RGBA', (cw, ch), (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(im)); a = np.array(im).astype(np.float32) / 255
        Mq = cv2.getPerspectiveTransform(np.float32([[0, 0], [cw, 0], [cw, ch], [0, ch]]), np.float32(quad))
        lay = cv2.warpPerspective(a, Mq, (src.shape[1], src.shape[0]), flags=cv2.INTER_AREA)
        if key is not None: _cache[key] = lay
    al = lay[..., 3:4] * strength
    lum = np.clip(cv2.GaussianBlur(src.mean(2), (0, 0), 6)[..., None] / max(1e-3, float(np.percentile(src.mean(2), 90))), 0.55, 1.05)
    return src * (1 - al) + lay[..., :3] * lum * al
OIL = (170, 30, 15, 235); PEN = (28, 40, 120, 255)
NAPQ = [(420, 180), (1120, 180), (1120, 640), (420, 640)]     # napkin quad in nap_hands (measured in cams.py)
NW, NH = 1000, 640
def _wipe(d, im, xy, s, f, fill, u):
    """text revealed left to right (0..1): the pen writing."""
    if u <= 0: return
    w = d.textlength(s, font=f); tmp = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(tmp).text(xy, s, font=f, fill=fill)
    box = (0, 0, int(xy[0] + w * clamp01(u) + 2), im.size[1]); im.alpha_composite(tmp.crop(box), (0, 0))
def nap_canvas(t):
    """the Ep 1 napkin: chili-oil burn chart, 钱, a skull, 30天 struck out, 60天 (Ep 2).  Here: 60 struck, 19天 written and struck, 18天 and a tiny 医院."""
    im = Image.new('RGBA', (NW, NH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ax, ay, bx, by = 70, 70, 600, 560
    d.line([(ax, ay), (ax, by), (bx, by)], fill=OIL, width=10, joint='curve')
    pts = [(ax + 28 + (bx - ax - 120) * v, min(by, ay + 44 + (by - ay - 44) * v ** 1.15 + 9 * math.sin(v * 17))) for v in np.linspace(0, 1, 60)]
    d.line(pts, fill=OIL, width=15, joint='curve')
    sx, sy, s = bx - 70, by - 62, 44                                    # the skull at day 30
    d.ellipse([sx - s * 0.75, sy - s * 0.9, sx + s * 0.75, sy + s * 0.6], fill=OIL); d.rectangle([sx - s * 0.42, sy + s * 0.3, sx + s * 0.42, sy + s * 0.72], fill=OIL)
    for ex in (-0.3, 0.3): d.ellipse([sx + ex * s - s * 0.2, sy - s * 0.32, sx + ex * s + s * 0.2, sy + s * 0.08], fill=(250, 240, 225, 255))
    d.text((ax + 34, ay - 30), '钱', font=font('kai', 66), fill=OIL)
    X = 660
    d.text((X + 40, 44), '30天', font=font('kai', 62), fill=OIL); d.line([(X + 24, 90), (X + 190, 74)], fill=PEN, width=7)
    d.text((X, 118), '60天', font=font('kai', 104), fill=PEN)
    u = clamp01((t - X60) / 0.25)
    if u > 0: d.line([(X - 14, 190), (X - 14 + 260 * u, 190 - 22 * u)], fill=PEN, width=9)
    _wipe(d, im, (X, 250), '19天', font('kai', 104), PEN, (t - W19) / 0.45)
    u = clamp01((t - X19) / 0.22)
    if u > 0: d.line([(X - 14, 322), (X - 14 + 260 * u, 322 - 22 * u)], fill=PEN, width=9)
    _wipe(d, im, (X, 384), '18天', font('kai', 118), PEN, (t - W18) / 0.4)
    _wipe(d, im, (X + 10, 520), '医院', font('kai', 50), PEN, (t - WYY) / 0.3)
    if t > WYY: d.line([(X + 120, 548), (X + 150, 548), (X + 170, 500)], fill=PEN, width=4)       # a small arrow from 医院 up to the 18
    return im
def nap_img(t):
    key = round(min(max(t, NAP0), WYY + 0.4) * 24)
    if key not in nap_img.c:
        if len(nap_img.c) > 3: nap_img.c.clear()
        im = nap_canvas(t); a = np.array(im).astype(np.float32) / 255
        Mq = cv2.getPerspectiveTransform(np.float32([[0, 0], [NW, 0], [NW, NH], [0, NH]]), np.float32(NAPQ))
        lay = cv2.warpPerspective(a, Mq, (1536, 1024), flags=cv2.INTER_AREA)
        src = IM['nap_hands']; al = lay[..., 3:4] * NAPMASK[..., None]
        soak = cv2.GaussianBlur(al[..., 0], (0, 0), 5)[..., None] * 0.18
        out = src * (1 - soak) + src * np.array([1.0, 0.8, 0.7], np.float32) * soak
        nap_img.c[key] = out * (1 - al * 0.93) + lay[..., :3] * (0.75 + 0.25 * src) * al * 0.93
    return nap_img.c[key]
nap_img.c = {}
NAPMASK = np.ones((1024, 1536), np.float32)     # 0 where her thumbs lie over the paper (set in cams.py)

# ------------------------------------------------------------------ the montage panels (one drawing, three tall panels)
PANELS = [(0, 508), (514, 1022), (1028, 1536)]     # x-ranges of the three panels in tript.png (measured in cams.py)
REST_Q = None                                      # the blank paper on the wall in panel 3 (source px quad), text 今天休息 in code
PW = 632; PX = [0, 644, 1288]
def _panels():
    out = []
    src = IM['tript']
    if REST_Q is not None:
        def dr(d):
            d.text((150, 100), '今天休息', font=font('kai', 120), fill=(30, 30, 40, 255), anchor='mm')
        src = quad_ink(src, REST_Q, 300, 200, lambda d: d.text((150, 100), '今天休息', font=font('kai', 66), fill=(30, 30, 40, 255), anchor='mm'))
    for (x0, x1) in PANELS:
        p = src[:, x0:x1]; k = max(PW / p.shape[1], H / p.shape[0]); q = cv2.resize(p, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
        ox = (q.shape[1] - PW) // 2; oy = (q.shape[0] - H) // 2; out.append((q[oy:oy + H, ox:ox + PW], k, x0, ox, oy))
    return out
def S_mont(t, t0):
    if S_mont.p is None: S_mont.p = _panels()
    img = np.full((H, W, 3), 0.96, np.float32) * np.array([1.0, 0.98, 0.94], np.float32)
    for i, (p, k, x0, ox, oy) in enumerate(S_mont.p):
        if t < PAN[i]: continue
        u = ease_out(clamp01((t - PAN[i]) / 0.2)); dy = int((1 - u) * H * (-1 if i % 2 == 0 else 1))
        ys0, ys1 = max(0, dy), min(H, H + dy)
        img[ys0:ys1, PX[i]:PX[i] + PW] = p[ys0 - dy:ys1 - dy]
        j = shake(t, STM[i], 10 - 2 * i, 0.25, 3 + i)
        img = stamp_xy(img, PX[i] + PW / 2 + j[0], 742 + j[1], i + 1, t, STM[i], rot=(-8, 6, -5)[i], sc=1.0)
    return img
S_mont.p = None

# ------------------------------------------------------------------ the crushed puck: ONE drawing (ep04/ref/crushed_puck.png), cut out and reused as a rigid opaque sprite
PUCK_BOX = (610, 350, 1090, 640)
def _puck():
    sh = rd(REF + 'crushed_puck.png'); x0, y0, x1, y1 = PUCK_BOX; c = sh[y0:y1, x0:x1]
    bg = np.median(sh[:60, :60].reshape(-1, 3), 0); dist = np.abs(c - bg).sum(2); lum = c.mean(2)
    m = ((lum < 0.5) & (dist > 0.35)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m); k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); m = (lab == k).astype(np.uint8)
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(m, cs, -1, 1, -1)
    ys, xs = np.where(m > 0); c = c[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; m = m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return c, m.astype(np.float32)
PUCK_RGB, PUCK_A = _puck()
PUCK_W = 150; PUCK_WARM = np.array([1.12, 1.03, 0.86], np.float32)
def puck_on(src, x, y, w=None, rot=0.0):
    """paste the puck sprite into a drawing (source px), centre (x, y), with a soft contact shadow.  Binary alpha, ~1 px edge."""
    w = w or PUCK_W; k = w / PUCK_RGB.shape[1]; hh, ww = src.shape[:2]
    M = cv2.getRotationMatrix2D((PUCK_RGB.shape[1] / 2, PUCK_RGB.shape[0] / 2), rot, k); M[0, 2] += x - PUCK_RGB.shape[1] / 2; M[1, 2] += y - PUCK_RGB.shape[0] / 2
    rgb = cv2.warpAffine(np.clip(PUCK_RGB * PUCK_WARM * 1.15, 0, 1), M, (ww, hh), flags=cv2.INTER_AREA)
    a = cv2.warpAffine(PUCK_A, M, (ww, hh), flags=cv2.INTER_AREA); a = cv2.GaussianBlur((a > 0.5).astype(np.float32), (0, 0), 0.8)
    shd = cv2.GaussianBlur(np.roll(np.roll(a, 7, 0), 5, 1), (0, 0), 7)[..., None] * 0.5
    out = src * (1 - shd)
    return out * (1 - a[..., None]) + rgb * a[..., None]
PK_P1 = (768, 600); PK_P0 = (768, 420)     # where the puck rests by Logan's fingertips / by 郑教练's fingertips in desk_hands (cams.py)

# ------------------------------------------------------------------ 胖哥's laminated call script (drawn in code: the lines he reads, in order)
SCRIPT = ['您好，这里是GFC。', '我们给您送了一顶免费的帽子。', '那个美国人来了，请说“不”。', '不然，您的拳馆会着火。', '祝您生活愉快！']
def script_card(hi, note=0.0):
    cw, ch = 1180, 700
    im = Image.new('RGBA', (cw, ch), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, cw - 1, ch - 1], 34, fill=(250, 250, 244, 255), outline=(150, 160, 175, 255), width=5)
    d.rounded_rectangle([14, 14, cw - 15, ch - 15], 24, outline=(205, 212, 222, 255), width=3)
    d.rectangle([14, 30, cw - 15, 128], fill=(34, 40, 60, 255))
    d.text((60, 80), 'GFC', font=font('heavy', 62), fill=(255, 205, 90, 255), anchor='lm')
    d.text((60 + d.textlength('GFC', font=font('heavy', 62)) + 26, 80), '电话话术', font=font('hei', 50), fill=(240, 240, 248, 255), anchor='lm')
    f = font('hei', 56)
    for i, s in enumerate(SCRIPT):
        y = 196 + i * 98
        if i == hi: d.rounded_rectangle([40, y - 44, cw - 40, y + 44], 12, fill=(255, 232, 150, 255))
        d.ellipse([58, y - 26, 110, y + 26], outline=(34, 40, 60, 255), width=4); d.text((84, y), str(i + 1), font=font('heavy', 36), fill=(34, 40, 60, 255), anchor='mm')
        d.text((134, y), s, font=f, fill=(24, 26, 34, 255), anchor='lm')
    if note > 0:      # row 19: he marks his card: 着火 underlined, and the note 慢一点
        y = 196 + 3 * 98; x0 = 134 + d.textlength('不然，您的拳馆会', font=f); x1 = x0 + d.textlength('着火', font=f)
        u = clamp01(note / 0.25); d.line([(x0 - 4, y + 38), (x0 - 4 + (x1 - x0 + 8) * u, y + 40)], fill=(200, 40, 36, 255), width=7)
        tmp = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(tmp).text((x1 + 60, y - 4), '慢一点', font=font('kai', 62), fill=(200, 40, 36, 255), anchor='lm')
        u2 = clamp01((note - 0.3) / 0.4)
        if u2 > 0: im.alpha_composite(tmp.crop((0, 0, int(x1 + 60 + 200 * u2), ch)), (0, 0))
    g = Image.new('RGBA', im.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)                           # a glossy streak (laminate)
    gd.polygon([(cw * 0.62, 0), (cw * 0.74, 0), (cw * 0.5, ch), (cw * 0.38, ch)], fill=(255, 255, 255, 34)); m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, cw - 1, ch - 1], 34, fill=255); im.paste(Image.alpha_composite(im, g), (0, 0), m)
    return np.array(im).astype(np.float32) / 255
_SC = {}
def script_over(bg, hi, note, t, t0, rot=-3.0):
    key = (hi, round(note * 24))
    if key not in _SC:
        if len(_SC) > 6: _SC.clear()
        _SC[key] = script_card(hi, note)
    c = _SC[key]; k = 0.98 * (1 + 0.012 * clamp01((t - t0) / 2.5)); cw, ch = c.shape[1], c.shape[0]
    Mx = cv2.getRotationMatrix2D((cw / 2, ch / 2), rot, k); Mx[0, 2] += 860 - cw / 2; Mx[1, 2] += 385 - ch / 2 + (1 - back_out(clamp01((t - t0) / 0.22), 1.2)) * 420
    lay = cv2.warpAffine(c, Mx, (W, H), flags=cv2.INTER_LINEAR); a = (lay[..., 3] > 0.5).astype(np.float32); a = cv2.GaussianBlur(a, (0, 0), 0.8)
    shd = cv2.GaussianBlur(np.roll(np.roll(a, 18, 0), 12, 1), (0, 0), 16)[..., None] * 0.6
    out = bg * (1 - shd)
    return out * (1 - a[..., None]) + lay[..., :3] * a[..., None]
def tick_card(n, pop=0.0):
    """瘦哥's list: 帽子 ×10, ten boxes; n of them ticked."""
    def dr(im, d):
        x, y, w, h = 56, 46, 560, 250
        d.rounded_rectangle([x + 5, y + 7, x + w + 5, y + h + 7], 20, fill=(10, 5, 5, 120))
        d.rounded_rectangle([x, y, x + w, y + h], 20, fill=(255, 250, 242, 246), outline=(120, 96, 70, 255), width=4)
        d.text((x + 30, y + 46), '帽子', font=font('heavy', 56), fill=(60, 45, 35, 255), anchor='lm')
        xx = x + 30 + d.textlength('帽子', font=font('heavy', 56)) + 22
        d.line([(xx, y + 30), (xx + 30, y + 62)], fill=(60, 45, 35, 255), width=7); d.line([(xx + 30, y + 30), (xx, y + 62)], fill=(60, 45, 35, 255), width=7)
        d.text((xx + 46, y + 46), '10', font=font('heavy', 60), fill=(60, 45, 35, 255), anchor='lm')
        d.text((x + w - 28, y + 48), 'hats sent', font=font('song', 30), fill=MID, anchor='rm')
        for i in range(10):
            bx = x + 34 + (i % 5) * 100; by = y + 96 + (i // 5) * 72
            d.rounded_rectangle([bx, by, bx + 54, by + 54], 8, outline=(90, 70, 55, 255), width=4)
            if i < n:
                s = 1.0 + (0.5 * (1 - pop) if (i == n - 1 and pop < 1) else 0)
                _check(d, bx + 6 - 20 * (s - 1), by + 2 - 20 * (s - 1), 46 * s, col=(46, 150, 80, 255), w=9)
    return rgba_layer(dr)
TICK9 = tick_card(9); TKD = (1244, 130)
BOXQ = None      # the carton's blank front panel in van_shou (source px quad) -> 帽子 ×10 in marker
def _box_text(d):
    d.text((40, 100), '帽子', font=font('heavy', 120), fill=(40, 30, 26, 240), anchor='lm')
    xx = 40 + d.textlength('帽子', font=font('heavy', 120)) + 34
    d.line([(xx, 64), (xx + 70, 138)], fill=(40, 30, 26, 240), width=14); d.line([(xx + 70, 64), (xx, 138)], fill=(40, 30, 26, 240), width=14)
    d.text((xx + 104, 100), '10', font=font('heavy', 128), fill=(40, 30, 26, 240), anchor='lm')
# ------------------------------------------------------------------ the poster: lettering in code, mapped into the poster's blank bands and sticker
PO_TOP = None; PO_BOT = None; PO_STK = None; PO_SIDE = None      # quads (source px) measured in cams.py
def _poster(src):
    if PO_TOP is None: return src
    fade = (248, 228, 184, 250)
    def top(d):
        ink = (70, 30, 24, 235)
        d.text((40, 100), 'GFC', font=font('heavy', 132), fill=ink, anchor='lm')
        xx = 40 + d.textlength('GFC', font=font('heavy', 132)) + 44; d.ellipse([xx - 11, 89, xx + 11, 111], fill=ink)
        d.text((xx + 44, 100), '重量级冠军', font=font('heavy', 104), fill=ink, anchor='lm')
    def side(d):
        for i, ch in enumerate('至今没人真正赢过他'): d.text((80, 55 + i * 110), ch, font=font('heavy', 96), fill=fade, anchor='mm')
    def stk(d): d.text((300, 80), '门票售完', font=font('heavy', 112), fill=(196, 38, 32, 255), anchor='mm')
    src = quad_ink(src, PO_TOP, 1000, 200, top, 0.92); src = quad_ink(src, PO_SIDE, 160, 990, side, 1.0)
    return quad_ink(src, PO_STK, 600, 160, stk, 0.95)

# ------------------------------------------------------------------ roll FX (row 15): one opaque arc of motion between the two drawings, and a landing puff
RB_ARC = None      # list of source-px points in roll_b tracing the roll path (cams.py), ending just behind Logan
def roll_arc(img, M, t, t0):
    if RB_ARC is None: return img
    u = (t - t0) / 0.55
    if u < 0 or u > 1: return img
    p = np.array([pt(M, x, y) for x, y in RB_ARC], np.float32); n = len(p)
    tt_ = np.linspace(0, n - 1, 60); q = np.stack([np.interp(tt_, np.arange(n), p[:, 0]), np.interp(tt_, np.arange(n), p[:, 1])], 1)
    k0 = int(60 * clamp01(u * 1.4 - 0.1) * 0.9)            # the tail end vanishes first (from the start of the roll)
    m = np.zeros((H, W), np.float32); e = np.zeros((H, W), np.float32)
    for off, th in ((-26, 5), (0, 9), (26, 5)):
        for i in range(k0, 59):
            w_ = max(1, int(th * (i - k0 + 1) / (60 - k0)))      # tapers to a point away from him
            a_, b_ = q[i] + (0, off), q[i + 1] + (0, off)
            cv2.line(e, tuple(map(int, a_)), tuple(map(int, b_)), 1.0, w_ + 5, cv2.LINE_AA); cv2.line(m, tuple(map(int, a_)), tuple(map(int, b_)), 1.0, w_, cv2.LINE_AA)
    img = over(img, np.array([0.14, 0.09, 0.08], np.float32), e)
    return over(img, np.ones(3, np.float32), m)
def puff(img, x, y, t, t0, s=110, dur=0.5):
    u = (t - t0) / dur
    if u < 0 or u > 1: return img
    m = np.zeros((H, W), np.float32); e = np.zeros((H, W), np.float32); r = np.random.default_rng(7)
    for i in range(6):
        ang = math.pi * (1.05 + 0.9 * i / 5); d_ = s * (0.5 + 0.9 * ease_out(u)); rr = int(s * 0.26 * (1 - u) * r.uniform(0.7, 1.2))
        if rr < 2: continue
        c_ = (int(x + math.cos(ang) * d_ * 1.4), int(y + math.sin(ang) * d_ * 0.45))
        cv2.circle(e, c_, rr + 4, 1.0, -1, cv2.LINE_AA); cv2.circle(m, c_, rr, 1.0, -1, cv2.LINE_AA)
    img = over(img, np.array([0.3, 0.2, 0.18], np.float32), e)
    return over(img, np.array([0.95, 0.92, 0.88], np.float32), m)

# ------------------------------------------------------------------ camera table (source px: centre x, centre y, zoom); tuned on the drawings in cams.py
F0 = ((768, 512, 1.0), (768, 500, 1.06))
C = {k: F0 for k in ('street', 'nap', 'zw', 'zcap', 'lh', 'zc6', 'zt6', 'lh7', 'pk7', 'zt8', 'photo', 'lb9', 'um', 'lb9c', 'se9', 'stare', 'lb10', 'zt11', 'slide', 'pv', 'g',
                     'gl', 'ra', 'rb', 'gp', 'van0', 'van', 'sh18', 'pg18', 'sh19', 'he', 'hc', 'hcap', 'po', 'lbow', 'dusk')}
ST4 = (1100, 300); ST7 = (400, 300); ST10 = (768, 330); UM_PT = (1000, 200); DOTS_XY = (900, 200); SPARK = [(300, 300), (700, 300)]; KNEE = (400, 800)
CARD_D = {}      # per-card (dx, dy) screen offsets, keyed by name
_cp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cams.py')
if os.path.exists(_cp): exec(open(_cp).read())
for k, pk in OPEN.items():
    IM[k + '_o'] = patch_on(IM[k], pk) if os.path.exists(G + f'layers/{pk}.png') else IM[k]
if BOXQ is not None: IM['van_shou'] = quad_ink(IM['van_shou'], BOXQ, 640, 200, _box_text, 0.9)
IM['poster'] = _poster(IM['poster'])
def talk(key, lid, t): return IM[key + '_o'] if flap(lid, t) else IM[key]
def lids(key, t, *ids):
    for lid in ids:
        if flap(lid, t): return IM[key + '_o']
    return IM[key]
def cam(name, t, key, lid=None, sh=(0, 0), ease=True, img=None, cn=None):
    a, b = C[cn or name]
    u = U(name, t) if ease else (t - shot_start(name)) / (shot_end(name) - shot_start(name))
    src = img if img is not None else (talk(key, lid, t) if lid else IM[key])
    return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), sh=sh)
def mv(src, a, b, u, sh=(0, 0)): return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), sh=sh)
def cd(name): return CARD_D.get(name, (0, 0))

# ------------------------------------------------------------------ shots
def S_street(t, t0):
    img, M = cam('street', t, 'street'); return day_in(img, DAY_MON, t, DAY1, 2.3)
def S_nap(t, t0):
    img, M = cam('nap', t, None, img=nap_img(t)); return vig(img, 0.25)
def S_zw(t, t0):
    img, M = cam('zw', t, 'z_wide'); return day_in(img, DAY_TUE, t, ZW0 + 0.15, ZCAP0 - ZW0 - 0.15, *cd('day_tue'))
def S_zcap(t, t0):
    img, M = cam('zcap', t, 'z_cap'); return img
def S_lh(t, t0): return cam('lh', t, 'l_hat', lid='05')[0]
def S_zc6(t, t0): return cam('zc6', t, 'z_cap')[0]
def S_zt6(t, t0): return cam('zt6', t, 'z_talk', lid='06')[0]
def S_lh7(t, t0): return cam('lh7', t, 'l_hat', lid='07')[0]
def _desk(p): return puck_on(IM['desk_hands'], p[0], p[1])
def S_pk7(t, t0):
    if S_pk7.im is None: S_pk7.im = _desk(PK_P1)
    img, M = cam('pk7', t, None, img=S_pk7.im, sh=shake(t, t0 + 0.02, 7, 0.2, 2)); return vig(img, 0.3)
S_pk7.im = None
def S_zt8(t, t0):
    u = smooth(clamp01((t - PHOTO) / 0.7)); a, b = C['zt8']; c = C['photo']; v = U('zt8', t)
    p0 = [lerp(a[i], b[i], v) for i in range(3)]
    return view(talk('z_talk', '08', t), *[lerp(p0[i], c[i], u) for i in range(3)])[0]
def S_lb9(t, t0): return cam('lb9', t, 'l_butt', lid='09a')[0]
def S_um(t, t0):
    img, M = cam('um', t, 'z_talk'); return sweat_drop(img, *pt(M, *UM_PT), 30 * M[0, 0], 1.0)
def S_lb9c(t, t0):
    img, M = cam('lb9c', t, 'l_butt', lid='09c', sh=shake(t, t0 + 0.1, 8, 0.25, 4))
    if t - t0 < 0.5: m_, c_ = focus_lines(t, alpha=0.3, seed=5, inner=(0.92, 0.88), col=(1, 1, 1)); img = over(img, c_, m_)
    return img
def S_se9(t, t0): return cam('se9', t, 's_eyes')[0]
def S_stare(t, t0):
    img, M = cam('stare', t, 'z_talk', lid='10')
    if t < L['10']: img = dots3(img, t, t0 + 0.2, *pt(M, *DOTS_XY))
    return card(img, CARD_GF, t, CARDGF, None, *cd('gf'))
def S_lb10(t, t0):
    img, M = cam('lb10', t, 'l_butt'); return card(img, CARD_GF, t, CARDGF, None, *cd('gf'))
def S_zt11(t, t0):
    img, M = cam('zt11', t, 'z_talk', lid='11'); return card(img, CARD_GF, t, CARDGF, CARDGF_END, *cd('gf'))
def S_slide(t, t0):
    u = ease_out(clamp01((t - SLIDE0 - 0.08) / (SLIDE1 - SLIDE0 - 0.08)))
    key = round(u * 40)
    if key not in S_slide.c:
        if len(S_slide.c) > 2: S_slide.c.clear()
        S_slide.c[key] = _desk((lerp(PK_P0[0], PK_P1[0], u), lerp(PK_P0[1], PK_P1[1], u)))
    img, M = cam('slide', t, None, img=S_slide.c[key]); return vig(img, 0.3)
S_slide.c = {}
def S_pv(t, t0):
    img, M = cam('pv', t, 'pave4')
    img = stamp_on(img, M, ST4[0], ST4[1], 4, t, STAMP4, rot=-7, sc=0.95)
    return card(img, CARD_MRY, t, CARDMRY, None, *cd('mry'))
def S_g(t, t0):
    img, M = cam('g', t, 'g_boss', sh=shake(t, L['13'], 14, 0.35, 6))
    if 0 <= t - L['13'] < 0.45: m_, c_ = focus_lines(t, alpha=0.4, seed=11, inner=(0.9, 0.9), col=(1, 1, 1)); img = over(img, c_, m_)
    return day_in(vig(img, 0.3), DAY_G7, t, G0 + 0.12, GL0 - G0 - 0.12)
def S_gl(t, t0):
    return cam('gl', t, 'g_logan', lid='14')[0]
def S_ra(t, t0):
    img, M = cam('ra', t, 'roll_a', ease=False); return vig(img, 0.25)
def S_rb(t, t0):
    img, M = cam('rb', t, 'roll_b', sh=shake(t, t0, 16, 0.35, 8))
    img = roll_arc(img, M, t, t0); img = puff(img, *pt(M, *KNEE), t, t0, 70 * M[0, 0])
    for i, (sx, sy) in enumerate(SPARK): img = sparkle_glint(img, *pt(M, sx, sy), t, t0 + 0.45 + 0.12 * i, 54)
    return img
def S_gp(t, t0):
    img, M = cam('gp', t, 'g_point', sh=shake(t, t0, 18, 0.4, 9))
    if t - t0 < 0.55: m_, c_ = focus_lines(t, alpha=0.45, seed=13, inner=(0.9, 0.86), col=(1, 1, 1)); img = over(img, c_, m_)
    img = stamp_on(img, M, ST7[0], ST7[1], 7, t, STAMP7, rot=6, sc=0.95)
    if t >= CARDGUN:      # the word card, smaller here (scaled about its top-left corner) so it clears his pointing hand
        k = back_out(clamp01((t - CARDGUN) / 0.22)); img = comp(img, CARD_GUN, min(1, k * 1.5), scale=0.76 * (0.9 + 0.1 * k), cx=50, cy=40)
    return img
def S_van(t, t0):
    u = smooth(clamp01((t - t0 - 0.25) / 0.7)); a = C['van0'][0]; b, c = C['van']; v = clamp01((t - t0 - 0.95) / max(0.1, shot_end('van') - t0 - 0.95))
    p = [lerp(lerp(a[i], b[i], u), c[i], ease_io(v) if u >= 1 else 0) for i in range(3)]
    img, M = view(talk('van_pang', '17', t), *p)
    return day_in(img, DAY_WED, t, VAN0 + 0.15, 2.5)
_PBG = {}
def _pbg(key, cx=768, cy=512, z=1.15, dark=0.42):
    if key not in _PBG: _PBG[key] = view(cv2.GaussianBlur(IM[key], (0, 0), 16) * dark, cx, cy, z)[0]
    return _PBG[key]
def S_sc18(t, t0):
    return script_over(_pbg('van_pang'), 2, 0.0, t, t0)
def _tick(img, t):
    if t < TICK10: return comp(img, TICK9, 1.0, dx=TKD[0], dy=TKD[1])
    return comp(img, tick_card(10, clamp01((t - TICK10) / 0.15)), 1.0, dx=TKD[0], dy=TKD[1])
def S_sh18(t, t0):
    img, M = cam('sh18', t, 'van_shou'); return card(_tick(img, t), CARD_ZH, t, CARDZH, None, *cd('zh'))
def S_pg18(t, t0):
    img, M = cam('pg18', t, 'van_pang', lid='18'); return card(img, CARD_ZH, t, CARDZH, None, *cd('zh'))
TICK10C = None
def S_sh19(t, t0):
    global TICK10C
    if TICK10C is None: TICK10C = tick_card(10, 1.0)
    img, M = cam('sh19', t, 'van_shou'); return card(comp(img, TICK10C, 1.0, dx=TKD[0], dy=TKD[1]), CARD_ZH, t, CARDZH, CARDZH_END, *cd('zh'))
def S_mk(t, t0):
    return script_over(_pbg('van_pang'), 3, max(0.0, t - MKW), t, t0, rot=2.5)
def S_he(t, t0):
    img, M = cam('he', t, 'he_wide'); return day_in(img, DAY_G10, t, HE0 + 0.2, 2.6)
def S_hc(t, t0):
    u = smooth(clamp01((t - HCAP) / 0.8)); a, b = C['hc']; c = C['hcap']; v = U('hc', t)
    p0 = [lerp(a[i], b[i], v) for i in range(3)]
    img, M = view(talk('he_close', '21', t), *[lerp(p0[i], c[i], u) for i in range(3)])
    img = day_in(img, DAY_G10, t, HE0 + 0.2, 2.6)
    return card(img, CARD_RE, t, CARDRE, None, *cd('re'))
def S_po(t, t0):
    a, b = C['po']; img, M = mv(IM['poster'], a, b, smooth(clamp01((t - t0 - 2.15) / 0.75))); return vig(img, 0.35)      # hold on the top, then drop to the sticker once the caption has gone
def S_lbow(t, t0):
    if t < CNT2 - 0.12: img, M = cam('lbow', t, 'l_bow', lid='23')
    else: img, M = mv(talk('l_bow', '23', t), *C['lbow2'], ease_io(clamp01((t - CNT2 + 0.12) / max(0.1, DUSK0 - CNT2 + 0.12))))
    if t >= CNT2:
        flip = CNT2 + 0.55
        img = card_in(img, LISTEN[1], t, CNT2, (356, 147)) if t < flip else comp(img, LISTEN[2], 1.0, scale=1 + 0.12 * (1 - ease_out(clamp01((t - flip) / 0.2))), cx=560, cy=197)
        if t >= flip: img = sparkle_glint(img, 536, 196, t, flip, 50)
    return img
def S_dusk(t, t0):
    bob = (0, abs(math.sin(twos(t - t0) * math.pi / 0.62)) * 3)
    img, M = cam('dusk', t, 'dusk_backs', sh=bob, ease=False)
    img = stamp_on(vig(img, 0.3), M, ST10[0], ST10[1], 10, t, STAMP10, rot=-6, sc=1.15, press=0.3)
    if t >= STAMP10 + 0.3: j = shake(t, STAMP10 + 0.3, 8, 0.3, 12)
    return card_in(img, CARD_TEN, t, CARDTEN, (960, 900))

FN = {'street': S_street, 'nap': S_nap, 'mont': S_mont, 'zw': S_zw, 'zcap': S_zcap, 'lh': S_lh, 'zc6': S_zc6, 'zt6': S_zt6, 'lh7': S_lh7, 'pk7': S_pk7, 'zt8': S_zt8,
      'lb9': S_lb9, 'um': S_um, 'lb9c': S_lb9c, 'se9': S_se9, 'stare': S_stare, 'lb10': S_lb10, 'zt11': S_zt11, 'slide': S_slide, 'pv': S_pv, 'g': S_g, 'gl': S_gl,
      'ra': S_ra, 'rb': S_rb, 'gp': S_gp, 'van': S_van, 'sc18': S_sc18, 'sh18': S_sh18, 'pg18': S_pg18, 'sh19': S_sh19, 'mk': S_mk, 'he': S_he, 'hc': S_hc, 'po': S_po,
      'lbow': S_lbow, 'dusk': S_dusk}
MCH = [(CNT0, 18), (ZW0 + 0.3, 17), (VAN0 + 0.3, 16)]
def money(img, t):
    if t < CNT0: return img
    n, tc = 18, CNT0
    for tc_, n_ in MCH:
        if t >= tc_: n, tc = n_, tc_
    k = back_out(clamp01((t - tc) / 0.22))
    return comp(img, MONEY[n], 1.0, scale=0.85 + 0.15 * k, cx=MX + MW / 2, cy=MY + MH / 2)
def frame(t):
    name, t0 = shot_at(t)
    img = FN[name](t, t0)
    out = finish(img) if name != 'mont' else np.clip(img, 0, 1)
    out = money(out, t)
    return out * smooth(min(1.0, t / 0.4 + 0.25))       # short lift at the very start; the scene ends on a hard cut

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
