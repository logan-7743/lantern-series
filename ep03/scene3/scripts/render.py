# Ep03 scene 3 renderer ("大山": script rows 1-20).  Pipeline copied from ep02/scene3/scripts/render.py (held key drawings + camera moves, mouth flaps on
# twos from aligned masked-edit patches, code-drawn cards / HUD / phone screens) with the fight language of ep01/scene5/scripts/render.py (impact frames,
# the gold wireframe + ghost of the predicted move, the HUD glitching out).  Rules from ep01/qc-lessons.md: no warps of drawings, gestures are separate
# keys joined by hard cuts, overlays are opaque, small punctuation drawn as shapes, all on-screen text drawn in code.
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
def patch_on(img, k, d=None):
    d = d or G
    p = np.array(Image.open(d + f'layers/{k}.png')).astype(np.float32) / 255
    x, y = map(int, open(d + f'layers/{k}.txt').read().split())
    out = img.copy(); reg = out[y:y + p.shape[0], x:x + p.shape[1]]; a = p[..., 3:4]
    out[y:y + p.shape[0], x:x + p.shape[1]] = reg * (1 - a) + p[..., :3] * a
    return out

KEYS = ['palm', 'logan_car', 'logan_touch', 'siyu_shout', 'siyu_right', 'siyu_chair', 'fat_finger', 'dashan_loom', 'logan_thumbs', 'logan_sit', 'logan_yell',
        'kick', 'dashan_hips', 'logan_flat', 'puck_hand', 'puck_pinch', 'disc_palm', 'dashan_look', 'heel_phone']
IM = {k: (rd(G + k + '.png') if os.path.exists(G + k + '.png') else np.full((1024, 1536, 3), 0.3, np.float32)) for k in KEYS}
def paint_out(img, x, y, r):
    """remove a small logo-like mark from a drawing (inpainted from its surroundings; nothing is moved)."""
    u8 = (np.clip(img, 0, 1) * 255).astype(np.uint8); m = np.zeros(u8.shape[:2], np.uint8); cv2.circle(m, (x, y), r, 255, -1)
    return cv2.inpaint(u8, m, 4, cv2.INPAINT_TELEA).astype(np.float32) / 255
if os.path.exists(G + 'fat_finger.png'): IM['fat_finger'] = paint_out(IM['fat_finger'], 485, 586, 13)      # squiggle on the headset's ear-cup read as a brand mark
OPEN = {'logan_touch': 'touch_open', 'siyu_shout': 'shout_open', 'siyu_right': 'right_open', 'logan_thumbs': 'thumbs_open', 'logan_yell': 'yell_open',
        'siyu_chair': 'chair_open', 'dashan_hips': 'hips_open', 'dashan_look': 'look_open', 'fat_finger': 'fat_open'}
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

# ------------------------------------------------------------------ measured positions (source px of each key); overridden by cams.py once the keys exist
CAM = {}
PTS = {}
_cp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cams.py')
if os.path.exists(_cp): exec(open(_cp).read())
def C(name, i=0): return CAM[name][i]

# ------------------------------------------------------------------ baked additions on the keys (before the mouth patches are applied)
def chroma(img):
    """mask of the plain green placeholder screen the phone was drawn with."""
    r, g, b = img[..., 0], img[..., 1], img[..., 2]
    m = ((g > 0.16) & (g > r * 1.3) & (g > b * 1.3)).astype(np.uint8)        # loose enough to take the green in the heel's shadow too
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n < 2: return np.zeros(img.shape[:2], np.float32), None
    k = 1 + int(np.argmax(st[1:, 4])); m = (lab == k).astype(np.uint8)
    quad = cv2.boxPoints(cv2.minAreaRect(cv2.findNonZero(m)))
    return cv2.dilate(m, np.ones((5, 5), np.uint8)).astype(np.float32), quad            # grown 2 px so no green fringe is left
def order_quad(q, landscape=True):
    """corners as TL, TR, BR, BL for a screen whose long side should run along the texture's long side."""
    q = np.array(q, np.float32); c = q.mean(0); ang = np.arctan2(q[:, 1] - c[1], q[:, 0] - c[0]); q = q[np.argsort(ang)]     # clockwise from the top-left-ish corner
    i0 = int(np.argmin(q[:, 0] + q[:, 1])); q = np.roll(q, -i0, axis=0)
    w_ = np.linalg.norm(q[1] - q[0]); h_ = np.linalg.norm(q[2] - q[1])
    if (w_ < h_) == landscape: q = np.roll(q, -1, axis=0)
    return q
def screen_on(img, tex, mask, quad, gain=1.0):
    h, w = tex.shape[:2]
    Mp = cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, h), (0, h)]), np.float32(quad))
    t_ = cv2.warpPerspective(tex, Mp, (img.shape[1], img.shape[0]), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE) * gain
    a = cv2.GaussianBlur(mask, (0, 0), 0.8)[..., None]
    return img * (1 - a) + t_ * a
YM, YQ = chroma(IM['logan_yell']); HM, HQ = chroma(IM['heel_phone'])
def degreen(img, mask, rad=30):
    """the model let the green placeholder spill onto what touches it (the shoe's sole): pull green back to neutral near the screen."""
    near = cv2.dilate(mask.astype(np.uint8), np.ones((rad, rad), np.uint8)) > 0
    r_, g_, b_ = img[..., 0], img[..., 1], img[..., 2]
    sp = near & (mask < 0.5) & (g_ > r_ * 1.08) & (g_ > b_ * 1.08)
    out = img.copy(); out[..., 1] = np.where(sp, (r_ + b_) / 2, g_); return out
IM['heel_phone'] = degreen(IM['heel_phone'], HM); IM['logan_yell'] = degreen(IM['logan_yell'], YM, 14)
if 'YQ' in PTS: YQ = np.float32(PTS['YQ'])
if 'HQ' in PTS: HQ = np.float32(PTS['HQ'])
if 'HQ' in PTS: HQ = np.float32(PTS['HQ'])

# ------------------------------------------------------------------ hazard lights (car A, screen left in the master view): an orange wash on a steady beat
_gx = np.linspace(1, 0, W, dtype=np.float32)[None, :] ** 1.3 * np.ones((H, 1), np.float32)
HZG = {'l': 0.25 + 0.75 * _gx, 'r': 0.25 + 0.75 * _gx[:, ::-1], 'f': np.full((H, W), 0.6, np.float32)}
ORANGE = np.array([1.0, 0.52, 0.08], np.float32)
def haz(img, t, a=0.30, side='l'):
    if not hazard(t): return img
    g = HZG[side][..., None] * a
    lum = img.max(2, keepdims=True)
    return np.clip(img * (1 - 0.25 * g) + g * ORANGE * (0.22 + 0.78 * lum), 0, 1)

# ------------------------------------------------------------------ REC (丝雨's own recording, at her desk)
REC_TXT = rgba_layer(lambda im, d: d.text((1742, 44), 'REC', font=font('hira', 40), fill=(255, 255, 255, 240), stroke_width=3, stroke_fill=(0, 0, 0, 150)))
def rec(img, t):
    img = comp(img, REC_TXT, 1.0)
    if (int(t * 1.5) % 2) == 0:
        m = np.zeros((H, W), np.float32); cv2.circle(m, (1716, 68), 17, 1.0, -1, cv2.LINE_AA)
        img = over(img, np.array([0.95, 0.12, 0.12], np.float32), m)
    return img

# ------------------------------------------------------------------ cards / HUD
def word_card(x, y, w, han, py, en, hsz=112, h=190, en2=None):
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 34, y + h / 2 - 4), han, font=font('heavy', hsz), fill=(220, 160, 30, 255), anchor='lm')
        tx = x + 34 + d.textlength(han, font=font('heavy', hsz)) + 28
        if en2:
            d.text((tx, y + h / 2 - 54), py, font=font('song', 50), fill=DARK, anchor='lm')
            d.text((tx, y + h / 2 + 8), en, font=font('song', 34), fill=MID, anchor='lm')
            d.text((tx, y + h / 2 + 54), en2, font=font('song', 34), fill=MID, anchor='lm')
        else:
            d.text((tx, y + h / 2 - 34), py, font=font('song', 50), fill=DARK, anchor='lm')
            d.text((tx, y + h / 2 + 34), en, font=font('song', 34), fill=MID, anchor='lm')
    return rgba_layer(dr)
def duo_card(x, y, w, rows, hsz=108, rh=150):
    """two target words on one card, one per row (左 / 右)."""
    h = rh * len(rows) + 20
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        for i, (han, py, en) in enumerate(rows):
            cy = y + 10 + rh * i + rh / 2
            if i: d.line([(x + 30, y + 10 + rh * i), (x + w - 30, y + 10 + rh * i)], fill=(225, 215, 200, 255), width=3)
            d.text((x + 34, cy - 4), han, font=font('heavy', hsz), fill=(220, 160, 30, 255), anchor='lm')
            tx = x + 34 + d.textlength(han, font=font('heavy', hsz)) + 30
            d.text((tx, cy - 28), py, font=font('song', 50), fill=DARK, anchor='lm')
            d.text((tx, cy + 32), en, font=font('song', 36), fill=MID, anchor='lm')
    return rgba_layer(dr)
def hud_box(x, y, w, h, rows, en=None, col=(255, 205, 90), tcol=(255, 240, 200, 255)):
    """Lantern HUD panel (ep02 scene 3).  rows = list of rows; a row is a list of items: str (text), ('dot',), ('colon',), ('pt',) decimal point, ('dash',) long dash, ('pct', str)."""
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 14, fill=(20, 14, 8, 220), outline=col + (255,), width=3)
        for (sx, sy) in ((x - 8, y - 8), (x + w + 8, y - 8), (x - 8, y + h + 8), (x + w + 8, y + h + 8)):
            dx = 30 if sx < x else -30; dy = 30 if sy < y else -30
            d.line([(sx, sy), (sx + dx, sy)], fill=col + (255,), width=4); d.line([(sx, sy), (sx, sy + dy)], fill=col + (255,), width=4)
        draw_lantern(d, x + 62, y + 72, 64, col + (255,), 4)
        cy = y + 70
        for r_i, row in enumerate(rows):
            cx = x + 124 if r_i == 0 else x + 40; f = font('heavy', 66 if r_i == 0 else 62)
            for it in row:
                if isinstance(it, str):
                    d.text((cx, cy), it, font=f, fill=tcol, anchor='lm'); cx += d.textlength(it, font=f)
                elif it[0] == 'dot': dot(d, cx + 26, cy + 2, 8, col + (255,)); cx += 52
                elif it[0] == 'colon': dot(d, cx + 16, cy - 15, 7, tcol); dot(d, cx + 16, cy + 17, 7, tcol); cx += 36
                elif it[0] == 'pt': dot(d, cx + 9, cy + 20, 6, tcol); cx += 18
                elif it[0] == 'dash': d.line([(cx + 10, cy + 2), (cx + 150, cy + 2)], fill=tcol, width=7); cx += 160
                elif it[0] == 'pct':
                    fp = font('heavy', 66); d.text((cx, cy), it[1], font=fp, fill=(255, 120, 90, 255) if len(it) > 2 else col + (255,), anchor='lm'); cx += d.textlength(it[1], font=fp)
            cy += 88
        if en: d.text((x + 40, y + h - 40), en, font=font('song', 34), fill=(215, 200, 170, 255), anchor='lm')
    return rgba_layer(dr)
HUD_NEXT = hud_box(40, 40, 700, 270, [['下一招', ('colon',)], ['右边', ('dot',), '0', ('pt',), '6秒']], 'next move: from the RIGHT, 0.6 s')
HUD_DEAD = hud_box(40, 40, 560, 190, [['预测', ('colon',), ('dash',)]], 'prediction: (nothing)')
K_LX = word_card(0, 0, 720, '流血', 'liúxuè', 'to bleed', hsz=108, h=180)
K_EG = word_card(0, 0, 820, '耳光', 'ěrguāng', 'a slap in the face', hsz=108, h=180)
K_ZY = duo_card(0, 0, 560, [('左', 'zuǒ', 'left'), ('右', 'yòu', 'right')])
K_DAN = word_card(0, 0, 760, '蛋', 'dàn', 'egg', hsz=120, h=210, en2='slang: balls (rude)')
K_TDG = word_card(0, 0, 1010, '铁裆功', 'tiědānggōng', '"iron crotch" kung fu', hsz=96, h=210, en2='(a real stunt art)')
K_HL = word_card(0, 0, 660, '坏了', 'huài le', 'broken', hsz=108, h=180)
def card_at(img, card, t, t0, x, y, wh):
    """cards are drawn at the origin of their layer; place the layer's top-left at (x, y)."""
    if t < t0: return img
    k = back_out(clamp01((t - t0) / 0.22)); w_, h_ = wh
    lay = cv2.warpAffine(card, np.float32([[1, 0, x], [0, 1, y]]), (W, H), flags=cv2.INTER_LINEAR)
    return comp(img, lay, min(1, k * 1.5), scale=0.9 + 0.1 * k, cx=x + w_ / 2, cy=y + h_ / 2)

# ------------------------------------------------------------------ gold: wireframe of a figure's own line art, and the ghost of the predicted palm
def edges_of(img, mask, lo=40, hi=110):
    g = (cv2.cvtColor(np.clip(img, 0, 1), cv2.COLOR_RGB2GRAY) * 255).astype(np.uint8)
    e = cv2.Canny(cv2.GaussianBlur(g, (0, 0), 1.4), lo, hi)
    if mask is not None: e = e * (cv2.dilate(mask.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0)
    return cv2.dilate(e, np.ones((2, 2), np.uint8)).astype(np.float32) / 255
def _person_mask(img, rect, seed_fg=None):
    u8 = (np.clip(img, 0, 1) * 255).astype(np.uint8)[..., ::-1].copy(); m = np.zeros(img.shape[:2], np.uint8)
    bg, fg = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    m[:] = cv2.GC_BGD; x0, y0, x1, y1 = rect; m[y0:y1, x0:x1] = cv2.GC_PR_FGD
    if seed_fg is not None:
        for (cx, cy, rx, ry) in seed_fg: cv2.ellipse(m, (cx, cy), (rx, ry), 0, 0, 360, cv2.GC_FGD, -1)
    cv2.grabCut(u8, m, None, bg, fg, 4, cv2.GC_INIT_WITH_MASK)
    out = ((m == cv2.GC_FGD) | (m == cv2.GC_PR_FGD)).astype(np.uint8)
    out = cv2.morphologyEx(out, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)); out = cv2.morphologyEx(out, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(out); k = 1 + int(np.argmax(st[1:, 4]))
    return (lab == k).astype(np.float32)
os.makedirs(G + 'layers', exist_ok=True)
def cached_mask(name, fn):
    p = G + f'layers/m_{name}.png'
    if os.path.exists(p): return (cv2.imread(p, 0) > 127).astype(np.float32)
    m = fn(); cv2.imwrite(p, (m * 255).astype(np.uint8)); return m
DM = cached_mask('dashan_loom', lambda: _person_mask(IM['dashan_loom'], PTS.get('loom_rect', (300, 20, 1300, 1010)), PTS.get('loom_seed', [(768, 500, 150, 330)])))
for (x0_, y0_, x1_, y1_) in PTS.get('loom_cut', []): DM[y0_:y1_, x0_:x1_] = 0          # GrabCut took the ceiling lamp behind his head for part of him
DE = edges_of(IM['dashan_loom'], cv2.erode(DM, np.ones((5, 5), np.uint8)), 14, 44)
DMs = cv2.GaussianBlur(DM, (0, 0), 1.2)
# the ghost: the palm drawing's own line art (mirrored: it is his LEFT hand this time), cut out of its white background
def mk_ghost():
    src = IM['palm'][:, ::-1]
    m = (src.min(2) < 0.93).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8))
    e = edges_of(src, m, 30, 90)
    ys, xs = np.nonzero(m); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    return e[y0:y1, x0:x1], m[y0:y1, x0:x1].astype(np.float32)
GHOST = mk_ghost()
def draw_ghost(img, cx, cy, height, a=1.0, rot=0.0, col=GOLDC):
    e, m = GHOST; s = height / e.shape[0]
    Mx = cv2.getRotationMatrix2D((e.shape[1] / 2, e.shape[0] / 2), rot, s); Mx[0, 2] += cx - e.shape[1] / 2; Mx[1, 2] += cy - e.shape[0] / 2
    E2 = cv2.warpAffine(e, Mx, (W, H), flags=cv2.INTER_LINEAR); M2 = cv2.warpAffine(m, Mx, (W, H), flags=cv2.INTER_LINEAR)
    E2 = np.clip(E2 * 1.6, 0, 1)
    img = over(img, col, M2 * 0.16 * a)
    img = over(img, col, np.clip(cv2.GaussianBlur(E2, (0, 0), 4) * 0.7 * a, 0, 1))
    return over(img, np.array([1.0, 0.95, 0.7], np.float32), E2 * a)
def wire(img, M, a=1.0, t=0.0, rev=None):
    """gold wireframe of 大山 (his own line art inside his mask), over the picture; nothing is warped."""
    e = cv2.warpAffine(DE, M, (W, H)); m = cv2.warpAffine(DMs, M, (W, H))
    if rev is not None: e = e * rev; m = m * rev
    pulse = 0.85 + 0.15 * math.sin(twos(t) * 7)
    img = img * (1 - 0.3 * m[..., None] * a) + ((e * 0.95 + cv2.GaussianBlur(e, (0, 0), 3) * 0.6) * pulse * a)[..., None] * GOLDC
    return np.clip(img, 0, 1)
def brackets(img, x0, y0, x1, y1, a=1.0, ln=46, col=GOLDC, th=5):
    m = np.zeros((H, W), np.float32)
    for (x, y, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        cv2.line(m, (int(x), int(y)), (int(x + sx * ln), int(y)), 1.0, th, cv2.LINE_AA); cv2.line(m, (int(x), int(y)), (int(x), int(y + sy * ln)), 1.0, th, cv2.LINE_AA)
    return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 5) * 0.8)[..., None] * col * a, 0, 1)
def impact(img, t, t0, n=2):
    """inverted impact frame for n frames (<= 2) starting at t0."""
    f = int(round((t - t0) * FPS))
    return invert_impact(img) if 0 <= f < n else img

# ------------------------------------------------------------------ phone / laptop screens (all text and her picture placed in code)
def _face_tex(w, h):
    """丝雨's face (a crop of this scene's own desk drawing) as the picture on Logan's phone."""
    cx, cy = PTS.get('siyu_face', (768, 400)); s = 300 if w > h else 560                    # crop height in source px
    src = IM['siyu_shout_o'] if 'siyu_shout_o' in IM else IM['siyu_shout']; cw = s * w / h
    crop = src[int(cy - s / 2):int(cy + s / 2), int(cx - cw / 2):int(cx + cw / 2)]
    return cv2.resize(crop, (w, h), interpolation=cv2.INTER_AREA)
PH_W, PH_H = 900, 420                       # phone screen texture (landscape; portrait = swapped)
_PT = {}
def phone_tex(t, state='live', land=True):
    """the video call on Logan's phone: her picture full screen, a name tag, a red hang-up button.  state: live / dead."""
    w, h = (PH_W, PH_H) if land else (PH_H, PH_W)
    if state == 'dead': return np.full((h, w, 3), 0.015, np.float32)
    if land not in _PT:
        im = _face_tex(w, h).copy()
        pil = Image.fromarray((np.clip(im, 0, 1) * 255).astype(np.uint8)).convert('RGBA'); lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.rounded_rectangle([18, 16, 226, 72], 14, fill=(0, 0, 0, 150)); d.text((34, 44), '刘丝雨', font=font('heavy', 38), fill=(255, 255, 255, 255), anchor='lm')
        d.ellipse([186, 34, 206, 54], fill=(80, 220, 120, 255))
        d.ellipse([w - 96, h - 96, w - 24, h - 24], fill=(225, 70, 70, 255))
        d.rounded_rectangle([w - 80, h - 66, w - 40, h - 54], 6, fill=(255, 255, 255, 255))
        _PT[land] = np.array(Image.alpha_composite(pil, lay).convert('RGB')).astype(np.float32) / 255
    return _PT[land]
def cracks(tex, origin, seed=5, n=11, a=1.0):
    """a web of cracks radiating from the point the heel pressed (texture space): bright thin lines with a dark side."""
    h, w = tex.shape[:2]; r = np.random.default_rng(seed); m = np.zeros((h, w), np.float32); ox, oy = origin
    ends = []
    for i in range(n):
        ang = math.pi * (0.55 + 0.9 * (i + r.uniform(0.1, 0.9)) / n); L_ = r.uniform(0.45, 1.1) * w
        p = [(ox, oy)]; segs = 5
        for k in range(1, segs + 1):
            ang += r.normal(0, 0.16); p.append((ox + math.cos(ang) * L_ * k / segs, oy + math.sin(ang) * L_ * k / segs))
        cv2.polylines(m, [np.int32(p)], False, 1.0, 2, cv2.LINE_AA); ends.append(p)
    for k in (2, 3, 4):                                                # rings joining the spokes
        for a_, b_ in zip(ends, ends[1:]):
            if r.uniform() < 0.75: cv2.line(m, tuple(np.int32(a_[k])), tuple(np.int32(b_[k])), 1.0, 1, cv2.LINE_AA)
    sh = np.roll(m, 2, 0)
    out = tex * (1 - 0.6 * sh[..., None] * a)
    return np.clip(out * (1 - m[..., None] * a) + np.array([0.86, 0.92, 0.95], np.float32) * m[..., None] * a, 0, 1)

# ------------------------------------------------------------------ shots
def cam(name, t, key, a, b, sh=(0, 0), lid=None, ease=True, img=None):
    u = U(name, t) if ease else (t - shot_start(name)) / (shot_end(name) - shot_start(name))
    src = img if img is not None else (talk(key, lid, t) if lid else IM[key])
    return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), sh=sh)
def cam2(name, t, key, lid=None, sh=(0, 0), img=None): return cam(name, t, key, CAM[name][0], CAM[name][1], sh=sh, lid=lid, img=img)

# --- the palm: an oversized white canvas so the hand can start small and rush the lens (rigid zoom of one drawing)
def _palm_canvas(flip):
    p = IM['palm'][:, ::-1] if flip else IM['palm']
    c = np.ones((1024 * 3, 1536 * 3, 3), np.float32); c[1024:2048, 1536:3072] = p
    return np.ascontiguousarray(c)
PALM_C = {False: _palm_canvas(False), True: _palm_canvas(True)}
PZ = 3.3                                          # canvas zoom: 3.0 would show the drawing 1:1; the palm fills most of the frame height
def S_slap(t, t0, crack, flip, t_end):
    """row 1 / row 9: black speed lines on white as the palm rushes in; on the crack a 2-frame inverted impact, then the palm huge, shaking, and held."""
    cx, cy = PTS.get('palm_c', (768, 520)); cx = (1536 - cx) if flip else cx
    d_ = -1 if flip else 1                                                              # first slap comes in from screen left, the second from screen right
    if t < crack:                                                                      # rigid slide of the one drawing across the white, with black speed lines
        u = clamp01((t - t0) / (crack - t0)); e_ = u ** 1.6
        img, M = view(PALM_C[flip], 1536 + cx + d_ * lerp(1500, 40, e_), 1024 + cy, PZ)
        m_, c_ = speed_lines_h(t, n=70, alpha=0.85, seed=3, col=(0.03, 0.03, 0.05)); img = over(img, c_, m_)
        return img
    tt = t - crack
    z = PZ * (1.0 + 0.06 * ease_out(tt / 0.5) + 0.02 * clamp01(tt / (t_end - crack)))
    img, M = view(PALM_C[flip], 1536 + cx, 1024 + cy, z, sh=shake(t, crack, 46, 0.45, 7))
    m_, c_ = focus_lines(t, n=120, alpha=0.9, seed=11, inner=(0.84, 0.80), col=(0.03, 0.03, 0.05), width=(5, 22)); img = over(img, c_, m_)
    return impact(img, t, crack, 2)
def S_slap1(t, t0): return S_slap(t, t0, CRACK1, False, CAR0)
def S_slap2(t, t0): return S_slap(t, t0, CRACK2A, True, SIT0)
def glass_bits(img, t, t0, origin, n=40, seed=3):
    """small opaque glass chips flying off the windscreen for the first half second (on twos, gravity)."""
    u = twos(t) - t0
    if u < 0 or u > 0.7: return img
    r = np.random.default_rng(seed); m = np.zeros((H, W), np.float32); ml = np.zeros((H, W), np.float32)
    for i in range(n):
        a = math.radians(r.uniform(180, 360)); sp = r.uniform(300, 1300); s = r.uniform(4, 11)
        x = origin[0] + math.cos(a) * sp * u; y = origin[1] + math.sin(a) * sp * u + 1500 * u * u
        rot = r.uniform(0, 3.14) + u * r.uniform(-12, 12)
        p = np.array([[x + math.cos(rot + k * 2.1) * s * (1 if k else 1.5), y + math.sin(rot + k * 2.1) * s * (1 if k else 1.5)] for k in range(3)], np.int32)
        cv2.fillConvexPoly(m, p, 1.0, cv2.LINE_AA); cv2.polylines(ml, [p], True, 1.0, 1, cv2.LINE_AA)
    img = over(img, np.array([0.78, 0.9, 0.95], np.float32), m)
    return over(img, np.array([0.2, 0.3, 0.4], np.float32), ml * 0.8)
def S_car(t, t0):
    tt = t - t0
    img, M = cam2('car', t, 'logan_car', sh=shake(t, t0, 34, 0.4, 3))
    img = glass_bits(img, t, t0, pt(M, *PTS.get('car_glass', (768, 300))))
    img = haz(img, t)
    return impact(img, t, t0, 1)
# --- her sideways view: the SAME drawing turned 90 degrees inside the call window of her laptop (code)
def side_screen(t):
    src = haz_src(IM['logan_car'], t)
    rot = cv2.rotate(src, cv2.ROTATE_90_CLOCKWISE)                                  # 1024 wide x 1536 high
    im = Image.new('RGB', (W, H), (22, 24, 34)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 64], fill=(34, 36, 50)); d.text((180, 32), '视频通话', font=font('hei', 34), fill=(205, 210, 225), anchor='lm')
    for i, c_ in enumerate(((235, 95, 85), (240, 190, 70), (95, 200, 110))): d.ellipse([30 + i * 40, 20, 54 + i * 40, 44], fill=c_)
    out = np.array(im).astype(np.float32) / 255
    fh = H - 64 - 110; fw = int(fh * 1024 / 1536); x0 = (W - fw) // 2; y0 = 64 + 20
    out[y0:y0 + fh, x0:x0 + fw] = cv2.resize(rot, (fw, fh), interpolation=cv2.INTER_AREA)
    lay = rgba_layer(lambda im_, d_: (d_.rounded_rectangle([x0 + 16, y0 + 16, x0 + 232, y0 + 70], 12, fill=(0, 0, 0, 150)),
                                      d_.text((x0 + 34, y0 + 43), '安守仁', font=font('heavy', 36), fill=(255, 255, 255, 255), anchor='lm'),
                                      d_.ellipse([W // 2 - 46, H - 100, W // 2 + 46, H - 8], fill=(225, 70, 70, 255)),
                                      d_.rounded_rectangle([W // 2 - 26, H - 62, W // 2 + 26, H - 46], 7, fill=(255, 255, 255, 255))))
    return comp(out, lay, 1.0)
def haz_src(src, t, a=0.3):
    """hazard wash in the drawing's own space (for pictures shown on a screen)."""
    if not hazard(t): return src
    g = (np.linspace(1, 0.25, src.shape[1], dtype=np.float32)[None, :] * np.ones((src.shape[0], 1), np.float32))[..., None] * a
    return np.clip(src * (1 - 0.25 * g) + g * ORANGE * (0.22 + 0.78 * src.max(2, keepdims=True)), 0, 1)
def S_side(t, t0):
    u = U('side', t)
    img, M = view(cv2.resize(side_screen(t), (1536, 864), interpolation=cv2.INTER_AREA), 768, 432, 1.0 + 0.03 * u)
    return rec(img, t)
def S_siyu(name, key, lid, card=None):
    def f(t, t0):
        img, M = cam2(name, t, key, lid=lid, sh=shake(t, L[lid], 8, 0.25, 3))
        img = rec(img, t)
        if card: img = card_at(img, *((card[0], t, card[1]) + PTS[name + '_card']))
        return img
    return f
def S_touch(t, t0):
    img, M = cam2('touch', t, 'logan_touch', lid='04')
    return haz(img, t)
def S_fat(t, t0):
    # the raised finger first, then a tilt down that lands on his face in time to see him say the second half of the line (not spread over the whole shot)
    u = ease_io((t - t0 - 0.9) / 1.1); d_ = clamp01((t - t0 - 2.0) / 2.4) * 0.04; a, b = CAM['fat']
    img, M = view(talk('fat_finger', '05', t), lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) + d_)
    img = haz(img, t)
    if 0 <= t - t0 - 0.1 < 0.5: img = emph_marks(img, *pt(M, *PTS.get('fat_tip', (900, 200))), 60, t, 1.0, col=(1, 1, 1))
    return card_at(img, K_EG, t, CARD_EG, *PTS['fat_card'])
def S_scan(t, t0):
    """row 6: 大山 goes gold (his own line art), the ghost of his OTHER hand plays out ahead of him on twos, HUD 下一招：右边 · 0.6秒."""
    tt = t - t0
    img, M = cam2('scan', t, 'dashan_loom')
    img = haz(img, t)
    sw = clamp01((tt - 0.2) / 0.7)
    xx = np.arange(W, dtype=np.float32)[None, :]; rev = np.clip((sw * (W + 200) - xx) / 140, 0, 1) * np.ones((H, 1), np.float32)
    if sw > 0: img = wire(img, M, 1.0, tt, rev)
    if 0 < sw < 1:
        lx = sw * (W + 200) - 70; b = np.zeros((H, W), np.float32); cv2.line(b, (int(lx), 0), (int(lx), H), 1.0, 5, cv2.LINE_AA)
        img = np.clip(img + cv2.GaussianBlur(b, (0, 0), 10)[..., None] * GOLDC * 0.9, 0, 1)
    if tt > 1.0:                                                                       # the ghost swing: from his wound-up left hand in toward the lens, looping
        hx, hy, hh = PTS.get('loom_hand', (1150, 330, 190)); ex, ey, eh = PTS.get('loom_hit', (640, 430, 520))
        k = ((twos(t) - t0 - 1.0) % 1.0) / 0.6
        if k <= 1.15:
            k = clamp01(k); e_ = ease_out(k)
            x_, y_ = pt(M, lerp(hx, ex, e_), lerp(hy, ey, e_))
            img = draw_ghost(img, x_, y_, lerp(hh, eh, e_) * M[0, 0], a=0.9 * (1 - 0.6 * clamp01((k - 0.8) / 0.2)), rot=lerp(-25, 12, e_))
    return card_at(img, HUD_NEXT, t, HUD1, *PTS.get('scan_hud', (60, 60, (780, 350))))
def S_thumbs(t, t0):
    img, M = cam2('thumbs', t, 'logan_thumbs', lid='08')
    img = haz(img, t)
    return card_at(img, K_ZY, t, CARD_ZY, *PTS['thumbs_card'])
def star_ring(img, t, x, y, n=5, rx=150, ry=42, s=30):
    """dizzy stars circling over his head (opaque sprites, on twos)."""
    m = np.zeros((H, W), np.float32); mo = np.zeros((H, W), np.float32)
    for i in range(n):
        a = twos(t) * 4.2 + i * 2 * math.pi / n
        if math.sin(a) < -0.55: continue                                             # the far side of the ring passes behind his head
        px, py = x + math.cos(a) * rx, y + math.sin(a) * ry
        star(mo, px, py, s * 1.35, a); star(m, px, py, s, a)
    img = over(img, np.array([0.45, 0.28, 0.05], np.float32), np.clip(mo, 0, 1))
    return over(img, np.array([1.0, 0.86, 0.3], np.float32), np.clip(m, 0, 1))
def S_sit(t, t0):
    tt = t - t0
    img, M = cam2('sit', t, 'logan_sit', sh=shake(t, t0, 22, 0.35, 5))
    img = haz(img, t)
    hx, hy, hr = PTS.get('sit_head', (768, 200, 150))
    k = M[0, 0]
    if tt > 0.25: img = star_ring(img, t, *pt(M, hx, hy), rx=hr * k, ry=hr * 0.28 * k, s=30 * k)
    return img
def S_yell(t, t0):
    src = talk('logan_yell', '12', t)
    if YQ is not None: src = screen_on(src, phone_tex(t, land=PTS.get('yell_landscape', True)), YM, order_quad(YQ, PTS.get('yell_landscape', True)))
    img, M = cam2('yell', t, 'logan_yell', img=src, sh=shake(t, L['12'] + wt('12', '现在'), 8, 0.3, 4))
    return haz(img, t, side=PTS.get('yell_side', 'l'))
def S_kick(t, t0):
    """row 14: ONE drawing.  A jolt and three impact strokes on the bell, then a long, still hold with a slow push-in while nothing happens."""
    tt = t - t0
    u = clamp01(tt / (HIPS0 - t0))
    a, b = CAM['kick']
    img, M = view(IM['kick'], lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), sh=shake(t, DONG, 16, 0.3, 9))
    img = haz(img, t)
    if 0 <= t - DONG < 0.4: img = emph_marks(img, *pt(M, *PTS.get('kick_pt', (800, 520))), 90, t, 1 - (t - DONG) / 0.4, col=(1, 1, 1))
    return img
def S_hips(t, t0):
    img, M = cam2('hips', t, 'dashan_hips', lid='15')
    img = haz(img, t)
    return card_at(img, K_TDG, t, CARD_TDG, *PTS['hips_card'])
def S_flat(t, t0):
    img, M = cam2('flat', t, 'logan_flat')
    img = haz(img, t, side='f', a=0.22)
    return gloom_lines(img, t, t0, a=0.3, avoid=PTS.get('flat_avoid', (500, 1420)))
def holo(img, t, x, y, s, a=1.0, flare=0.0):
    """the paper-lantern hologram over the puck (lib3.holo_layer, from ep01 scene 2)."""
    return np.clip(img + holo_layer(t, x, y, s, a, flare)[..., None] * GOLDC, 0, 1)
def S_puck(t, t0):
    img, M = cam2('puck', t, 'puck_hand', sh=shake(t, t0 + 0.55, 8, 0.25, 4))
    img = haz(img, t)
    px, py, ps = PTS.get('puck_top', (700, 480, 300))
    return holo(img, t, *pt(M, px, py), ps * M[0, 0], 0.9)
def S_pinch(t, t0):
    """row 18, before: finger and thumb close on it.  The hologram is still up, a little unsteady, and the HUD starts a prediction it never finishes.
    On the crunch: a 2-frame inverted impact, then a hard cut to the flat disc (a separate complete drawing)."""
    tt = t - t0
    img, M = cam2('pinch', t, 'puck_pinch')
    img = haz(img, t)
    px, py, ps = PTS.get('pinch_top', (760, 430, 280))
    jit = 1.0 if int(twos(t) * 12) % 4 else 0.55                                      # it flickers as the fingers close
    img = holo(img, t, *pt(M, px, py), ps * M[0, 0], 0.9 * jit)
    return impact(img, t, CRUNCH, 2)
def gold_shards(img, t, t0, origin, n=18, seed=8):
    """the gold ghosts scatter: fragments of the ghost palm's line art fly out from the disc and die (on twos; additive light, like all the gold)."""
    u = twos(t) - t0
    if u < 0 or u > 1.3: return img
    r = np.random.default_rng(seed)
    for i in range(n):
        ang = r.uniform(0, 2 * math.pi); sp = r.uniform(250, 900); hh = r.uniform(90, 260); rot0 = r.uniform(-180, 180); life = r.uniform(0.6, 1.25)
        if u > life: continue
        d_ = sp * (1 - math.exp(-u * 2.6)) / 2.6 * 2.2
        a = (1 - u / life) * (0.4 if int((twos(t) + i * 0.083) * 12) % 3 == 0 else 1.0)
        img = draw_ghost(img, origin[0] + math.cos(ang) * d_, origin[1] + math.sin(ang) * d_, hh, a=0.75 * a, rot=rot0 + 240 * u,
                         col=np.array([1.0, 0.35, 0.3], np.float32) if i % 4 == 0 else GOLDC)
    return img
def S_disc(t, t0):
    """row 18, after: the flat disc in his palm (separate drawing).  The hologram stutters over it and collapses, the gold scatters, red glitch bars,
    HUD 预测：—— flickers and goes out.  After GOLD_OUT nothing gold is drawn again in this scene."""
    tt = t - t0
    img, M = cam2('disc', t, 'disc_palm', sh=shake(t, t0, 26, 0.35, 6))
    img = haz(img, t)
    dx, dy = pt(M, *PTS.get('disc_pt', (768, 512)))
    if tt < 1.15:                                                                     # hologram: stutters, tilts, shrinks, gone
        on = int(twos(t) * 12) % 3 != 0 and not (0.55 < tt < 0.7)
        if on: img = holo(img, t, dx + 14 * math.sin(tt * 40), dy, 300 * M[0, 0] * (1 - 0.6 * clamp01(tt / 1.15)), 0.85 * (1 - clamp01((tt - 0.7) / 0.45)), flare=0.3 if tt < 0.2 else 0)
    img = gold_shards(img, t, t0 + 0.04, (dx, dy))
    if tt < 1.3:                                                                      # red glitch bars (screen-space bars; the picture itself is not displaced)
        r = np.random.default_rng(fr(twos(t))); m = np.zeros((H, W), np.float32)
        for i in range(6):
            y = int(r.uniform(0, H)); hh = int(r.uniform(4, 22)); m[y:y + hh] = r.uniform(0.25, 0.7) * (1 - tt / 1.3)
        img = over(img, np.array([1.0, 0.15, 0.12], np.float32), m)
    if t < GOLD_OUT:                                                                  # the last HUD line
        left = GOLD_OUT - t
        vis = True if left > 0.7 else (int(twos(t) * 12) % 2 == 0 if left > 0.25 else int(twos(t) * 12) % 3 == 0)
        if vis: img = card_at(img, HUD_DEAD, t, t0 + 0.12, *PTS.get('disc_hud', (60, 60, (640, 270))))
    return img
def S_look(t, t0):
    # wide on the hand and the disc first; then a quick push to his face BEFORE the line, so the caption never sits on the disc
    u = ease_io((t - t0 - 0.6) / 0.5); d_ = clamp01((t - t0 - 1.1) / 2.8) * 0.04; a, b = CAM['look']
    img, M = view(talk('dashan_look', '19', t), lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) + d_)
    img = haz(img, t)
    return card_at(img, K_HL, t, CARD_HL, *PTS['look_card'])
def S_fat2(t, t0):
    img, M = cam2('fat2', t, 'fat_finger', lid='20')
    return haz(img, t)
def S_heel(t, t0):
    """row 20: one held drawing.  Her picture is live on the screen; on the crack the web appears across it with a jolt, the picture collapses to a line
    and the screen is dead.  The hazard wash stops on the same frame (times.hazard)."""
    tt = t - CRACK2
    org = PTS.get('heel_org', (PH_W * 0.86, PH_H * 0.5))
    if tt < 0: tex = phone_tex(t)
    elif tt < 0.21:
        tex = cracks(phone_tex(CRACK2), org)
        k = clamp01((tt - 0.085) / 0.12)                                               # the picture collapses to a thin line, then nothing
        if k > 0:
            hh = max(2, int(PH_H * (1 - k) / 2)); dead = np.full_like(tex, 0.015); dead[PH_H // 2 - hh:PH_H // 2 + hh] = tex[PH_H // 2 - hh:PH_H // 2 + hh] * 1.2
            tex = cracks(np.clip(dead, 0, 1), org)
    else: tex = cracks(phone_tex(t, 'dead'), org)
    src = IM['heel_phone']
    if HQ is not None: src = screen_on(src, tex, HM, order_quad(HQ, True))
    img, M = cam2('heel', t, 'heel_phone', img=src, sh=shake(t, CRACK2, 30, 0.3, 8))
    img = haz(img, t, side=PTS.get('heel_side', 'l'))
    if 0 <= tt < 1 / FPS: img = flash(img, 0.5)
    return img

FN = {'slap1': S_slap1, 'car': S_car, 'side': S_side, 'touch': S_touch, 'fat': S_fat, 'scan': S_scan, 'thumbs': S_thumbs, 'slap2': S_slap2, 'sit': S_sit,
      'yell': S_yell, 'kick': S_kick, 'hips': S_hips, 'flat': S_flat, 'puck': S_puck, 'pinch': S_pinch, 'disc': S_disc, 'look': S_look, 'fat2': S_fat2, 'heel': S_heel}

for k, pk in OPEN.items():
    IM[k + '_o'] = patch_on(IM[k], pk) if os.path.exists(G + f'layers/{pk}.png') else IM[k]
FN.update({'siyu03': S_siyu('siyu03', 'siyu_shout', '03', (K_LX, CARD_LX)), 'siyu07': S_siyu('siyu07', 'siyu_right', '07'),
           'siyu10': S_siyu('siyu10', 'siyu_right', '10'), 'siyu11': S_siyu('siyu11', 'siyu_shout', '11'),
           'chair': S_siyu('chair', 'siyu_chair', '13', (K_DAN, CARD_DAN))})

def frame(t):
    name, t0 = shot_at(t)
    out = finish(FN[name](t, t0))
    return out                                                  # opens on the slap (no fade-in) and ends on a hard cut

if __name__ == '__main__':
    out = sys.argv[1]
    if '--preview' in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index('--preview') + 1].split(',')]
        for i, t in enumerate(ts):
            Image.fromarray((np.clip(frame(t), 0, 1) * 255).astype(np.uint8)).save(f'{out}_{i:02d}_{t:.2f}.jpg', quality=88)
        sys.exit()
    nf = int(round(T_END * FPS)); f0 = 0
    if '--range' in sys.argv:                                   # frames a..b only (for patching a fixed shot into an existing render with ffmpeg concat)
        f0, nf = [int(x) for x in sys.argv[sys.argv.index('--range') + 1].split(',')]
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-tune', 'animation', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out],
                         stdin=subprocess.PIPE)
    for i in range(f0, nf):
        t = i / FPS
        p.stdin.write((np.clip(frame(t), 0, 1) * 255 + 0.5).astype(np.uint8).tobytes())
        if i % 240 == 0: print('frame', i, '/', nf, shot_at(t)[0], flush=True)
    p.stdin.close(); p.wait()
    print('wrote', out)
