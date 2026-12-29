# Ep05 scene 3 renderer ("滚滚", the panda base: script rows 1-21).  Pipeline copied from ep04/scene5/scripts/render.py.
# Held key drawings + camera moves, mouth flaps on twos from aligned masked-edit patches, code-drawn FX / cards / HUD / sign.
# The panda in the wide and POV-over-the-rail shots is a rigid opaque cut-out of the approved sheet (ep05/ref/panda.png) on the empty set painting.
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

KEYS = ['est', 'two', 'logan_cond', 'keeper_mega', 'keeper_pov', 'logan_wave', 'crowd', 'kid_mum', 'logan_point', 'keeper_plain', 'collar', 'panda_eyes',
        'panda_sit', 'logan_gurgle', 'pov_belly']
IM = {k: rd(G + k + '.png') for k in KEYS}
SET = rd(E + 'ref/set_panda.png')
# ------------------------------------------------------------------ plates: the empty set + the panda cut-out from the sheet (rigid, opaque)
PX0, PY0, PS = 250, 240, 2.1                       # plate = set region (250,240)-(1350,859) at 2.1x  -> 2310 x 1300
def P2(x, y): return ((x - PX0) * PS, (y - PY0) * PS)
PANDA_AT = {'sleep': (694, 507, 70), 'back': (700, 508, 98)}        # set px: centre x, bottom y, height
PANDA_ROT = {'sleep': 9.0, 'back': 0.0}                              # rigid rotation of the cut-out (degrees, clockwise on screen): head end down onto the logs
def _top(x): return 510.0 - (min(max(x, 560.0), 695.0) - 560.0) * 9.5 / 135.0   # set px: the top line of the platform's front logs (seen edge-on)
PANDA_SINK = {'sleep': 8.0, 'back': 5.0}                             # set px of the cut-out hidden behind the front logs: it lies ON the platform, a little back from the edge
def mk_plate(kind):
    reg = cv2.resize(SET[PY0:PY0 + 619, PX0:PX0 + 1100], (2310, 1300), interpolation=cv2.INTER_CUBIC)
    reg = np.clip(reg + (reg - cv2.GaussianBlur(reg, (0, 0), 2.0)) * 0.5, 0, 1)
    sp = np.array(Image.open(G + f'layers/sp_{kind}.png')).astype(np.float32) / 255
    cx, by, h = PANDA_AT[kind]; s = h * PS / sp.shape[0]
    sp = cv2.resize(sp, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    if PANDA_ROT[kind]:
        pad = int(max(sp.shape[:2]) * 0.3); sp = cv2.copyMakeBorder(sp, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
        Mr = cv2.getRotationMatrix2D((sp.shape[1] / 2, sp.shape[0] / 2), -PANDA_ROT[kind], 1.0); sp = cv2.warpAffine(sp, Mr, (sp.shape[1], sp.shape[0]), flags=cv2.INTER_CUBIC)
        ys, xs = np.where(sp[..., 3] > 0.5); sp = sp[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    hh, ww = sp.shape[:2]
    X, Y = P2(cx, by + PANDA_SINK[kind]); x = int(X - ww / 2); y = int(Y - hh)
    al = (sp[..., 3] > 0.5)
    for i in range(ww):                                               # the front logs cover whatever is below their top line
        yt = int(round(P2(0, _top(PX0 + (x + i) / PS))[1])) + 1 - y
        if yt < hh: al[max(0, yt):, i] = False
    a = _bin_alpha(al, 0.7)
    rgb = np.clip(sp[..., :3] * np.array([0.90, 0.93, 0.91], np.float32) + np.array([0.02, 0.035, 0.035], np.float32), 0, 1)       # a touch of the morning haze
    reg[y:y + hh, x:x + ww] = reg[y:y + hh, x:x + ww] * (1 - a) + rgb * a
    m = np.zeros(reg.shape[:2], np.float32); m[y:y + hh, x:x + ww] = al
    return reg.astype(np.float32), m
IM['plate_sleep'], M_SLEEP = mk_plate('sleep')
IM['plate_back'], M_BACK = mk_plate('back')
# fixes painted as aligned masked edits: his sore right arm hangs (row 9); her phone is not in her left hand (row 17)
IM['crowd'] = patch_on(IM['crowd'], 'crowd_arm'); IM['collar'] = patch_on(IM['collar'], 'collar_phone')
OPEN = {'two': None, 'logan_cond': 'cond_open', 'logan_wave': 'wave_open', 'kid_mum': 'kid_open', 'logan_point': 'point_open', 'keeper_plain': 'kplain_open',
        'collar': 'collar_open'}
for k, pk in OPEN.items():
    if pk: IM[k + '_o'] = patch_on(IM[k], pk)
IM['two_so'] = patch_on(IM['two'], 'two_siyu_open'); IM['two_lo'] = patch_on(IM['two'], 'two_logan_open')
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
def pair_card(x, y, w, good, good_py, good_en, bad, bad_py, bad_en, gsz=120, bsz=84, foot=None, bad_strike=True):
    h = 340 + (64 if foot else 0)
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 36, y + 22), good, font=font('heavy', gsz), fill=GOLDT)
        tx = x + 36 + d.textlength(good, font=font('heavy', gsz)) + 26
        d.text((tx, y + 36), good_py, font=font('song', 46), fill=DARK)
        d.text((tx, y + 104), good_en, font=font('song', 28), fill=MID)
        _check(d, x + w - 92, y + 38, 58)
        d.line([(x + 30, y + 186), (x + w - 30, y + 186)], fill=(225, 215, 200, 255), width=3)
        d.text((x + 36, y + 206), bad, font=font('heavy', bsz), fill=GREY)
        bw = d.textlength(bad, font=font('heavy', bsz)); tx = x + 36 + bw + 26
        if bad_strike: d.line([(x + 30, y + 206 + bsz * 0.62), (x + 42 + bw, y + 206 + bsz * 0.62)], fill=(215, 60, 50, 255), width=7)
        d.text((tx, y + 212), bad_py, font=font('song', 40), fill=GREY)
        d.text((tx, y + 266), bad_en, font=font('song', 28), fill=GREY)
        _cross(d, x + w - 86, y + 226, 48)
        if foot:
            d.line([(x + 30, y + 336), (x + w - 30, y + 336)], fill=(225, 215, 200, 255), width=3)
            cx = x + 36; cy = y + 370
            for it in foot:
                if it == '/': d.line([(cx + 14, cy + 16), (cx + 26, cy - 16)], fill=MID, width=3); cx += 44
                elif it[0] == 'h': d.text((cx, cy), it[1], font=font('heavy', 42), fill=GOLDT, anchor='lm'); cx += d.textlength(it[1], font=font('heavy', 42)) + 10
                else: d.text((cx, cy + 2), it[1], font=font('song', 30), fill=MID, anchor='lm'); cx += d.textlength(it[1], font=font('song', 30)) + 8
    return rgba_layer(dr)
def word_card(x, y, w, han, py, en, hsz=112, h=190):
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 34, y + h / 2 - 4), han, font=font('heavy', hsz), fill=GOLDT, anchor='lm')
        tx = x + 34 + d.textlength(han, font=font('heavy', hsz)) + 28
        d.text((tx, y + h / 2 - 34), py, font=font('song', 50), fill=DARK, anchor='lm')
        d.text((tx, y + h / 2 + 34), en, font=font('song', 34), fill=MID, anchor='lm')
    return rgba_layer(dr)
def gun_card(x, y, w=860):
    """row 17: 滚滚 Gǔngun = "Rolly", a pet name for pandas  /  滚！ gǔn = get lost! (rude).  The exclamation mark is drawn as a shape."""
    h = 340
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 36, y + 22), '滚滚', font=font('heavy', 112), fill=GOLDT)
        tx = x + 36 + d.textlength('滚滚', font=font('heavy', 112)) + 26
        d.text((tx, y + 34), 'Gǔngun', font=font('song', 46), fill=DARK)
        d.text((tx, y + 100), '"Rolly", a pet name for pandas', font=font('song', 28), fill=MID)
        d.line([(x + 30, y + 186), (x + w - 30, y + 186)], fill=(225, 215, 200, 255), width=3)
        d.text((x + 36, y + 206), '滚', font=font('heavy', 84), fill=(200, 70, 60, 255))
        bx = x + 36 + d.textlength('滚', font=font('heavy', 84)) + 14
        d.rounded_rectangle([bx, y + 222, bx + 12, y + 266], 5, fill=(200, 70, 60, 255)); d.ellipse([bx - 1, y + 274, bx + 13, y + 288], fill=(200, 70, 60, 255))
        tx = bx + 44
        d.text((tx, y + 212), 'gǔn', font=font('song', 40), fill=DARK)
        d.text((tx, y + 266), 'get lost!  (rude)', font=font('song', 28), fill=MID)
    return rgba_layer(dr)
CARD_MYS = word_card(50, 140, 690, '没意思', 'méi yìsi', 'boring, no fun', hsz=96, h=180)
CARD_KEEPER = word_card(1080, 560, 800, '饲养员', 'sìyǎngyuán', 'keeper (of animals)', hsz=104, h=190)
CARD_ZHI = pair_card(60, 110, 880, '一只熊猫', 'yì zhī xióngmāo', 'one panda', '一头熊猫', 'yì tóu xióngmāo', '"one head of panda"', gsz=84, bsz=72,
                     foot=[('h', '只'), ('e', 'zhī = most animals'), '/', ('h', '头'), ('e', 'tóu = cattle, pigs')])
CARD_GUN = gun_card(60, 110)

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
    """status corner, bottom left, above the caption band: 钱够：5天 · 签证：44天  (geometry of ep04 scene 4: x=64, y=742, height 76)."""
    segs = ['钱够', 'colon', '5', '天', 'dot', '签证', 'colon', '44', '天']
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
def pov(img, a=1.0):
    """through the glasses: soft dark lens edge, gold corner ticks, the lantern mark top-left, the status corner bottom-left."""
    img = img * (1 - LENSV)
    img = comp(img, POVLAY, a)
    return glow_layer(img, STATUS, a, 0.5)
def rec_pill(img, t):
    """her phone is recording him (rows 1-20): the REC pill on the shots of Logan that are her camera's subject."""
    x, y, w, h = 1510, 54, 350, 84
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 42, fill=(10, 10, 12, 170))
        r = 17 + 1.5 * math.sin(twos(t) * 6)
        d.ellipse([x + 44 - r, y + h / 2 - r, x + 44 + r, y + h / 2 + r], fill=(235, 45, 40, 255))
        d.text((x + 76, y + h / 2), 'REC', font=font('heavy', 40), fill=(255, 255, 255, 255), anchor='lm')
        d.text((x + w - 26, y + h / 2), f'{int(t) // 60:02d}:{int(t) % 60:02d}', font=font('hira', 34), fill=(255, 255, 255, 255), anchor='rm')
    return comp(img, rgba_layer(dr), 1.0)
def rec_led(img, M, xy, t, r=5):
    """the small red recording light on the back of her phone (drawn in code, source px)."""
    if xy is None: return img
    sx, sy = pt(M, *xy); m = np.zeros((H, W), np.float32); cv2.circle(m, (int(sx), int(sy)), max(3, int(r * M[0, 0])), 1.0, -1, cv2.LINE_AA)
    k = 0.75 + 0.25 * math.sin(twos(t) * 6)
    img = np.clip(img + cv2.GaussianBlur(m, (0, 0), 6)[..., None] * np.array([1.0, 0.2, 0.15], np.float32) * 0.6 * k, 0, 1)
    return over(img, np.array([0.95, 0.18, 0.14], np.float32), m)
def brackets(img, x0, y0, x1, y1, a=1.0, ln=46, col=GOLDC, th=5):
    m = np.zeros((H, W), np.float32)
    for (x, y, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        cv2.line(m, (int(x), int(y)), (int(x + sx * ln), int(y)), 1.0, th, cv2.LINE_AA); cv2.line(m, (int(x), int(y)), (int(x), int(y + sy * ln)), 1.0, th, cv2.LINE_AA)
    return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 5) * 0.8)[..., None] * col * a, 0, 1)
def gold_outline(img, mask, M, a=1.0, wipe=1.0):
    """a gold line round a cut-out (its own silhouette, mapped through the camera), drawn on left to right."""
    mm = cv2.warpAffine(mask, M, (W, H), flags=cv2.INTER_LINEAR); b = (mm > 0.5).astype(np.uint8)
    e = (cv2.dilate(b, np.ones((9, 9), np.uint8)) - cv2.dilate(b, np.ones((3, 3), np.uint8))).astype(np.float32)
    if wipe < 1:
        xs = np.nonzero(e.any(0))[0]
        if len(xs): e[:, int(xs[0] + (xs[-1] - xs[0] + 1) * wipe):] = 0
    img = over(img, GOLDC, cv2.GaussianBlur(mm, (0, 0), 2) * 0.10 * a)
    img = np.clip(img + cv2.GaussianBlur(e, (0, 0), 6)[..., None] * GOLDC * 0.7 * a, 0, 1)
    return over(img, np.array([1.0, 0.9, 0.55], np.float32), cv2.GaussianBlur(e, (0, 0), 0.8) * a)
def leader(img, p0, p1, a=1.0):
    m = np.zeros((H, W), np.float32); cv2.line(m, (int(p0[0]), int(p0[1])), (int(p1[0]), int(p1[1])), 1.0, 4, cv2.LINE_AA); cv2.circle(m, (int(p0[0]), int(p0[1])), 9, 1.0, -1, cv2.LINE_AA)
    return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 4) * 0.7)[..., None] * GOLDC * a, 0, 1)
TAG2_P = P(1130, 150, 730, [['大熊猫', ('dot',), '一只'], ['预测', ('colon',), '睡觉', ('dot',), ('pct', '99%')]], 'giant panda · one · prediction: asleep · 99%', sz=54)
HEARD_P = P(1010, 130, 850, [['你说了', ('colon',), ('q', '胸毛'), ('cross',)]], 'you said: "xiōngmáo"', sz=58, rh=88, icon=True)
TAG8_P = P(1130, 610, 730, [['预测', ('colon',), '生气', ('dot',), ('pct', '100%')]], 'prediction: angry · 100%', sz=54)
BITE = P(60, 150, 900, [['咬合力', ('colon',), '很大', ('dot',), '建议', ('colon',), ('pct', '别摸')]], 'bite force: high · advice: do not stroke', sz=56, rh=88, icon=True)
TAG21_P = P(1030, 300, 830, [['肚子', ('dot',), '预测', ('colon',), '十分钟', ('dot',), ('pct', '87%')]], 'stomach · prediction: ten minutes · 87%', sz=54, rh=88)
def hud_pair(x, y, w=900):
    """row 8, the CARD in HUD gold: 熊猫 xióngmāo = panda ✓ / 胸毛 xiōngmáo = chest hair ✗."""
    h = 330; col = (255, 205, 90)
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 16, fill=(20, 14, 8, 232), outline=col + (255,), width=4)
        for (sx, sy) in ((x - 8, y - 8), (x + w + 8, y - 8), (x - 8, y + h + 8), (x + w + 8, y + h + 8)):
            dx = 30 if sx < x else -30; dy = 30 if sy < y else -30
            d.line([(sx, sy), (sx + dx, sy)], fill=col + (255,), width=4); d.line([(sx, sy), (sx, sy + dy)], fill=col + (255,), width=4)
        for i, (han, py, en, ok) in enumerate((('熊猫', 'xióngmāo', '= panda', True), ('胸毛', 'xiōngmáo', '= chest hair', False))):
            cy = y + 88 + i * 156
            d.text((x + 36, cy), han, font=font('heavy', 104), fill=col + (255,) if ok else (255, 150, 120, 255), anchor='lm')
            tx = x + 36 + d.textlength(han, font=font('heavy', 104)) + 30
            d.text((tx, cy - 26), py, font=font('song', 56), fill=TXT, anchor='lm')
            d.text((tx, cy + 34), en, font=font('song', 38), fill=(215, 200, 170, 255), anchor='lm')
            if ok: _check(d, x + w - 104, cy - 34, 62, (110, 220, 130, 255), 11)
            else: _cross(d, x + w - 98, cy - 26, 52, (255, 110, 85, 255), 11)
        d.line([(x + 30, y + 166), (x + w - 30, y + 166)], fill=(120, 96, 40, 255), width=3)
    return rgba_layer(dr)
HUD_PAIR = hud_pair(960, 130)

# ------------------------------------------------------------------ measured points on the drawings (source px)
MEAS = {}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'meas.py')).read())

def day_card(img, t, t0):
    a = smooth((t - t0 - 0.3) / 0.35) * (1 - smooth((t - (POV0 - 0.4)) / 0.3))
    if a <= 0: return img
    def dr(im, d):
        f = font('kai', 112); parts = ['星期六', '早上', '熊猫基地']; ws = [d.textlength(p, font=f) for p in parts]; gap = 84
        tot = sum(ws) + gap * 2; x0 = W / 2 - tot / 2; y = 170; cx = x0
        for i, (p, w_) in enumerate(zip(parts, ws)):
            d.text((cx, y), p, font=f, fill=CREAM, anchor='lm'); cx += w_
            if i < 2: dot(d, cx + gap / 2, y + 6, 10, GOLD); cx += gap
        d.text((W / 2, y + 96), 'Saturday  ·  morning  ·  the panda base', font=font('song', 44), fill=(235, 228, 215, 255), anchor='mm')
    lay = rgba_layer(dr); sh = cv2.GaussianBlur(lay[..., 3], (0, 0), 8)
    img = img * (1 - np.clip(sh * 0.85, 0, 1)[..., None] * a)
    return comp(img, lay, a)

# ------------------------------------------------------------------ shots.  Cameras: (centre x, centre y, zoom) in source px.
def S_est(t, t0):
    img, M = mv(IM['est'], (768, 520, 1.0), (768, 490, 1.07), U('est', t))
    return day_card(img, t, t0)
PV = ((1155, 640, 1.0), (1090, 600, 1.22))                                  # plate coords (2310 x 1300)
def S_pov(t, t0):
    img, M = mv(IM['plate_sleep'], *PV, U('pov', t))
    if t >= SCAN:
        u = clamp01((t - SCAN) / 0.55); y = int(u * H)
        if u < 1:
            m = np.zeros((H, W), np.float32); m[max(0, y - 3):y + 3] = 1; img = over(img, GOLDC, cv2.GaussianBlur(m, (0, 0), 7) * 0.5)
        img = gold_outline(img, M_SLEEP, M, a=1.0, wipe=clamp01((t - SCAN - 0.2) / 0.5))
    img = pov(img)
    if t >= TAG2:
        img = card_in(img, TAG2_P, t, TAG2, (1495, 250))
    return img
TW = ((768, 470, 1.0), (768, 455, 1.06))
def S_two(t, t0):
    img, M = mv(lids('two', t, '03', sfx='_so'), *TW, U('two', t))
    return rec_led(img, M, MEAS.get('led_two'), t)
CW = MEAS.get('cond_w', ((768, 470, 1.0), (768, 455, 1.05))); CC = MEAS.get('cond_c', ((760, 330, 1.5), (760, 322, 1.58)))
def S_cond(t, t0):
    img, M = mv(lids('logan_cond', t, '04'), *CW, U('cond', t)); return rec_pill(img, t)
def S_cond2(t, t0):
    u = smooth(clamp01((t - t0) / 0.16)); a, b, c = CW[1], CC[0], CC[1]                  # not a cut: a snap push-in on the word he practised
    img, M = mv(lids('logan_cond', t, '04'), [lerp(a[i], b[i], u) for i in range(3)], c, U('cond2', t) if u >= 1 else 0)
    if SPARK4 <= t:
        sx, sy = pt(M, *MEAS.get('cond_spark', (980, 190)))
        img = sparkle_glint(img, sx, sy, t, SPARK4, 46); img = sparkle_glint(img, sx + 70, sy + 60, t, SPARK4 + 0.12, 24)
    return rec_pill(img, t)
def S_si5(t, t0):
    a, b = MEAS.get('si5', ((1080, 400, 1.5), (1090, 392, 1.58)))
    img, M = mv(lids('two', t, '05', sfx='_so'), a, b, U('si5', t))
    img = rec_led(img, M, MEAS.get('led_two'), t)
    return card_in(img, CARD_MYS, t, CARD5, (395, 230))
def mega_rings(img, M, t, lid, n=3):
    """sound coming out of the megaphone: short arcs in front of the bell, redrawn on twos while she speaks."""
    if not (L[lid] <= t <= L[lid] + speech_end(lid) + 0.1): return img
    bx, by = pt(M, *MEAS.get('bell', (900, 300))); m = np.zeros((H, W), np.float32); ph = (fr(twos(t)) // 2) % 3
    for i in range(n):
        r = 70 + 46 * i + 14 * ph
        cv2.ellipse(m, (int(bx), int(by)), (int(r), int(r * 1.15)), 0, -32, 32, 1.0, 6, cv2.LINE_AA)
    return over(img, np.ones(3, np.float32), m * 0.85)
KMC = MEAS.get('km', ((700, 440, 1.12), (715, 430, 1.2)))
def S_km(t, t0):
    img, M = mv(IM['keeper_mega'], *KMC, U('km', t), sh=shake(t, t0, 10, 0.3, 4))
    img = mega_rings(img, M, t, '06')
    return card_in(img, CARD_KEEPER, t, CARD6, (1480, 655))
def S_wave(t, t0):
    a, b = MEAS.get('wave', ((768, 470, 1.0), (768, 450, 1.07)))
    img, M = mv(lids('logan_wave', t, '07'), a, b, U('wave', t)); return rec_pill(img, t)
KPV = MEAS.get('kpov', ((700, 470, 1.0), (680, 450, 1.1), (665, 432, 1.2)))
def S_kpov(t, t0):
    img, M = mv(IM['keeper_pov'], KPV[0], KPV[1], U('kpov', t))
    img = pov(img)
    if t >= HEARD:
        img = card_in(img, HEARD_P, t, HEARD, (1435, 190))
        if t - HEARD < 0.25: img = flash(img, 0.10 * (1 - (t - HEARD) / 0.25), (1.0, 0.3, 0.2))
    return img
def S_frz(t, t0):
    a, b = MEAS.get('frz', ((760, 330, 1.55), (760, 326, 1.6)))
    img, M = mv(IM['logan_wave'], a, b, U('frz', t))
    sx, sy = pt(M, *MEAS.get('frz_sweat', (900, 200)))
    img = sweat_drop(img, sx, sy + 40 * clamp01((t - t0) / 1.2), 38, smooth((t - t0 - 0.1) / 0.2))
    return rec_pill(img, t)
def S_kpov2(t, t0):
    img, M = mv(IM['keeper_pov'], KPV[1], KPV[2], U('kpov2', t))
    img = pov(img)
    img = card_in(img, HUD_PAIR, t, CARD8, (1410, 295))
    if t >= TAG8:
        fx_, fy_ = pt(M, *MEAS.get('kface', (560, 250)))
        img = leader(img, (fx_, fy_), (1130, 660), min(1, (t - TAG8) / 0.15)); img = card_in(img, TAG8_P, t, TAG8, (1495, 670))
    return img
def S_km9(t, t0):
    a, b = MEAS.get('km9', ((720, 400, 1.3), (730, 395, 1.38)))
    img, M = mv(IM['keeper_mega'], a, b, U('km9', t), sh=shake(t, L['09'], 12, 0.3, 5))
    return mega_rings(img, M, t, '09')
def S_crowd(t, t0):
    tt = t - t0
    img, M = mv(IM['crowd'], (768, 500, 1.0), (768, 470, 1.1), ease_out(clamp01(tt / 2.6)), sh=shake(t, t0, 9, 0.3, 7))
    if tt < 0.45: m_, c_ = focus_lines(t, alpha=0.4 * (1 - tt / 0.45), seed=5, inner=(0.8, 0.75), cx=MEAS.get('crowd_fx', 960), cy=440); img = over(img, c_, m_)
    lx, ly = pt(M, *MEAS.get('crowd_sweat', (830, 300)))
    return sweat_drop(img, lx, ly + 30 * clamp01((tt - 0.5) / 1.5), 30 * M[0, 0] / 1.25, smooth((tt - 0.5) / 0.25))
KD = MEAS.get('kid', ((560, 470, 1.3), (575, 455, 1.36), (900, 470, 1.12)))
def S_kid(t, t0):
    u = ease_io(clamp01((t - PAN11) / 0.55))                                   # one move: off the boy, along the arm that has his backpack, to his mother
    v = U('kid', t)
    a = [lerp(KD[0][i], KD[1][i], clamp01((t - t0) / max(0.1, PAN11 - t0))) for i in range(3)]
    img, M = mv(lids('kid_mum', t, '10'), a, KD[2], u, sh=shake(t, PAN11 + 0.3, 8, 0.3, 2))
    if L['10'] <= t < L['10'] + 0.5:
        ex, ey = pt(M, *MEAS.get('kid_emph', (520, 250))); img = emph_marks(img, ex, ey, 70, t, 0.9, col=(1, 1, 1))
    return img
PT = MEAS.get('point', ((768, 470, 1.0), (790, 455, 1.08)))
def S_point(t, t0):
    u = clamp01((t - POINT0) / max(0.1, T_PT_END - POINT0))
    img, M = mv(lids('logan_point', t, '12'), *PT, ease_io(u)); return rec_pill(img, t)
T_PT_END = None
INSC = (P2(735, 455) + (2.0,), P2(725, 462) + (2.25,))
def S_ins12(t, t0):
    img, M = mv(IM['plate_sleep'], *INSC, U('ins12', t)); return img
def S_kid13(t, t0):
    a, b = MEAS.get('kid13', ((540, 440, 1.6), (548, 432, 1.68)))
    img, M = mv(lids('kid_mum', t, '13'), a, b, U('kid13', t))
    return card_in(img, CARD_ZHI, t, CARD13, (500, 312))
LG14 = MEAS.get('log14', ((470, 420, 1.5), (478, 410, 1.56), (470, 330, 2.0), (472, 326, 2.06)))
COW14 = L['14'] + wt('14', '牛') - 0.08
def S_log14(t, t0):
    src = lids('two', t, '14', sfx='_lo')
    if t < COW14: img, M = mv(src, LG14[0], LG14[1], clamp01((t - t0) / (COW14 - t0)))
    else:
        u = smooth(clamp01((t - COW14) / 0.16)); a, b, c = LG14[1], LG14[2], LG14[3]
        img, M = mv(src, [lerp(a[i], b[i], u) for i in range(3)], c, clamp01((t - COW14 - 0.16) / 2.0) if u >= 1 else 0)
    return rec_pill(img, t)
KPC = MEAS.get('kp', ((768, 440, 1.12), (768, 428, 1.2), (768, 400, 1.34), (768, 392, 1.4)))
def S_kp15(t, t0):
    img, M = mv(lids('keeper_plain', t, '15'), KPC[0], KPC[1], U('kp15', t), sh=shake(t, t0 + 0.05, 8, 0.25, 3)); return img
SL15 = (P2(760, 470) + (1.75,), P2(748, 468) + (1.95,))
def zzz(img, x, y, t, t0):
    """three small Z shapes drifting up from the sleeping panda (drawn as lines, not font glyphs)."""
    m = np.zeros((H, W), np.float32)
    for i in range(3):
        u = ((twos(t) - t0) * 0.45 + i * 0.33) % 1.0; s = 16 + 26 * u; cx = x + 70 * u + 14 * math.sin(u * 6 + i); cy = y - 150 * u
        pts = np.array([[cx - s, cy - s], [cx + s, cy - s], [cx - s, cy + s], [cx + s, cy + s]], np.int32)
        cv2.polylines(m, [pts], False, float(math.sin(math.pi * u)), max(3, int(s * 0.22)), cv2.LINE_AA)
    img = over(img, np.array([0.15, 0.2, 0.3], np.float32), cv2.dilate(m, np.ones((5, 5), np.uint8)) * 0.6)
    return over(img, np.ones(3, np.float32), m)
def S_sleep15(t, t0):
    img, M = mv(IM['plate_sleep'], *SL15, U('sleep15', t))
    hx, hy = pt(M, *P2(650, 462)); return zzz(img, hx, hy, t, t0)
LG16 = MEAS.get('log16', ((480, 400, 1.62), (486, 392, 1.7)))
def S_log16(t, t0):
    img, M = mv(lids('two', t, '16', sfx='_lo'), *LG16, U('log16', t))
    if t - t0 < 0.5: img = emph_marks(img, *pt(M, *MEAS.get('q16', (600, 170))), 60, t, 0.9, col=(1, 1, 1))
    return rec_pill(img, t)
CL = MEAS.get('collar', ((790, 470, 1.04), (768, 470, 1.0), (790, 455, 1.08)))
def S_collar(t, t0):
    tt = t - t0; u = ease_out(clamp01(tt / 0.3))
    img, M = mv(lids('collar', t, '17'), [lerp(CL[0][i], CL[1][i], u) for i in range(3)], CL[2], ease_io(clamp01((tt - 0.3) / 3.2)) if u >= 1 else 0, sh=shake(t, t0, 16, 0.3, 6))
    if tt < 0.3:
        m_, c_ = speed_lines_h(t, n=26, alpha=0.4 * (1 - tt / 0.3), seed=5); img = over(img, c_, m_)
    return img
G17 = (P2(722, 432) + (1.7,), P2(716, 436) + (1.82,))
def S_gun17(t, t0):
    img, M = mv(IM['plate_sleep'], *G17, U('gun17', t))
    hx, hy = pt(M, *P2(650, 462)); img = zzz(img, hx, hy, t, t0)
    return card_in(img, CARD_GUN, t, CARD17, (490, 280))
def S_eyes(t, t0):
    a, b = MEAS.get('eyes', ((768, 512, 1.0), (740, 500, 1.12)))
    img, M = mv(IM['panda_eyes'], a, b, U('eyes', t)); return img
ST = MEAS.get('sit', ((800, 480, 1.0), (840, 470, 1.1)))
def S_sit(t, t0):
    tt = t - t0; f = int(round(tt * FPS))
    img, M = mv(IM['panda_sit'], [lerp(ST[1][i], ST[0][i], ease_out(clamp01(tt / 0.3))) for i in range(3)], ST[1], ease_io(clamp01((tt - 0.5) / 3.3)) if tt > 0.5 else 0,
                sh=shake(t, t0, 30, 0.4, 8))
    if f < 2: return invert_impact(img)
    if tt < 0.5: m_, c_ = focus_lines(t, alpha=0.55 * (1 - tt / 0.5), seed=6, inner=(0.8, 0.74), cx=MEAS.get('sit_fx', (1100, 420))[0], cy=MEAS.get('sit_fx', (1100, 420))[1]); img = over(img, c_, m_)
    if tt < 1.1:
        k = back_out(clamp01((tt - 0.06) / 0.18)); xk, yk = MEAS.get('kacha', (430, 640))
        img = fx_text(img, '咔嚓', xk, yk, int(200 * (0.6 + 0.4 * k)), a=min(1, k * 1.5) * (1 - smooth((tt - 0.85) / 0.25)), col=(255, 235, 120, 255), edge=(60, 20, 10, 255), rot=-10)
    img = pov(img)
    return card_in(img, BITE, t, HUD18, (510, 215))
def S_kp19(t, t0):
    img, M = mv(lids('keeper_plain', t, '19'), KPC[2], KPC[3], U('kp19', t)); return img
BK = (P2(760, 468) + (1.7,), P2(742, 470) + (1.86,))
LUMP_FROM = P2(700, 480); LUMP_TO = P2(700, 505.5)
def lump(img, M, t):
    """one green lump the size of a bread roll (code-drawn, opaque, rigid): it drops from under the tail onto the platform and stays there."""
    if t < LUMP: return img
    u = clamp01((t - LUMP) / 0.22); x = LUMP_FROM[0]; y = lerp(LUMP_FROM[1], LUMP_TO[1], u * u)
    if u >= 1: y -= 5 * max(0, math.sin(math.pi * clamp01((t - LUMP - 0.22) / 0.14)))
    sx, sy = pt(M, x, y); s = M[0, 0] * PS
    m = np.zeros((H, W), np.float32); o = np.zeros((H, W), np.float32); hi = np.zeros((H, W), np.float32)
    ax = (int(7.2 * s), int(5.2 * s) if u < 1 else int(4.6 * s))
    cv2.ellipse(m, (int(sx), int(sy - ax[1])), ax, 0, 0, 360, 1.0, -1, cv2.LINE_AA); cv2.ellipse(o, (int(sx), int(sy - ax[1])), ax, 0, 0, 360, 1.0, max(2, int(0.9 * s)), cv2.LINE_AA)
    cv2.ellipse(hi, (int(sx - ax[0] * 0.3), int(sy - ax[1] * 1.3)), (int(ax[0] * 0.35), max(1, int(ax[1] * 0.22))), -10, 0, 360, 1.0, -1, cv2.LINE_AA)
    img = over(img, np.array([0.36, 0.47, 0.20], np.float32), m)
    img = over(img, np.array([0.52, 0.62, 0.30], np.float32), cv2.GaussianBlur(hi, (0, 0), 1.2) * m)
    return over(img, np.array([0.16, 0.22, 0.10], np.float32), o)
def S_back(t, t0):
    img, M = mv(IM['plate_back'], *BK, U('back', t))
    img = lump(img, M, t)
    if 0 <= t - LUMP - 0.22 < 0.3:
        lx, ly = pt(M, *LUMP_TO); img = emph_marks(img, lx + 30, ly - 20, 44, t, 0.9, col=(1, 1, 1))
    return img
def S_si20(t, t0):
    a, b = MEAS.get('si20', ((1085, 380, 1.7), (1092, 374, 1.78)))
    img, M = mv(lids('two', t, '20', sfx='_so'), a, b, U('si20', t)); return rec_led(img, M, MEAS.get('led_two'), t)
# the sign on the visitor path: the blank board of the set's signpost, lettered in perspective in code
SIGN_Q = MEAS.get('sign_q', [(77, 489), (224, 492), (219, 617), (80, 626)])
def _sign_plate():
    s = 4.0; x0, y0, w, h = 0, 400, 400, 300
    reg = cv2.resize(SET[y0:y0 + h, x0:x0 + w], None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
    reg = np.clip(reg + (reg - cv2.GaussianBlur(reg, (0, 0), 3.0)) * 0.6, 0, 1)
    TW_, TH_ = 1200, 1000
    lay = Image.new('RGBA', (TW_, TH_), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    ink = (247, 240, 222, 255); f1 = font('heavy', 330); f2 = font('heavy', 150); f3 = font('heavy', 190)
    d.text((TW_ / 2, 250), '滚滚', font=f1, fill=ink, anchor='mm')
    d.line([(150, 480), (TW_ - 150, 480)], fill=(230, 190, 90, 255), width=14)
    wa = d.textlength('粉丝', font=f2); wb = d.textlength('2,000', font=f3); wc = d.textlength('万', font=f2); tot = wa + 50 + wb + 14 + wc; cx = TW_ / 2 - tot / 2; cy = 720
    d.text((cx, cy), '粉丝', font=f2, fill=ink, anchor='lm'); cx += wa + 50
    d.text((cx, cy - 6), '2,000', font=f3, fill=(255, 214, 110, 255), anchor='lm'); cx += wb + 14
    d.text((cx, cy), '万', font=f2, fill=ink, anchor='lm')
    q = np.float32([((x - x0) * s, (y - y0) * s) for x, y in SIGN_Q]); c = q.mean(0); q = c + (q - c) * 0.84
    Hm = cv2.getPerspectiveTransform(np.float32([[0, 0], [TW_, 0], [TW_, TH_], [0, TH_]]), q)
    wl = cv2.warpPerspective(np.array(lay).astype(np.float32) / 255, Hm, (reg.shape[1], reg.shape[0]), flags=cv2.INTER_AREA)
    a = wl[..., 3:4]; sh = cv2.GaussianBlur(np.roll(np.roll(a[..., 0], 5, 0), 4, 1), (0, 0), 2.5)[..., None] * 0.6
    lum = np.clip(cv2.GaussianBlur(reg.mean(2), (0, 0), 14)[..., None] / 0.42, 0.75, 1.1)
    reg = reg * (1 - sh * (1 - a)); reg = reg * (1 - a) + wl[..., :3] * lum * a
    return reg.astype(np.float32)
IM['sign'] = _sign_plate()
def S_sign(t, t0):
    img, M = mv(IM['sign'], (640, 610, 1.0), (625, 615, 1.1), U('sign', t))        # the lettering sits above the caption band
    return sparkles(img, t, 5, 12, (1100, 120, 1800, 700), 8, 22, (1, 0.92, 0.6))
def S_gur(t, t0):
    tt = t - t0; a, b = MEAS.get('gur', ((768, 500, 1.1), (768, 480, 1.3)))
    wob = (math.sin(tt * 38) * 5 * (1 if GURGLE <= t < GURGLE + 1.7 else 0), 0)
    img, M = mv(IM['logan_gurgle'], a, b, ease_out(clamp01(tt / 2.2)), sh=wob)
    if GURGLE <= t < GURGLE + 1.9:
        k = clamp01((t - GURGLE) / 0.2) * (1 - smooth((t - GURGLE - 1.6) / 0.3)); gx, gy = MEAS.get('gulu', (420, 700))
        img = fx_text(img, '咕——噜——', gx, gy + 4 * math.sin(tt * 20), 80, a=k, col=(210, 235, 170, 255), edge=(40, 60, 30, 255), rot=-6, fk='yuan')
    return gloom_lines(img, t, t0, a=0.3 * smooth(tt / 0.6), avoid=MEAS.get('gur_avoid', (520, 1400)))
def S_belly(t, t0):
    tt = t - t0; a, b = MEAS.get('belly', ((768, 512, 1.0), (760, 500, 1.08)))
    img, M = mv(IM['pov_belly'], a, b, U('belly', t), sh=(math.sin(tt * 30) * 3 * (1 - clamp01(tt / 1.2)), 0))
    bx, by = pt(M, *MEAS.get('belly_pt', (760, 520)))
    m = np.zeros((H, W), np.float32)
    for i in range(3):
        r = 70 + 50 * i + 30 * ((twos(t) * 2.2) % 1.0)
        cv2.ellipse(m, (int(bx), int(by)), (int(r * 1.3), int(r)), 0, 0, 360, 1.0 - 0.3 * i, 4, cv2.LINE_AA)
    img = np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 5))[..., None] * GOLDC * 0.55 * smooth(tt / 0.3), 0, 1)
    img = pov(img)
    if t >= TAG21:
        img = leader(img, (bx + 120, by - 60), (1030, 350), min(1, (t - TAG21) / 0.15)); img = card_in(img, TAG21_P, t, TAG21, (1445, 360))
    return img
import times as _T
T_PT_END = INS12
def S_point2(t, t0):
    img, M = mv(lids('logan_point', t, '12'), PT[1], MEAS.get('point2', (800, 445, 1.14)), U('point2', t)); return rec_pill(img, t)

FN = {'est': S_est, 'pov': S_pov, 'two': S_two, 'cond': S_cond, 'cond2': S_cond2, 'si5': S_si5, 'km': S_km, 'wave': S_wave, 'kpov': S_kpov, 'frz': S_frz,
      'kpov2': S_kpov2, 'km9': S_km9, 'crowd': S_crowd, 'kid': S_kid, 'point': S_point, 'ins12': S_ins12, 'point2': S_point2, 'kid13': S_kid13,
      'log14': S_log14, 'kp15': S_kp15, 'sleep15': S_sleep15, 'log16': S_log16, 'collar': S_collar, 'gun17': S_gun17, 'eyes': S_eyes, 'sit': S_sit, 'kp19': S_kp19,
      'back': S_back, 'si20': S_si20, 'sign': S_sign, 'gur': S_gur, 'belly': S_belly}

def frame(t):
    name, t0 = shot_at(t)
    img = FN[name](t, t0)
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
