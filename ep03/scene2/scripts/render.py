# Ep03 scene 2 renderer ("Rounds one and two": script rows 1-18).  Pipeline copied from ep02/scene3/scripts/render.py (held drawings + camera
# moves, mouth flaps on twos from aligned masked-edit patches, code-drawn cards / HUD / screens) with the fight language of ep01/scene5/scripts/
# render.py (Lantern view: gold wireframe + ghost of the predicted move, already-moved cuts, 2-frame impact frames, speed lines, cornfield flash).
# Rules from ep01/qc-lessons.md: no warps of drawings, gestures are separate drawings joined by hard cuts, overlays opaque, all text drawn in code.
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
KEYS = ['setup', 'four', 'siyu_back', 'siyu_rec', 'pang_charge', 'pang_down', 'shou_note', 'gun_step', 'gun_swing', 'siyu_shout', 'logan_phone',
        'logan_knee', 'logan_shut', 'dl_entry', 'gun_hood', 'logan_stand', 'siyu_count', 'dashan_wide', 'dashan_low']
def load(k):
    p = G + k + '.png'
    if os.path.exists(p):
        im = rd(p)
        return cv2.resize(im, (1536, 1024), interpolation=cv2.INTER_AREA) if im.shape[:2] != (1024, 1536) else im
    return np.full((1024, 1536, 3), 0.3, np.float32)   # grey = not generated yet (previews only)
IM = {k: load(k) for k in KEYS}
IM['farm'] = rd(G + 'farm_ep01.png')
if IM['farm'].shape[:2] != (1024, 1536): IM['farm'] = cv2.resize(IM['farm'], (1536, 1024), interpolation=cv2.INTER_AREA)
IM['garage'] = rd(E + 'ref/garage.png')
OPEN = {'siyu_rec': 'rec_open', 'shou_note': 'note_open', 'logan_phone': 'phone_open', 'logan_stand': 'stand_open', 'siyu_count': 'count_open', 'dashan_low': 'low_open'}
def has_patch(k): return os.path.exists(G + f'layers/{k}.png')
def talk(key, lid, t): return IM[key + '_o'] if flap(lid, t) else IM[key]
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
def cam(name, t, key, a, b, sh=(0, 0), lid=None, ease=True, img=None):
    u = U(name, t) if ease else (t - shot_start(name)) / (shot_end(name) - shot_start(name))
    src = img if img is not None else (talk(key, lid, t) if lid else IM[key])
    return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), sh=sh)

# ------------------------------------------------------------------ measured on the drawings (source px); overridden by cams.py
PUCK_SETUP = (640, 420); PHQ_SETUP = None                       # setup: puck top centre; phone screen quad
FOUR_BOX = [(250, 250, 470, 900), (500, 330, 730, 900), (760, 260, 980, 900), (1000, 120, 1330, 900)]   # four: a box round each man
LAPQ = [(600, 80), (1400, 80), (1400, 560), (600, 560)]         # siyu_back: laptop screen quad
BACK_A, BACK_B = (1000, 320, 1.7), (768, 512, 1.0)
REC_A, REC_B = (768, 480, 1.0), (760, 450, 1.1); REC_TAP = (1300, 880)
CH_A, CH_B = (768, 520, 1.0), (768, 500, 1.12)
DOWN_C = (768, 512, 1.0); DOWN_PT = (420, 700); SCALE_PT = (768, 760)
NOTE_A, NOTE_B = (768, 460, 1.05), (768, 440, 1.14); NOTE_G = (850, 760, 1.5)
STEP_A, STEP_B = (768, 512, 1.0), (800, 470, 1.1)
SCAN_C = (768, 512, 1.0); GHOST_AT = (520, 80, 860)             # scan: ghost bottom-centre x, top y, height (screen px)
SHOUT_A, SHOUT_B = (768, 480, 1.08), (768, 470, 1.14)
PHONE_A, PHONE_B = (768, 480, 1.0), (790, 440, 1.12)
KNEE_C = (700, 520, 1.06)
SHUT_A, SHUT_B = (768, 500, 1.02), (768, 490, 1.12)
DL_C = (768, 512, 1.04)
HOOD_A, HOOD_B = (700, 512, 1.04), (840, 520, 1.12); HAZ_LAMPS = [(250, 640), (640, 640)]; PUCK_HOOD = (1150, 520)
STAND_A, STAND_B = (700, 470, 1.05), (690, 440, 1.14)
COUNT_A, COUNT_B = (768, 480, 1.02), (768, 460, 1.1)
SHADOW_A, SHADOW_B = (640, 380, 1.3), (630, 370, 1.38)
BIG_A, BIG_B = (768, 512, 1.0), (800, 470, 1.08); CLAP_PT = (900, 480)
LOW_A, LOW_B = (768, 540, 1.0), (768, 480, 1.1)
ARROW_DX = -0.42                                                 # gun_swing figure box, from its mask
_cp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cams.py')
if os.path.exists(_cp): exec(open(_cp).read())
for k, pk in OPEN.items(): IM[k + '_o'] = patch_on(IM[k], pk) if has_patch(pk) else IM[k]

# ------------------------------------------------------------------ cards / HUD
def word_card(x, y, w, han, py, en, hsz=112, h=190):
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 34, y + h / 2 - 4), han, font=font('heavy', hsz), fill=(220, 160, 30, 255), anchor='lm')
        tx = x + 34 + d.textlength(han, font=font('heavy', hsz)) + 28
        d.text((tx, y + h / 2 - 34), py, font=font('song', 50), fill=DARK, anchor='lm')
        d.text((tx, y + h / 2 + 34), en, font=font('song', 34), fill=MID, anchor='lm')
    return rgba_layer(dr)
def pair_card(x, y, w, good, good_py, good_en, bad, bad_py, bad_en, gsz=120, bsz=96):
    h = 340
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 36, y + 22), good, font=font('heavy', gsz), fill=(220, 160, 30, 255))
        tx = x + 36 + d.textlength(good, font=font('heavy', gsz)) + 26
        d.text((tx, y + 36), good_py, font=font('song', 50), fill=DARK)
        d.text((tx, y + 100), good_en, font=font('song', 36), fill=MID)
        _check(d, x + w - 92, y + 38, 58)
        d.line([(x + 30, y + 186), (x + w - 30, y + 186)], fill=(225, 215, 200, 255), width=3)
        grey = (150, 140, 135, 255)
        d.text((x + 36, y + 206), bad, font=font('heavy', bsz), fill=grey)
        bw = d.textlength(bad, font=font('heavy', bsz)); tx = x + 36 + bw + 26
        d.text((tx, y + 212), bad_py, font=font('song', 44), fill=grey)
        d.text((tx, y + 268), bad_en, font=font('song', 34), fill=grey)
        _cross(d, x + w - 86, y + 226, 48)
    return rgba_layer(dr)
def name_card(x, y, w, cn, py, en, col=(150, 170, 90)):
    h = 200
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 20, fill=(0, 0, 0, 140))
        d.rounded_rectangle([x, y, x + w, y + h], 20, fill=(14, 16, 18, 236), outline=col + (255,), width=4)
        d.rounded_rectangle([x, y, x + 16, y + h], 8, fill=col + (255,))
        f = font('heavy', 104); d.text((x + 50, y + h / 2 - 6), cn, font=f, fill=(240, 240, 232, 255), anchor='lm')
        tx = x + 50 + d.textlength(cn, font=f) + 34
        dot(d, tx - 16, y + h / 2 - 4, 7, col + (255,))
        d.text((tx + 10, y + h / 2 - 36), en, font=font('song', 60), fill=(235, 240, 200, 255), anchor='lm')
        d.text((tx + 12, y + h / 2 + 40), py, font=font('song', 36), fill=(175, 180, 170, 255), anchor='lm')
    return rgba_layer(dr)
def hud_box(x, y, w, h, rows, en=None, col=(255, 205, 90), meter=False):
    """Lantern HUD panel.  rows = list of rows; a row is a list of items: str (text), ('dot',), ('colon',), ('pct', str[, red])."""
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 14, fill=(20, 14, 8, 224), outline=col + (255,), width=3)
        for (sx, sy) in ((x - 8, y - 8), (x + w + 8, y - 8), (x - 8, y + h + 8), (x + w + 8, y + h + 8)):
            dx = 30 if sx < x else -30; dy = 30 if sy < y else -30
            d.line([(sx, sy), (sx + dx, sy)], fill=col + (255,), width=4); d.line([(sx, sy), (sx, sy + dy)], fill=col + (255,), width=4)
        draw_lantern(d, x + 62, y + 72, 64, col + (255,), 4)
        cy = y + 70
        for r_i, row in enumerate(rows):
            cx = x + 124 if r_i == 0 else x + 40; f = font('heavy', 66 if r_i == 0 else 62)
            for it in row:
                if isinstance(it, str):
                    d.text((cx, cy), it, font=f, fill=(255, 240, 200, 255), anchor='lm'); cx += d.textlength(it, font=f)
                elif it[0] == 'dot': dot(d, cx + 26, cy + 2, 8, col + (255,)); cx += 52
                elif it[0] == 'colon': dot(d, cx + 16, cy - 15, 7, (255, 240, 200, 255)); dot(d, cx + 16, cy + 17, 7, (255, 240, 200, 255)); cx += 36
                elif it[0] == 'pct':
                    fp = font('heavy', 66); d.text((cx, cy), it[1], font=fp, fill=(255, 110, 85, 255) if len(it) > 2 else col + (255,), anchor='lm'); cx += d.textlength(it[1], font=fp)
            cy += 88
        if meter:      # a power meter pinned in the red
            mx0, mx1, my = x + 40, x + w - 40, cy - 8
            n = 16
            for i in range(n):
                c = (90, 200, 110, 255) if i < 6 else ((240, 200, 70, 255) if i < 11 else (240, 70, 55, 255))
                xa = mx0 + (mx1 - mx0) * i / n
                d.rectangle([xa + 3, my - 20, xa + (mx1 - mx0) / n - 3, my + 20], fill=c)
            d.rectangle([mx0 - 4, my - 26, mx1 + 4, my + 26], outline=(255, 240, 200, 255), width=3)
        if en: d.text((x + 40, y + h - 40), en, font=font('song', 34), fill=(215, 200, 170, 255), anchor='lm')
    return rgba_layer(dr)
HUD_T4 = hud_box(60, 800, 640, 190, [['目标', ('colon',), '4']], 'targets: 4')
HUD_TRIP = hud_box(60, 730, 800, 280, [['预测', ('colon',), '绊倒'], ['自己的秤', ('dot',), ('pct', '98%')]], 'prediction: trips over his own scale')
HUD_NEXT = hud_box(1050, 560, 800, 280, [['下一招', ('colon',), '上面'], ['钢管', ('dot',), '0.8秒']], 'next move: from ABOVE, pipe, 0.8 s')
HUD_SLAP = hud_box(60, 36, 760, 350, [['预测', ('colon',), '掌掴'], ['力量', ('colon',), ('pct', '？？？', 1)]], 'prediction: slap   power: ???', meter=True)
CARD_KAN = word_card(40, 610, 880, '看得见', 'kàn de jiàn', 'can see', hsz=104, h=180)
CARD_GUN = name_card(50, 60, 790, '阿棍', 'Ā Gùn', '"The Stick"')
CARD_FEI = word_card(50, 290, 790, '废物', 'fèiwu', 'useless person (rude)', hsz=104, h=180)
CARD_MIAN = pair_card(60, 50, 860, '上面', 'shàngmiàn', '= above, on top', '面', 'miàn', '= noodles')
CARD_LUN = word_card(530, 610, 860, '轮到', 'lún dào', "it's (someone's) turn", hsz=104, h=180)
LANT_TAG = rgba_layer(lambda im, d: (d.text((70, 52), '灯', font=font('hira', 40), fill=GOLD), dot(d, 128, 78, 5, GOLD),
                                     d.text((146, 52), 'LANTERN', font=font('hira', 40), fill=GOLD),
                                     d.text((70, 104), 'motion forecast', font=font('song', 26), fill=(240, 225, 190, 220))))
REC_TXT = rgba_layer(lambda im, d: d.text((1742, 44), 'REC', font=font('hira', 40), fill=(255, 255, 255, 240), stroke_width=3, stroke_fill=(0, 0, 0, 150)))
def rec(img, t):
    img = comp(img, REC_TXT, 1.0)
    if (int((t - TAPREC) * 1.5) % 2) == 0:
        m = np.zeros((H, W), np.float32); cv2.circle(m, (1716, 68), 17, 1.0, -1, cv2.LINE_AA)
        img = over(img, np.array([0.95, 0.12, 0.12], np.float32), m)
    return img
def impact(img, t, t0, n=2):
    f = int(round((t - t0) * FPS))
    return invert_impact(img) if 0 <= f < n else img

# ------------------------------------------------------------------ hazard lights (from car A, screen left): a tinted version of each drawing on a steady beat
_xx = np.linspace(0, 1, W, dtype=np.float32)[None, :, None]
def hazard(img, t, k=1.0, from_left=True, lamps=None, M=None):
    if not haz_on(t): return img
    g = (1 - _xx) if from_left else _xx
    a = (0.16 + 0.34 * g) * k
    lit = img * np.array([1.55, 1.0, 0.5], np.float32) + np.array([0.10, 0.035, 0.0], np.float32)
    out = img * (1 - a) + lit * a
    if lamps is not None:
        m = np.zeros((H, W), np.float32)
        for (x, y) in lamps:
            sx, sy = pt(M, x, y); cv2.circle(m, (int(sx), int(sy)), int(15 * M[0, 0]), 1.0, -1, cv2.LINE_AA)
        out = out + (cv2.GaussianBlur(m, (0, 0), 40 * M[0, 0]) * 3.2 + cv2.GaussianBlur(m, (0, 0), 5) * 1.0)[..., None] * np.array([1.0, 0.55, 0.08], np.float32)
    return np.clip(out, 0, 1)

# ------------------------------------------------------------------ the Lantern view (from ep01 scene 5): tinted feed + gold wireframe + ghost
def edges_of(img, mask=None, lo=40, hi=110):
    g = (cv2.cvtColor(np.clip(img, 0, 1), cv2.COLOR_RGB2GRAY) * 255).astype(np.uint8)
    e = cv2.Canny(cv2.GaussianBlur(g, (0, 0), 1.4), lo, hi)
    if mask is not None: e = e * (cv2.dilate(mask.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0)
    return cv2.dilate(e, np.ones((2, 2), np.uint8)).astype(np.float32) / 255
_EC = {}
def lantern_feed(img, key, M, t, rev=None):
    """img = the camera view of IM[key]; returns the Lantern's view of it (cool dark feed, every line gold).  rev = optional reveal mask (screen)."""
    if key not in _EC: _EC[key] = edges_of(IM[key], None, 30, 90)
    e = cv2.warpAffine(_EC[key], M, (W, H), flags=cv2.INTER_LINEAR)
    feed = (cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)[..., None] * np.array([0.30, 0.42, 0.55], np.float32)) * 2.1 + 0.025
    feed = over(feed, GOLDC, cv2.GaussianBlur(e, (0, 0), 3) * 0.6)
    feed = over(feed, np.array([1.0, 0.92, 0.6], np.float32), e)
    y = int((t * 0.9 % 1.0) * H); m = np.zeros((H, W), np.float32); m[max(0, y - 3):y + 3] = 1
    feed = over(feed, GOLDC, cv2.GaussianBlur(m, (0, 0), 6) * 0.4)
    if rev is None: return np.clip(feed, 0, 1)
    return np.clip(img * (1 - rev[..., None]) + feed * rev[..., None], 0, 1)
LANT_TAG_R = np.roll(LANT_TAG, 1500, axis=1); LANT_TAG_BR = np.roll(np.roll(LANT_TAG, 1500, axis=1), 880, axis=0)
def lantern_frame(img, tag='tl'):
    m = np.zeros((H, W), np.float32); cv2.rectangle(m, (34, 34), (W - 34, H - 34), 1.0, 4)
    for (x, y, dx, dy) in ((34, 34, 1, 1), (W - 34, 34, -1, 1), (34, H - 34, 1, -1), (W - 34, H - 34, -1, -1)):
        cv2.line(m, (x, y), (x + 90 * dx, y), 1.0, 10); cv2.line(m, (x, y), (x, y + 90 * dy), 1.0, 10)
    img = over(img, GOLDC, m)
    return comp(img, {'tl': LANT_TAG, 'tr': LANT_TAG_R, 'br': LANT_TAG_BR}[tag], 1.0)
def brackets(img, x0, y0, x1, y1, a=1.0, ln=46, col=GOLDC, th=5):
    m = np.zeros((H, W), np.float32)
    for (x, y, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        cv2.line(m, (int(x), int(y)), (int(x + sx * ln), int(y)), 1.0, th, cv2.LINE_AA); cv2.line(m, (int(x), int(y)), (int(x), int(y + sy * ln)), 1.0, th, cv2.LINE_AA)
    return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 5) * 0.8)[..., None] * col * a, 0, 1)
# the ghost: A Gun's own line art from the overhead-swing drawing (plain grey background -> exact cut-out)
def _swing_mask():
    p = G + 'layers/m_gun_swing.png'
    if os.path.exists(p) and os.path.getmtime(p) > os.path.getmtime(G + 'gun_swing.png'): return (cv2.imread(p, 0) > 127).astype(np.float32)
    im = IM['gun_swing']; b = np.concatenate([im[:12].reshape(-1, 3), im[-12:].reshape(-1, 3), im[:, :12].reshape(-1, 3), im[:, -12:].reshape(-1, 3)])
    bg = np.median(b, 0); d = np.abs(im - bg).max(2)
    m = (d > 0.075).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n > 1:
        big = st[1:, 4].max(); m = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 0.02 * big]).astype(np.uint8)
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(m, cs, -1, 1, -1)     # fill holes
    os.makedirs(G + 'layers', exist_ok=True); cv2.imwrite(p, m * 255)
    return m.astype(np.float32)
SWM = _swing_mask() if os.path.exists(G + 'gun_swing.png') else np.zeros((1024, 1536), np.float32)
def mk_ghost():
    ys, xs = np.nonzero(SWM)
    if len(xs) == 0: return None
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    e = edges_of(IM['gun_swing'], SWM, 30, 90)
    return e[y0:y1, x0:x1], SWM[y0:y1, x0:x1], IM['gun_swing'][y0:y1, x0:x1]
GHOST = mk_ghost()
def draw_ghost(img, cx_bottom, y_top, height, a=1.0, flip=False, col=GOLDC):
    if GHOST is None: return img
    e, m, _ = GHOST; s = height / e.shape[0]
    e = cv2.resize(e, None, fx=s, fy=s); m = cv2.resize(m, None, fx=s, fy=s)
    if flip: e = e[:, ::-1]; m = m[:, ::-1]
    h, w = e.shape; x0 = int(cx_bottom - w / 2); y0 = int(y_top)
    E2 = np.zeros((H, W), np.float32); M2 = np.zeros((H, W), np.float32)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xb <= xa or yb <= ya: return img
    E2[ya:yb, xa:xb] = e[ya - y0:yb - y0, xa - x0:xb - x0]; M2[ya:yb, xa:xb] = m[ya - y0:yb - y0, xa - x0:xb - x0]
    img = over(img, col, M2 * 0.22 * a)
    img = over(img, col, cv2.GaussianBlur(E2, (0, 0), 4) * 0.7 * a)
    return over(img, np.array([1.0, 0.95, 0.7], np.float32), E2 * a)
def paste_figure(img, cx_bottom, y_top, height, flip=False, lum=1.0):
    """the swing drawing's figure as an opaque cut-out (binary mask, 1 px edge) over img."""
    _, m, rgb = GHOST; s = height / m.shape[0]
    rgb = cv2.resize(rgb, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC); m = cv2.resize(m, None, fx=s, fy=s)
    if flip: rgb = rgb[:, ::-1]; m = m[:, ::-1]
    m = cv2.GaussianBlur((cv2.erode((m > 0.5).astype(np.uint8), np.ones((3, 3), np.uint8))).astype(np.float32), (0, 0), 0.8)
    h, w = m.shape; x0 = int(cx_bottom - w / 2); y0 = int(y_top)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xb <= xa or yb <= ya: return img
    out = img.copy(); a = m[ya - y0:yb - y0, xa - x0:xb - x0, None]
    out[ya:yb, xa:xb] = out[ya:yb, xa:xb] * (1 - a) + np.clip(rgb[ya - y0:yb - y0, xa - x0:xb - x0] * lum, 0, 1) * a
    return out
def down_arrow(img, x, y0, y1, t, a=1.0):
    """'from above': a gold arc + arrow head coming straight down, pulsing on twos."""
    m = np.zeros((H, W), np.float32); k = 0.5 + 0.5 * math.sin(twos(t) * 14)
    for i in range(3):
        yy = y0 + (y1 - y0) * (0.2 + 0.3 * i) + 26 * k
        cv2.line(m, (int(x - 70), int(yy - 52)), (int(x), int(yy)), 1.0, 13, cv2.LINE_AA); cv2.line(m, (int(x + 70), int(yy - 52)), (int(x), int(yy)), 1.0, 13, cv2.LINE_AA)
    return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 5) * 0.8)[..., None] * GOLDC * a, 0, 1)
def speed_lines_v(t, n=60, alpha=0.7, seed=3, col=(1, 1, 1)):
    r = np.random.default_rng(seed * 31 + fr(twos(t)))
    m = np.zeros((H, W), np.float32)
    for _ in range(n):
        x = r.uniform(0, W); y0 = r.uniform(-200, H); ln = r.uniform(200, 800); th = r.uniform(1, 4)
        cv2.line(m, (int(x), int(y0)), (int(x), int(y0 + ln)), 1.0, int(th), cv2.LINE_AA)
    return cv2.GaussianBlur(m, (0, 0), 0.8) * alpha, np.array(col, np.float32)
_GBLUR = cv2.GaussianBlur(IM['garage'], (0, 0), 16) * 0.55

# ------------------------------------------------------------------ screens drawn in code
def _lapscreen():
    """what her laptop shows: the phone's view of the garage (the four men), turned 90 degrees, pillarboxed like a sideways video call."""
    sw, sh = 1280, 800
    rot = cv2.rotate(IM['four'], cv2.ROTATE_90_CLOCKWISE)                       # 1024 wide x 1536 tall
    s = sh / rot.shape[0]; small = cv2.resize(rot, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    fill = cv2.resize(cv2.GaussianBlur(rot, (0, 0), 30), (sw, sh)) * 0.35
    x0 = (sw - small.shape[1]) // 2; fill[:, x0:x0 + small.shape[1]] = small
    im = Image.fromarray((np.clip(fill, 0, 1) * 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([24, 22, 330, 84], 14, fill=(20, 22, 30))
    dot(d, 54, 53, 10, (80, 210, 120)); d.text((78, 53), '视频通话  安守仁', font=font('hei', 30), fill=(235, 238, 245), anchor='lm')
    return np.array(im).astype(np.float32) / 255
LAPSCR = _lapscreen()
def quad_paste(img, tex, quad, erode=1, gain=1.0):
    h, w = tex.shape[:2]
    Mp = cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, h), (0, h)]), np.float32(quad))
    t_ = cv2.warpPerspective(tex, Mp, (img.shape[1], img.shape[0]), flags=cv2.INTER_AREA)
    m = np.zeros(img.shape[:2], np.uint8); cv2.fillConvexPoly(m, np.int32(quad), 255)
    if erode: m = cv2.erode(m, np.ones((erode * 2 + 1, erode * 2 + 1), np.uint8))
    a = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 0.8)[..., None]
    return img * (1 - a) + t_ * gain * a
IM['siyu_back'] = quad_paste(IM['siyu_back'], LAPSCR, LAPQ)
def _callscreen():
    uw, uh = 360, 740
    im = Image.new('RGB', (uw, uh), (30, 32, 46)); d = ImageDraw.Draw(im)
    for y in range(0, uh, 4): d.rectangle([0, y, uw, y + 4], fill=(28 + y // 40, 30 + y // 32, 44 + y // 24))
    d.ellipse([uw / 2 - 90, 150, uw / 2 + 90, 330], fill=(236, 214, 190)); d.text((uw / 2, 238), '丝', font=font('kai', 120), fill=(120, 70, 50), anchor='mm')
    d.text((uw / 2, 410), '刘丝雨', font=font('heavy', 64), fill=(255, 255, 255), anchor='mm')
    d.text((uw / 2, 480), '视频通话中', font=font('hei', 30), fill=(120, 220, 150), anchor='mm')
    d.ellipse([uw / 2 - 46, 590, uw / 2 + 46, 682], fill=(225, 70, 70))
    return np.array(im).astype(np.float32) / 255
if PHQ_SETUP: IM['setup'] = quad_paste(IM['setup'], _callscreen(), PHQ_SETUP, gain=0.9)
def scale_img(val, lit=1.0, s=760):
    """the bathroom scale from straight above (drawn in code): white body, grey display window, the number."""
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([8, 8, s - 8, s - 8], 70, fill=(236, 238, 240, 255), outline=(70, 80, 95, 255), width=8)
    d.rounded_rectangle([40, 40, s - 40, s - 40], 50, outline=(205, 210, 216, 255), width=4)
    for fx_ in (0.3, 0.7):       # two foot pads
        d.rounded_rectangle([s * fx_ - 95, s * 0.44, s * fx_ + 95, s * 0.9], 80, fill=(222, 226, 230, 255), outline=(196, 202, 210, 255), width=3)
    x0, y0, x1, y1 = s * 0.2, s * 0.1, s * 0.8, s * 0.34
    d.rounded_rectangle([x0, y0, x1, y1], 18, fill=(int(150 + 40 * lit), int(178 + 40 * lit), int(150 + 30 * lit), 255), outline=(60, 70, 70, 255), width=6)
    f = font('heavy', 128); fk = font('heavy', 60); tw = d.textlength(val, font=f)
    xx = (x0 + x1) / 2 - (tw + 100) / 2
    d.text((xx, (y0 + y1) / 2 - 4), val, font=f, fill=(24, 34, 30, 255), anchor='lm')
    d.text((xx + tw + 18, (y0 + y1) / 2 + 22), 'kg', font=fk, fill=(24, 34, 30, 255), anchor='lm')
    return np.array(im).astype(np.float32) / 255
_SCALE_SEQ = ['0.0', '238.5', '121.0', '172.5', '139.5', '156.0', '146.5', '151.5', '148.5', '150.5']   # v2: settles on 149.5 (was 112.5)
_SC = {}
def scale_tex(val, lit):
    if (val, lit) not in _SC: _SC[(val, lit)] = scale_img(val, lit)
    return _SC[(val, lit)]

# ------------------------------------------------------------------ particles / shadows
_CY, _CX = np.mgrid[0:H // 2, 0:W // 2].astype(np.float32)
def chalk_cloud(img, t, t0, ox, oy, s=1.0, n=46, seed=7):
    """a white chalk puff from the clap: soft puffs spreading and drifting up, on twos; an effect layer (smoke), nothing is displaced."""
    u = twos(t) - t0
    if u < 0: return img
    r = np.random.default_rng(seed); m = np.zeros((H // 2, W // 2), np.float32)
    for i in range(n):
        ang = r.uniform(0, 2 * math.pi); sp = r.uniform(120, 620) * s; rad0 = r.uniform(18, 60) * s; life = r.uniform(1.4, 3.2)
        if u > life: continue
        d = sp * (1 - math.exp(-u * 2.6)) / 2.6
        x = ox + math.cos(ang) * d * 1.25; y = oy + math.sin(ang) * d * 0.75 - 46 * u * s
        rad = rad0 * (1 + 1.6 * u); a = (1 - u / life) ** 1.3 * r.uniform(0.35, 0.8)
        sg = max(4.0, rad / 2 * 0.6)
        m += float(a) * 0.17 * np.exp(-((_CX - x / 2) ** 2 + (_CY - y / 2) ** 2) / (2 * sg * sg))      # soft additive puffs: no disc edges
    m = cv2.resize(m, (W, H))
    img = over(img, np.array([0.96, 0.96, 0.93], np.float32), np.clip(m * 1.1, 0, 0.72))
    if u < 0.12: img = flash(img, 0.18 * (1 - u / 0.12))
    return img
def big_shadow(img, k, cx=1250, top=40):
    """a huge head-and-shoulders shadow sliding in over the frame from screen right (multiply only)."""
    if k <= 0: return img
    m = np.zeros((H // 2, W // 2), np.float32); x = cx + (1 - ease_out(k)) * 1300
    cv2.ellipse(m, (int(x / 2), int((top + 250) / 2)), (170, 190), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
    cv2.ellipse(m, (int(x / 2), int((top + 1150) / 2)), (520, 420), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
    cv2.rectangle(m, (int(x / 2), 0), (W, H), 1.0, -1)
    m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 3.5), (W, H))
    return img * (1 - 0.74 * m[..., None])
def hit_frame(t, t0, seed=3, cx=W * 0.42, cy=H * 0.36):
    """row 11 impact frame, no bodies: white field, black focus lines and a jagged burst; frames 2-3 inverted."""
    f = int(round((t - t0) * FPS))
    img = np.ones((H, W, 3), np.float32)
    m, _ = focus_lines(t, 150, (0.22, 0.2), (0, 0, 0), 1.0, seed=seed, cx=cx, cy=cy, width=(5, 22))
    img = img * (1 - np.clip(m, 0, 1)[..., None])
    r = np.random.default_rng(seed + f // 2); pts = []
    for i in range(22):
        a = 2 * math.pi * i / 22; rr = (250 if i % 2 == 0 else 110) * r.uniform(0.8, 1.25)
        pts.append([cx + math.cos(a) * rr * 1.25, cy + math.sin(a) * rr])
    b = np.zeros((H, W), np.float32); cv2.fillPoly(b, [np.array(pts, np.int32)], 1.0, cv2.LINE_AA)
    img = img * (1 - b[..., None]) + np.array([1.0, 0.82, 0.25], np.float32) * b[..., None] if f >= 4 else img * (1 - b[..., None])
    if 2 <= f < 4: img = 1 - img
    return img

# ------------------------------------------------------------------ shots
def S_setup(t, t0):
    tt = t - t0; u = U('setup', t)
    img, M = view(IM['setup'], lerp(768, 790, u), 512, 1.0 + 0.03 * u)
    if t >= BLOOM:
        k = clamp01((t - BLOOM) / 0.6); px, py = pt(M, *PUCK_SETUP)
        h = holo_layer(t, px, py, 200 * M[0, 0] * (0.3 + 0.7 * ease_out(k)), a=min(1, k * 1.6), flare=max(0, 1 - (t - BLOOM) / 0.35))
        img = np.clip(img + h[..., None] * GOLDC, 0, 1)
    return img
def S_four(t, t0):
    tt = t - t0; u = U('four', t)
    img, M = view(IM['four'], 768, lerp(520, 500, u), 1.0 + 0.04 * u)
    sw = clamp01((t - SWEEP) / 0.9)
    if sw > 0:
        xx = np.arange(W, dtype=np.float32)[None, :]
        rev = np.clip((sw * (W + 300) - xx) / 160, 0, 1) * np.ones((H, 1), np.float32)
        img = lantern_feed(img, 'four', M, t, rev)
        if sw < 1:
            lx = sw * (W + 300) - 80; b = np.zeros((H, W), np.float32); cv2.line(b, (int(lx), 0), (int(lx), H), 1.0, 6, cv2.LINE_AA)
            img = np.clip(img + cv2.GaussianBlur(b, (0, 0), 12)[..., None] * GOLDC, 0, 1)
        for i, (x0, y0, x1, y1) in enumerate(FOUR_BOX):
            ti = SWEEP + 0.9 * (pt(M, x1, 0)[0] + 80) / (W + 300)
            if t >= ti:
                a = min(1, (t - ti) / 0.15); p0 = pt(M, x0, y0); p1 = pt(M, x1, y1)
                img = brackets(img, p0[0], p0[1], p1[0], p1[1], a)
                lay = rgba_layer(lambda im, d: (d.rounded_rectangle([p0[0] + 10, p0[1] + 10, p0[0] + 80, p0[1] + 64], 8, fill=(255, 205, 90, 255)),
                                                d.text((p0[0] + 45, p0[1] + 36), str(i + 1), font=font('heavy', 44), fill=(30, 20, 5, 255), anchor='mm')))
                img = comp(img, lay, a)
        img = lantern_frame(img, 'br')
        img = card_in(img, HUD_T4, t, HUD4, (380, 895))
    return img
def S_back(t, t0):
    u = smooth(clamp01((t - (L['02'] + 0.7)) / 1.5))
    img, M = view(IM['siyu_back'], lerp(BACK_A[0], BACK_B[0], u), lerp(BACK_A[1], BACK_B[1], u), lerp(BACK_A[2], BACK_B[2], u))
    return card_in(img, CARD_KAN, t, CARDK, (480, 700))
def S_rec(t, t0):
    img, M = cam('rec', t, 'siyu_rec', REC_A, REC_B, lid='03', sh=shake(t, TAPREC, 6, 0.2, 2))
    if 0 <= t - TAPREC < 0.3: img = emph_marks(img, *pt(M, *REC_TAP), 70, t, 1 - (t - TAPREC) / 0.3, col=(1, 1, 1))
    return rec(img, t) if t >= TAPREC else img
def S_charge(t, t0):
    tt = t - t0; u = (t - t0) / (DOWN0 - CHARGE0)
    bob = (0, abs(math.sin(twos(t) * math.pi / 0.3)) * 12)
    img, M = view(IM['pang_charge'], lerp(CH_A[0], CH_B[0], u), lerp(CH_A[1], CH_B[1], u), lerp(CH_A[2], CH_B[2], u ** 1.5), sh=bob)
    m_, c_ = focus_lines(t, 90, (0.72, 0.66), (1, 1, 1), 0.45, seed=4); img = over(img, c_, m_)
    return card_in(img, HUD_TRIP, t, HUDP, (460, 870))
def S_down(t, t0):
    tt = t - t0
    img, M = view(IM['pang_down'], DOWN_C[0], DOWN_C[1], DOWN_C[2] + 0.03 * U('down', t), sh=shake(t, t0, 36, 0.45, 5))
    if tt < 0.5: img = emph_marks(img, *pt(M, *DOWN_PT), 120, t, 1 - tt / 0.5, col=(1, 1, 1))
    return impact(img, t, t0, 2)
_SC_BG = cv2.GaussianBlur(IM['pang_down'], (0, 0), 12) * 0.5
def S_scale(t, t0):
    """insert, drawn in code: the scale's display jumps about and settles on 149.5 kg."""
    tt = t - t0
    img, M = view(_SC_BG, SCALE_PT[0], SCALE_PT[1], 2.0)
    if t < SETTLE: val = _SCALE_SEQ[min(len(_SCALE_SEQ) - 1, int(tt / (SETTLE - t0) * len(_SCALE_SEQ)))]; lit = 1.0
    else: val = '149.5'; lit = 1.0 if (t - SETTLE < 0.9 and int((t - SETTLE) / 0.15) % 2 == 1) else 0.4
    tex = scale_tex(val, lit); s = tex.shape[0]
    k = back_out(clamp01(tt / 0.25), 1.2); sc = (0.98 + 0.03 * clamp01(tt / 3.0)) * (0.9 + 0.1 * k)
    sh_ = shake(t, t0, 8, 0.3, 3) if t < SETTLE else shake(t, SETTLE, 5, 0.2, 4)
    Mx = cv2.getRotationMatrix2D((s / 2, s / 2), 4.0, sc); Mx[0, 2] += W / 2 - s / 2 + sh_[0]; Mx[1, 2] += 440 - s / 2 + sh_[1]
    lay = cv2.warpAffine(tex, Mx, (W, H), flags=cv2.INTER_LINEAR)
    shd = cv2.GaussianBlur(np.roll(np.roll(lay[..., 3], 16, 0), 12, 1), (0, 0), 14)[..., None] * 0.6
    img = img * (1 - shd)
    a = (lay[..., 3:4] > 0.5).astype(np.float32); a = cv2.GaussianBlur(a, (0, 0), 0.8)[..., None]
    img = img * (1 - a) + lay[..., :3] * np.array([0.82, 0.9, 1.0], np.float32) * a
    if t >= SETTLE: img = sparkle_glint(img, 1250, 200, t, SETTLE + 0.05, 70)
    return img
def S_note(t, t0):
    # opens close on his left hand (clipboard + Logan's folded glasses, kept safe), pulls back before he speaks: the caption band would hide the glasses
    u = smooth(clamp01((t - t0 - 0.35) / 0.85)); v = clamp01((t - t0 - 1.2) / 3.4)
    img, M = view(talk('shou_note', '06', t), lerp(NOTE_G[0], NOTE_A[0], u), lerp(NOTE_G[1], NOTE_A[1], u) + (NOTE_B[1] - NOTE_A[1]) * v, lerp(NOTE_G[2], NOTE_A[2], u) + (NOTE_B[2] - NOTE_A[2]) * v)
    return img
def S_step(t, t0):
    img, M = cam('step', t, 'gun_step', STEP_A, STEP_B, sh=shake(t, t0 + 0.1, 8, 0.25, 3))
    img = card_in(img, CARD_GUN, t, CARDG, (450, 160))
    return card_in(img, CARD_FEI, t, CARDF, (470, 380))
def _scan(t, t0, c, ghost_at, hud=True, k_dur=0.7):
    tt = t - t0
    img, M = view(IM['gun_step'], *c)
    img = lantern_feed(img, 'gun_step', M, t)
    k = clamp01((twos(t) - t0 - 0.15) / k_dur)
    gx, gy, gh = ghost_at
    img = draw_ghost(img, gx + 160 * (1 - ease_out(k)), gy, gh, a=0.95 * min(1, tt / 0.15))
    img = down_arrow(img, gx + ARROW_DX * gh, gy + 0.02 * gh, gy + gh * 0.75, t, min(1, tt / 0.3))
    img = lantern_frame(img, 'tr')
    return card_in(img, HUD_NEXT, t, t0 + (HUDN - SCAN0), (1450, 700)) if hud else img
def S_scan(t, t0): return _scan(t, t0, SCAN_C, GHOST_AT)
def S_ghost2(t, t0):
    c = (SCAN_C[0] - 40, SCAN_C[1] - 30, SCAN_C[2] * 1.12)
    return _scan(t, t0, c, (GHOST_AT[0] - 30, GHOST_AT[1] - 40, GHOST_AT[2] * 1.12), hud=False, k_dur=0.45)
def S_shout(t, t0):
    img, M = cam('shout', t, 'siyu_shout', SHOUT_A, SHOUT_B, sh=shake(t, L['09'] + wt('09', '上面'), 12, 0.35, 4))
    m_, c_ = focus_lines(t, alpha=0.4, seed=9, inner=(0.86, 0.8), col=(1.0, 0.97, 0.9)); img = over(img, c_, m_)
    return rec(img, t)
def S_phone(t, t0):
    img, M = cam('phone', t, 'logan_phone', PHONE_A, PHONE_B, lid='10')
    return card_in(img, CARD_MIAN, t, CARDS, (490, 220))
def S_swing(t, t0):
    tt = t - t0; u = tt / (HIT0 - SWING0)
    img, _ = view(_GBLUR, 768, 512, 1.0)
    hgt = 1130 + 520 * u
    img = paste_figure(img, W * 0.56, 30 - 110 * u, hgt)
    m_, c_ = speed_lines_v(t, 70, 0.75, 5); img = over(img, c_, m_)
    return img
def S_hit(t, t0): return hit_frame(t, t0)
def S_knee(t, t0):
    tt = t - t0
    img, M = view(IM['logan_knee'], KNEE_C[0], KNEE_C[1], KNEE_C[2] + 0.04 * U('knee', t), sh=shake(t, t0, 40, 0.5, 6))
    if tt < 0.6: img = emph_marks(img, *pt(M, *KNEE_PT), 110, t, 1 - tt / 0.6, col=(1, 1, 1))
    return img
def S_shut(t, t0):
    img, M = cam('shut', t, 'logan_shut', SHUT_A, SHUT_B)
    return vig(img, 0.5)
def S_dl(t, t0):
    tt = t - t0
    img, M = view(IM['dl_entry'], DL_C[0] + 30 * ease_out(tt / 0.4), DL_C[1], DL_C[2] + 0.05 * clamp01(tt / 1.4), sh=shake(t, t0, 20, 0.3, 8))
    m_, c_ = speed_lines_h(t, 55, 0.5, 7); img = over(img, c_, m_)
    return img
def S_farm(t, t0):
    img, M = view(IM['farm'], 768, 512, 1.0 + 0.05 * (t - t0) / 0.17)
    return flash(img, 0.25 * (1 - (t - t0) / 0.17), (1, 0.85, 0.4))
_SLAM_BG = cv2.GaussianBlur(IM['gun_hood'], (0, 0), 22) * 0.6
def S_slam(t, t0):
    """the slam happens off the drawings: one impact frame + focus / speed lines over the blurred landing drawing, then the result."""
    img, M = view(_SLAM_BG, 700, 540, 1.08, sh=shake(t, t0, 50, 0.4, 5))
    m_, c_ = focus_lines(t, 130, (0.3, 0.26), (1, 1, 1), 0.9, seed=33); img = over(img, c_, m_)
    m_, c_ = speed_lines_h(t, 70, 0.7, 9); img = over(img, c_, m_)
    return impact(img, t, t0, 2)
def S_hood(t, t0):
    tt = t - t0; u = smooth(clamp01((tt - 0.9) / 2.3))
    img, M = view(IM['gun_hood'], lerp(HOOD_A[0], HOOD_B[0], u), lerp(HOOD_A[1], HOOD_B[1], u), lerp(HOOD_A[2], HOOD_B[2], u), sh=shake(t, t0, 30, 0.5, 2))
    img = hazard(img, t, 0.9, lamps=HAZ_LAMPS, M=M)
    if tt > 2.2:
        px, py = pt(M, *PUCK_HOOD); img = sparkle_glint(img, px + 10, py - 30, t, HOOD0 + 2.25, 90); img = sparkle_glint(img, px - 40, py - 80, t, HOOD0 + 2.45, 50)
    return img
def S_stand(t, t0):
    img, M = cam('stand', t, 'logan_stand', STAND_A, STAND_B, lid='15')
    return hazard(img, t, 1.0)
def S_count(t, t0):
    img, M = cam('count', t, 'siyu_count', COUNT_A, COUNT_B, lid='16')
    return rec(img, t)
def S_shadow(t, t0):
    tt = t - t0
    img, M = cam('shadow', t, 'logan_stand', SHADOW_A, SHADOW_B)
    img = hazard(img, t, 1.0)
    return big_shadow(img, clamp01((tt - 0.35) / 1.3))
def S_big(t, t0):
    tt = t - t0
    img, M = cam('big', t, 'dashan_wide', BIG_A, BIG_B, sh=shake(t, CLAP, 14, 0.35, 3))
    img = hazard(img, t, 1.0)
    img = chalk_cloud(img, t, CLAP, *pt(M, *CLAP_PT), s=M[0, 0])
    return card_in(img, HUD_SLAP, t, HUDS, (440, 212))
def S_low(t, t0):
    img, M = cam('low', t, 'dashan_low', LOW_A, LOW_B, lid='18')
    img = hazard(img, t, 1.0)
    img = vig(img, 0.35)
    return card_in(img, CARD_LUN, t, CARDL, (960, 690))

FN = {'setup': S_setup, 'four': S_four, 'back': S_back, 'rec': S_rec, 'charge': S_charge, 'down': S_down, 'scale': S_scale, 'note': S_note, 'step': S_step,
      'scan': S_scan, 'shout': S_shout, 'phone': S_phone, 'swing': S_swing, 'hit': S_hit, 'knee': S_knee, 'shut': S_shut, 'ghost2': S_ghost2, 'dl': S_dl,
      'farm': S_farm, 'slam': S_slam, 'hood': S_hood, 'stand': S_stand, 'count': S_count, 'shadow': S_shadow, 'big': S_big, 'low': S_low}

def frame(t):
    name, t0 = shot_at(t)
    out = finish(FN[name](t, t0))
    return out * smooth(min(1.0, t / 0.35 + 0.35))        # short lift from 35% at the very start (no long black opening); hard cut at the end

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
