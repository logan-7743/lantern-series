# Ep02 scene 3 renderer ("Rex at the door": script lines 1-25).  Same pipeline as ep02/scene1/scripts/render.py:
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

KEYS = ['hall_walk', 'hall_stop', 'rex_sil', 'rex_arms', 'rex_keys', 'rex_point', 'cap_touch', 'apt_in', 'rex_tear', 'rex_sit', 'puck_set', 'puck_tap',
        'cheque_slide', 'rex_thumb', 'logan_flat', 'logan_correct', 'rex_blank', 'logan_cheque', 'rex_and', 'rex_scan', 'phone_desk', 'logan_point',
        'rex_cold', 'rex_door', 'spies', 'logan_capoff', 'cap_pov'] + (['spies_gesture'] if GESTURE else [])
IM = {k: rd(G + k + '.png') for k in KEYS}
OPEN = {'hall_stop': 'hstop_open', 'rex_arms': 'arms_open', 'rex_keys': 'keys_open', 'rex_point': 'rpoint_open', 'cap_touch': 'capt_open',
        'rex_sit': 'sit_open', 'rex_thumb': 'thumb_open', 'logan_correct': 'corr_open', 'logan_cheque': 'chk_open', 'logan_flat': 'flat_open',
        'logan_point': 'lpoint_open', 'rex_cold': 'cold_open', 'logan_capoff': 'off_open'}
if os.path.exists(G + 'layers/andring.png'): IM['rex_and'] = patch_on(IM['rex_and'], 'andring')     # the ring belongs on his RIGHT hand only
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

# ------------------------------------------------------------------ baked additions (text drawn in code, in the prop's own space)
def _seal(img, cx, cy, r, rot=0.0, size=30):
    """GFC + ring embossed in gold on the blank black wax seal (same treatment as ep01 scene 6 / ep02 scene 1)."""
    lay = Image.new('L', (220, 220), 0); d = ImageDraw.Draw(lay)
    d.text((110, 108), 'GFC', font=font('heavy', size), fill=255, anchor='mm')
    d.ellipse([110 - r, 110 - r, 110 + r, 110 + r], outline=255, width=3)
    lay = lay.rotate(rot, resample=Image.BICUBIC)
    m = np.zeros(img.shape[:2], np.float32); x0, y0 = int(cx - 110), int(cy - 110)
    m[y0:y0 + 220, x0:x0 + 220] = np.array(lay).astype(np.float32) / 255
    m = cv2.GaussianBlur(m, (0, 0), 0.6)[..., None]
    return img * (1 - m) + np.array([0.80, 0.64, 0.28], np.float32) * m
SEALS = {'puck_tap': (603, 818, 44, 0, 34), 'rex_tear': (595, 508, 32, 14, 24), 'puck_set': (503, 786, 25, 8, 20), 'cheque_slide': (171, 876, 30, 0, 22)}
for _k, _v in SEALS.items(): IM[_k] = _seal(IM[_k], *_v)
for k, pk in OPEN.items():
    IM[k + '_o'] = patch_on(IM[k], pk) if os.path.exists(G + f'layers/{pk}.png') else IM[k]

# ------------------------------------------------------------------ the noodle on the cap (line 1) and its fall (line 2): an opaque code-drawn sprite
def noodle_pts(cx, cy, s, rot=0.0, dx=0.0, dy=0.0, curl=1.0):
    """a single flat noodle draped over the cap: from the crown, down over the brim, with a small hook at the end. (cx, cy) = crown top, s = cap width."""
    base = [(-0.10, 0.03), (-0.02, -0.01), (0.07, 0.01), (0.12, 0.08), (0.10, 0.17), (0.16, 0.25), (0.25, 0.30), (0.30, 0.38), (0.26, 0.45 * curl), (0.20, 0.47 * curl)]
    pts = np.array(base, np.float32) * s
    # smooth with a Catmull-Rom-ish resample
    tt_ = np.linspace(0, len(pts) - 1, 60); xs = np.interp(tt_, np.arange(len(pts)), pts[:, 0]); ys = np.interp(tt_, np.arange(len(pts)), pts[:, 1])
    k = np.ones(7) / 7; xs = np.convolve(np.pad(xs, 3, 'edge'), k, 'valid'); ys = np.convolve(np.pad(ys, 3, 'edge'), k, 'valid')
    c, sn = math.cos(rot), math.sin(rot); mx, my = xs.mean(), ys.mean()
    X = (xs - mx) * c - (ys - my) * sn + mx + cx + dx; Y = (xs - mx) * sn + (ys - my) * c + my + cy + dy
    return np.stack([X, Y], 1)
def noodle_on(src, cx, cy, s, rot=0.0, dx=0.0, dy=0.0, lum=1.0):
    out = src.copy(); p = noodle_pts(cx, cy, s, rot, dx, dy).astype(np.int32)
    w = max(4, int(s * 0.042))
    ol = np.zeros(src.shape[:2], np.float32); body = np.zeros_like(ol); hi = np.zeros_like(ol)
    cv2.polylines(ol, [p], False, 1.0, w + 4, cv2.LINE_AA); cv2.polylines(body, [p], False, 1.0, w, cv2.LINE_AA)
    cv2.polylines(hi, [p - [1, 1]], False, 1.0, max(1, w // 3), cv2.LINE_AA)
    out = out * (1 - np.clip(ol, 0, 1)[..., None]) + np.array([0.20, 0.13, 0.07], np.float32) * lum * np.clip(ol, 0, 1)[..., None]
    out = out * (1 - np.clip(body, 0, 1)[..., None]) + np.array([0.86, 0.74, 0.46], np.float32) * lum * np.clip(body, 0, 1)[..., None]
    out = out * (1 - np.clip(hi, 0, 1)[..., None] * 0.8) + np.array([0.97, 0.90, 0.66], np.float32) * lum * np.clip(hi, 0, 1)[..., None] * 0.8
    return out
NOODLE_WALK = (650, 30, 96)       # hall_walk: crown top x, y, cap width (source px)
NOODLE_STOP = (800, 50, 330)       # hall_stop
IM['hall_walk_n'] = noodle_on(IM['hall_walk'], *NOODLE_WALK, lum=0.8)

# ------------------------------------------------------------------ the phone on the desk (phone_desk): call screen drawn in code inside the dark screen; the cheque printed on the blank slip
UW, UH = 704, 1446
def _ui(draw_fn, bg):
    im = Image.new('RGB', (UW, UH), bg); draw_fn(im, ImageDraw.Draw(im)); return im
def _handset(s, col, rot):
    im = Image.new('RGBA', (s * 2, s * 2), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.arc([s * 0.45, s * 0.7, s * 1.55, s * 1.9], 200, 340, fill=col, width=int(s * 0.2))
    dd.rounded_rectangle([s * 0.36, s * 0.86, s * 0.74, s * 1.2], 8, fill=col); dd.rounded_rectangle([s * 1.26, s * 0.86, s * 1.64, s * 1.2], 8, fill=col)
    return im.rotate(rot, resample=Image.BICUBIC)
def _avatar(im, d, t, ring=True):
    for y in range(0, UH, 4): d.rectangle([0, y, UW, y + 4], fill=(28 + y // 60, 30 + y // 48, 44 + y // 36))
    pul = 0.5 + 0.5 * math.sin(twos(t) * 9) if ring else 0
    if ring: d.ellipse([UW / 2 - 150 - 26 * pul, 250 - 26 * pul, UW / 2 + 150 + 26 * pul, 550 + 26 * pul], outline=(255, 205, 90), width=5)
    d.ellipse([UW / 2 - 150, 250, UW / 2 + 150, 550], fill=(236, 214, 190))
    d.text((UW / 2, 396), '丝', font=font('kai', 190), fill=(120, 70, 50), anchor='mm')
    d.text((UW / 2, 680), '刘丝雨', font=font('heavy', 120), fill=(255, 255, 255), anchor='mm')
def ui_call(t):
    def dr(im, d):
        _avatar(im, d, t)
        f = font('hei', 56); w_ = d.textlength('来电', font=f); x0 = UW / 2 - (w_ + 90) / 2
        d.text((x0, 800), '来电', font=f, fill=(200, 205, 220), anchor='lm')
        for i in range(3):
            if i <= int(twos(t) * 3) % 3: d.ellipse([x0 + w_ + 22 + i * 26 - 6, 812, x0 + w_ + 22 + i * 26 + 6, 824], fill=(200, 205, 220))
        for cx_, col, rot in ((190, (225, 70, 70), 135), (UW - 190, (70, 185, 120), 0)):
            d.ellipse([cx_ - 92, 1130, cx_ + 92, 1314], fill=col)
            hs = _handset(70, (255, 255, 255, 255), rot); im.paste(hs, (int(cx_ - 70), 1222 - 78), hs)
    return _ui(dr, (30, 32, 46))
def ui_dial(t):
    """v5: HE calls HER.  刘丝雨 (dot) 呼叫中 with the three dots counting, speaker already on, hang-up button."""
    def dr(im, d):
        _avatar(im, d, t)
        f = font('hei', 60); wa = d.textlength('呼叫中', font=f); x0 = UW / 2 - (wa + 100) / 2
        d.text((x0, 800), '呼叫中', font=f, fill=(200, 205, 220), anchor='lm')
        for i in range(3):
            if i <= int(twos(t) * 3) % 3: d.ellipse([x0 + wa + 26 + i * 28 - 7, 806, x0 + wa + 26 + i * 28 + 7, 820], fill=(200, 205, 220))
        cx_, cy_ = UW / 2 - 150, 1250
        d.ellipse([cx_ - 92, cy_ - 92, cx_ + 92, cy_ + 92], fill=(255, 205, 90))
        d.polygon([(cx_ - 46, cy_ - 16), (cx_ - 20, cy_ - 16), (cx_ + 8, cy_ - 42), (cx_ + 8, cy_ + 42), (cx_ - 20, cy_ + 16), (cx_ - 46, cy_ + 16)], fill=(40, 34, 30))
        for k in (0, 1): d.arc([cx_ - 6 - 22 * k, cy_ - 30 - 22 * k, cx_ + 34 + 22 * k, cy_ + 30 + 22 * k], -50, 50, fill=(40, 34, 30), width=8)
        cx2 = UW / 2 + 150
        d.ellipse([cx2 - 92, cy_ - 92, cx2 + 92, cy_ + 92], fill=(225, 70, 70)); hs = _handset(70, (255, 255, 255, 255), 135); im.paste(hs, (int(cx2 - 70), int(cy_ - 78)), hs)
        d.text((cx_, cy_ + 132), '免提', font=font('hei', 40), fill=(255, 205, 90), anchor='mm')
        d.text((cx2, cy_ + 132), '挂断', font=font('hei', 40), fill=(200, 205, 220), anchor='mm')
    return _ui(dr, (30, 32, 46))
def ui_speaker(t, level, t0):
    """in call, on speaker: 刘丝雨 (dot) 免提, a call timer, a lit speaker button and a voice-level meter that moves only while she talks."""
    def dr(im, d):
        _avatar(im, d, t, ring=False)
        f = font('hei', 60); wa, wb = d.textlength('通话中', font=f), d.textlength('免提', font=f); x0 = UW / 2 - (wa + wb + 70) / 2
        d.text((x0, 800), '通话中', font=f, fill=(200, 205, 220), anchor='lm')
        dot(d, x0 + wa + 35, 802, 8, (255, 205, 90))
        d.text((x0 + wa + 70, 800), '免提', font=f, fill=(255, 205, 90), anchor='lm')
        sec = max(0, int(t - t0)); d.text((UW / 2, 890), f'00:{sec:02d}', font=font('hira', 50), fill=(170, 176, 196), anchor='mm')
        r = np.random.default_rng(int(twos(t) * 24)); n = 13
        for i in range(n):                                      # voice meter
            hgt = 10 + level * (24 + 62 * r.uniform(0.2, 1.0) * math.sin(math.pi * (i + 0.5) / n))
            x = UW / 2 + (i - (n - 1) / 2) * 34
            d.rounded_rectangle([x - 10, 1035 - hgt, x + 10, 1035 + hgt], 10, fill=(255, 205, 90) if level > 0.1 else (90, 96, 120))
        cx_, cy_ = UW / 2 - 150, 1250                           # speaker button (lit) + hang up
        d.ellipse([cx_ - 92, cy_ - 92, cx_ + 92, cy_ + 92], fill=(255, 205, 90))
        d.polygon([(cx_ - 46, cy_ - 16), (cx_ - 20, cy_ - 16), (cx_ + 8, cy_ - 42), (cx_ + 8, cy_ + 42), (cx_ - 20, cy_ + 16), (cx_ - 46, cy_ + 16)], fill=(40, 34, 30))
        for k in (0, 1): d.arc([cx_ - 6 - 22 * k, cy_ - 30 - 22 * k, cx_ + 34 + 22 * k, cy_ + 30 + 22 * k], -50, 50, fill=(40, 34, 30), width=8)
        cx2 = UW / 2 + 150
        d.ellipse([cx2 - 92, cy_ - 92, cx2 + 92, cy_ + 92], fill=(225, 70, 70)); hs = _handset(70, (255, 255, 255, 255), 135); im.paste(hs, (int(cx2 - 70), int(cy_ - 78)), hs)
        d.text((cx_, cy_ + 132), '免提', font=font('hei', 40), fill=(255, 205, 90), anchor='mm')
        d.text((cx2, cy_ + 132), '挂断', font=font('hei', 40), fill=(200, 205, 220), anchor='mm')
    return _ui(dr, (30, 32, 46))
def cheque_img(w=1500, h=830):
    """a generic invented cheque (no bank, no real currency art): GFC, payee, Y8,888 in figures and in words, a scribble signature."""
    im = Image.new('RGB', (w, h), (244, 238, 220)); d = ImageDraw.Draw(im); k = h / 640
    def Y(y): return int(y * k)
    for y in range(0, h, 14): d.line([(0, y), (w, y)], fill=(236, 229, 208), width=2)
    for i in range(0, w, 46): d.arc([i - 60, h - 150, i + 60, h - 30], 200, 340, fill=(226, 216, 190), width=2)
    d.rectangle([14, 14, w - 14, h - 14], outline=(150, 120, 60), width=6); d.rectangle([28, 28, w - 28, h - 28], outline=(190, 165, 100), width=2)
    d.text((70, Y(56)), '支票', font=font('heavy', 92), fill=(60, 45, 30)); d.text((290, Y(56) + 44), 'CHEQUE', font=font('song', 46), fill=(120, 100, 70))
    cx_, cy_ = w - 470, Y(100)
    d.ellipse([cx_ - 52, cy_ - 52, cx_ + 52, cy_ + 52], outline=(170, 130, 50), width=6); d.polygon([(cx_, cy_ - 30), (cx_ + 27, cy_ + 20), (cx_ - 27, cy_ + 20)], fill=(170, 130, 50))
    d.text((cx_ + 74, cy_ - 38), 'GFC', font=font('heavy', 70), fill=(150, 112, 40), anchor='lm'); d.text((cx_ + 74, cy_ + 34), '全球格斗冠军赛', font=font('hei', 34), fill=(120, 100, 70), anchor='lm')
    f = font('hei', 44); g = (110, 95, 75); ink = (30, 30, 60)
    d.text((70, Y(236)), '收款人', font=f, fill=g, anchor='lm'); d.text((70, Y(236) + 46), 'Pay to', font=font('song', 30), fill=g, anchor='lm')
    d.text((240, Y(246)), '安守仁', font=font('kai', 92), fill=ink, anchor='lm'); d.line([(230, Y(246) + 62), (800, Y(246) + 62)], fill=g, width=2)
    d.rounded_rectangle([w - 620, Y(246) - 86, w - 70, Y(246) + 86], 12, fill=(255, 252, 240), outline=(150, 120, 60), width=4)
    fy, fn = font('hira', 112), font('heavy', 124); wy = d.textlength('¥', font=fy); wn = d.textlength('8,888', font=fn); x0 = w - 345 - (wy + 16 + wn) / 2
    d.text((x0, Y(246) + 4), '¥', font=fy, fill=ink, anchor='lm'); d.text((x0 + wy + 16, Y(246) - 4), '8,888', font=fn, fill=ink, anchor='lm')
    d.text((70, Y(386)), '人民币', font=f, fill=g, anchor='lm'); d.text((70, Y(386) + 46), 'Amount', font=font('song', 30), fill=g, anchor='lm')
    d.text((240, Y(392)), '捌仟捌佰捌拾捌元整', font=font('kai', 84), fill=ink, anchor='lm'); d.line([(230, Y(392) + 58), (w - 70, Y(392) + 58)], fill=g, width=2)
    d.text((70, Y(520)), '用途', font=f, fill=g, anchor='lm'); d.text((70, Y(520) + 46), 'For', font=font('song', 30), fill=g, anchor='lm')
    d.text((240, Y(526)), '灯笼 AI（全部）', font=font('kai', 68), fill=ink, anchor='lm'); d.line([(230, Y(526) + 52), (790, Y(526) + 52)], fill=g, width=2)
    # signature: a confident scribble (drawn, not a font) + printed name
    sx, sy = w - 570, Y(530); pts = []
    for i in range(160):
        u = i / 159; pts.append((sx + u * 420 + 26 * math.sin(u * 30), sy - 34 * math.sin(u * 9.5) * (1 - 0.5 * u) - 40 * math.exp(-((u - 0.08) / 0.05) ** 2) - 32 * math.exp(-((u - 0.5) / 0.04) ** 2)))
    d.line(pts, fill=(25, 25, 70), width=5, joint='curve'); d.line([(sx - 10, sy + 40), (sx + 450, sy + 40)], fill=g, width=2)
    d.text((sx + 220, sy + 66), 'Rex Calloway', font=font('song', 32), fill=g, anchor='mm')
    return im
CHEQUE = cheque_img()
def quad_paste(img, tex, quad, shade=True, erode=2):
    """print a flat texture into a quad of the drawing (perspective), shaded by the surface's own lighting; opaque, 1 px edge."""
    h, w = tex.shape[:2]
    Mp = cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, h), (0, h)]), np.float32(quad))
    t_ = cv2.warpPerspective(tex, Mp, (img.shape[1], img.shape[0]), flags=cv2.INTER_AREA)
    m = np.zeros(img.shape[:2], np.uint8); cv2.fillConvexPoly(m, np.int32(quad), 255)
    if erode: m = cv2.erode(m, np.ones((erode * 2 + 1, erode * 2 + 1), np.uint8))
    a = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 0.8)[..., None]
    if shade:
        lum = cv2.GaussianBlur(img.max(2), (0, 0), 10)[..., None]; ref = float(np.percentile(lum[m > 0], 90)) if (m > 0).any() else 1.0
        t_ = t_ * np.clip(lum / max(ref, 1e-3), 0.45, 1.1) * np.array([1.0, 0.95, 0.84], np.float32)
    return img * (1 - a) + t_ * a
PHQ = [(430, 150), (800, 150), (800, 880), (430, 880)]            # phone screen quad in phone_desk (source px), set by measure below
CHQQ = [(900, 380), (1380, 380), (1380, 600), (900, 600)]         # the blank slip's quad in phone_desk
SLIPQ = None
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'quads.py')).read()) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'quads.py')) else None
_CHQ_F = np.array(CHEQUE).astype(np.float32) / 255
IM['phone_desk'] = quad_paste(IM['phone_desk'], _CHQ_F, CHQQ)
def phone_src(ui):
    u = np.array(ui).astype(np.float32) / 255
    return quad_paste(IM['phone_desk'], u, PHQ, shade=False, erode=1)

# ------------------------------------------------------------------ cards / HUD
def mk_rex_card():
    def dr(im, d):
        x, y, w, h = 70, 60, 900, 220
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 20, fill=(0, 0, 0, 140))
        d.rounded_rectangle([x, y, x + w, y + h], 20, fill=(14, 14, 20, 235), outline=(200, 160, 60, 255), width=4)
        d.rounded_rectangle([x, y, x + 16, y + h], 8, fill=(200, 160, 60, 255))
        d.text((x + 50, y + 22), 'Rex Calloway', font=font('song', 76), fill=(240, 215, 140, 255))
        f = font('hira', 44); a_, b_ = '全球格斗冠军赛 GFC', '老板'; wa = d.textlength(a_, font=f)
        d.text((x + 52, y + 118), a_, font=f, fill=(235, 235, 240, 255)); dot(d, x + 52 + wa + 26, y + 144, 6, (200, 160, 60, 255)); d.text((x + 52 + wa + 52, y + 118), b_, font=f, fill=(235, 235, 240, 255))
        f2 = font('song', 28); a_, b_ = 'Global Fighting Championship', 'the boss'; wa = d.textlength(a_, font=f2)
        d.text((x + 52, y + 174), a_, font=f2, fill=(170, 170, 185, 255)); dot(d, x + 52 + wa + 18, y + 192, 4, (170, 170, 185, 255)); d.text((x + 52 + wa + 36, y + 174), b_, font=f2, fill=(170, 170, 185, 255))
    return rgba_layer(dr)
CARD_REX = mk_rex_card()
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
def hud_box(x, y, w, h, rows, en=None, col=(255, 205, 90)):
    """Lantern HUD panel.  rows = list of rows; a row is a list of items: str (text), ('dot',), ('colon',), ('check',), ('pct', str)."""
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
                    d.text((cx, cy), it, font=f, fill=(255, 240, 200, 255), anchor='lm'); cx += d.textlength(it, font=f)
                elif it[0] == 'dot': dot(d, cx + 26, cy + 2, 8, col + (255,)); cx += 52
                elif it[0] == 'colon': dot(d, cx + 16, cy - 15, 7, (255, 240, 200, 255)); dot(d, cx + 16, cy + 17, 7, (255, 240, 200, 255)); cx += 36
                elif it[0] == 'check': _check(d, cx + 22, cy - 34, 62, (90, 220, 120, 255), 12); cx += 100
                elif it[0] == 'pct':
                    fp = font('heavy', 66); d.text((cx, cy), it[1], font=fp, fill=(255, 120, 90, 255) if len(it) > 2 else col + (255,), anchor='lm'); cx += d.textlength(it[1], font=fp)
            cy += 88
        if en: d.text((x + 40, y + h - 40), en, font=font('song', 34), fill=(215, 200, 170, 255), anchor='lm')
    return rgba_layer(dr)
HUD_PRED = hud_box(40, 560, 700, 270, [['预测', ('colon',)], ['先笑', ('dot',), '然后威胁', ('dot',), ('pct', '97%')]], 'prediction: smile first, then threaten')
HUD_TICK = hud_box(70, 70, 570, 190, [['威胁', ('check',)]], 'threat: confirmed')     # v3: top LEFT (Logan's face is top right in the fingers insert)
HUD2_XY = (355, 165)
HUD_TROUBLE = hud_box(70, 70, 760, 200, [['预测', ('colon',), '麻烦', ('dot',), ('pct', '100%', 1)]], 'prediction: trouble')
CARD_8 = word_card(40, 300, 600, '八千八', 'bā qiān bā', '8,800 (for ¥8,888)', hsz=84, h=160)
CARD_JILI = word_card(40, 480, 600, '吉利', 'jílì', 'lucky, auspicious', hsz=84, h=150)
CARD_MAI = pair_card(1120, 28, 740, '卖', 'mài  (4th tone)', 'to sell', '买', 'mǎi  (3rd tone)', 'to buy', gsz=120, bsz=96)
CARD_MAFAN = word_card(1090, 70, 760, '麻烦', 'máfan', 'trouble', hsz=108, h=180)
CARD_WANDAN = word_card(1040, 60, 820, '完蛋', 'wándàn', 'done for, screwed', hsz=108, h=180)
def fx_text(img, s, x, y, sz, a=1.0, col=(255, 255, 255, 255), edge=(40, 25, 20, 255), rot=0.0, fk='heavy'):
    def dr(im, d): d.text((x, y), s, font=font(fk, sz), fill=col, anchor='mm', stroke_width=max(4, sz // 14), stroke_fill=edge)
    lay = rgba_layer(dr)
    if rot:
        M = cv2.getRotationMatrix2D((x, y), rot, 1.0); lay = cv2.warpAffine(lay, M, (W, H), flags=cv2.INTER_LINEAR)
    return comp(img, lay, a)
FLICK = [0.55, 0.62, 1.7, 2.45, 2.52, 3.3, 4.6, 5.9, 6.0, 6.9, 8.6, 10.2, 12.1, 12.2, 14.9, 16.6, 18.1, 19.9, 20.0, 21.4, 22.9, 24.2, 24.3, 25.6, 27.3, 28.9, 29.0, 30.4, 32.2, 33.6, 33.7]
FLICK = [f for f in FLICK if not (MAT0 - 0.15 <= f < PT2_0 + 0.1)]     # v4: the tube does not flicker across the flashback
def flick(img, t):
    """the dying fluorescent tube: brief brightness dips of the whole frame (2 frames each, never a strobe run)."""
    g = 1.0
    for f in FLICK:
        if 0 <= t - f < 0.085: g = 0.74
    return img * g if g < 1 else img

# ------------------------------------------------------------------ the scan: gold wireframe of Rex's own line art inside his mask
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
SCAN_RECT = (300, 20, 1536, 1024); SCAN_SEED = [(752, 400, 180, 300), (800, 850, 400, 150)]
_mp = G + 'layers/m_rex_scan.png'
if os.path.exists(_mp): RM = (cv2.imread(_mp, 0) > 127).astype(np.float32)
else:
    RM = _person_mask(IM['rex_scan'], SCAN_RECT, SCAN_SEED); cv2.imwrite(_mp, (RM * 255).astype(np.uint8))
_g = cv2.GaussianBlur(cv2.cvtColor((IM['rex_scan'] * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY), (0, 0), 1.3)
RE = cv2.Canny(_g, 30, 80).astype(np.float32) / 255 * cv2.erode(RM, np.ones((5, 5), np.uint8))
RMs = cv2.GaussianBlur(RM, (0, 0), 1.2)
def scan_reveal(img, M, tt, t_on=0.25, dur=0.8):
    """the Lantern's light sweeps left to right; behind the sweep Rex is a gold wireframe (his own line art), nothing is warped."""
    sw = clamp01((tt - t_on) / dur)
    if sw <= 0: return img
    e = cv2.warpAffine(RE, M, (W, H)); m = cv2.warpAffine(RMs, M, (W, H))
    xx = np.arange(W, dtype=np.float32)[None, :]
    rev = np.clip((sw * (W + 200) - xx) / 140, 0, 1)
    pulse = 0.85 + 0.15 * math.sin(twos(tt) * 7)
    img = img * (1 - 0.3 * (m * rev)[..., None]) + ((e * 0.95 + cv2.GaussianBlur(e, (0, 0), 3) * 0.6) * rev * pulse)[..., None] * GOLDC
    if sw < 1:
        lx = sw * (W + 200) - 70; b = np.zeros((H, W), np.float32); cv2.line(b, (int(lx), 0), (int(lx), H), 1.0, 5, cv2.LINE_AA)
        img = img + cv2.GaussianBlur(b, (0, 0), 10)[..., None] * GOLDC * 0.9
    return np.clip(img, 0, 1)
def brackets(img, x0, y0, x1, y1, a=1.0, ln=46, col=GOLDC, th=5):
    m = np.zeros((H, W), np.float32)
    for (x, y, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        cv2.line(m, (int(x), int(y)), (int(x + sx * ln), int(y)), 1.0, th, cv2.LINE_AA); cv2.line(m, (int(x), int(y)), (int(x), int(y + sy * ln)), 1.0, th, cv2.LINE_AA)
    return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 5) * 0.8)[..., None] * col * a, 0, 1)

# ------------------------------------------------------------------ v4: the flashback insert (Ep 1's doormat drawing, read-only copy in gen/mat_insert_ep01.png)
def _flashback(img):
    """memory grade, colour only (no geometry): black-and-white with a cool lift; the envelope keeps a little of its gold;
    the cap (drawn red in Ep 1, grey ever since Ep 2 scene 1) comes out the grey of the cap he is wearing."""
    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV); hue, sat, val = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    lum = (img * np.array([0.299, 0.587, 0.114], np.float32)).sum(2)
    red = (((hue < 14) | (hue > 340)) & (sat > 0.45) & (val > 0.12)).astype(np.uint8)
    red = cv2.morphologyEx(red, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); red = cv2.morphologyEx(red, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(red)
    red = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.float32) if n > 1 else red.astype(np.float32)        # the cap only
    ra = cv2.GaussianBlur(red, (0, 0), 1.0)
    g = lum * (1 - ra) + val * 0.66 * ra                                                                     # red is dark in luma; lift it to the cap's mid grey
    g = np.clip(g, 0, 1) ** 0.82 * 1.45
    out = g[..., None] * np.array([0.96, 0.99, 1.06], np.float32)
    gold = ((hue > 26) & (hue < 46) & (sat > 0.36) & (val > 0.22)).astype(np.uint8)
    gold = cv2.morphologyEx(gold, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(gold)
    pts = cv2.findNonZero((lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8))                             # the envelope: its convex hull, so the whole flat shape is tinted evenly
    gold = np.zeros(img.shape[:2], np.uint8); cv2.fillConvexPoly(gold, cv2.convexHull(pts), 1)
    gold = cv2.erode(gold, np.ones((3, 3), np.uint8)).astype(np.float32)
    gold = gold * (1 - cv2.dilate(red, np.ones((7, 7), np.uint8)))                                           # never the cap's edge
    ga = cv2.GaussianBlur(gold, (0, 0), 1.2)[..., None]
    col = np.clip(img ** 0.82 * 1.45, 0, 1)
    return np.clip(out * (1 - 0.6 * ga) + col * 0.6 * ga, 0, 1)
def _mat_seal(img):   # GFC on the blank wax seal, as in Ep 1 scene 6
    lay = Image.new('L', (1536, 1024), 0); d = ImageDraw.Draw(lay)
    d.text((566, 498), 'GFC', font=font('heavy', 30), fill=255, anchor='mm'); d.ellipse([530, 462, 602, 534], outline=255, width=3)
    m = cv2.GaussianBlur(np.array(lay).astype(np.float32) / 255, (0, 0), 0.6)[..., None]
    return img * (1 - m) + np.array([0.78, 0.62, 0.26], np.float32) * m
IM['mat_fb'] = _flashback(_mat_seal(rd(G + 'mat_insert_ep01.png')))
def mk_lastnight():
    def dr(im, d):
        d.rounded_rectangle([70, 50, 470, 210], 22, fill=(18, 16, 22, 215), outline=(235, 235, 240, 255), width=3)
        d.text((270, 108), '昨晚', font=font('heavy', 76), fill=(255, 250, 240, 255), anchor='mm')
        d.text((270, 172), 'Last night', font=font('song', 36), fill=(225, 225, 232, 255), anchor='mm')
    return rgba_layer(dr)
CARD_LASTNIGHT = mk_lastnight()
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
_FB_EDGE = (np.clip((np.sqrt(((_xx - W / 2) / (W / 2)) ** 2 + ((_yy - H / 2) / (H / 2)) ** 2) - 0.62) / 0.75, 0, 1) ** 1.6 * 0.55)
def white_flash(t):
    """white flash into the flashback (4 frames, decaying) and out of it (2 frames up, 2 frames down on the next shot): never a strobe run."""
    a = 0.0
    if 0 <= t - MAT0 < 4.5 / FPS: a = max(a, (1 - (t - MAT0) / (4.5 / FPS)) ** 1.5)
    if 0 < PT2_0 - t <= 2.5 / FPS: a = max(a, 0.75 * (1 - (PT2_0 - t) / (3 / FPS)))
    if 0 <= t - PT2_0 < 2.5 / FPS: a = max(a, 0.55 * (1 - (t - PT2_0) / (2.5 / FPS)))
    return a
# ------------------------------------------------------------------ shots
def cam(name, t, key, a, b, sh=(0, 0), lid=None, ease=True, img=None):
    u = U(name, t) if ease else (t - shot_start(name)) / (shot_end(name) - shot_start(name))
    src = img if img is not None else (talk(key, lid, t) if lid else IM[key])
    return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), sh=sh)
def S_hall(t, t0):
    bob = (0, abs(math.sin(twos(t - 0.02) * math.pi / 0.56)) * 5)                     # trudging: a small step bob of the whole frame
    img, M = cam('hall', t, 'hall_walk_n', (760, 470, 1.0), (700, 414, 1.14), sh=bob)
    return flick(img, t)
def S_stop(t, t0):
    tt = t - t0; cx, cy, s = NOODLE_STOP
    if t < NOODLE: src = noodle_on(IM['hall_stop'], cx, cy, s)
    else:                                                                             # the noodle slides off the brim and drops (rigid sprite over the opaque key)
        u = t - NOODLE; dy = 1900 * u * u + 60 * u; dx = 70 * u
        src = noodle_on(IM['hall_stop'], cx, cy, s, rot=1.6 * u, dx=dx, dy=dy) if dy < 1100 else IM['hall_stop']
    img, M = view(src, 800, lerp(400, 430, ease_out(tt / 0.25)), 1.0 + 0.04 * U('stop', t), sh=shake(t, t0, 12, 0.3, 4))
    if tt < 0.4: img = emph_marks(img, *pt(M, 1010, 90), 80, t, 1 - tt / 0.4, col=(1, 1, 1))
    return flick(img, t)
def S_sil(t, t0):
    img, M = cam('sil', t, 'rex_sil', (860, 500, 1.0), (1000, 470, 1.22))
    return flick(img, t)
def S_arms(t, t0):
    tt = t - t0
    img, M = view(talk('rex_arms', '03', t), 768, 500, lerp(1.1, 1.0, ease_out(tt / 0.3)) + 0.03 * U('arms', t), sh=shake(t, t0, 10, 0.3, 2))
    img = flick(img, t)
    return card_in(img, CARD_REX, t, CARDR, (520, 170))
def S_lq(t, t0):
    img, M = cam('lq', t, 'hall_stop', (820, 330, 1.32), (815, 320, 1.4), lid='04')
    img = sweat_drop(img, *pt(M, 1010, 150), 34 * M[0, 0] / 1.45, 1.0)
    return flick(img, t)
def S_keys(t, t0):
    jg = math.sin(twos(t) * 40) * 3 if (t - t0 < 0.5) else 0
    img, M = cam('keys', t, 'rex_keys', (720, 430, 1.06), (700, 420, 1.14), lid='05')
    if jg: img = emph_marks(img, *pt(M, 660, 380), 60, t, 0.9, col=(1, 1, 0.8))
    return flick(img, t)
def S_kreact(t, t0):
    # v3: "Your landlord cried."  Logan, same drawing and framing as his question two shots earlier, the push-in carried on
    img, M = cam('kreact', t, 'hall_stop', (815, 320, 1.4), (812, 314, 1.46))
    return flick(img, t)
def S_keys2(t, t0):
    # v3: "I liked that."  closer on the grin, the key ring still in frame; the keys jingle once he has said it
    img, M = cam('keys2', t, 'rex_keys', (880, 300, 1.4), (890, 290, 1.47), lid='05')
    if t > L['05'] + speech_end('05'): img = emph_marks(img, *pt(M, 660, 380), 60, t, 0.9, col=(1, 1, 0.8))
    return flick(img, t)
def S_point(t, t0):
    img, M = cam('point', t, 'rex_point', PT_A, PT_B, lid='06', sh=shake(t, t0, 8, 0.25, 3))
    return flick(img, t)
def S_capc(t, t0):
    # v4: a beat on the hat itself (the cap on his head, his eyes going up to it), before Rex explains where it came from
    tt = t - t0
    img, M = cam('capc', t, 'hall_stop', CC_A, CC_B)
    if tt < 0.5: img = emph_marks(img, *pt(M, *CC_PT), 70, t, 1 - tt / 0.5, col=(1, 1, 1))
    return flick(img, t)
def S_mat(t, t0):
    # v4 flash insert: Ep 1's doormat, the gold envelope and the cap, as a memory.  One held drawing, slow push-in, card 昨晚 for the whole insert.
    img, M = cam('mat', t, 'mat_fb', MAT_A, MAT_B, ease=False)
    img = over(img, np.array([1, 1, 1], np.float32), _FB_EDGE)
    return card_in(img, CARD_LASTNIGHT, t, CARDY, (270, 130))
def S_point2(t, t0):
    # v4: "You wore the free hat and skipped the letter."  back on Rex, same drawing as before the insert, the push-in carried on from where it stopped
    img, M = cam('point2', t, 'rex_point', PT_B, PT_C, lid='06')
    return flick(img, t)
def S_free(t, t0):
    # v4 7a: "Kid. There's no such thing as a free hat."  Rex, arms wide
    img, M = cam('free', t, 'rex_arms', FR_A, FR_B, lid='07a')
    return flick(img, t)
def S_capt(t, t0):
    img, M = cam('capt', t, 'cap_touch', (800, 400, 1.05), (808, 386, 1.17), lid='07')
    return flick(img, t)
def S_in(t, t0):
    img, M = cam('in', t, 'apt_in', IN_A, IN_B)
    return img
def S_tear(t, t0):
    tt = t - t0
    img, M = view(IM['rex_tear'], 990, 600, 1.46 + 0.05 * U('tear', t), sh=shake(t, RIP, 16, 0.35, 7))
    if 0 <= t - RIP < 0.085: img = flash(img, 0.25, (1, 0.95, 0.8))
    if 0 <= t - RIP < 0.45: img = emph_marks(img, *pt(M, 1010, 380), 90, t, 1 - (t - RIP) / 0.45, col=(1, 0.95, 0.7))
    return img
def S_sit(t, t0):
    tt = t - t0
    img, M = cam('sit', t, 'rex_sit', (800, 500, 1.0), (790, 480, 1.07), lid='09', sh=shake(t, t0 + 0.15, 9, 0.3, 5))
    if 0.12 <= tt < 0.55: img = emph_marks(img, *pt(M, 560, 900), 70, t, 1.0, col=(1, 1, 1))       # the little chair complains
    return img
def S_pset(t, t0):
    tt = t - t0
    img, M = view(IM['puck_set'], 800, lerp(470, 500, ease_out(tt / 0.5)), 1.12 + 0.04 * U('pset', t), sh=shake(t, t0 + 0.5, 6, 0.2, 2))
    return img
def S_buy(t, t0):
    img, M = cam('buy', t, 'rex_sit', (800, 330, 1.42), (790, 320, 1.5), lid='10')
    return img
def S_tap(t, t0):
    sh = (0, 0)
    for w_ in ('model', 'weights', 'lamp'):
        s_ = shake(t, L['10'] + wt('10', w_) + 0.05, 7, 0.18, 3)
        if s_ != (0.0, 0.0): sh = s_
    img, M = cam('tap', t, 'puck_tap', TAP_A, TAP_B, sh=sh)
    for w_ in ('model', 'weights', 'lamp'):
        tw = L['10'] + wt('10', w_) + 0.05
        if 0 <= t - tw < 0.28: img = emph_marks(img, *pt(M, *TAP_PT), 60, t, 1 - (t - tw) / 0.28, col=(1, 0.95, 0.7))
    return img
def S_slide(t, t0):
    tt = t - t0; u = ease_out(tt / 0.9)
    img, M = view(IM['cheque_slide'], lerp(1040, 900, u), lerp(470, 600, u), 1.18, sh=shake(t, t0 + 0.85, 6, 0.2, 4))
    if 0.15 < tt < 0.8: m_, c_ = speed_lines_h(t, n=22, alpha=0.3, seed=7); m_[:540] *= 0; img = over(img, c_, m_)
    return img
_CH_BG = cv2.GaussianBlur(IM['cheque_slide'], (0, 0), 14) * 0.45
def S_chq(t, t0):
    """the cheque, full frame (drawn in code): slides up into view over the blurred desk, then holds."""
    tt = t - t0
    img, M = view(_CH_BG, 900, 600, 1.2)
    k = back_out(clamp01(tt / 0.3), 1.4)
    ch = _CHQ_F; h, w = ch.shape[:2]; sc = 0.92 + 0.03 * clamp01(tt / 3.0)
    Mx = cv2.getRotationMatrix2D((w / 2, h / 2), -3.0, sc); Mx[0, 2] += W / 2 - w / 2; Mx[1, 2] += 520 - h / 2 + (1 - k) * 700
    lay = cv2.warpAffine(ch, Mx, (W, H), flags=cv2.INTER_LINEAR); a = cv2.warpAffine(np.ones((h, w), np.float32), Mx, (W, H), flags=cv2.INTER_LINEAR)
    shd = cv2.GaussianBlur(np.roll(np.roll(a, 14, 0), 10, 1), (0, 0), 12)[..., None] * 0.6
    img = img * (1 - shd)
    a = a[..., None]; img = img * (1 - a) + lay * np.array([1.0, 0.97, 0.9], np.float32) * a
    img = sparkle_glint(img, 1400, 330, t, t0 + 0.55, 80)
    return img
def S_thumb(t, t0):
    tt = t - t0
    img, M = view(talk('rex_thumb', '12', t), 760, 430, lerp(1.14, 1.06, ease_out(tt / 0.3)) + 0.04 * U('thumb', t))
    return sparkle_glint(img, *pt(M, 320, 310), t, t0 + 0.2, 70)
def S_react(t, t0):
    img, M = cam('react', t, 'logan_flat', (600, 400, 1.18), (590, 390, 1.24))
    return gloom_lines(img, t, t0, a=0.3, avoid=(380, 1100))
def S_corr(t, t0):
    img, M = cam('corr', t, 'logan_correct', (560, 420, 1.08), (570, 400, 1.16), lid='13')
    if t >= PROUD:                                                                              # a tiny proud sparkle
        img = sparkle_glint(img, *pt(M, 250, 430), t, PROUD, 80); img = sparkle_glint(img, *pt(M, 760, 150), t, PROUD + 0.12, 46)
    return img
def S_blank(t, t0):
    img, M = cam('blank', t, 'rex_blank', BL_A, BL_B)
    img = card_in(img, CARD_8, t, CARD8, CARD8_XY)
    return card_in(img, CARD_JILI, t, CARD8 + 0.18, CARDJ_XY)
def S_chk(t, t0):
    img, M = cam('chk', t, 'logan_cheque', (590, 500, 1.1), (600, 470, 1.2), lid='14')
    if t < CARD8_END: img = comp(comp(img, CARD_8, 1.0), CARD_JILI, 1.0)
    return img
def S_lap(t, t0):
    # v3: "My laptop cost more than that."  he looks up from the cheque at Rex (separate drawing, hard cut)
    img, M = cam('lap', t, 'logan_flat', (610, 390, 1.3), (604, 380, 1.37), lid='14')
    return img
def S_sit2(t, t0):
    # v3 15a: "...you beat a guy named A-Biao in a gym that smells like feet."  Rex in the chair, one slow push-in
    img, M = cam('sit2', t, 'rex_sit', (800, 360, 1.2), (795, 335, 1.3), lid='15a')
    return img
def S_hurt(t, t0):
    # v3 15a: "Twelve hundred bucks is more than your ass is worth."  over Logan's face (the cheque still in his hands)
    img, M = cam('hurt', t, 'logan_cheque', (590, 330, 1.46), (590, 320, 1.56))
    return gloom_lines(img, t, t0, a=0.25, avoid=(300, 1250))
def S_and(t, t0):
    tt = t - t0
    img, M = view(IM['rex_and'], 740, 440, lerp(1.22, 1.1, ease_out(tt / 0.25)), sh=shake(t, L['15'], 12, 0.3, 6))
    if t < L['15'] + 0.8: m_, c_ = focus_lines(t, alpha=0.4, seed=5, inner=(0.85, 0.78), col=(1.0, 0.95, 0.8)); img = over(img, c_, m_)
    return img
def S_scan(t, t0):
    tt = t - t0
    img, M = cam('scan', t, 'rex_scan', (690, 460, 1.1), (690, 450, 1.16))
    img = scan_reveal(img, M, tt)
    if tt > 1.0:
        x0, y0 = pt(M, 560, 110); x1, y1 = pt(M, 950, 720); img = brackets(img, x0, y0, x1, y1, min(1, (tt - 1.0) / 0.2))
    return card_in(img, HUD_PRED, t, HUD1, HUD1_XY)
def S_ns(t, t0):
    # v5 17: "It's not for sale."  Logan looking up at Rex (the drawing used under the laptop line), hard cut from the scan
    img, M = cam('ns', t, 'logan_flat', (610, 390, 1.3), (604, 380, 1.37), lid='17')
    return img
def S_alone(t, t0):
    # v5 23a: Rex is gone.  Logan alone, looking down at the desk (hands and cheque out of frame); the next shot is what he is looking at
    img, M = cam('alone', t, 'logan_cheque', AL_A, AL_B)
    return vig(img, 0.3)
def _lvl(lid, t):
    if lid not in L: return 0.0
    tl = t - L[lid]
    return 1.0 if 0 <= tl <= speech_end(lid) and flap(lid, t) else (0.35 if 0 <= tl <= speech_end(lid) else 0.0)
def S_ph(name, lid):
    def f(t, t0):
        u = U(name, t)
        img, M = view(phone_src(ui_speaker(t, _lvl(lid, t), PICK)), PH_C[0] + (30 if name == 'ph24' else 0) + 10 * u, PH_C[1], PH_C[2] + 0.03 * u,
                      sh=shake(t, L[lid], 6, 0.25, 3)) if name != 'ph25a' else view(
            phone_src(ui_speaker(t, _lvl(lid, t), PICK)), PH_C[0] + 45 - 10 * u, PH_C[1], PH_C[2] + 0.05 + 0.03 * u, sh=shake(t, L[lid], 6, 0.25, 3))
        if name == 'ph20': img = card_in(img, CARD_MAI, t, CARDM, (1490, 198))
        if name == 'ph25a': img = card_in(img, CARD_WANDAN, t, CARDW, (1450, 150))
        return img
    return f
def S_ph18(t, t0):
    # v5 23a + 18: he has dialled her: 呼叫中 (ringback tone), she picks up on the first ring (the screen changes to 通话中 · 免提), then her line
    u = U('ph18', t)
    ui = ui_dial(t) if t < PICK else ui_speaker(t, _lvl('18', t), PICK)
    img, M = view(phone_src(ui), PH_C[0] + 10 * u, PH_C[1], PH_C[2] + 0.03 * u, sh=shake(t, L['18'], 6, 0.25, 3))
    return img
def S_wait(t, t0):
    # v5: "...What's inside?" lands on Logan; he answers in the same shot: 19 "Rex Calloway was just in my apartment."
    img, M = cam('wait', t, 'logan_flat', (620, 430, 1.1), (608, 405, 1.18), lid='19a')
    return img
def S_cq(t, t0):
    # v5 19: "He wants to buy our company."  the cheque on the desk (the call still open on the phone beside it)
    img, M = cam('cq', t, 'phone_desk', CQ_A, CQ_B, img=phone_src(ui_speaker(t, 0.0, PICK)))
    return quad_paste(img, _CHQ_F, [pt(M, *q) for q in CHQQ])     # the cheque printed again at screen resolution into the same quad, so its text stays sharp this close
def S_fine(t, t0):
    # v5 21: "...It's fine, I said it to him in English."  finger up, pleased with himself (the drawing from his correction of Rex)
    img, M = cam('fine', t, 'logan_correct', FN_A, FN_B, lid='21b')
    return img
def S_pt(t, t0):
    tw = L['19b'] + wt('19b', '不')
    img, M = view(talk('logan_point', '19b', t), 760, 420, lerp(1.12, 1.02, ease_out((t - t0) / 0.3)), sh=shake(t, tw, 10, 0.3, 5))
    return img
def S_pt21(t, t0):
    img, M = view(talk('logan_point', '21', t), 900, 330, 1.42 + 0.04 * U('pt21', t), sh=shake(t, L['21'], 14, 0.35, 9))
    m_, c_ = focus_lines(t, alpha=0.5, seed=17, inner=(0.82, 0.74), col=(1.0, 0.95, 0.8)); img = over(img, c_, m_)
    if t < PT21_0 + 0.9: img = comp(img, CARD_MAI, 1.0)
    return img
def _cold(t):
    # ONE continuous slow push-in on the same drawing for the whole threat (never a cut between two zooms of one drawing)
    # v3: the line is three shots now: Rex (slow push-in), Logan's pointing hand on "all ten fingers", Rex closer and off-centre for "till Friday"
    if t < FING0:
        u = smooth(clamp01((t - COLD0) / (FING0 - COLD0)))
        img, M = view(talk('rex_cold', '22', t), lerp(CO_A[0], CO_B[0], u), lerp(CO_A[1], CO_B[1], u), lerp(CO_A[2], CO_B[2], u), sh=shake(t, COLD0 + 0.1, 8, 0.3, 4))
        return vig(img, 0.35 + 0.08 * u)
    u = smooth(clamp01((t - COLD2_0) / (DOOR0 - COLD2_0)))
    img, M = view(talk('rex_cold', '22', t), lerp(CO2_A[0], CO2_B[0], u), lerp(CO2_A[1], CO2_B[1], u), lerp(CO2_A[2], CO2_B[2], u))
    img = vig(img, 0.45 + 0.05 * u)
    return comp(img, HUD_TICK, 1.0) if HUD2 <= t < HUD2_END else img
def S_fing(t, t0):
    # Logan's hands while Rex, off-screen, counts fingers; the HUD tick lands on "fingers"
    # v5: his two hands on Rex's cheque (he has not stood up or pointed at anyone in the new order; the pointing drawing is now only his re-enactment for 丝雨)
    img, M = cam('fing', t, 'logan_cheque', FI_A, FI_B)
    img = vig(img, 0.4)
    return card_in(img, HUD_TICK, t, HUD2, HUD2_XY) if t < HUD2_END else img
def S_cold(t, t0):
    tt = t - t0
    return _cold(t)
def S_cold2(t, t0):
    return _cold(t)
def S_door(t, t0):
    img, M = cam('door', t, 'rex_door', (700, 470, 1.0), (720, 450, 1.1))
    return img
def S_spy(t, t0):
    tt = t - t0
    img, M = cam('spy', t, 'spies', (800, 500, 1.02), (640, 480, 1.3))
    if 0.5 < tt < 1.3: img = sweat_drop(img, *pt(M, 560, 250), 30 * M[0, 0] / 1.3, 1.0)
    return flick(img, t - SPY0 + 0.3)
def S_spy2(t, t0):
    # v3 (optional): a separate complete drawing: the thumb across the throat, slapped down.  One held drawing + a jolt and impact marks on the slap.
    img, M = cam('spy2', t, 'spies_gesture', SP2_A, SP2_B, sh=shake(t, SLAP, 12, 0.3, 6))
    if 0 <= t - SLAP < 0.35: img = emph_marks(img, *pt(M, *SP2_PT), 70, t, 1 - (t - SLAP) / 0.35, col=(1, 1, 1))
    return flick(img, t - SPY2_0 + 0.8)
def S_off(t, t0):
    img, M = cam('off', t, 'logan_capoff', (760, 480, 1.06), (770, 440, 1.14), lid='25')
    return img
def S_pov(t, t0):
    img, M = cam('pov', t, 'cap_pov', POV_A, POV_B)
    img = vig(img, 0.4)
    img = card_in(img, HUD_TROUBLE, t, HUD3, (450, 170))
    return card_in(img, CARD_MAFAN, t, CARDT, (1470, 160))

# camera table for keys measured after generation (source px: centre x, centre y, zoom)
PT_A, PT_B = (800, 420, 1.08), (800, 410, 1.14); PT_C = (800, 400, 1.22)
CC_A, CC_B = (815, 216, 1.9), (815, 210, 1.98); CC_PT = (1000, 60)
MAT_A, MAT_B = (768, 585, 1.0), (768, 585, 1.025)
FR_A, FR_B = (768, 500, 1.0), (768, 490, 1.045)
IN_A, IN_B = (768, 512, 1.0), (740, 500, 1.08)
TAP_A, TAP_B = (800, 700, 1.08), (800, 700, 1.16); TAP_PT = (1075, 398)
BL_A, BL_B = (700, 440, 1.04), (700, 430, 1.1)
CO_A, CO_B = (800, 432, 1.0), (800, 390, 1.12); CO2_A, CO2_B = (590, 300, 1.4), (590, 290, 1.47)   # v3: his whole head stays in frame
FI_A, FI_B = (560, 770, 1.7), (560, 770, 1.78)     # v5 (was the pointing hand: (480, 340, 1.55), (470, 335, 1.62) on logan_point)
SP2_A, SP2_B = (768, 512, 1.0), (640, 440, 1.16); SP2_PT = (610, 440)
POV_A, POV_B = (768, 540, 1.0), (768, 560, 1.1)
AL_A, AL_B = (590, 296, 1.6), (590, 290, 1.66)
CQ_A, CQ_B = (1140, 600, 1.96), (1140, 596, 2.03)
FN_A, FN_B = (570, 410, 1.12), (575, 395, 1.19)
PH_C = (700, 640, 1.0)     # cy is clamped by view(): the desk shots sit at the bottom of the drawing so the phone clears the caption band
CARD8_XY, CARDJ_XY, HUD1_XY = (340, 380), (340, 555), (390, 695)
_cp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cams.py')
if os.path.exists(_cp): exec(open(_cp).read())

FN = {'hall': S_hall, 'stop': S_stop, 'sil': S_sil, 'arms': S_arms, 'lq': S_lq, 'keys': S_keys, 'point': S_point, 'capt': S_capt, 'in': S_in, 'tear': S_tear,
      'sit': S_sit, 'pset': S_pset, 'buy': S_buy, 'tap': S_tap, 'slide': S_slide, 'chq': S_chq, 'thumb': S_thumb, 'react': S_react, 'corr': S_corr,
      'blank': S_blank, 'chk': S_chk, 'and': S_and, 'scan': S_scan, 'ns': S_ns, 'alone': S_alone, 'ph18': S_ph18, 'wait': S_wait, 'cq': S_cq, 'fine': S_fine, 'pt': S_pt,
      'ph20': S_ph('ph20', '20'), 'pt21': S_pt21, 'cold': S_cold, 'cold2': S_cold2, 'door': S_door, 'spy': S_spy, 'spy2': S_spy2, 'capc': S_capc, 'mat': S_mat, 'point2': S_point2, 'free': S_free, 'kreact': S_kreact, 'keys2': S_keys2, 'lap': S_lap,
      'sit2': S_sit2, 'hurt': S_hurt, 'fing': S_fing, 'ph25a': S_ph('ph25a', '25a'), 'ph24': S_ph('ph24', '24'), 'off': S_off, 'pov': S_pov}

def frame(t):
    name, t0 = shot_at(t)
    out = finish(FN[name](t, t0))
    wf = white_flash(t)
    if wf > 0: out = out * (1 - wf) + wf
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
