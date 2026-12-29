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


E1G = E1 + 'scene1/gen/'
KEYS = ['desk_wide', 'logan_call', 'logan_front', 'mum_porch', 'mum_phone', 'desk_plate', 'glasses_hand', 'logan_nog', 'puck_open', 'chip', 'lens', 'clamp',
        'palm', 'wear', 'alive', 'wry', 'pov_room']
def _ld(k):
    p = G + k + '.png'
    return rd(p) if os.path.exists(p) else np.full((1024, 1536, 3), 0.25, np.float32)
IM = {k: _ld(k) for k in KEYS}
IM['mum_phone'] = IM['mum_phone'][:, ::-1].copy()        # mirrored so the barn stays on the same side of her as in mum_porch (no text or readable prop in it; the ticket is code)
IM['farm'] = rd(E1G + 'farm.png'); IM['farm_t'] = patch_on(IM['farm'], 'cow_turn', E1G)
OPEN = {'logan_call': 'call_open', 'logan_front': 'front_open', 'mum_porch': 'mum_open', 'alive': 'alive_open', 'wry': 'wry_open'}
for k, pk in OPEN.items():
    IM[k + '_o'] = patch_on(IM[k], pk) if os.path.exists(G + f'layers/{pk}.png') else IM[k]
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


REFD = E + 'ref/'
GOLD3 = (255, 205, 90); HTXT = (255, 240, 200, 255)
def card_at(img, card, t, t0, xy, t1=None):
    if t < t0 or (t1 is not None and t >= t1): return img
    return card_in(img, card, t, t0, xy)
def hud_box(x, y, w, h, rows, en=None, col=GOLD3, icon=True, fs=62):
    """Lantern HUD panel (same drawing as ep03/scene2 hud_box).  a row is a list of items: str, ('dot',), ('colon',), ('pct', str[, red]), ('check',), ('cross',)."""
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 14, fill=(20, 14, 8, 224), outline=col + (255,), width=3)
        for (sx, sy) in ((x - 8, y - 8), (x + w + 8, y - 8), (x - 8, y + h + 8), (x + w + 8, y + h + 8)):
            dx = 30 if sx < x else -30; dy = 30 if sy < y else -30
            d.line([(sx, sy), (sx + dx, sy)], fill=col + (255,), width=4); d.line([(sx, sy), (sx, sy + dy)], fill=col + (255,), width=4)
        if icon: draw_lantern(d, x + 62, y + 72, 64, col + (255,), 4)
        cy = y + 70
        for r_i, row in enumerate(rows):
            cx = x + (124 if (r_i == 0 and icon) else 40); f = font('heavy', fs)
            for it in row:
                if isinstance(it, str):
                    d.text((cx, cy), it, font=f, fill=HTXT, anchor='lm'); cx += d.textlength(it, font=f)
                elif it[0] == 'dot': dot(d, cx + 26, cy + 2, 8, col + (255,)); cx += 52
                elif it[0] == 'colon': dot(d, cx + 16, cy - 15, 7, HTXT); dot(d, cx + 16, cy + 17, 7, HTXT); cx += 36
                elif it[0] == 'pct':
                    d.text((cx, cy), it[1], font=f, fill=(255, 110, 85, 255) if len(it) > 2 else col + (255,), anchor='lm'); cx += d.textlength(it[1], font=f)
                elif it[0] == 'py': d.text((cx + 22, cy + 2), it[1], font=font('song', 44), fill=(235, 220, 185, 255), anchor='lm'); cx += 22 + d.textlength(it[1], font=font('song', 44))
                elif it[0] == 'check': _check(d, x + w - 92, cy - 30, 54, (110, 220, 130, 255))
                elif it[0] == 'cross': _cross(d, x + w - 88, cy - 24, 46, (255, 110, 85, 255))
            cy += 88
        if en: d.text((x + 40, y + h - 40), en, font=font('song', 34), fill=(215, 200, 170, 255), anchor='lm')
    return rgba_layer(dr)
def brackets(img, x0, y0, x1, y1, a=1.0, ln=46, col=GOLDC, th=5):
    m = np.zeros((H, W), np.float32)
    for (x, y, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        cv2.line(m, (int(x), int(y)), (int(x + sx * ln), int(y)), 1.0, th, cv2.LINE_AA); cv2.line(m, (int(x), int(y)), (int(x), int(y + sy * ln)), 1.0, th, cv2.LINE_AA)
    return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 5) * 0.8)[..., None] * col * a, 0, 1)
def edges_of(img, mask=None, lo=40, hi=110):
    g = (cv2.cvtColor(np.clip(img, 0, 1), cv2.COLOR_RGB2GRAY) * 255).astype(np.uint8)
    e = cv2.Canny(cv2.GaussianBlur(g, (0, 0), 1.4), lo, hi)
    if mask is not None: e = e * (cv2.dilate(mask.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0)
    return cv2.dilate(e, np.ones((2, 2), np.uint8)).astype(np.float32) / 255
def quad_paste(img, tex, quad, erode=1, gain=1.0):
    h, w = tex.shape[:2]
    Mp = cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, h), (0, h)]), np.float32(quad))
    t_ = cv2.warpPerspective(tex, Mp, (img.shape[1], img.shape[0]), flags=cv2.INTER_AREA)
    m = np.zeros(img.shape[:2], np.uint8); cv2.fillConvexPoly(m, np.int32(quad), 255)
    if erode: m = cv2.erode(m, np.ones((erode * 2 + 1, erode * 2 + 1), np.uint8))
    a = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 0.8)[..., None]
    return img * (1 - a) + t_ * gain * a

# ------------------------------------------------------------------ camera table + measured points (overridden by cams.py)
C = dict(
    est=((768, 512, 1.0), (700, 500, 1.1)), l04=((768, 470, 1.0), (760, 440, 1.07)), l06=((640, 380, 1.3), (630, 360, 1.38)),
    cow=((800, 560, 1.1), (900, 640, 1.5)), lis7=((768, 420, 1.25), (768, 410, 1.3)), l08=((768, 440, 1.15), (768, 425, 1.22)),
    l09=((768, 430, 1.3), (760, 440, 1.36)), l11=((768, 440, 1.2), (768, 420, 1.34)), puck9=((768, 520, 1.25), (768, 520, 1.4)),
    gl13=((768, 512, 1.0), (790, 500, 1.08)), nog=((768, 440, 1.1), (768, 430, 1.16)), nog2=((768, 420, 1.35), (768, 410, 1.45)),
    pk14=((768, 520, 1.55), (768, 520, 1.65)), pk14b=((768, 520, 1.65), (768, 520, 1.95)),
    mo1=((768, 512, 1.0), (768, 512, 1.07)), mo2=((768, 512, 1.07), (768, 512, 1.0)), mo3=((768, 512, 1.0), (768, 512, 1.07)), mo4=((768, 512, 1.07), (768, 512, 1.0)),
    palm=((768, 512, 1.0), (768, 480, 1.1)), wear=((768, 460, 1.05), (768, 440, 1.14)), alive=((768, 440, 1.1), (768, 430, 1.18)),
    hud19=((520, 512, 1.25), (540, 512, 1.3)), l20=((768, 440, 1.12), (768, 425, 1.22)), hud21=((1010, 512, 1.25), (1000, 512, 1.3)),
    l21=((768, 430, 1.3), (768, 425, 1.36)))
MUM_C = (768, 590, 1.0); TICK_C = (768, 560, 1.0)
SV_X, SV_W, SV_H = 388, 760, 428; SV_Y0, SV_Y1 = 190, -52          # self-view crop of logan_front: full face -> forehead and the top rim of the glasses
PHQ = [(396, 150), (746, 150), (761, 880), (411, 885)]             # mum_phone (mirrored) screen quad: tl, tr, br, bl
PUCK_DESK = (768, 560, 0.62, -8); PUCK_GH = (1150, 760, 0.42, 10)  # puck sprite on desk_plate / glasses_hand: cx, cy, scale, rot
LENS13 = [(700, 300), (900, 300), (900, 420), (700, 420)]
LENS_A = [[(600, 380), (740, 380), (740, 470), (600, 470)], [(800, 380), (940, 380), (940, 470), (800, 470)]]
LENS_W = LENS_A
CHAIR = [(900, 250), (1400, 250), (1400, 950), (900, 950)]
AVA = (850, 420, 250)
_cp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cams.py')
if os.path.exists(_cp): exec(open(_cp).read())
def cam(name, t, key, lid=None, sh=(0, 0), ease=True, img=None, cn=None):
    a, b = C[cn or name]
    u = U(name, t) if ease else (t - shot_start(name)) / (shot_end(name) - shot_start(name))
    src = img if img is not None else (talk(key, lid, t) if lid else IM[key])
    return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), sh=sh)

# ------------------------------------------------------------------ the crushed puck: ONE drawing (ep04/ref/crushed_puck.png, three-quarter view), reused as a rigid opaque cutout
def _puck():
    im = rd(REFD + 'crushed_puck.png')[330:700, 600:1090]
    lum = im.mean(2); m = (lum < 0.37).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); c = max(cs, key=cv2.contourArea)
    a = np.zeros(m.shape, np.uint8); cv2.drawContours(a, [c], -1, 1, -1)
    a = cv2.erode(a, np.ones((3, 3), np.uint8))
    return im, a.astype(np.float32)
PUCK_RGB, PUCK_A = _puck()
def puck_on(src, cx, cy, s, rot, warm=(1.5, 1.22, 0.8), gain=1.0):
    """bake the puck cutout into a 1536x1024 drawing (source space): contact shadow, lamp-warmed, binary alpha with a ~1 px edge."""
    h, w = PUCK_RGB.shape[:2]; Hs, Ws = src.shape[:2]
    Mx = cv2.getRotationMatrix2D((w / 2, h / 2), rot, s); Mx[0, 2] += cx - w / 2; Mx[1, 2] += cy - h / 2
    rgb = cv2.warpAffine(PUCK_RGB, Mx, (Ws, Hs), flags=cv2.INTER_AREA); a = cv2.warpAffine(PUCK_A, Mx, (Ws, Hs), flags=cv2.INTER_AREA)
    a = _bin_alpha(a > 0.5, 0.8)
    sh = cv2.GaussianBlur(np.roll(np.roll(a[..., 0], int(8 * s + 3), 0), int(10 * s + 3), 1), (0, 0), 7 * s + 3)[..., None] * 0.7
    out = src * (1 - sh)
    return out * (1 - a) + np.clip(rgb * np.array(warm, np.float32) * gain, 0, 1) * a
IM['desk_puck'] = puck_on(IM['desk_plate'], *PUCK_DESK)
IM['gh_puck'] = puck_on(IM['glasses_hand'], *PUCK_GH, gain=0.9)

# ------------------------------------------------------------------ cards
CARD_SIYU = pair_card(60, 40, 800, '丝雨', 'Sīyǔ', '1st tone, 3rd tone', '"See you"', '', '= goodbye (English)', gsz=112, bsz=64)
CARD_XIU = word_card(1080, 60, 760, '修', 'xiū', 'to repair, to fix', hsz=120, h=190)
HUD_FIX = hud_box(1010, 360, 850, 300, [['修好了', ('py', 'xiū hǎo le'), ('check',)], ['活了', ('py', 'huó le'), ('cross',)]], None, icon=False, fs=70)
def _hudfix_en():
    def dr(im, d):
        d.text((1010 + 40, 360 + 124), '= fixed, repaired', font=font('song', 34), fill=(215, 200, 170, 255), anchor='lm')
        d.text((1010 + 40, 360 + 212 + 44), '= came to life (people, animals)', font=font('song', 34), fill=(215, 200, 170, 255), anchor='lm')
    return rgba_layer(dr)
def _mk_hudfix():
    x, y, w, h = 1000, 430, 870, 330; col = GOLD3
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 14, fill=(20, 14, 8, 232), outline=col + (255,), width=3)
        for (sx, sy) in ((x - 8, y - 8), (x + w + 8, y - 8), (x - 8, y + h + 8), (x + w + 8, y + h + 8)):
            dx = 30 if sx < x else -30; dy = 30 if sy < y else -30
            d.line([(sx, sy), (sx + dx, sy)], fill=col + (255,), width=4); d.line([(sx, sy), (sx, sy + dy)], fill=col + (255,), width=4)
        f = font('heavy', 84)
        d.text((x + 40, y + 66), '修好了', font=f, fill=col + (255,), anchor='lm'); tx = x + 40 + d.textlength('修好了', font=f) + 26
        d.text((tx, y + 50), 'xiū hǎo le', font=font('song', 46), fill=HTXT, anchor='lm'); d.text((tx, y + 100), '= fixed, repaired', font=font('song', 34), fill=(215, 200, 170, 255), anchor='lm')
        _check(d, x + w - 96, y + 36, 58, (110, 220, 130, 255))
        d.line([(x + 30, y + 162), (x + w - 30, y + 162)], fill=(120, 96, 44, 255), width=3)
        f2 = font('heavy', 72); grey = (170, 150, 120, 255)
        d.text((x + 40, y + 236), '活了', font=f2, fill=grey, anchor='lm'); bw = d.textlength('活了', font=f2); tx = x + 40 + bw + 26
        d.line([(x + 34, y + 240), (x + 46 + bw, y + 240)], fill=(255, 110, 85, 255), width=6)
        d.text((tx, y + 220), 'huó le', font=font('song', 42), fill=grey, anchor='lm'); d.text((tx, y + 268), '= came to life (people, animals)', font=font('song', 32), fill=grey, anchor='lm')
        _cross(d, x + w - 90, y + 212, 48, (255, 110, 85, 255))
    return rgba_layer(dr)
HUD_FIX = _mk_hudfix()
HUD_CHAIR = hud_box(70, 70, 860, 210, [['椅子', ('dot',), '预测', ('colon',), '会响', ('dot',), ('pct', '99%')]], 'chair · prediction: will squeak · 99%')

# ------------------------------------------------------------------ laptop screens drawn in code: desktop reminder, incoming call, the call window, call ended
def bezel(img):
    m = np.ones((H, W), np.float32); cv2.rectangle(m, (22, 22), (W - 23, H - 23), 0.0, -1)
    return over(img, np.array([0.02, 0.02, 0.025], np.float32), cv2.GaussianBlur(m, (0, 0), 1.2))
def _grad(c0, c1):
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    return np.ones((H, W, 3), np.float32) * (np.array(c0, np.float32) * (1 - yy) + np.array(c1, np.float32) * yy)
DESK_BG = _grad((0.06, 0.08, 0.15), (0.03, 0.035, 0.07))
def _wall():
    def dr(im, d): draw_lantern(d, W / 2, H / 2 - 40, 360, (255, 205, 90, 255), 10)
    return rgba_layer(dr)
WALL_L = _wall()
def _toast():
    x, y, w, h = 1040, 70, 810, 250
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 26, fill=(0, 0, 0, 120))
        d.rounded_rectangle([x, y, x + w, y + h], 26, fill=(244, 244, 248, 250))
        d.rounded_rectangle([x, y, x + 16, y + h], 8, fill=(230, 120, 60, 255))
        bx, by = x + 86, y + 76                                   # bell, drawn as shapes
        d.pieslice([bx - 30, by - 34, bx + 30, by + 26], 180, 360, fill=(230, 120, 60, 255)); d.rectangle([bx - 30, by - 4, bx + 30, by + 14], fill=(230, 120, 60, 255))
        d.rounded_rectangle([bx - 40, by + 12, bx + 40, by + 24], 6, fill=(230, 120, 60, 255)); d.ellipse([bx - 9, by + 26, bx + 9, by + 44], fill=(230, 120, 60, 255))
        d.text((x + 150, y + 74), '提醒', font=font('heavy', 62), fill=(230, 120, 60, 255), anchor='lm')
        f = font('heavy', 72); d.text((x + 50, y + 176), '签证到期', font=f, fill=(30, 30, 38, 255), anchor='lm'); cx = x + 50 + d.textlength('签证到期', font=f)
        dot(d, cx + 26, y + 178, 8, (120, 120, 130, 255)); cx += 52
        d.text((cx, y + 176), '还有', font=f, fill=(30, 30, 38, 255), anchor='lm'); cx += d.textlength('还有', font=f)
        d.text((cx + 6, y + 176), '47', font=f, fill=(215, 60, 50, 255), anchor='lm'); cx += d.textlength('47', font=f) + 12
        d.text((cx, y + 176), '天', font=f, fill=(30, 30, 38, 255), anchor='lm')
    return rgba_layer(dr)
TOAST = _toast()
_LF = None
def lf_pad():
    global _LF
    if _LF is None:
        im = IM['logan_front']; top = cv2.GaussianBlur(im[:6], (0, 0), 12).mean(0, keepdims=True)
        _LF = np.vstack([np.repeat(top, 260, 0), im])
    return _LF
def sv_tex(y0, w, h, xs=SV_X, ws=SV_W, hs=SV_H, dim=1.0):
    """what the laptop camera sees of him: a window (ws x hs source px at xs, y0) of logan_front, resized to w x h.  y0 slides up as the lid tips back (a camera move on a held drawing)."""
    src = lf_pad(); yy = y0 + 260
    Mx = np.array([[w / ws, 0, -xs * w / ws], [0, h / hs, -yy * h / hs]], np.float32)
    return cv2.warpAffine(src, Mx, (int(w), int(h)), flags=cv2.INTER_AREA) * dim
def rrect_mask(w, h, r):
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=255)
    return np.array(m).astype(np.float32)[..., None] / 255
def put(img, tex, x, y, r=14, border=None):
    h, w = tex.shape[:2]; x, y = int(round(x)), int(round(y))
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return img
    m = rrect_mask(w, h, r)[y0 - y:y1 - y, x0 - x:x1 - x]; t_ = tex[y0 - y:y1 - y, x0 - x:x1 - x]
    if border:
        bw, bc = border; inner = np.zeros((h, w, 1), np.float32); inner[bw:h - bw, bw:w - bw] = rrect_mask(w - 2 * bw, h - 2 * bw, max(2, r - bw))
        inner = inner[y0 - y:y1 - y, x0 - x:x1 - x]; t_ = t_ * inner + np.array(bc, np.float32) * (1 - inner)
    img[y0:y1, x0:x1] = img[y0:y1, x0:x1] * (1 - m) + t_ * m
    return img
def _mic(d, x, y, s, col):
    d.rounded_rectangle([x - s * 0.22, y - s * 0.5, x + s * 0.22, y + s * 0.12], s * 0.22, fill=col)
    d.arc([x - s * 0.4, y - s * 0.3, x + s * 0.4, y + s * 0.38], 0, 180, fill=col, width=max(3, int(s * 0.1))); d.line([(x, y + s * 0.38), (x, y + s * 0.6)], fill=col, width=max(3, int(s * 0.1)))
def _camicon(d, x, y, s, col):
    d.rounded_rectangle([x - s * 0.5, y - s * 0.3, x + s * 0.2, y + s * 0.3], s * 0.1, fill=col); d.polygon([(x + s * 0.24, y), (x + s * 0.55, y - s * 0.28), (x + s * 0.55, y + s * 0.28)], fill=col)
def _handset(s, col, rot):
    im = Image.new('RGBA', (s * 2, s * 2), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.arc([s * 0.45, s * 0.7, s * 1.55, s * 1.9], 200, 340, fill=col, width=int(s * 0.2))
    dd.rounded_rectangle([s * 0.36, s * 0.86, s * 0.74, s * 1.2], 8, fill=col); dd.rounded_rectangle([s * 1.26, s * 0.86, s * 1.64, s * 1.2], 8, fill=col)
    return im.rotate(rot, resample=Image.BICUBIC)
SVR = (1470, 56, 380, 214)                                       # self-view window on screen: x, y, w, h
def chrome(K, secs):
    """call-window furniture at K x scale: frame with a rounded hole, name pill, timer, buttons (the self-view is added by the caller)."""
    w, h = int(W * K), int(H * K)
    def dr(im, d):
        d.rectangle([0, 0, w, h], fill=(14, 15, 20, 255)); d.rounded_rectangle([30 * K, 24 * K, (W - 30) * K, (H - 24) * K], 30 * K, fill=(0, 0, 0, 0))
        d.rounded_rectangle([64 * K, 54 * K, 420 * K, 136 * K], 41 * K, fill=(10, 10, 14, 190))
        dot(d, 104 * K, 95 * K, 11 * K, (90, 210, 120, 255)); d.text((134 * K, 93 * K), '妈妈', font=font('heavy', int(46 * K)), fill=(255, 255, 255, 255), anchor='lm')
        d.text((396 * K, 95 * K), f'{secs // 60:02d}:{secs % 60:02d}', font=font('hira', int(36 * K)), fill=(225, 228, 235, 255), anchor='rm')
        for i, (colr, ic) in enumerate((((40, 42, 52, 220), 'mic'), ((40, 42, 52, 220), 'cam'), ((225, 70, 70, 255), 'end'))):
            if K != 1.0: continue                                 # punch-in on the self-view: the lower buttons would sit under the caption band
            cx_, cy_ = 1800 * K, (360 + i * 96) * K; r = 38 * K
            d.ellipse([cx_ - r, cy_ - r, cx_ + r, cy_ + r], fill=colr)
            if ic == 'mic': _mic(d, cx_, cy_, 44 * K, (255, 255, 255, 255))
            elif ic == 'cam': _camicon(d, cx_, cy_, 44 * K, (255, 255, 255, 255))
            else: hs = _handset(int(30 * K), (255, 255, 255, 255), 0); im.paste(hs, (int(cx_ - 30 * K), int(cy_ - 34 * K)), hs)
    return rgba_layer(dr, (w, h))
_CH = {}
def call_ui(t, mum, mc, svy, K=1.0, F=(0, 0), Cc=(0, 0)):
    """the video-call window.  mum = her drawing, mc = camera on it (cx, cy, zoom); svy = self-view crop top (source px).  K, F, Cc: punch-in (screen p -> (p - F) * K + Cc)."""
    secs = max(0, int(t - CALL0)); kq = (round(K, 3), secs)
    if kq not in _CH:
        if len(_CH) > 6: _CH.clear()
        _CH[kq] = chrome(K, secs)
    ox, oy = Cc[0] - F[0] * K, Cc[1] - F[1] * K
    k = W / mum.shape[1] * mc[2]; cx = min(max(mc[0], W / 2 / k), mum.shape[1] - W / 2 / k); cy = min(max(mc[1], H / 2 / k), mum.shape[0] - H / 2 / k)
    Mx = np.array([[k * K, 0, (W / 2 - k * cx) * K + ox], [0, k * K, (H / 2 - k * cy) * K + oy]], np.float32)
    img = cv2.warpAffine(mum, Mx, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    ch = _CH[kq]; x0, y0 = int(round(-ox)), int(round(-oy))
    if K == 1.0: lay = ch
    else:
        lay = np.zeros((H, W, 4), np.float32); lay[..., :3] = 0.06; lay[..., 3] = 1
        sx0, sy0 = max(0, x0), max(0, y0); sx1, sy1 = min(ch.shape[1], x0 + W), min(ch.shape[0], y0 + H)
        lay[sy0 - y0:sy1 - y0, sx0 - x0:sx1 - x0] = ch[sy0:sy1, sx0:sx1]
    img = img * (1 - lay[..., 3:4]) + lay[..., :3] * lay[..., 3:4]
    sx, sy, sw, sh_ = SVR
    img = put(img, sv_tex(svy, sw * K, sh_ * K), sx * K + ox, sy * K + oy, int(16 * K), border=(max(3, int(4 * K)), (0.92, 0.93, 0.96)))
    return img, Mx
def mum_talk(t, *ids):
    for lid in ids:
        if flap(lid, t): return IM['mum_porch_o']
    return IM['mum_porch']
def _ava(r):
    cx, cy, rs = AVA
    c = cv2.resize(IM['mum_porch'][cy - rs:cy + rs, cx - rs:cx + rs], (2 * r, 2 * r), interpolation=cv2.INTER_AREA)
    m = np.zeros((2 * r, 2 * r), np.float32); cv2.circle(m, (r, r), r - 2, 1.0, -1, cv2.LINE_AA)
    return c, m[..., None]
def ring_ui(t):
    img = _grad((0.07, 0.075, 0.1), (0.04, 0.042, 0.06))
    pv = sv_tex(60, 1060, 596, xs=268, ws=1000, hs=563, dim=0.8)                 # he sees himself in the dark preview window
    img = put(img, pv, 70, 96, 24, border=(4, (0.3, 0.31, 0.36)))
    r = 120; c, m = _ava(r); ax, ay = 1530, 230
    pul = 0.5 + 0.5 * math.sin(twos(t) * 9)
    def dr(im, d):
        d.rounded_rectangle([96, 120, 350, 190], 35, fill=(10, 10, 14, 180)); d.text((223, 153), '我的画面', font=font('hei', 36), fill=(225, 228, 235, 255), anchor='mm')
        d.ellipse([ax - r - 10 - 22 * pul, ay - r - 10 - 22 * pul, ax + r + 10 + 22 * pul, ay + r + 10 + 22 * pul], outline=(120, 200, 140, 255), width=5)
        d.text((ax, 440), '妈妈', font=font('heavy', 120), fill=(255, 255, 255, 255), anchor='mm')
        d.text((ax, 548), '视频通话', font=font('hei', 56), fill=(200, 205, 220, 255), anchor='mm')
        f = font('hei', 50); w_ = d.textlength('来电', font=f); x0 = ax - (w_ + 96) / 2
        d.text((x0, 626), '来电', font=f, fill=(120, 200, 140, 255), anchor='lm')
        for i in range(3):
            if i <= int(twos(t) * 3) % 3: d.ellipse([x0 + w_ + 24 + i * 26 - 6, 632, x0 + w_ + 24 + i * 26 + 6, 644], fill=(120, 200, 140, 255))
        for cx_, col, rot in ((ax - 120, (225, 70, 70, 255), 0), (ax + 120, (70, 185, 120, 255), 135)):
            d.ellipse([cx_ - 62, 700, cx_ + 62, 824], fill=col); hs = _handset(46, (255, 255, 255, 255), rot); im.paste(hs, (int(cx_ - 46), 762 - 52), hs)
    img = comp(img, rgba_layer(dr), 1.0)
    img[ay - r:ay + r, ax - r:ax + r] = img[ay - r:ay + r, ax - r:ax + r] * (1 - m) + c * m
    return bezel(img)
def ended_ui(t):
    img = _grad((0.05, 0.052, 0.07), (0.025, 0.026, 0.04)); r = 120; c, m = _ava(r); ax, ay = W // 2, 300; secs = int(HANG - CALL0)
    img[ay - r:ay + r, ax - r:ax + r] = img[ay - r:ay + r, ax - r:ax + r] * (1 - m) + c * 0.55 * m
    def dr(im, d):
        d.text((ax, 510), '妈妈', font=font('heavy', 110), fill=(235, 235, 240, 255), anchor='mm')
        d.text((ax, 640), '通话结束', font=font('hei', 76), fill=(230, 120, 110, 255), anchor='mm')
        d.text((ax, 730), f'{secs // 60:02d}:{secs % 60:02d}', font=font('hira', 48), fill=(150, 156, 176, 255), anchor='mm')
    return bezel(comp(img, rgba_layer(dr), 1.0))
def _ticket():
    """everything that must be read sits in the top 3/4 of the screen, above the caption band; the bottom is grey fine-print bars (shapes)."""
    tw, th = 520, 1092; im = Image.new('RGB', (tw, th), (244, 246, 250)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, tw, 150], fill=(52, 96, 170))
    px, py_ = tw / 2, 78                                           # a small plane, drawn as shapes
    d.polygon([(px - 70, py_ + 8), (px + 60, py_ - 8), (px + 78, py_), (px + 60, py_ + 8)], fill=(255, 255, 255))
    d.polygon([(px - 10, py_), (px - 44, py_ - 46), (px - 26, py_ - 46), (px + 24, py_ - 4)], fill=(255, 255, 255)); d.polygon([(px - 10, py_), (px - 44, py_ + 46), (px - 26, py_ + 46), (px + 24, py_ + 4)], fill=(255, 255, 255))
    d.polygon([(px - 70, py_ + 4), (px - 86, py_ - 24), (px - 74, py_ - 24), (px - 54, py_)], fill=(255, 255, 255))
    f = font('heavy', 86); d.text((tw / 2, 232), '新海', font=f, fill=(24, 26, 34), anchor='mm')
    d.line([(tw / 2, 292), (tw / 2, 340)], fill=(52, 96, 170), width=12); d.polygon([(tw / 2 - 28, 334), (tw / 2 + 28, 334), (tw / 2, 372)], fill=(52, 96, 170))
    d.text((tw / 2, 432), '爱荷华', font=f, fill=(24, 26, 34), anchor='mm')
    d.rounded_rectangle([tw / 2 - 110, 496, tw / 2 + 110, 582], 43, fill=(255, 236, 200), outline=(230, 150, 40), width=5); d.text((tw / 2, 537), '单程', font=font('heavy', 56), fill=(200, 110, 10), anchor='mm')
    d.text((tw / 2, 690), '$900', font=font('heavy', 150), fill=(215, 60, 50), anchor='mm')
    d.line([(40, 800), (tw - 40, 800)], fill=(205, 210, 220), width=4)
    for i, wd in enumerate((0.8, 0.62, 0.72, 0.5)): d.rounded_rectangle([50, 838 + i * 52, 50 + (tw - 100) * wd, 858 + i * 52], 10, fill=(214, 218, 228))
    return np.array(im).astype(np.float32) / 255
TICKET = _ticket()

# ------------------------------------------------------------------ HUD pieces (his point of view)
def hud_frame(img, a=1.0):
    """what every POV shot carries: thin gold corner marks and the small lantern icon + 灯 top left."""
    m = np.zeros((H, W), np.float32)
    for (x, y, dx, dy) in ((40, 40, 1, 1), (W - 40, 40, -1, 1), (40, H - 40, 1, -1), (W - 40, H - 40, -1, -1)):
        cv2.line(m, (x, y), (x + 80 * dx, y), 1.0, 5, cv2.LINE_AA); cv2.line(m, (x, y), (x, y + 80 * dy), 1.0, 5, cv2.LINE_AA)
    img = np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 5) * 0.7)[..., None] * GOLDC * a, 0, 1)
    return comp(img, ICON_L, a)
ICON_L = rgba_layer(lambda im, d: (draw_lantern(d, 112, 124, 70, GOLD, 5), d.text((166, 122), '灯', font=font('hira', 46), fill=GOLD, anchor='lm')))
def glow_layer(img, lay, a=1.0, g=0.5):
    """a code HUD layer with a soft gold bloom behind it."""
    al = lay[..., 3] * a
    img = np.clip(img + cv2.GaussianBlur(al, (0, 0), 9)[..., None] * GOLDC * g * 0.5, 0, 1)
    return comp(img, lay, a)
def dots3(d, x, y, n, r=6, gap=26, col=GOLD):
    for i in range(n): d.ellipse([x + i * gap - r, y - r, x + i * gap + r, y + r], fill=col)
def typed(s, k): return s[:max(0, min(len(s), int(k)))]
def status_corner(img, t):
    """bottom left, above the caption band: 钱够：N天 · 签证：N天 [· 已过零点].  Writes itself from STAT0; the numbers tick over at TICK_Q / TICK_V."""
    if t < STAT0: return img
    q = '8' if t >= TICK_Q else '9'; v = '46' if t >= TICK_V else '47'
    segs = [('钱够', 0), ('colon', 0), (q, 1 if TICK_Q <= t < TICK_Q + 0.5 else 0), ('天', 0), ('dot', 0), ('签证', 0), ('colon', 0), (v, 1 if TICK_V <= t < TICK_V + 0.5 else 0), ('天', 0)]
    if t >= MIDN: segs += [('dot', 0), ('已过零点', 2)]
    n = int((twos(t) - STAT0) / 0.07) + 1
    x, y, hgt = 64, 742, 76; f = font('heavy', 46)
    def dr(im, d):
        cx = x + 84; shown = 0; items = []
        for s_, fl in segs:
            if shown >= n and t < MIDN: break
            shown += 1 if s_ in ('colon', 'dot') else len(s_)
            items.append((s_, fl))
        wtot = 84
        for s_, fl in items: wtot += 30 if s_ == 'colon' else (48 if s_ == 'dot' else d.textlength(s_, font=f) + 2)
        d.rounded_rectangle([x, y, x + wtot + 26, y + hgt], 12, fill=(20, 14, 8, 215), outline=GOLD, width=3)
        draw_lantern(d, x + 44, y + hgt / 2 - 3, 40, GOLD, 3)
        for s_, fl in items:
            if s_ == 'colon': dot(d, cx + 12, y + hgt / 2 - 11, 5, HTXT); dot(d, cx + 12, y + hgt / 2 + 13, 5, HTXT); cx += 30
            elif s_ == 'dot': dot(d, cx + 24, y + hgt / 2 + 1, 6, GOLD); cx += 48
            else:
                col = (255, 255, 255, 255) if fl == 1 else (GOLD if (s_.isdigit() or fl == 2) else HTXT)
                d.text((cx, y + hgt / 2), s_, font=f, fill=col, anchor='lm'); cx += d.textlength(s_, font=f) + 2
    return glow_layer(img, rgba_layer(dr), 1.0, 0.5)
def lens_gold(img, M, polys, t, a=1.0):
    """gold HUD light on both lenses (additive, inside the measured lens shapes only): a soft wash, a few short text-like bars, a slow sweep."""
    lm = np.zeros((H, W), np.float32); bars = np.zeros((H, W), np.float32)
    for pi, poly in enumerate(polys):
        p = np.array([pt(M, x, y) for x, y in poly], np.float32); one = np.zeros((H, W), np.float32)
        cv2.fillPoly(one, [p.astype(np.int32)], 1.0, cv2.LINE_AA); lm = np.maximum(lm, one)
        x0, y0 = p.min(0); x1, y1 = p.max(0); wd, hg = x1 - x0, y1 - y0
        r = np.random.default_rng(pi * 7 + int(twos(t) * 3))
        for i in range(3):
            yy = y0 + hg * (0.28 + 0.2 * i); ln = wd * (0.25 + 0.3 * r.uniform())
            cv2.line(bars, (int(x0 + wd * 0.14), int(yy)), (int(x0 + wd * 0.14 + ln), int(yy)), 1.0, max(2, int(hg * 0.05)), cv2.LINE_AA)
    lm = cv2.GaussianBlur(lm, (0, 0), 1.2); wash = lm * (0.2 + 0.05 * math.sin(twos(t) * 5))
    add = (wash + cv2.GaussianBlur(bars, (0, 0), 1.0) * lm * 0.55)[..., None] * GOLDC * a
    return np.clip(img + add, 0, 1)
def glint13(img, M, t):
    u = (t - GLINT) / 0.6
    if u < 0 or u > 1.25: return img
    poly = np.array([pt(M, x, y) for x, y in LENS13], np.float32)
    lm = np.zeros((H, W), np.float32); cv2.fillPoly(lm, [poly.astype(np.int32)], 1.0, cv2.LINE_AA)
    x0, x1 = poly[:, 0].min(), poly[:, 0].max(); y0, y1 = poly[:, 1].min(), poly[:, 1].max(); wd = x1 - x0
    m = np.zeros((H, W), np.float32)
    if u <= 1:
        xc = x0 - 0.2 * wd + 1.4 * wd * smooth(u); sl = 0.45 * (y1 - y0)
        for off, th, a in ((0, max(5, int(wd * 0.09)), 1.0), (wd * 0.14, max(2, int(wd * 0.03)), 0.7)):
            cv2.line(m, (int(xc + off + sl), int(y0 - 10)), (int(xc + off - sl), int(y1 + 10)), a, th, cv2.LINE_AA)
        m = cv2.GaussianBlur(m, (0, 0), 1.5) * lm
        img = np.clip(img + (m * 0.95 + cv2.GaussianBlur(m, (0, 0), 7) * 0.5 * lm)[..., None] * GOLDC, 0, 1)
    if 0.75 <= u <= 1.25:
        k = (u - 0.75) / 0.5; s_ = np.zeros((H, W), np.float32); star(s_, x1 - wd * 0.08, y0 + (y1 - y0) * 0.22, 46 * math.sin(math.pi * k), 0.0)
        img = np.clip(img + (s_ + cv2.GaussianBlur(s_, (0, 0), 5) * 0.8)[..., None] * GOLDC, 0, 1)
    return img
def gold_star(img, x, y, t, t0, s=46):
    u = (t - t0) / 0.5
    if u < 0 or u > 1: return img
    m = np.zeros((H, W), np.float32); star(m, x, y, s * math.sin(math.pi * u), 0.2)
    return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 6) * 0.8)[..., None] * GOLDC, 0, 1)

# ------------------------------------------------------------------ montage stamps + clock (code)
def stamp(n, a_, b_, ok):
    x, y, h = 50, 44, 124; f = font('heavy', 68)
    def dr(im, d):
        wa, wb = d.textlength(a_, font=f), d.textlength(b_, font=f); w = 132 + wa + 56 + wb + 120
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 22, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 22, fill=(255, 250, 242, 246), outline=(230, 180, 70, 255), width=5)
        d.ellipse([x + 26, y + 24, x + 102, y + 100], outline=(60, 45, 35, 255), width=6); d.text((x + 64, y + 61), str(n), font=font('heavy', 50), fill=(60, 45, 35, 255), anchor='mm')
        d.text((x + 128, y + h / 2 - 2), a_, font=f, fill=(45, 30, 25, 255), anchor='lm'); dot(d, x + 128 + wa + 28, y + h / 2, 8, (150, 130, 115, 255))
        d.text((x + 128 + wa + 56, y + h / 2 - 2), b_, font=f, fill=(60, 150, 85, 255) if ok else (205, 60, 50, 255), anchor='lm')
        if ok: _check(d, x + w - 96, y + 34, 56, w=11)
        else: _cross(d, x + w - 90, y + 38, 48, w=11)
    return rgba_layer(dr)
STAMPS = [stamp(1, '外壳', '坏了', False), stamp(2, '芯片', '没坏', True), stamp(3, '投影', '坏了', False), stamp(4, '眼镜', '没坏', True)]
def clock(txt):
    x, y, w, h = 1560, 48, 310, 116
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 20, fill=(12, 12, 16, 225), outline=(90, 92, 104, 255), width=3)
        d.text((x + w / 2, y + h / 2 - 2), txt, font=font('hira', 78), fill=(120, 235, 150, 255), anchor='mm')
    return rgba_layer(dr)
CLK = {k: clock(k) for k in ('23:40', '04:10')}
def S_mont(i, key):
    def fn(t, t0):
        nm = f'mo{i + 1}'; img, M = cam(nm, t, key)
        img = vig(img, 0.35)
        if i == 3: img = steam(img, t, *pt(M, *SMOKE_PT), 40, 150, 0.22, 3) if SMOKE_PT else img
        if t - t0 < 2 / 24 and i > 0: img = np.clip(img + 0.25 * (1 - (t - t0) * 12), 0, 1)       # a soft frame flash on each cut (time passing)
        img = card_in(img, STAMPS[i], t, t0 + 0.15, (420, 106))
        return comp(img, CLK['23:40' if i < 2 else '04:10'], 1.0)
    return fn
SMOKE_PT = None

# ------------------------------------------------------------------ shots
def S_est(t, t0):
    img, M = cam('est', t, 'desk_wide'); return vig(img, 0.3)
def S_lap(t, t0):
    tt = t - t0; img = DESK_BG.copy()
    img = np.clip(img + WALL_L[..., 3:4] * GOLDC * 0.1, 0, 1)
    k = back_out(clamp01((t - REM) / 0.3), 1.2) if t >= REM else 0
    if k > 0: img = comp(img, TOAST, min(1, k * 1.4), dx=(1 - k) * 500)
    z = 1.0 + 0.03 * clamp01(tt / 3.3); img = view(img, W / 2, H / 2, z)[0] if z != 1.0 else img
    return bezel(img) * smooth(tt / 0.45 + 0.15)
def S_ring(t, t0):
    on = ((t - t0) % 1.3) < 0.8
    return ring_ui(t)
def svy_at(t): return lerp(SV_Y0, SV_Y1, smooth((t - TIP0) / (TIP1 - TIP0)))
def S_call(t, t0):
    u = U('call', t); mc = (MUM_C[0], MUM_C[1], MUM_C[2] + 0.03 * u)
    img, M = call_ui(t, mum_talk(t, '03'), mc, svy_at(t)); return bezel(img) * smooth((t - t0) / 0.25 + 0.3)
FORE_K = 2.5
def _fore(t, name, drift=0.0):
    u = U(name, t); F = (SVR[0] + SVR[2] / 2, SVR[1] + SVR[3] / 2)
    img, M = call_ui(t, IM['mum_porch'], MUM_C, SV_Y1, K=FORE_K + drift * u, F=F, Cc=(W / 2, 318)); return bezel(img)
def S_fore(t, t0): return _fore(t, 'fore', 0.06)
def S_fore2(t, t0): return _fore(t, 'fore2', 0.0)
def S_fore3(t, t0): return _fore(t, 'fore3', 0.08)
def S_l04(t, t0): return cam('l04', t, 'logan_call', lid='04')[0]
def S_l06(t, t0): return cam('l06', t, 'logan_call', lid='06')[0]
def _mum(t, name, *ids, z0=0.0, z1=0.03, card=None):
    u = U(name, t); mc = (MUM_C[0], MUM_C[1], MUM_C[2] + lerp(z0, z1, u))
    img, M = call_ui(t, mum_talk(t, *ids), mc, SV_Y1); return bezel(img)
def S_m05(t, t0): return _mum(t, 'm05', '05')
def S_cow(t, t0):
    img, M = cam('cow', t, 'farm', img=IM['farm_t'] if t >= COWT else IM['farm']); return img
def S_m07(t, t0): return _mum(t, 'm07', '07', z0=0.02, z1=0.05)
def S_lis7(t, t0): return cam('lis7', t, 'logan_front')[0]
def S_m07b(t, t0): return _mum(t, 'm07b', '07', z0=0.05, z1=0.08)
def S_l08(t, t0):
    img, M = cam('l08', t, 'logan_front', lid='08')
    img = card_at(img, CARD_SIYU, t, CARDS, (460, 210))
    return gold_star(img, 826, 110, t, CARDS + 0.12, 50)
def S_m08(t, t0):
    img = _mum(t, 'm08', z0=0.0, z1=0.04)
    return comp(img, CARD_SIYU, 1.0) if t < CARDS_END else img
def S_l09(t, t0): return cam('l09', t, 'logan_front', lid='09')[0]
def S_puck9(t, t0): return vig(cam('puck9', t, 'desk_puck')[0], 0.4)
def S_m10(t, t0): return _mum(t, 'm10', '10')
def S_tick(t, t0):
    u = U('tick', t); mc = (TICK_C[0], TICK_C[1], TICK_C[2] + 0.04 * u)
    img, Mx = call_ui(t, IM['mum_phone'], mc, SV_Y1)
    q = [pt(Mx, x, y) for x, y in PHQ]
    base, _ = call_ui(t, IM['mum_phone'], mc, SV_Y1)
    tk = quad_paste(np.zeros_like(img), TICKET, q); m = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(m, np.int32(q), 255)
    hole = (rgba_hole(t)[..., None])
    a = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), np.uint8)).astype(np.float32) / 255, (0, 0), 0.8)[..., None] * hole
    return bezel(img * (1 - a) + tk * a)
def rgba_hole(t):
    """1 inside the call window where her picture shows (so the ticket never draws over the self-view or the buttons)."""
    m = np.ones((H, W), np.float32); sx, sy, sw, sh_ = SVR; m[sy - 4:sy + sh_ + 4, sx - 4:sx + sw + 4] = 0
    return m
def S_m10b(t, t0): return _mum(t, 'm10b', '10', z0=0.04, z1=0.1)
def S_l11(t, t0): return cam('l11', t, 'logan_front', lid='11')[0]
def S_m12(t, t0): return _mum(t, 'm12', '12', z0=0.02, z1=0.06)
def S_endc(t, t0): return ended_ui(t)
def S_gl13(t, t0):
    img, M = cam('gl13', t, 'gh_puck'); return vig(glint13(img, M, t), 0.4)
def S_nog(t, t0): return vig(cam('nog', t, 'logan_nog')[0], 0.35)
def S_pk14(t, t0): return vig(cam('pk14', t, 'desk_puck')[0], 0.45)
def S_nog2(t, t0): return vig(cam('nog2', t, 'logan_nog')[0], 0.35)
def S_pk14b(t, t0):
    img, M = cam('pk14b', t, 'desk_puck'); img = vig(img, 0.45)
    return card_at(img, CARD_XIU, t, CARDX, (1460, 155))
def S_palm(t, t0): return vig(cam('palm', t, 'palm')[0], 0.35)
def S_wear(t, t0): return vig(cam('wear', t, 'wear')[0], 0.3)
def S_boot(t, t0):
    tt = t - t0; img = np.zeros((H, W, 3), np.float32) + np.array([0.012, 0.01, 0.008], np.float32)
    a = smooth((t - CHIME + 0.1) / 0.5)
    if a > 0:
        img = hud_frame(img, a)
        g = np.zeros((H, W), np.float32); cv2.circle(g, (112, 124), 60, 1.0, -1); img = np.clip(img + cv2.GaussianBlur(g, (0, 0), 40)[..., None] * GOLDC * 0.25 * a * (0.8 + 0.2 * math.sin(twos(t) * 8)), 0, 1)
    if BOOT_TXT <= t < HELLO:
        nd = 1 + int((twos(t) - BOOT_TXT) / 0.22) % 6; f = font('heavy', 88)
        def dr(im, d):
            wa, wb = d.textlength('灯', font=f), d.textlength('启动中', font=f); x0 = W / 2 - (wa + 60 + wb + 6 * 30) / 2
            d.text((x0, 500), '灯', font=f, fill=GOLD, anchor='lm'); dot(d, x0 + wa + 30, 504, 9, GOLD)
            d.text((x0 + wa + 60, 500), '启动中', font=f, fill=HTXT, anchor='lm'); dots3(d, x0 + wa + 60 + wb + 22, 532, nd, 6, 28, HTXT)
            k = clamp01((t - BOOT_TXT) / (HELLO - BOOT_TXT - 0.1)); bx0, bx1 = W / 2 - 330, W / 2 + 330
            d.rounded_rectangle([bx0, 600, bx1, 616], 8, outline=GOLD, width=3); d.rounded_rectangle([bx0, 600, bx0 + (bx1 - bx0) * k, 616], 8, fill=GOLD)
        img = glow_layer(img, rgba_layer(dr), 1.0, 0.6)
    if t >= HELLO:
        s_ = typed('你好，守仁。', (twos(t) - HELLO) / 0.09 + 1)
        def dr(im, d): d.text((W / 2 - 330, 520), s_, font=font('heavy', 120), fill=GOLD, anchor='lm')
        img = glow_layer(img, rgba_layer(dr), 1.0, 0.8)
    return img
def S_alive(t, t0):
    img, M = cam('alive', t, 'alive', lid='18'); return lens_gold(img, M, LENS_A, t)
LINE19 = '东西不说“活了”。说“修好了”。'
def pov_base(img, t):
    img = np.clip(img * np.array([1.0, 0.98, 0.94], np.float32), 0, 1)
    return hud_frame(vig(img, 0.35), 1.0)
def S_hud19(t, t0):
    img, M = cam('hud19', t, 'pov_room'); img = pov_base(img, t)
    if t >= TYPE19:
        s_ = typed(LINE19, (twos(t) - TYPE19) / 0.07 + 1); x, y, w, h = 90, 250, 1180, 150
        def dr(im, d):
            d.rounded_rectangle([x, y, x + w, y + h], 14, fill=(20, 14, 8, 224), outline=GOLD, width=3)
            for (sx, sy) in ((x - 8, y - 8), (x + w + 8, y - 8), (x - 8, y + h + 8), (x + w + 8, y + h + 8)):
                dx = 30 if sx < x else -30; dy = 30 if sy < y else -30
                d.line([(sx, sy), (sx + dx, sy)], fill=GOLD, width=4); d.line([(sx, sy), (sx, sy + dy)], fill=GOLD, width=4)
            draw_lantern(d, x + 62, y + 72, 64, GOLD, 4)
            d.text((x + 124, y + h / 2 - 3), s_, font=font('heavy', 68), fill=HTXT, anchor='lm')
        img = glow_layer(img, rgba_layer(dr), min(1, (t - TYPE19) / 0.12 + 0.3), 0.4)
    return card_at(img, HUD_FIX, t, CARDF, (1435, 615))
def S_l20(t, t0):
    img, M = cam('l20', t, 'wry', lid='20'); return lens_gold(img, M, LENS_W, t, 0.8)
_CHE = None
def S_hud21(t, t0):
    global _CHE
    img, M = cam('hud21', t, 'pov_room'); img = pov_base(img, t)
    if _CHE is None:
        cm = np.zeros((1024, 1536), np.uint8); cv2.fillPoly(cm, [np.int32(CHAIR)], 1); _CHE = edges_of(IM['pov_room'] * 2.2, cm, 25, 70) * cv2.erode(cm, np.ones((3, 3), np.uint8))
    k = clamp01((twos(t) - t0 - 0.15) / 0.55)
    e = cv2.warpAffine(_CHE, M, (W, H), flags=cv2.INTER_LINEAR)
    yy = np.arange(H, dtype=np.float32)[:, None]; p = np.array([pt(M, x, y) for x, y in CHAIR]); y0, y1 = p[:, 1].min(), p[:, 1].max(); x0, x1 = p[:, 0].min(), p[:, 0].max()
    rev = (yy < y0 + (y1 - y0) * k * 1.05).astype(np.float32); e = e * rev
    pulse = 0.85 + 0.15 * math.sin(twos(t) * 6)
    img = np.clip(img + (e * 1.0 + cv2.GaussianBlur(e, (0, 0), 4) * 0.9)[..., None] * GOLDC * pulse, 0, 1)
    if k >= 1: img = brackets(img, x0 - 14, y0 - 14, x1 + 14, y1 + 14, min(1, (t - t0 - 0.7) / 0.15))
    img = card_at(img, HUD_CHAIR, t, TAG21, (500, 175))
    return status_corner(img, t)
def S_l21(t, t0):
    img, M = cam('l21', t, 'wry', lid='21'); return lens_gold(img, M, LENS_W, t, 0.8)
BLACK = np.zeros((H, W, 3), np.float32)
FN = {'est': S_est, 'lap': S_lap, 'ring': S_ring, 'call': S_call, 'fore': S_fore, 'l04': S_l04, 'm05': S_m05, 'cow': S_cow, 'l06': S_l06, 'm07': S_m07, 'lis7': S_lis7,
      'm07b': S_m07b, 'l08': S_l08, 'm08': S_m08, 'l09': S_l09, 'puck9': S_puck9, 'm10': S_m10, 'tick': S_tick, 'm10b': S_m10b, 'fore2': S_fore2, 'l11': S_l11,
      'm12': S_m12, 'fore3': S_fore3, 'endc': S_endc, 'gl13': S_gl13, 'nog': S_nog, 'pk14': S_pk14, 'nog2': S_nog2, 'pk14b': S_pk14b,
      'mo1': S_mont(0, 'puck_open'), 'mo2': S_mont(1, 'chip'), 'mo3': S_mont(2, 'lens'), 'mo4': S_mont(3, 'clamp'), 'palm': S_palm, 'wear': S_wear, 'boot': S_boot,
      'alive': S_alive, 'hud19': S_hud19, 'l20': S_l20, 'hud21': S_hud21, 'l21': S_l21, 'black': lambda t, t0: BLACK}
CODE_SHOTS = ('black', 'boot', 'lap', 'ring', 'endc')

def frame(t):
    name, t0 = shot_at(t)
    img = FN[name](t, t0)
    if name in CODE_SHOTS: out = np.clip(img, 0, 1)
    else: out = finish(img) * smooth(min(1.0, t / 0.5 + 0.2))       # short lift at the very start; hard cut to black at BLACK0
    return out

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
