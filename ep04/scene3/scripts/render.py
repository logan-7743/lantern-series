# Ep04 scene 3 renderer ("九 / 酒", the noodle shop at night: script rows 1-21).  Copied from ep03/scene5/scripts/render.py, same pipeline:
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

KEYS = ['est', 'egg', 'lph', 'sarm', 'lpuz', 'stalk', 'bottle', 'lcup', 'pour', 'clink', 'lred', 'sdrink', 'lsick', 'scoat', 'obucket', 'bwide', 'sclose']
def _ld(k):
    p = G + k + '.png'; return rd(p) if os.path.exists(p) else np.full((1024, 1536, 3), 0.3, np.float32)
IM = {k: _ld(k) for k in KEYS}
IM['olook'] = rd(G + 'o_flat_ep02.png')          # the Ep 2 drawing of the owner holding eye contact (reused, as the script's row 1 asks: he looks at Logan's face)
OPEN = {'lph': 'lph_open', 'lpuz': 'lpuz_open', 'stalk': 'stalk_open', 'lcup': 'lcup_open', 'sclose': 'sclose_open', 'obucket': 'obucket_open'}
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
# ------------------------------------------------------------------ cards
def mk_time_card(a, b, a_en, b_en):
    """day card, the same look as Ep 3 scene 1's 星期五 · 晚上 (the dot is a drawn circle)."""
    def dr(im, d):
        x, y, w, h = 70, 56, 560, 176
        d.rounded_rectangle([x, y, x + w, y + h], 22, fill=(18, 16, 22, 220), outline=(235, 235, 240, 255), width=3)
        f = font('heavy', 76); wa = d.textlength(a, font=f); wb = d.textlength(b, font=f); x0 = x + (w - (wa + 56 + wb)) / 2
        d.text((x0, y + 60), a, font=f, fill=(255, 206, 84, 255), anchor='lm'); dot(d, x0 + wa + 28, y + 62, 7, (255, 250, 240, 255))
        d.text((x0 + wa + 56, y + 60), b, font=f, fill=(255, 250, 240, 255), anchor='lm')
        f2 = font('song', 36); wa = d.textlength(a_en, font=f2); wb = d.textlength(b_en, font=f2); x0 = x + (w - (wa + 40 + wb)) / 2
        d.text((x0, y + 132), a_en, font=f2, fill=(225, 225, 232, 255), anchor='lm'); dot(d, x0 + wa + 20, y + 134, 4, (225, 225, 232, 255))
        d.text((x0 + wa + 40, y + 132), b_en, font=f2, fill=(225, 225, 232, 255), anchor='lm')
    return rgba_layer(dr)
CARD_DAY = mk_time_card('星期三', '晚上', 'Wednesday', 'night')
def jiu_card(x, y, w):
    """九 / 酒: two words, one sound.  A third row for 白酒.  (no tick / cross: nobody is wrong this time)"""
    h = 470
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        for i, (han, py, en) in enumerate((('九', 'jiǔ', 'nine'), ('酒', 'jiǔ', 'alcohol'))):
            yy = y + 26 + i * 132
            d.text((x + 36, yy), han, font=font('heavy', 96), fill=(220, 160, 30, 255))
            d.text((x + 170, yy + 8), py, font=font('song', 58), fill=DARK); d.text((x + 330, yy + 22), '= ' + en, font=font('song', 40), fill=MID)
        d.line([(x + 30, y + 150), (x + w - 30, y + 150)], fill=(225, 215, 200, 255), width=3)
        d.rounded_rectangle([x + 30, y + 290, x + w - 30, y + 340], 12, fill=(250, 232, 190, 255))
        d.text((x + w / 2, y + 315), 'same sound, same tone', font=font('song', 32), fill=(120, 80, 20, 255), anchor='mm')
        d.text((x + 36, y + 362), '白酒', font=font('heavy', 62), fill=(220, 160, 30, 255))
        d.text((x + 180, y + 362), 'báijiǔ', font=font('song', 42), fill=DARK)
        d.text((x + 180, y + 414), 'Chinese grain liquor', font=font('song', 32), fill=MID)
    return rgba_layer(dr)
CARD_RENT = two_card(1170, 40, 700, '房租', 'fángzū', 'rent', '房东', 'fángdōng', 'landlord')
CARD_JIU = jiu_card(60, 40, 720)
CARD_GAN = word_card(60, 40, 900, '干杯', 'gānbēi', 'cheers ("dry the cup")', hsz=112, h=190)
CARD_XIN = word_card(1050, 40, 820, '相信', 'xiāngxìn', 'to believe', hsz=112, h=190)
CARD_TU = pair_card(60, 30, 880, '吐', 'tù', 'to throw up', '脱', 'tuō', 'to take off (clothes)', gsz=112, bsz=84)

CX, CY = 1330, 70
def mk_counter(n):
    """假装听懂 counter, the Ep 2 / Ep 3 look."""
    def dr(im, d):
        x, y, w, h = CX, CY, 520, 120
        d.rounded_rectangle([x + 5, y + 7, x + w + 5, y + h + 7], 22, fill=(10, 5, 5, 120))
        d.rounded_rectangle([x, y, x + w, y + h], 22, fill=(40, 30, 60, 235), outline=(255, 205, 90, 255), width=4)
        f = font('hira', 52); d.text((x + 30, y + 18), '假装听懂', font=f, fill=(255, 245, 230, 255))
        cx_ = x + 30 + d.textlength('假装听懂', font=f) + 22
        dot(d, cx_, y + 36, 6, (255, 245, 230, 255)); dot(d, cx_, y + 62, 6, (255, 245, 230, 255))          # the colon, drawn as two dots
        d.text((x + 400, y + 6), str(n), font=font('heavy', 88), fill=(255, 205, 90, 255))
        d.text((x + 30, y + 80), 'pretended to understand', font=font('song', 26), fill=(220, 210, 235, 255))
    return rgba_layer(dr)
COUNTER4 = mk_counter(4)
def mk_money(n, hot=False):
    """钱够：N天 (days of money left), in the same corner and the same pill as the 假装听懂 counter."""
    def dr(im, d):
        x, y, w, h = CX, CY, 520, 120
        d.rounded_rectangle([x + 5, y + 7, x + w + 5, y + h + 7], 22, fill=(10, 5, 5, 120))
        d.rounded_rectangle([x, y, x + w, y + h], 22, fill=(40, 30, 60, 235), outline=(255, 110, 90, 255) if hot else (255, 205, 90, 255), width=4)
        f = font('hira', 52); d.text((x + 30, y + 18), '钱够', font=f, fill=(255, 245, 230, 255))
        cx_ = x + 30 + d.textlength('钱够', font=f) + 22
        dot(d, cx_, y + 36, 6, (255, 245, 230, 255)); dot(d, cx_, y + 62, 6, (255, 245, 230, 255))
        col = (255, 110, 90, 255) if hot else (255, 205, 90, 255)
        d.text((x + 300, y + 6), str(n), font=font('heavy', 88), fill=col, anchor='ma')
        d.text((x + 372, y + 20), '天', font=font('heavy', 68), fill=col)
        d.text((x + 30, y + 80), 'days of money left', font=font('song', 26), fill=(220, 210, 235, 255))
    return rgba_layer(dr)
MONEY = {n: mk_money(n) for n in range(9, 17)}; MONEY9 = mk_money(9, True)

# ------------------------------------------------------------------ the napkin (the Ep 1 drawing; all writing in the napkin's own space, in code)
IM['e1_napkin'] = rd(G + 'napkin_ep01.png')
_e1 = open(E1 + 'scene2/scripts/render.py').read()
exec(_e1[_e1.index('NAP = (300, 330, 1355, 885)'):_e1.index('def napkin_labels')])
_e2 = open(R + 'ep02/scene2/scripts/render.py').read()
exec(_e2[_e2.index('_x0, _y0, _x1, _y1 = NAP'):_e2.index('# ------------------------------------------------------------------ cards / stamps / counter')])   # NAP_C = Ep 2's napkin: 30天 struck out, 60天 written in
COLX = 856; ROWY = (330, 388, 446)
def _nap_col(src):
    def dr(d):
        d.line([(T30[0] - 70, T30[1] - 62), (T30[0] + 176, T30[1] - 80)], fill=PEN, width=8)               # 60天 struck out
        for i, n in enumerate(('19天', '18天', '17天')):
            d.text((COLX, ROWY[i]), n, font=font('kai', 54), fill=PEN)
            d.line([(COLX - 14, ROWY[i] + 34 + 3 * (i % 2)), (COLX + 128, ROWY[i] + 26)], fill=PEN, width=6)
        d.text((COLX + 142, ROWY[1] + 14), '医院', font=font('kai', 30), fill=PEN)                      # the tiny note beside 18: the hospital bill
        d.text((COLX - 10, 506), '16天', font=font('kai', 72), fill=PEN)
    return draw_src(src, dr)
NAP_D = _nap_col(NAP_C)                       # as the scene opens: 60, 19, 18, 17 crossed out; 16天 live
def _nap_x16(src):
    def dr(d): d.line([(COLX - 26, 506 + 46), (COLX + 170, 506 + 30)], fill=PEN, width=8)
    return draw_src(src, dr)
NAP_E = _nap_x16(NAP_D)
def _nap_nine(src):
    def dr(d):
        d.text((596, 344), '9天', font=font('kai', 124), fill=PEN)
        d.line([(590, 486), (806, 476)], fill=PEN, width=7)
    return draw_src(src, dr)
NAP_F = _nap_nine(NAP_E)

# ------------------------------------------------------------------ phones drawn in code (whole handsets, not drawings)
UW, UH = 704, 1446
PINK = (244, 160, 188)
def _ui(draw_fn, bg):
    im = Image.new('RGB', (UW, UH), bg); draw_fn(im, ImageDraw.Draw(im)); return im
RENT_LINES = ['【R.C.物业】尊敬的租户：', '您的房租由 ¥2,400', '调整为 ¥7,200，', '三天内付清，逾期换锁。', '祝您生活愉快。']
PS_LINES = ['P.S. Nobody gives the hat', 'back. — R']
def _rich(d, x, y, s_, f, col, hot=(205, 40, 36)):
    """one bubble line; the two amounts are set in red."""
    for part in s_.replace('¥2,400', '\x00¥2,400\x00').replace('¥7,200', '\x00¥7,200\x00').split('\x00'):
        if not part: continue
        d.text((x, y), part, font=f, fill=hot if part.startswith('¥') else col); x += d.textlength(part, font=f)
def ui_rent(k1, k2):
    """a plain chat screen (no real app's look): the contact 新房东, the rent notice, then the P.S.  k = 0..1 bubble pops."""
    def dr(im, d):
        d.rectangle([0, 0, UW, 150], fill=(246, 246, 248)); d.line([(0, 150), (UW, 150)], fill=(214, 214, 220), width=2)
        d.line([(52, 60), (30, 84), (52, 108)], fill=(60, 60, 70), width=6, joint='curve')
        d.text((UW / 2, 84), '新房东', font=font('heavy', 58), fill=(30, 30, 36), anchor='mm')
        for i in range(3): d.ellipse([UW - 96 + i * 22, 78, UW - 84 + i * 22, 90], fill=(60, 60, 70))
        d.text((UW / 2, 206), '星期三 晚上', font=font('hei', 32), fill=(150, 150, 160), anchor='mm')
        y0 = 262
        def avatar(y):
            d.rounded_rectangle([28, y, 116, y + 88], 16, fill=(70, 74, 90))
            d.polygon([(72, y + 16), (36, y + 46), (48, y + 46), (48, y + 74), (96, y + 74), (96, y + 46), (108, y + 46)], fill=(214, 218, 230))      # a little house
            d.rectangle([64, y + 52, 80, y + 74], fill=(70, 74, 90))
        f = font('hei', 41); lh = 64
        bw = int(max(d.textlength(s_, font=f) for s_ in RENT_LINES)) + 56; bh = lh * len(RENT_LINES) + 40
        if k1 > 0:
            yy = y0 + int((1 - k1) * 30); x0 = 138
            avatar(yy); d.polygon([(x0 - 14, yy + 44), (x0 + 4, yy + 28), (x0 + 4, yy + 60)], fill=(255, 255, 255))
            d.rounded_rectangle([x0, yy, x0 + bw, yy + bh], 22, fill=(255, 255, 255))
            for i, s_ in enumerate(RENT_LINES): _rich(d, x0 + 28, yy + 20 + i * lh, s_, f, (24, 24, 30))
        if k2 > 0:
            f2 = font('song', 42); bw2 = int(max(d.textlength(s_, font=f2) for s_ in PS_LINES)) + 56; bh2 = 62 * len(PS_LINES) + 40
            yy = y0 + bh + 34 + int((1 - k2) * 30); x0 = 138
            avatar(yy); d.polygon([(x0 - 14, yy + 44), (x0 + 4, yy + 28), (x0 + 4, yy + 60)], fill=(255, 255, 255))
            d.rounded_rectangle([x0, yy, x0 + bw2, yy + bh2], 22, fill=(255, 255, 255))
            for i, s_ in enumerate(PS_LINES): d.text((x0 + 28, yy + 18 + i * 62), s_, font=f2, fill=(24, 24, 30))
        d.rectangle([0, UH - 330, UW, UH], fill=(246, 246, 248)); d.rounded_rectangle([40, UH - 290, UW - 150, UH - 210], 16, fill=(255, 255, 255), outline=(214, 214, 220), width=2)
    return _ui(dr, (236, 236, 240))
def ui_stats(k):
    """丝雨's phone, a plain dark creator page: 粉丝 · 本周  −2,000.  k = 0..1 the number counting down."""
    def dr(im, d):
        for y in range(0, UH, 4): d.rectangle([0, y, UW, y + 4], fill=(20 + y // 90, 20 + y // 100, 28 + y // 60))
        f = font('heavy', 64); wa, wb = d.textlength('粉丝', font=f), d.textlength('本周', font=f); x0 = UW / 2 - (wa + wb + 64) / 2
        d.text((x0, 250), '粉丝', font=f, fill=(235, 235, 245), anchor='lm'); dot(d, x0 + wa + 32, 252, 8, (235, 235, 245))
        d.text((x0 + wa + 64, 250), '本周', font=f, fill=(235, 235, 245), anchor='lm')
        n = int(round(2000 * k)); s_ = f'{n:,}'; fN = font('heavy', 170); wN = d.textlength(s_, font=fN); xN = UW / 2 - (wN + 96) / 2
        red = (255, 92, 96)
        d.rounded_rectangle([xN, 452, xN + 74, 472], 6, fill=red)                 # the minus sign, drawn
        d.text((xN + 96, 462), s_, font=fN, fill=red, anchor='lm')
        pts = [(70, 700), (170, 690), (270, 730), (370, 720), (470, 830), (560, 900), (634, 990)]       # this week's line, going down
        d.line(pts, fill=red, width=10, joint='curve')
        for p in pts: dot(d, p[0], p[1], 9, red)
        d.polygon([(634, 1030), (600, 968), (668, 968)], fill=red)
        for i in range(4): d.line([(60, 660 + i * 120), (UW - 60, 660 + i * 120)], fill=(60, 60, 76), width=2)
    return _ui(dr, (20, 20, 28))
TH1 = Image.open(G + 'thumb1_ep03s3_logan_sit.png').convert('RGB'); TH2 = Image.open(G + 'thumb2_ep03s5_logan_nog.png').convert('RGB')
def _play(d, cx, cy, r=44):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(0, 0, 0, 150), outline=(255, 255, 255, 230), width=4)
    d.polygon([(cx - r * 0.3, cy - r * 0.45), (cx - r * 0.3, cy + r * 0.45), (cx + r * 0.5, cy)], fill=(255, 255, 255, 240))
def ui_drafts():
    """草稿箱 · 2个视频 · 未发布.  Thumbnail 1 lies on its side (what her laptop saw); thumbnail 2 is the phone clip."""
    def dr(im, d):
        for y in range(0, UH, 4): d.rectangle([0, y, UW, y + 4], fill=(20 + y // 90, 20 + y // 100, 28 + y // 60))
        d.line([(52, 70), (30, 94), (52, 118)], fill=(235, 235, 245), width=6, joint='curve')
        d.text((UW / 2, 94), '草稿箱', font=font('heavy', 70), fill=(245, 245, 250), anchor='mm')
        f = font('hei', 44); wa, wb = d.textlength('2个视频', font=f), d.textlength('未发布', font=f); x0 = UW / 2 - (wa + wb + 56) / 2
        d.text((x0, 196), '2个视频', font=f, fill=(190, 192, 206), anchor='lm'); dot(d, x0 + wa + 28, 198, 6, (190, 192, 206))
        d.text((x0 + wa + 56, 196), '未发布', font=f, fill=(255, 150, 120), anchor='lm')
        t1 = TH1.rotate(90, expand=True).resize((300, 450), Image.LANCZOS)        # sideways: the laptop fell over in Ep 3
        t2 = TH2.resize((600, 400), Image.LANCZOS)
        for th, (x, y) in ((t1, (52, 270)), (t2, (52, 760))):
            m = Image.new('L', th.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, th.size[0] - 1, th.size[1] - 1], 22, fill=255)
            im.paste(th, (x, y), m); d.rounded_rectangle([x, y, x + th.size[0], y + th.size[1]], 22, outline=(90, 92, 110), width=3)
        d2 = ImageDraw.Draw(im, 'RGBA'); _play(d2, 52 + 150, 270 + 225); _play(d2, 52 + 300, 760 + 200)
        for (x, y) in ((392, 300), (52 + 600 - 170, 760 + 20)):
            d.rounded_rectangle([x, y, x + 150, y + 54], 14, fill=(255, 150, 120)); d.text((x + 75, y + 27), '未发布', font=font('hei', 34), fill=(40, 20, 16), anchor='mm')
        for i in range(3): d.rounded_rectangle([392, 400 + i * 54, 392 + (250, 190, 220)[i], 424 + i * 54], 10, fill=(58, 60, 76))     # blank text bars
    return _ui(dr, (20, 20, 28))
def phone_img(ui, case=None):
    pad = 22; cw = 16 if case else 0; bw, bh = UW + 2 * pad + 2 * cw, UH + 2 * pad + 2 * cw
    im = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if case: d.rounded_rectangle([0, 0, bw - 1, bh - 1], 100, fill=case + (255,), outline=tuple(int(c * 0.72) for c in case) + (255,), width=4)
    d.rounded_rectangle([cw, cw, bw - 1 - cw, bh - 1 - cw], 84, fill=(12, 12, 14, 255), outline=(70, 72, 80, 255), width=5)
    m = Image.new('L', (UW, UH), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, UW - 1, UH - 1], 64, fill=255)
    im.paste(ui.convert('RGBA'), (cw + pad, cw + pad), m)
    return im
def phone_back_img():
    """the back of 丝雨's own phone: plain graphite, a generic three-lens camera block, no logo."""
    pad = 22; bw, bh = UW + 2 * pad, UH + 2 * pad
    im = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, bw - 1, bh - 1], 84, fill=(52, 54, 62, 255), outline=(96, 98, 110, 255), width=5)
    d.rounded_rectangle([44, 44, 330, 330], 60, fill=(40, 42, 50, 255), outline=(84, 86, 98, 255), width=4)
    for (x, y) in ((116, 116), (116, 250), (250, 183)):
        d.ellipse([x - 52, y - 52, x + 52, y + 52], fill=(14, 14, 18, 255), outline=(100, 104, 118, 255), width=5); d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=(34, 40, 66, 255))
    d.ellipse([236, 76, 264, 104], fill=(230, 226, 200, 255))
    return im
def phone_over(bg, im, cx, top, wpx, rot=0.0, sx=1.0):
    """a code-drawn handset, opaque, over a background; (cx, top) = top-centre of the body on screen, wpx = body width, sx = horizontal flip squash."""
    a_ = np.array(im).astype(np.float32) / 255; bw, bh = im.size; k = wpx / bw
    Mx = cv2.getRotationMatrix2D((bw / 2, 0), rot, k); Mx[0, 2] += cx - bw / 2; Mx[1, 2] += top
    S = np.array([[max(abs(sx), 0.02), 0, cx * (1 - max(abs(sx), 0.02))], [0, 1, 0], [0, 0, 1]], np.float32)
    Mx = (S @ np.vstack([Mx, [0, 0, 1]]))[:2]
    lay = cv2.warpAffine(a_, Mx, (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR)
    al = np.clip((lay[..., 3] - 0.5) * 4 + 0.5, 0, 1)                           # a hard edge
    shd = cv2.GaussianBlur(np.roll(np.roll(al, 18, 0), 14, 1), (0, 0), 16)[..., None] * 0.65
    out = bg * (1 - shd); al = al[..., None]
    return out * (1 - al) + lay[..., :3] * al
PH_RENT = {}
def ph_rent(k1, k2):
    key = (round(k1, 2), round(k2, 2))
    if key not in PH_RENT: PH_RENT[key] = phone_img(ui_rent(*key), PINK)
    return PH_RENT[key]
PH_BACK = phone_back_img(); PH_DRAFT = phone_img(ui_drafts()); PH_STATS = {}
def ph_stats(k):
    k = round(k, 2)
    if k not in PH_STATS: PH_STATS[k] = phone_img(ui_stats(k))
    return PH_STATS[k]
_PBG = {}
def _pbg(key, cx=768, cy=512, z=1.15, dark=0.42):
    kk = (key, cx, cy, z, dark)
    if kk not in _PBG: _PBG[kk] = view(cv2.GaussianBlur(IM[key], (0, 0), 16) * dark, cx, cy, z)[0]
    return _PBG[kk]
def band_dark(img, y0=760, amt=0.72):
    yy = np.arange(H, dtype=np.float32)[:, None, None]; return img * (1 - amt * np.clip((yy - y0) / 200, 0, 1))

# ------------------------------------------------------------------ text mapped onto a drawn surface (the bottle's blank label)
def quad_layer(src_shape, quad, draw_fn, size=(400, 300)):
    """draw on a flat RGBA canvas and map it into `quad` (source px: TL, TR, BR, BL) -> (rgb, alpha) in source space."""
    im = Image.new('RGBA', size, (0, 0, 0, 0)); draw_fn(im, ImageDraw.Draw(im))
    a_ = np.array(im).astype(np.float32) / 255
    Mp = cv2.getPerspectiveTransform(np.float32([[0, 0], [size[0], 0], [size[0], size[1]], [0, size[1]]]), np.float32(quad))
    lay = cv2.warpPerspective(a_, Mp, (src_shape[1], src_shape[0]), flags=cv2.INTER_AREA)
    return lay[..., :3], lay[..., 3:4]
def label_text(im, d):
    w, h = im.size; ink = (150, 24, 20, 255)
    d.text((w / 2, h * 0.36), '白酒', font=font('kai', int(h * 0.5)), fill=ink, anchor='mm')
    f = font('heavy', int(h * 0.3)); tw = d.textlength('52', font=f); x0 = w / 2 - (tw + h * 0.1) / 2
    d.text((x0, h * 0.78), '52', font=f, fill=(40, 30, 26, 255), anchor='lm')
    r = h * 0.045; cx_ = x0 + tw + h * 0.07; cy_ = h * 0.69
    d.ellipse([cx_ - r, cy_ - r, cx_ + r, cy_ + r], outline=(40, 30, 26, 255), width=max(2, int(h * 0.018)))       # the degree sign, drawn
LABELS = {}        # key -> quad (TL, TR, BR, BL) of the bottle's blank label, measured on the drawing (cams.py)

# ------------------------------------------------------------------ camera table (source px: centre x, centre y, zoom); tuned on the drawings in cams.py
C = dict(
    est=((768, 512, 1.0), (790, 500, 1.06)), olook=((800, 400, 1.15), (810, 380, 1.22)), eggp=((500, 600, 1.5), (520, 600, 1.5)), egg=((1000, 560, 1.4), (1000, 550, 1.48)),
    lph=((768, 460, 1.05), (768, 440, 1.13)), nap=((800, 540, 1.2), (790, 520, 1.27)), arm=((768, 480, 1.05), (768, 460, 1.1)),
    puz=((768, 440, 1.1), (790, 420, 1.18)), s7=((768, 440, 1.1), (768, 425, 1.16)), bot=((768, 512, 1.0), (768, 500, 1.07)),
    l8=((768, 460, 1.05), (768, 440, 1.12)), pour=((768, 512, 1.05), (768, 500, 1.13)), clink=((768, 512, 1.1), (768, 512, 1.16)),
    red=((768, 512, 1.0), (750, 490, 1.07)), l11=((768, 420, 1.25), (768, 400, 1.33)), s12=((768, 430, 1.18), (768, 415, 1.24)),
    l13=((768, 440, 1.12), (768, 430, 1.16)), s15=((768, 420, 1.25), (768, 410, 1.3)), drinkp=((600, 800, 1.6), (600, 800, 1.6)), drink=((768, 470, 1.05), (768, 450, 1.1)),
    sick=((768, 470, 1.05), (768, 450, 1.12)), coat=((1000, 450, 1.3), (1000, 440, 1.34)), slurp=((400, 480, 1.7), (400, 475, 1.76)),
    ob=((768, 480, 1.05), (768, 460, 1.12)), bw=((768, 512, 1.0), (768, 500, 1.05)), sr19=((768, 430, 1.2), (768, 425, 1.23)),
    bw2=((600, 560, 1.4), (600, 550, 1.5)), s21=((768, 430, 1.25), (768, 415, 1.36)))
PH_BG = 'lph'; STEAM_PT = (500, 150); CLINK_PT = (768, 480); SLURP_PT = (430, 380); BUCKET_PT = (600, 420); SICK_PT = (768, 300); EGG_PT = (1000, 560)
_cp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cams.py')
if os.path.exists(_cp): exec(open(_cp).read())
for _k, _q in LABELS.items():
    if _k in IM:
        _rgb, _a = quad_layer(IM[_k].shape, _q, label_text, (300, 300)); IM[_k] = IM[_k] * (1 - _a) + _rgb * _a
for k, pk in OPEN.items():
    IM[k + '_o'] = patch_on(IM[k], pk) if os.path.exists(G + f'layers/{pk}.png') else IM[k]
def smear(im, x0, y0, x1, y1):
    """a far neon sign the image model filled with glyph-like marks: smear it down its length so it reads as a plain strip of light."""
    out = im.copy(); pad = 24; ya, yb = max(0, y0 - pad), min(im.shape[0], y1 + pad)
    b = cv2.GaussianBlur(np.ascontiguousarray(im[ya:yb, x0:x1]), (0, 0), sigmaX=1.2, sigmaY=14)
    m = np.zeros((yb - ya, x1 - x0), np.float32); m[y0 - ya:y1 - ya, 3:-3] = 1; m = cv2.GaussianBlur(m, (0, 0), 3)[..., None]
    out[ya:yb, x0:x1] = im[ya:yb, x0:x1] * (1 - m) + b * m
    return out
SMEAR = dict(est=(1114, 122, 1162, 212), obucket=(1034, 0, 1062, 136))
for _k, _b in SMEAR.items():
    if _k in IM:
        IM[_k] = smear(IM[_k], *_b)
        if _k + '_o' in IM: IM[_k + '_o'] = smear(IM[_k + '_o'], *_b)
def scab_on(im, x, y0, fixed=False):
    """the open-mouth patches lose the scab on his lower lip: put it back where the opening meets the lower lip (column x, searched downward from y0)."""
    lum = im[..., :3].mean(2); y = y0
    while not fixed and y < y0 + 40 and lum[y, x] > 0.42: y += 1          # down to the dark opening
    while not fixed and y < y0 + 60 and lum[y, x] <= 0.42: y += 1         # ...and out of it: the lower-lip edge
    m = np.zeros(im.shape[:2], np.float32); cv2.ellipse(m, (x, y + 2), (3, 5), 12, 0, 360, 1.0, -1, cv2.LINE_AA); m = cv2.GaussianBlur(m, (0, 0), 0.7)[..., None]
    return im * (1 - m * 0.9) + np.float32([0.42, 0.08, 0.07]) * m * 0.9
SCAB = dict(lph=(822, 346), lpuz=(791, 438), lcup=(811, 374, True))       # lcup: measured (the search lands on his teeth there)
for _k, _sc in SCAB.items():
    if _k in IM and os.path.exists(G + f'layers/{OPEN[_k]}.png'): IM[_k + '_o'] = scab_on(IM[_k + '_o'], *_sc)
def flush(im, cx, cy, rx, ry, amt):
    """the drink has gone to his face: a soft red tint on SKIN pixels only, inside a feathered ellipse (source px)."""
    h, w = im.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    e = np.clip(1.25 - ((xx - cx) / rx) ** 2 - ((yy - cy) / ry) ** 2, 0, 1); e = cv2.GaussianBlur(np.minimum(e * 2, 1), (0, 0), 9)
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    skin = ((r > g) & (g > b) & (r - b > 0.16) & (r > 0.45) & (g > 0.3)).astype(np.float32); skin = cv2.GaussianBlur(skin, (0, 0), 2)
    m = (e * skin * amt)[..., None]
    return im * (1 - m) + (im * np.float32([1.06, 0.72, 0.7])) * m
FLUSH = dict(lcup=(790, 300, 125, 165, 0.75))
for _k, _f in FLUSH.items():
    if _k in IM:
        IM[_k + 'r'] = flush(IM[_k], *_f); IM[_k + 'r_o'] = flush(IM[_k + '_o'], *_f)
def cam(name, t, key, lid=None, sh=(0, 0), ease=True, img=None, cn=None, rot=0.0):
    a, b = C[cn or name]
    u = U(name, t) if ease else (t - shot_start(name)) / (shot_end(name) - shot_start(name))
    src = img if img is not None else (talk(key, lid, t) if lid else IM[key])
    return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), rot=rot, sh=sh)
def mv(src, a, b, u, sh=(0, 0)):
    return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), sh=sh)
def lids(key, t, *ids):
    for lid in ids:
        if flap(lid, t): return IM[key + '_o']
    return IM[key]
def hold(img, card, t, t0, t1, xy):
    """a card that pops in at t0 and is simply gone at t1 (cards may carry across a cut)."""
    return card_in(img, card, t, t0, xy) if t0 <= t < t1 else img
def cxy(card):
    ys, xs = np.where(card[..., 3] > 0.5); return ((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2)
XY = {k: cxy(v) for k, v in dict(day=CARD_DAY, rent=CARD_RENT, jiu=CARD_JIU, gan=CARD_GAN, xin=CARD_XIN, tu=CARD_TU, cnt=COUNTER4).items()}

# ------------------------------------------------------------------ shots
def S_est(t, t0):
    img, M = cam('est', t, 'est')
    if DAY0 <= t < DAY1: img = comp(img, CARD_DAY, smooth((t - DAY0) / 0.3) * (1 - smooth((t - (DAY1 - 0.3)) / 0.3)))
    return vig(img, 0.25)
def S_olook(t, t0):
    img, M = cam('olook', t, 'olook'); return vig(img, 0.25)
def S_egg(t, t0):
    # one drawing: the phone lying face-down by the vinegar bottle, then the camera slides to his hand and the egg
    u = smooth(clamp01((t - t0 - 0.75) / 0.6)); a, b, c = C['eggp'][0], C['egg'][0], C['egg'][1]
    v = ease_io(clamp01((t - t0 - 1.35) / max(0.1, shot_end('egg') - t0 - 1.35)))
    on = BUZZ <= t < BUZZ + 0.42
    img, M = mv(IM['egg'], [lerp(a[i], b[i], u) for i in range(3)], c, v if u >= 1 else 0, sh=(math.sin(twos(t) * 60) * 3, 0) if on else (0, 0))
    if EGGP <= t < EGGP + 0.4: img = emph_marks(img, *pt(M, *EGG_PT), 60, t, 0.9, col=(1, 1, 1))
    return vig(img, 0.25)
PH_X, PH_TOP, PH_W = 960, 30, 600
PH_TOP2, PH_W2 = 20, 500          # her phone (stats, drafts): smaller, so the whole screen sits above the caption band
def S_msg(t, t0):
    tt_ = t - t0
    k1 = back_out(clamp01((t - BUB1) / 0.22), 1.6) if t >= BUB1 else 0; k2 = back_out(clamp01((t - BUB2) / 0.22), 1.6) if t >= BUB2 else 0
    on = (t - t0 < 0.42) or (BUB2 - 0.15 <= t < BUB2 + 0.25)
    z = 1 + 0.012 * clamp01(tt_ / 4) + 0.035 * smooth((t - BUB2) / 0.5); dy = -22 * smooth((t - BUB2) / 0.5)          # the P.S. arrives: a small push and tilt down to it
    img = phone_over(_pbg(PH_BG, *PBG_AT), ph_rent(min(1, k1), min(1, k2)), PH_X + (math.sin(twos(t) * 60) * 4 if on else 0), PH_TOP + dy + (1 - back_out(clamp01(tt_ / 0.25), 1.2)) * 500, PH_W * z, 2.0)
    return band_dark(img)
def S_lph(t, t0):
    img, M = cam('lph', t, 'lph', lid='03')
    return hold(img, CARD_RENT, t, CARDR, CARDR_END, XY['rent'])
def S_nap(t, t0):
    if t < STRIKE: src = NAP_D
    elif t < NINE:
        k = clamp01((t - STRIKE) / 0.22); src = NAP_D.copy(); x_ = int(COLX - 30 + 210 * k); src[:, :x_] = NAP_E[:, :x_]
    else:
        k = clamp01((t - NINE) / 0.5); src = NAP_E.copy(); x_ = int(580 + 240 * k); src[:, :x_] = NAP_F[:, :x_]
    img, M = cam('nap', t, None, img=src)
    if t < SPIN: cnt = MONEY[16]
    elif t < SPIN + 0.6: cnt = MONEY[max(10, 16 - int((t - SPIN) / 0.6 * 7))]
    else: cnt = MONEY9
    k = back_out(clamp01((t - SPIN - 0.6) / 0.2)) if t >= SPIN + 0.6 else 1.0
    return comp(img, cnt, smooth((t - t0 - 0.15) / 0.25), scale=0.9 + 0.1 * k if t >= SPIN + 0.6 else 1.0, cx=CX + 260, cy=CY + 60)
def S_arm(t, t0):
    img, M = cam('arm', t, 'sarm', sh=shake(t, L['05'], 8, 0.3, 3)); return img
def S_puz(t, t0):
    img, M = cam('puz', t, 'lpuz', lid='06')
    if t >= L['06'] + wt('06', '他') - 0.5: img = qmark(img, *pt(M, *QM_PT), 70 * M[0, 0], clamp01((t - (L['06'] + wt('06', '他') - 0.5)) / 0.15))
    return img
def S_s7(t, t0):
    img, M = cam('s7', t, 'stalk', lid='07'); return img
def S_bot(t, t0):
    img, M = cam('bot', t, 'bottle', sh=shake(t, t0 + 0.05, 7, 0.25, 2))
    return hold(img, CARD_JIU, t, CARDJ, CARDJ_END, XY['jiu'])
def S_l8(t, t0):
    img, M = cam('l8', t, 'lcup', lid='08'); return img
def S_pour(t, t0):
    img, M = cam('pour', t, 'pour')
    if CNT4 <= t < CNT4_END:
        img = card_in(img, COUNTER4, t, CNT4, XY['cnt'])
        if t - CNT4 < 0.35: img = flash(img, 0.18 * (1 - (t - CNT4) / 0.35), (1, 0.85, 0.4))
    return img
def S_clink(t, t0):
    img, M = cam('clink', t, 'clink', sh=shake(t, CLINKT, 10, 0.3, 6))
    if CLINKT <= t < CLINKT + 0.3:
        m = np.zeros((H, W), np.float32); star(m, *pt(M, *CLINK_PT), 90 * math.sin(math.pi * (t - CLINKT) / 0.3) + 10, 0.4); img = over(img, np.ones(3, np.float32), m)
    return hold(img, CARD_GAN, t, CARDG, CARDG_END, XY['gan'])
def S_red(t, t0):
    img, M = cam('red', t, 'lred', sh=shake(t, t0, 12, 0.4, 8))
    x, y = pt(M, *STEAM_PT)
    for i, dx in enumerate((-70, 0, 70)): img = steam(img, t, x + dx * M[0, 0], y, 70, 210, 0.5, seed=i + 1)
    return hold(img, CARD_GAN, t, CARDG, CARDG_END, XY['gan'])
def S_l11(t, t0):
    img, M = cam('l11', t, 'lcupr', lid='11'); return img
def S_s12(t, t0):
    img, M = cam('s12', t, 'stalk', lid='12'); return img
def S_flip(t, t0):
    # insert, code: her phone, face-down all night, is turned over (a rigid squash-flip of the handset), and the week's number counts down
    tt_ = t - t0; u = clamp01((tt_ - 0.25) / 0.36); bg = _pbg('stalk', *PBG_S)
    if u < 0.5: im, sx = PH_BACK, 1 - 2 * u
    else: im, sx = ph_stats(ease_out(clamp01((tt_ - 0.7) / 0.9))), 2 * u - 1
    img = phone_over(bg, im, PH_X2, PH_TOP2 + (1 - back_out(clamp01(tt_ / 0.22), 1.2)) * 400, PH_W2 * (1 + 0.012 * clamp01(tt_ / 3)), -2.0, sx)
    return band_dark(img)
def S_l13(t, t0):
    img, M = cam('l13', t, 'lcupr', lid='13'); return img
def S_dr(t, t0):
    tt_ = t - t0
    img = phone_over(_pbg('stalk', *PBG_S), PH_DRAFT, PH_X2, PH_TOP2 - 6 * clamp01(tt_ / 4), PH_W2 * (1.012 + 0.015 * clamp01(tt_ / 4)), -2.0)
    return band_dark(img)
def S_s15(t, t0):
    img, M = cam('s15', t, 'stalk', lid='15'); return img
def S_drink(t, t0):
    # one drawing: the phone, face-down again by the vinegar bottle; the camera rises to her, drinking
    u = smooth(clamp01((t - t0 - 0.9) / 0.9)); a, b, c = C['drinkp'][0], C['drink'][0], C['drink'][1]
    v = ease_io(clamp01((t - t0 - 1.8) / max(0.1, shot_end('drink') - t0 - 1.8)))
    img, M = mv(IM['sdrink'], [lerp(a[i], b[i], u) for i in range(3)], c, v if u >= 1 else 0)
    return hold(img, CARD_XIN, t, CARDX, CARDX_END, XY['xin'])
def S_sick(t, t0):
    sway = 1.6 * math.sin((t - t0) * 2.1)
    img, M = cam('sick', t, 'lsick', rot=sway, sh=(sway * 14, 0))
    img = gloom_lines(img, t, t0 + 0.2, seed=21, col=(0.1, 0.22, 0.12), a=0.4, avoid=GLOOM_AVOID)
    return vig(img, 0.3, (0.05, 0.12, 0.06))
def S_coat(t, t0):
    img, M = cam('coat', t, 'scoat', sh=shake(t, t0, 14, 0.35, 4))
    if t - t0 < 0.5: m_, c_ = focus_lines(t, alpha=0.3, seed=9, inner=(0.92, 0.88), col=(1, 1, 1)); img = over(img, c_, m_)
    return img
def S_slurp(t, t0):
    u = smooth(clamp01((t - t0) / 0.22)); a, b, c = C['coat'][1], C['slurp'][0], C['slurp'][1]          # not a cut: the camera whips across to the next table
    img, M = mv(IM['scoat'], [lerp(a[i], b[i], u) for i in range(3)], c, U('slurp', t) if u >= 1 else 0)
    if u >= 1: img = sweat_drop(img, *pt(M, *SLURP_PT), 26 * M[0, 0], 1.0)
    return img
def S_ob(t, t0):
    img, M = cam('ob', t, 'obucket', lid='18')
    return hold(img, CARD_TU, t, CARDT, CARDT_END, XY['tu'])
def _heave(t):
    for k, th in enumerate(RETCHES):
        if 0 <= t - th < 0.5: return shake(t, th, 9, 0.5, 11 + k)
    return (0, 0)
def S_bw(t, t0):
    img, M = cam('bw', t, 'bwide', sh=_heave(t))
    for th in RETCHES:
        if 0 <= t - th < 0.45: img = emph_marks(img, *pt(M, *BUCKET_PT), 60 * M[0, 0], t, 0.9, col=(1, 1, 1))
    return hold(img, CARD_TU, t, CARDT, CARDT_END, XY['tu'])
def S_sr19(t, t0):
    img, M = cam('sr19', t, 'sclose'); return img
def S_bw2(t, t0):
    img, M = cam('bw2', t, 'bwide')
    if flap('20', t): img = emph_marks(img, *pt(M, *BUCKET_PT), 46 * M[0, 0], t, 0.8, col=(1, 1, 1))       # the voice comes out of the bucket
    return img
def S_s21(t, t0):
    img, M = cam('s21', t, 'sclose', lid='21'); return img
BLACK = np.zeros((H, W, 3), np.float32)
RETCHES = (RETCH, RETCH + 1.05)
QM_PT = (1000, 200); PBG_AT = (768, 512, 1.15, 0.42); PBG_S = (768, 512, 1.15, 0.36); PH_X2 = 960; GLOOM_AVOID = (620, 1340)
if os.path.exists(_cp): exec(open(_cp).read())

FN = {'est': S_est, 'olook': S_olook, 'egg': S_egg, 'msg': S_msg, 'lph': S_lph, 'nap': S_nap, 'arm': S_arm, 'puz': S_puz, 's7': S_s7, 'bot': S_bot, 'l8': S_l8,
      'pour': S_pour, 'clink': S_clink, 'red': S_red, 'l11': S_l11, 's12': S_s12, 'flip': S_flip, 'l13': S_l13, 'dr': S_dr, 's15': S_s15, 'drink': S_drink,
      'sick': S_sick, 'coat': S_coat, 'slurp': S_slurp, 'ob': S_ob, 'bw': S_bw, 'sr19': S_sr19, 'bw2': S_bw2, 's21': S_s21, 'black': lambda t, t0: BLACK}

def frame(t):
    name, t0 = shot_at(t)
    img = FN[name](t, t0)
    if name == 'black': return np.clip(img, 0, 1)
    return finish(img) * smooth(min(1.0, t / 0.4 + 0.25))       # short lift at the very start; HARD cut to black at BLACK0 (script: "Hard cut.")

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
