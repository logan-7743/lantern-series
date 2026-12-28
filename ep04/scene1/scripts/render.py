# Ep04 scene 1 renderer ("打针", the hospital: script rows 1-19 + title slam).  Copied from ep03/scene5/scripts/render.py, same pipeline:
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

KEYS = ['room_wide', 'doc_chin', 'logan_two', 'tape', 'doc_pen', 'logan_finger', 'doc_write', 'tray', 'logan_wall', 'doc_syringe', 'siyu_chair',
        'pillow_yelp', 'doc_gloves', 'pillow_thumb', 'over_shoulder', 'cashier', 'siyu_helmet']
IM = {k: rd(G + k + '.png') for k in KEYS if os.path.exists(G + k + '.png')}
for k in KEYS: IM.setdefault(k, np.full((1024, 1536, 3), 0.3, np.float32))
# base drawing -> patch.  logan_wall is drawn with the mouth OPEN (shouting): its patch is the closed mouth, so base and patch swap roles there.
OPEN = {'logan_two': 'two_open', 'logan_finger': 'fing_open', 'doc_write': 'docw_open', 'doc_syringe': 'syr_open', 'siyu_chair': 'siyu_open', 'doc_chin': 'chin_open', 'over_shoulder': 'ots_open'}
for k, pk in OPEN.items():
    IM[k + '_o'] = patch_on(IM[k], pk) if os.path.exists(G + f'layers/{pk}.png') else IM[k]
IM['logan_wall_o'] = IM['logan_wall']
if os.path.exists(G + 'layers/wall_closed.png'): IM['logan_wall'] = patch_on(IM['logan_wall'], 'wall_closed')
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
# ------------------------------------------------------------------ phones drawn in code (the whole handset, not a drawing): call screens and the message
UW, UH = 704, 1446
def _ui(draw_fn, bg):
    im = Image.new('RGB', (UW, UH), bg); draw_fn(im, ImageDraw.Draw(im)); return im
def _handset(s, col, rot):
    im = Image.new('RGBA', (s * 2, s * 2), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.arc([s * 0.45, s * 0.7, s * 1.55, s * 1.9], 200, 340, fill=col, width=int(s * 0.2))
    dd.rounded_rectangle([s * 0.36, s * 0.86, s * 0.74, s * 1.2], 8, fill=col); dd.rounded_rectangle([s * 1.26, s * 0.86, s * 1.64, s * 1.2], 8, fill=col)
    return im.rotate(rot, resample=Image.BICUBIC)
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


# ================================================================== ep04 scene 1: cards, counter, code inserts, shots
def mid_dot(d, x, y, r, col): d.ellipse([x - r, y - r, x + r, y + r], fill=col)
def times_x(d, x, y, s, col, w=5):
    d.line([(x - s, y - s), (x + s, y + s)], fill=col, width=w); d.line([(x + s, y - s), (x - s, y + s)], fill=col, width=w)
def day_card(a_, b_, en):
    """day card, top left: 星期五 (dot) 深夜.  The middle dot is a drawn shape."""
    def dr(im, d):
        f = font('heavy', 84); wa, wb = d.textlength(a_, font=f), d.textlength(b_, font=f); x, y = 60, 54; w = wa + wb + 150; h = 190
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(22, 26, 40, 236), outline=(230, 180, 70, 255), width=5)
        d.text((x + 40, y + 68), a_, font=f, fill=(255, 250, 240, 255), anchor='lm')
        mid_dot(d, x + 40 + wa + 35, y + 70, 9, (255, 205, 90, 255))
        d.text((x + 40 + wa + 70, y + 68), b_, font=f, fill=(255, 250, 240, 255), anchor='lm')
        d.text((x + 42, y + 150), en, font=font('song', 36), fill=(215, 215, 230, 255), anchor='lm')
    return rgba_layer(dr)
CARD_DAY = day_card('星期五', '深夜', 'Friday, late at night')
def rude_card(x, y, w, han, py, l1, l2):
    h = 250
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 34, y + 96), han, font=font('heavy', 112), fill=(220, 160, 30, 255), anchor='lm')
        tx = x + 34 + d.textlength(han, font=font('heavy', 112)) + 28
        d.text((tx, y + 62), py, font=font('song', 50), fill=DARK, anchor='lm')
        d.text((tx, y + 124), l1, font=font('song', 34), fill=MID, anchor='lm')
        d.text((x + 36, y + 200), l2, font=font('song', 34), fill=(200, 70, 60, 255), anchor='lm')
    return rgba_layer(dr)
CARD_YB = rude_card(40, 40, 700, '有病', 'yǒu bìng', 'to be ill', 'slang: "you\'re nuts"  (rude)')
CARD_DZ = pair_card(1120, 36, 760, '打针', 'dǎ zhēn', 'to get an injection', '打屁股', 'dǎ pìgu', 'to spank', gsz=104, bsz=84)
CARD_GX = two_card(40, 36, 760, '关心', 'guānxīn', 'to care about', '看热闹', 'kàn rènao', 'to enjoy watching the trouble')
CARD_SB = word_card(40, 40, 900, '说了不算', 'shuō le bú suàn', "doesn't have the final say", hsz=96, h=190)
CARDY_XY, CARDD_XY, CARDGX_XY, CARDS_XY = (390, 165), (1500, 206), (420, 200), (490, 135)

# ------------------------------------------------------------------ the corner counter (the Ep 1-3 style): 假装听懂 3 -> 4, and 真的听懂: 1 under it
CX, CY, CW = 50, 26, 530
def mk_counter(n):
    def dr(im, d):
        x, y, w, h = CX, CY, CW, 246
        d.rounded_rectangle([x + 5, y + 7, x + w + 5, y + h + 7], 22, fill=(10, 5, 5, 120))
        d.rounded_rectangle([x, y, x + w, y + h], 22, fill=(40, 30, 60, 235), outline=(255, 205, 90, 255), width=4)
        for k, (lab, en, num, col) in enumerate((('假装听懂', 'pretended to understand', n, (255, 205, 90, 255)), ('真的听懂', 'really understood', '1', (120, 230, 150, 255)))):
            yy = y + 126 * k
            f = font('hira', 52); d.text((x + 30, yy + 18), lab, font=f, fill=(255, 245, 230, 255))
            cx_ = x + 30 + d.textlength(lab, font=f) + 22
            mid_dot(d, cx_, yy + 36, 6, (255, 245, 230, 255)); mid_dot(d, cx_, yy + 62, 6, (255, 245, 230, 255))          # the colon, drawn as two dots
            if num: d.text((x + 400, yy + 6), num, font=font('heavy', 88), fill=col)
            d.text((x + 30, yy + 80), en, font=font('song', 26), fill=(220, 210, 235, 255))
        d.line([(x + 24, y + 124), (x + w - 24, y + 124)], fill=(120, 105, 150, 255), width=2)
    return rgba_layer(dr)
def mk_num(n):
    def dr(im, d): d.text((CX + 400, CY + 6), n, font=font('heavy', 88), fill=(255, 205, 90, 255))
    return rgba_layer(dr)
CNT_BOX, NUM3, NUM4 = mk_counter(''), mk_num('3'), mk_num('4')
def counter(img, t):
    if t < COUNT: return img
    k = back_out(clamp01((t - COUNT) / 0.22))
    img = comp(img, CNT_BOX, min(1, k * 1.5), scale=0.9 + 0.1 * k, cx=CX + CW / 2, cy=CY + 123)
    if t < TICK: return comp(img, NUM3, min(1, k * 1.5), scale=0.9 + 0.1 * k, cx=CX + CW / 2, cy=CY + 123)
    k2 = back_out(clamp01((t - TICK) / 0.25), 3.0)
    img = comp(img, NUM4, 1.0, scale=0.6 + 0.4 * k2, cx=CX + 425, cy=CY + 58)
    return sparkle_glint(img, CX + 480, CY + 30, t, TICK + 0.05, 60)

# ------------------------------------------------------------------ code inserts: the form, the comments, the payment
def mk_form():
    """the registration form 丝雨 filled in: a sheet of paper on a clipboard, tilted a little.  Printed labels in grey, her handwriting in blue."""
    Wp, Hp = 1240, 760
    im = Image.new('RGBA', (Wp + 80, Hp + 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 30, Wp + 79, Hp + 119], 26, fill=(150, 112, 78, 255), outline=(96, 68, 44, 255), width=5)                     # clipboard
    d.rectangle([40, 70, Wp + 40, Hp + 100], fill=(252, 251, 246, 255), outline=(205, 200, 190, 255), width=2)                          # paper
    d.rounded_rectangle([Wp / 2 - 110, 0, Wp / 2 + 190, 82], 14, fill=(176, 180, 188, 255), outline=(84, 88, 98, 255), width=4)           # clip
    d.rounded_rectangle([Wp / 2 - 60, 14, Wp / 2 + 140, 46], 10, fill=(120, 124, 134, 255))
    grey, ink = (120, 122, 130, 255), (28, 52, 150, 255)
    d.text((Wp / 2 + 40, 150), '急诊登记表', font=font('hei', 54), fill=(60, 62, 70, 255), anchor='mm')
    d.line([(90, 196), (Wp - 10, 196)], fill=(60, 62, 70, 255), width=3)
    y1, y2 = 330, 560
    for yy, lab in ((y1, '职业'), (y2, '受伤原因')):
        d.text((100, yy), lab, font=font('hei', 60), fill=grey, anchor='lm'); lw = d.textlength(lab, font=font('hei', 60))
        mid_dot(d, 100 + lw + 18, yy - 12, 5, grey); mid_dot(d, 100 + lw + 18, yy + 14, 5, grey)
        d.line([(100 + lw + 44, yy + 50), (Wp - 20, yy + 50)], fill=(170, 172, 180, 255), width=2)
    d.text((300, y1 - 6), 'CEO', font=font('kai', 104), fill=ink, anchor='lm')
    fk = font('kai', 92); x = 420
    for word, n in (('钢管', '1'), ('耳光', '2')):
        d.text((x, y2 - 6), word, font=fk, fill=ink, anchor='lm'); x += d.textlength(word, font=fk) + 34
        times_x(d, x, y2, 17, ink, 7); x += 34
        d.text((x, y2 - 6), n, font=fk, fill=ink, anchor='lm'); x += d.textlength(n, font=fk) + 22
        if word == '钢管': d.text((x, y2 - 6), '，', font=fk, fill=ink, anchor='lm'); x += 70
    return np.array(im).astype(np.float32) / 255
FORM = mk_form()
def S_form(t, t0):
    tt = t - t0; k = back_out(clamp01(tt / 0.25), 1.3)
    bg = _pbg('logan_two', 768, 480, 1.25, 0.5)
    rgb, a = FORM[..., :3], FORM[..., 3]
    sc = 1.0 + 0.02 * clamp01(tt / 3.0)
    img = bg * (1 - cv2.GaussianBlur(paste(np.zeros_like(bg), np.ones_like(rgb), a, 974, 456 + (1 - k) * 600 + 16, sc, -3.0)[..., 0], (0, 0), 14)[..., None] * 0.6)
    img = paste(img, rgb, a, 960, 440 + (1 - k) * 600, sc, -3.0)
    # she taps the last box with her pen: a small gold underline grows under 耳光 x2 (code)
    return img
CM_TXT = ['今天怎么没更新？', '老外呢？', '老外死了吗？', '死了记得发视频。']
def ui_comments(t):
    """丝雨's phone: a plain comment list under her (unposted) page.  Made-up layout, no real app's look.  Avatars are flat colour discs, names are grey bars."""
    def dr(im, d):
        d.rectangle([0, 0, UW, 150], fill=(250, 250, 252)); d.line([(0, 150), (UW, 150)], fill=(222, 222, 228), width=2)
        d.line([(52, 60), (30, 84), (52, 108)], fill=(60, 60, 70), width=6, joint='curve')
        d.text((UW / 2, 84), '评论', font=font('heavy', 56), fill=(30, 30, 36), anchor='mm')
        cols = ((240, 150, 150), (150, 190, 240), (240, 205, 130), (170, 215, 170))
        for i, s_ in enumerate(CM_TXT):
            if t < CMT[i]: break
            k = back_out(clamp01((t - CMT[i]) / 0.2), 1.6); y = 172 + i * 122 + int((1 - k) * 26)
            d.ellipse([34, y, 114, y + 80], fill=cols[i])
            d.rounded_rectangle([136, y + 4, 136 + 150 + 30 * (i % 2), y + 26], 8, fill=(200, 202, 212))
            d.text((136, y + 74), s_, font=font('hei', 52), fill=(24, 24, 30), anchor='ls' if False else 'lm')
            d.line([(136, y + 110), (UW - 30, y + 110)], fill=(232, 232, 238), width=2)
        if t >= DRAFT:
            k = back_out(clamp01((t - DRAFT) / 0.25), 1.4); y = 668 + int((1 - k) * 40)
            d.rounded_rectangle([30, y, UW - 30, y + 170], 22, fill=(36, 38, 48), outline=(255, 205, 90), width=4)
            for j in range(2):
                x0 = 54 + j * 104; d.rounded_rectangle([x0, y + 26, x0 + 88, y + 150], 10, fill=(84, 88, 104))
                d.polygon([(x0 + 32, y + 66), (x0 + 32, y + 110), (x0 + 64, y + 88)], fill=(200, 204, 216))
            f = font('hei', 44); x = 280
            d.text((x, y + 56), '草稿箱', font=f, fill=(255, 255, 255), anchor='lm'); x += d.textlength('草稿箱', font=f) + 20
            mid_dot(d, x, y + 58, 5, (255, 255, 255)); x += 20
            d.text((x, y + 56), '2个视频', font=f, fill=(255, 255, 255), anchor='lm')
            d.rounded_rectangle([280, y + 96, 280 + 170, y + 152], 14, fill=(215, 70, 60))
            d.text((365, y + 123), '未发布', font=font('heavy', 40), fill=(255, 255, 255), anchor='mm')
    return _ui(dr, (255, 255, 255))
def ui_pay(t):
    """her phone at the cashier: the Ep 3 message from 雷总 still showing as a banner at the top, and the payment result."""
    def dr(im, d):
        for y in range(0, UH, 4): d.rectangle([0, y, UW, y + 4], fill=(244 - y // 120, 246 - y // 120, 250 - y // 160))
        d.rounded_rectangle([24, 40, UW - 24, 216], 28, fill=(255, 255, 255), outline=(214, 216, 226), width=3)
        d.rounded_rectangle([46, 76, 150, 180], 18, fill=(150, 60, 50)); d.text((98, 128), '雷', font=font('heavy', 64), fill=(255, 240, 225), anchor='mm')
        f = font('heavy', 46); d.text((176, 96), '雷总', font=f, fill=(30, 30, 36), anchor='lm'); lw = d.textlength('雷总', font=f)
        mid_dot(d, 176 + lw + 16, 86, 5, (30, 30, 36)); mid_dot(d, 176 + lw + 16, 108, 5, (30, 30, 36))
        d.text((176, 162), '合同先暂停。', font=font('hei', 50), fill=(60, 62, 72), anchor='lm')
        if t >= PAID:
            k = back_out(clamp01((t - PAID) / 0.25), 1.8); cy = 430
            r = int(110 * k)
            d.ellipse([UW / 2 - r, cy - r, UW / 2 + r, cy + r], fill=(60, 180, 110))
            if k > 0.6: d.line([(UW / 2 - 52, cy + 4), (UW / 2 - 14, cy + 44), (UW / 2 + 58, cy - 40)], fill=(255, 255, 255), width=20, joint='curve')
            d.text((UW / 2, 630), '支付成功', font=font('heavy', 84), fill=(30, 32, 40), anchor='mm')
            d.text((UW / 2, 790), '¥680', font=font('hira', 150), fill=(30, 32, 40), anchor='mm')
            d.text((UW / 2, 900), '新海市医院', font=font('hei', 40), fill=(130, 134, 146), anchor='mm')
    return _ui(dr, (244, 246, 250))

def impact_star(img, x, y, s, t, t0):
    """a jagged manga impact burst (white, dark outline, a yellow core), redrawn on twos."""
    u = t - t0
    if u < 0 or u > 1.2: return img
    k = back_out(clamp01(u / 0.1), 2.5) * (1 - 0.15 * clamp01((u - 0.5) / 0.7)); r = np.random.default_rng(3 + fr(twos(t)) // 3)
    pts = []
    for i in range(22):
        a = 2 * math.pi * i / 22; rr = s * k * (1.0 if i % 2 == 0 else 0.48) * r.uniform(0.85, 1.12)
        pts.append([x + math.cos(a) * rr, y + math.sin(a) * rr])
    m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [np.array(pts, np.int32)], 1.0, cv2.LINE_AA)
    o = cv2.dilate(m, np.ones((13, 13), np.uint8))
    core = np.zeros((H, W), np.float32); cv2.fillPoly(core, [np.array([[x + (px - x) * 0.55, y + (py - y) * 0.55] for px, py in pts], np.int32)], 1.0, cv2.LINE_AA)
    img = over(img, np.array([0.12, 0.08, 0.1], np.float32), o)
    img = over(img, np.ones(3, np.float32), m)
    return over(img, np.array([1.0, 0.86, 0.3], np.float32), core)

# ------------------------------------------------------------------ camera table (source px: centre x, centre y, zoom); measured values are overridden in cams.py
C = dict(
    wide=((768, 512, 1.0), (768, 520, 1.07)), chin=((720, 470, 1.08), (800, 460, 1.14)),
    two_a=((768, 380, 1.6), (768, 372, 1.68)), two_b=((820, 470, 1.05), (830, 465, 1.09)),
    tape=((768, 512, 1.0), (768, 520, 1.08)), pen=((768, 500, 1.02), (760, 500, 1.08)), fing=((768, 480, 1.02), (790, 470, 1.1)),
    docw=((768, 440, 1.1), (768, 420, 1.18)), defl=((700, 380, 1.55), (700, 376, 1.6)), docw2=((768, 420, 1.18), (768, 410, 1.24)),
    tray=((768, 512, 1.0), (740, 500, 1.1)), wall_a=((768, 512, 1.0), (768, 505, 1.04)), wall_b=((768, 360, 1.5), (768, 350, 1.58)),
    syr=((768, 470, 1.04), (790, 450, 1.12)), siyu=((768, 440, 1.1), (768, 420, 1.18)), yelp=((768, 512, 1.04), (768, 512, 1.1)),
    glov=((768, 512, 1.0), (800, 500, 1.08)), blank=((560, 520, 1.5), (560, 515, 1.6)), thumb=((768, 512, 1.0), (775, 512, 1.04)),
    ots=((768, 500, 1.0), (790, 480, 1.08)), s17_a=((768, 360, 1.45), (768, 356, 1.5)), s17_b=((768, 600, 1.3), (768, 606, 1.34)),
    cash=((768, 512, 1.0), (790, 500, 1.08)), helm=((768, 470, 1.04), (768, 450, 1.12)))
SPARK_PT = (1150, 300); TAP_PT = (500, 520); SWEAT_PT = (880, 300); STAR_PT = (1250, 330); BUZZ_PT = (800, 600); TEAR_PT = (700, 420)
_cp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cams.py')
if os.path.exists(_cp): exec(open(_cp).read())
def cam(name, t, key, lid=None, sh=(0, 0), ease=True, img=None, cn=None):
    a, b = C[cn or name]
    u = U(name, t) if ease else (t - shot_start(name)) / (shot_end(name) - shot_start(name))
    src = img if img is not None else (talk(key, lid, t) if lid else IM[key])
    return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), sh=sh)
def mv(src, a, b, u, sh=(0, 0)):
    return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), sh=sh)
def seg(src, t, a0, a1, b0, b1, t_sw, dur_sw, t0, t1, sh=(0, 0)):
    """one held drawing, two framings: drift a0->a1 until t_sw, a fast camera move (dur_sw) to b0, then drift b0->b1 until t1.  A camera move, not a cut."""
    if t < t_sw:
        return mv(src, a0, a1, ease_io((t - t0) / max(0.05, t_sw - t0)), sh)
    u = smooth((t - t_sw) / dur_sw)
    if u < 1: return mv(src, a1, b0, u, sh)
    return mv(src, b0, b1, ease_io((t - t_sw - dur_sw) / max(0.05, t1 - t_sw - dur_sw)), sh)
_PBG = {}
def _pbg(key, cx=768, cy=512, z=1.15, dark=0.42):
    k_ = (key, cx, cy, z, dark)
    if k_ not in _PBG: _PBG[k_] = view(cv2.GaussianBlur(IM[key], (0, 0), 16) * dark, cx, cy, z)[0]
    return _PBG[k_]

# ------------------------------------------------------------------ shots
def S_wide(t, t0):
    img, M = cam('wide', t, 'room_wide')
    return card_in(img, CARD_DAY, t, CARDF, (400, 150)) if t < CHIN0 - 0.25 else img
def S_chin(t, t0):
    img, M = cam('chin', t, 'doc_chin', lid='02'); return img
def S_two(t, t0):
    img, M = seg(talk('logan_two', '03', t), t, C['two_a'][0], C['two_a'][1], C['two_b'][0], C['two_b'][1], PULL, 0.16, t0, shot_end('two'))
    if SPARK <= t: img = sparkle_glint(img, *pt(M, *SPARK_PT), t, SPARK, 46)
    return img
def S_tape(t, t0):
    img, M = cam('tape', t, 'tape', sh=shake(t, t0 + 1.2, 6, 0.25, 3)); return img
def S_pen(t, t0):
    img, M = cam('pen', t, 'doc_pen', sh=shake(t, TAP, 14, 0.35, 5))
    if TAP <= t < TAP + 0.5: img = emph_marks(img, *pt(M, *TAP_PT), 70, t, 1.0, col=(1, 1, 1))
    return img
def S_fing(t, t0):
    img, M = cam('fing', t, 'logan_finger', lid='06'); return img
def _cardy(img, t): return card_in(img, CARD_YB, t, CARDY, CARDY_XY) if t < CARDY_END else img
def S_docw(t, t0):
    img, M = cam('docw', t, 'doc_write', lid='07'); return _cardy(img, t)
def S_defl(t, t0):
    img, M = cam('defl', t, 'logan_finger')
    return _cardy(sweat_drop(img, *pt(M, *SWEAT_PT), 34 * M[0, 0], 1.0), t)
def S_docw2(t, t0):
    img, M = cam('docw2', t, 'doc_write', lid='08'); return _cardy(img, t)
def S_tray(t, t0):
    img, M = cam('tray', t, 'tray'); return img
def S_wall(t, t0):
    a, b = (C['wall_a'], C['wall_b'])
    src = talk('logan_wall', '09', t)
    if t < PUNCH: img, M = mv(src, a[0], a[1], ease_io((t - t0) / (PUNCH - t0)), sh=shake(t, t0, 20, 0.4, 4))
    else: img, M = mv(src, b[0], b[1], ease_io((t - PUNCH) / (shot_end('wall') - PUNCH)), sh=shake(t, PUNCH, 14, 0.5, 6))      # a hard punch-in on 丝雨！ (emphasis)
    if t - t0 < 0.5 or 0 <= t - PUNCH < 0.9:
        m_, c_ = focus_lines(t, alpha=0.4, seed=9, inner=(0.86, 0.8), col=(1, 1, 1)); img = over(img, c_, m_)
    return img
def S_syr(t, t0):
    img, M = cam('syr', t, 'doc_syringe', lid='10')
    return card_in(img, CARD_DZ, t, CARDD, CARDD_XY)
def S_siyu(t, t0):
    img, M = cam('siyu', t, 'siyu_chair', lid='11'); return img
def S_yelp(t, t0):
    f = fr(t) - fr(t0)
    img, M = cam('yelp', t, 'pillow_yelp', sh=shake(t, JAB, 30, 0.6, 2))
    m_, c_ = focus_lines(t, alpha=0.55 * (1 - clamp01((t - t0 - 0.9) / 0.6)), seed=4, inner=(0.8, 0.74), col=(1, 1, 1)); img = over(img, c_, m_)
    img = impact_star(img, STAR_PT[0], STAR_PT[1], 150, t, JAB)
    if f == 1: return invert_impact(img)
    if f == 2: return flash(img, 0.5)
    return img
def S_glov(t, t0):
    img, M = cam('glov', t, 'doc_gloves'); return img
def S_blank(t, t0):
    img, M = cam('blank', t, 'pillow_thumb')
    return img
def S_thumb(t, t0):
    u = smooth(clamp01((t - t0) / 0.18)); a, b, c = C['blank'][1], C['thumb'][0], C['thumb'][1]        # not a cut: the camera drops back and finds the thumb
    img, M = mv(IM['pillow_thumb'], [lerp(a[i], b[i], u) for i in range(3)], c, U('thumb', t) if u >= 1 else 0)
    on = BUZZ <= t < BUZZ + 0.42
    return counter(img, t)
def S_phc(t, t0):
    tt = t - t0; on = (tt < 0.3) or any(0 <= t - c_ < 0.18 for c_ in CMT)
    img = phone_over(_pbg('siyu_chair', 768, 520, 1.2, 0.4), ui_comments(t), 960 + (math.sin(twos(t) * 60) * 3 if on else 0), 30 + (1 - back_out(clamp01(tt / 0.25), 1.2)) * 500,
                     700 * (1 + 0.012 * clamp01(tt / 5)), -2.0)
    yy = np.arange(H, dtype=np.float32)[:, None, None]; return img * (1 - 0.75 * np.clip((yy - 840) / 150, 0, 1))
def S_ots(t, t0):
    img, M = cam('ots', t, 'over_shoulder', lid='16'); return img
def S_s17(t, t0):
    img, M = seg(talk('siyu_chair', '17', t), t, C['s17_a'][0], C['s17_a'][1], C['s17_b'][0], C['s17_b'][1], FLIP, 0.45, t0, shot_end('s17'))
    return card_in(img, CARD_GX, t, CARDG, CARDGX_XY)
def S_cash(t, t0):
    img, M = cam('cash', t, 'cashier'); return img
def S_pay(t, t0):
    tt = t - t0; dn = ease_io(clamp01((t - POCKET) / 0.5)) ** 2 * 1300 if t >= POCKET else 0
    cx_, cy_, z_ = C['cash'][1]; bg = _pbg('cashier', cx_, cy_, z_, 0.42)
    k = smooth(clamp01((t - POCKET - 0.1) / 0.4)) if t >= POCKET else 0.0          # the phone goes into her pocket and the corridor comes back up (both backs to camera)
    if k > 0: bg = lerp(bg, view(IM['cashier'], cx_, cy_, z_ + 0.02 * k)[0], k)
    img = phone_over(bg, ui_pay(t), 960, 30 + (1 - back_out(clamp01(tt / 0.25), 1.2)) * 500 + dn, 570 * (1 + 0.012 * clamp01(tt / 4)), 2.0)
    yy = np.arange(H, dtype=np.float32)[:, None, None]; return img * (1 - 0.75 * (1 - k) * np.clip((yy - 830) / 150, 0, 1))
def S_helm(t, t0):
    img, M = cam('helm', t, 'siyu_helmet', sh=shake(t, t0 + 0.05, 8, 0.3, 2))
    return card_in(img, CARD_SB, t, CARDS, CARDS_XY)
def mk_title():
    def dr(im, d):
        f = font('heavy', 176); s = '玉米地来的老外'
        tw = d.textlength(s, font=f); x = (W - tw) / 2; y = 300
        d.text((x + 10, y + 14), s, font=f, fill=(20, 8, 0, 200))
        d.text((x, y), s, font=f, fill=(255, 214, 90, 255), stroke_width=10, stroke_fill=(70, 30, 10, 255))
        text_c(d, (W / 2, 610), '第4集：《没人要》', font('heavy', 92), (255, 250, 240, 255), stroke=7, sfill=(70, 30, 10, 255))
        f2 = font('song', 36); a_, b_ = 'THE FOREIGNER FROM THE CORNFIELD', 'Ep. 4  "Nobody Wants Us"'; wa = d.textlength(a_, font=f2); wb = d.textlength(b_, font=f2); x0 = (W - (wa + 70 + wb)) / 2
        for s_, xx_ in ((a_, x0), (b_, x0 + wa + 70)): d.text((xx_, 722), s_, font=f2, fill=(255, 240, 215, 245), anchor='lm', stroke_width=3, stroke_fill=(40, 20, 5, 220))
        d.ellipse([x0 + wa + 29, 716, x0 + wa + 41, 728], fill=(255, 240, 215, 245), outline=(40, 20, 5, 220))
    return rgba_layer(dr)
TITLE_L = mk_title()
def S_title(t, t0):
    f = fr(t) - fr(t0)
    a = C['helm'][1]; bg, M = view(IM['siyu_helmet'], a[0], a[1], a[2] + 0.03 * (t - t0))
    bg = cv2.GaussianBlur(bg, (0, 0), 6) * 0.5
    m, c = focus_lines(t, 120, (0.55, 0.45), (1, 0.85, 0.4), 0.55, seed=21, width=(3, 12))
    bg = over(bg, c, m)
    k = back_out(min(1, (t - t0) / 0.18), 1.4)
    img = comp(bg, TITLE_L, 1.0, scale=1.6 - 0.6 * k)
    sh = shake(t, t0, 26, 0.45, 8)
    Ms = np.float32([[1, 0, sh[0]], [0, 1, sh[1]]]); img = cv2.warpAffine(img, Ms, (W, H), borderMode=cv2.BORDER_REFLECT)
    if f == 0: return invert_impact(img)
    if f == 1: return flash(img, 0.6)
    return img

FN = {'wide': S_wide, 'chin': S_chin, 'two': S_two, 'form': S_form, 'tape': S_tape, 'pen': S_pen, 'fing': S_fing, 'docw': S_docw, 'defl': S_defl, 'docw2': S_docw2,
      'tray': S_tray, 'wall': S_wall, 'syr': S_syr, 'siyu': S_siyu, 'yelp': S_yelp, 'glov': S_glov, 'blank': S_blank, 'thumb': S_thumb, 'phc': S_phc, 'ots': S_ots,
      's17': S_s17, 'cash': S_cash, 'pay': S_pay, 'helm': S_helm, 'title': S_title}

def frame(t):
    name, t0 = shot_at(t)
    img = FN[name](t, t0)
    out = finish(img) * smooth(min(1.0, t / 0.5 + 0.2))       # short lift at the very start
    return out * (1.0 if T_END - t > 0.09 else 0.0)            # hard cut out (scene 2 opens on a morning street)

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
