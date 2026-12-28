# Ep01 scene 1 renderer (beats 1-16: cold open, title, airport).  Held key drawings + camera moves (pans / push-ins / snap zooms),
# mouth flaps on twos from aligned masked-edit patches, blinks, hair sway, and code-drawn FX / cards / screen faces / title.
# Same limited-animation approach as ep-alpaca/anime-ep.  No AI video, no frame interpolation.
# usage: render.py OUT_clean.mp4 [--preview t1,t2,...]
import sys, os, math, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
from fx import *     # noqa

def rd(p): return np.array(Image.open(p).convert('RGB')).astype(np.float32) / 255
def patch_on(img, k):
    p = np.array(Image.open(G + f'layers/{k}.png')).astype(np.float32) / 255
    x, y = map(int, open(G + f'layers/{k}.txt').read().split())
    out = img.copy(); reg = out[y:y + p.shape[0], x:x + p.shape[1]]; a = p[..., 3:4]
    out[y:y + p.shape[0], x:x + p.shape[1]] = reg * (1 - a) + p[..., :3] * a
    return out

KEYS = ['lei_cage', 'biao_cage', 'logan_cage', 'cage_wide', 'farm', 'air_plate', 'logan_hero', 'taxi', 'logan_cash', 'logan_upside',
        'siyu_ring', 'logan_hug', 'hug_taxi', 'siyu_air', 'logan_plead', 'hug_siyu', 'apt_code', 'video_call', 'plane_pacific', 'plane_land']
IM = {k: rd(G + k + '.png') for k in KEYS}
IM['umm'] = patch_on(IM['logan_hug'], 'umm_face')     # v3: frozen awkward "Ummm" face (closed pursed mouth), same arms-out pose
# paint out the small letter on A Biao's right glove in the wide (sample the glove's own black leather)
def _fix_glove(img):
    x0, y0, x1, y1 = 1072, 405, 1092, 431
    reg = (img[y0:y1, x0:x1] * 255).astype(np.uint8)
    m = (reg.max(2) > 70).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((3, 3), np.uint8))
    img[y0:y1, x0:x1] = cv2.inpaint(reg, m, 3, cv2.INPAINT_TELEA).astype(np.float32) / 255
    return img
IM['cage_wide'] = _fix_glove(IM['cage_wide'])
OPEN = {'lei_cage': 'lei_open', 'biao_cage': 'biao_open', 'logan_cage': 'lcage_open2', 'logan_cash': 'cash_open2', 'logan_upside': 'ups_open',
        'logan_hug': 'hug_open2', 'siyu_ring': 'ring_open', 'siyu_air': 'air_open', 'hug_taxi': 'hugt_open', 'logan_plead': 'plead_open2', 'hug_siyu': 'hugs_open'}
BLINK = {'logan_cage': 'lcage_blink', 'siyu_air': 'air_blink', 'logan_hero': 'hero_blink'}
for k, pk in OPEN.items():
    if os.path.exists(G + f'layers/{pk}.png'): IM[k + '_o'] = patch_on(IM[k], pk)
    else: IM[k + '_o'] = IM[k]; print('no patch', pk)
for k, pk in BLINK.items(): IM[k + '_b'] = patch_on(IM[k], pk)
IM['farm_t'] = patch_on(IM['farm'], 'cow_turn')

# ------------------------------------------------------------------ mouths, blinks, hair
OPEN_V = {1, 2, 3, 4, 5, 8, 9, 10, 11, 12, 13}
def flap(lid, t, cut=None):
    v = J[lid]['visemes']; tl = twos(t) - L[lid]
    vv = [x for x in v if x[0] > 0 or x is v[0]]
    if tl < 0 or tl > speech_end(lid) + 0.05: return False
    if cut is not None and tl > cut: return False
    cur = 0
    for ts, vid in vv:
        if ts <= tl: cur = vid
        else: break
    n = int(round(twos(t) * FPS)) // 2
    if cur in (0, 21): return False
    if cur in OPEN_V: return n % 3 != 2
    return n % 2 == 0
def blink(t, times, n=3): return any(0 <= fr(t) - fr(b) < n for b in times)
def pick(key, o=False, b=False):
    if b and key + '_b' in IM: return IM[key + '_b']
    if o: return IM[key + '_o']
    return IM[key]

def hair_mask(img, box, kind='dark'):
    g = img.mean(2); warm = img[..., 0] - img[..., 2]
    if kind == 'dark': m = ((g < 0.36) & (warm > 0.03))
    else: m = (warm > 0.18) & (g > 0.3) & (g < 0.85) & (img[..., 1] - img[..., 2] > 0.1)
    m = m.astype(np.float32)
    bm = np.zeros_like(m); bm[box[1]:box[3], box[0]:box[2]] = 1
    bm = cv2.GaussianBlur(bm, (0, 0), 30)
    return cv2.GaussianBlur(m, (0, 0), 5) * bm
HB = {'siyu_air': ((700, 120, 1130, 760), 280, 'dark'), 'siyu_ring': ((700, 110, 1120, 760), 260, 'dark'),
      'logan_hero': ((690, 60, 900, 168), 60, 'blond')}
HM = {k: (hair_mask(IM[k], b, kd), y0) for k, (b, y0, kd) in HB.items()}
_YX = {}
def sway(src, key, t, amp=2.0, per=2.3, ramp=400):
    if key not in HM: return src
    m, y0 = HM[key]
    h, w = src.shape[:2]
    if (h, w) not in _YX: _YX[(h, w)] = np.mgrid[0:h, 0:w].astype(np.float32)
    yy, xx = _YX[(h, w)]
    ph = 2 * math.pi * twos(t) / per
    dx = m * amp * np.sin(ph - yy / 260.0) * np.clip((yy - y0) / ramp, 0, 1)
    return cv2.remap(src, xx - dx, yy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

def talk(t, key, lid, blinks=(), hair=0.0, cut=None, ramp=400):
    o = flap(lid, t, cut) if lid else False
    b = blink(t, blinks)
    src = pick(key, o, b)
    if hair: src = sway(src, key, t, hair, ramp=ramp)
    return src

# ------------------------------------------------------------------ colours / text layers
GOLD = (255, 205, 90, 255); CREAM = (255, 248, 235, 255); PINK = (255, 150, 180, 255); CYAN = (120, 230, 255, 255)
def card_layer(lines, x, y, w, h, accent=(255, 150, 180)):
    """styled lower-third / upper-left name or vocab card: lines = [(text, font, size, rgba, dy)]"""
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 20, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 20, fill=(255, 250, 242, 238))
        d.rounded_rectangle([x, y, x + 16, y + h], 8, fill=accent + (255,))
        for s, fk, sz, col, dy in lines: d.text((x + 40, y + dy), s, font=font(fk, sz), fill=col)
    return rgba_layer(dr)
DARK = (45, 30, 25, 255); MID = (110, 80, 65, 255)
CARD_SI = card_layer([('刘丝雨', 'hira', 54, DARK, 18), ('Liú Sīyǔ', 'song', 30, MID, 84), ('联合创始人 · 营销', 'hira', 34, (200, 70, 110, 255), 126),
                      ('co-founder · marketing', 'song', 28, MID, 172)], 1360, 520, 470, 220)
CARD_AN = card_layer([('安守仁', 'hira', 54, DARK, 18), ('Ān Shǒurén  ·  "Logan"', 'song', 30, MID, 84), ('灯笼AI · CEO', 'hira', 34, (40, 110, 190, 255), 126),
                      ('Lantern AI · CEO', 'song', 28, MID, 172)], 70, 70, 470, 220, accent=(110, 170, 240))
def mk_hehuo(row):
    def dr(im, d):
        x, y, w, h = 70, 60, 640, 300 if row >= 2 else 180
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 240), outline=(196, 140, 20, 255), width=5)
        d.text((x + 36, y + 22), '合伙人', font=font('hira', 78), fill=(196, 140, 20, 255))
        d.text((x + 300, y + 32), 'héhuǒrén', font=font('song', 44), fill=(110, 70, 45, 255))
        d.text((x + 300, y + 92), '= business partner', font=font('song', 32), fill=(110, 80, 60, 255))
        d.line([(x + 608, y + 40), (x + 588, y + 80), (x + 618, y + 22)], fill=(50, 160, 70, 255), width=0)
        d.line([(x + 560, y + 60), (x + 585, y + 92), (x + 625, y + 36)], fill=(50, 160, 70, 255), width=10, joint='curve')
        if row >= 2:
            d.line([(x + 30, y + 160), (x + w - 30, y + 160)], fill=(210, 180, 150, 255), width=3)
            d.text((x + 36, y + 182), '火锅人', font=font('hira', 64), fill=(200, 70, 60, 255))
            d.text((x + 300, y + 186), 'huǒguō rén', font=font('song', 40), fill=(110, 70, 45, 255))
            d.text((x + 300, y + 238), '= "hotpot person"', font=font('song', 30), fill=(110, 80, 60, 255))
            d.line([(x + 565, y + 190), (x + 615, y + 245)], fill=(210, 50, 45, 255), width=10); d.line([(x + 615, y + 190), (x + 565, y + 245)], fill=(210, 50, 45, 255), width=10)
    return rgba_layer(dr)
HEHUO = [None, mk_hehuo(1), mk_hehuo(2)]

def mk_title():
    def dr(im, d):
        f = font('heavy', 176); s = '玉米地来的老外'
        tw = d.textlength(s, font=f); x = (W - tw) / 2; y = 330
        d.text((x + 10, y + 14), s, font=f, fill=(20, 8, 0, 200))
        d.text((x, y), s, font=f, fill=(255, 214, 90, 255), stroke_width=10, stroke_fill=(70, 30, 10, 255))
        text_c(d, (W / 2, 245), '《', font('heavy', 1), (0, 0, 0, 0))
        text_c(d, (W / 2, 640), '第1集：听懂了', font('heavy', 84), (255, 250, 240, 255), stroke=7, sfill=(70, 30, 10, 255))
        text_c(d, (W / 2, 750), 'THE FOREIGNER FROM THE CORNFIELD   ·   Ep. 1  "Totally Got It"', font('song', 36), (255, 240, 215, 245), stroke=3, sfill=(40, 20, 5, 220))
    return rgba_layer(dr)
TITLE_L = mk_title()
DAYS_L = shadowed([('两天前', 'kai', 120, (W / 2, H * 0.45), CREAM), ('two days earlier', 'song', 44, (W / 2, H * 0.58), (235, 225, 210, 230))])
REC_TXT = rgba_layer(lambda im, d: d.text((1742, 44), 'REC', font=font('hira', 40), fill=(255, 255, 255, 240), stroke_width=3, stroke_fill=(0, 0, 0, 150)))
def rec(img, t):
    img = comp(img, REC_TXT, 1.0)
    if (int(t * 1.5) % 2) == 0:
        m = np.zeros((H, W), np.float32); cv2.circle(m, (1716, 68), 17, 1.0, -1, cv2.LINE_AA)
        img = over(img, np.array([0.95, 0.12, 0.12], np.float32), m)
    return img

# chat bubbles (livestream comments) rising on the left
# CHATS now lives in times.py (v4: third bubble 这老外能活几天？; audio.py pops follow the same list)
def mk_bubble(s):
    f = font('yuan', 40); tw = int(ImageDraw.Draw(Image.new('RGB', (1, 1))).textlength(s, font=f))
    im = Image.new('RGBA', (tw + 60, 74), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, tw + 56, 70], 34, fill=(255, 255, 255, 215), outline=(255, 140, 175, 255), width=4)
    d.text((28, 10), s, font=f, fill=(70, 40, 50, 255))
    return np.array(im).astype(np.float32) / 255
BUB = [mk_bubble(s) for s, _ in CHATS]
def chats(img, t, t0):
    for (s, dt), b in zip(CHATS, BUB):
        u = t - t0 - dt
        if u < 0 or u > 3.2: continue
        a = min(1, u / 0.2) * (1 - smooth((u - 2.6) / 0.6))
        k = back_out(min(1, u / 0.25))
        y = int(820 - 95 * (u * 1.25)); x = 60 + int(20 * math.sin(u * 2 + dt))
        if y < 120: continue
        bb = cv2.resize(b, (max(2, int(b.shape[1] * k)), max(2, int(b.shape[0] * k))))
        hh, ww = bb.shape[:2]
        if y + hh > H or x + ww > W: continue
        reg = img[y:y + hh, x:x + ww]; al = bb[..., 3:4] * a
        img[y:y + hh, x:x + ww] = reg * (1 - al) + bb[..., :3] * al
    return img

# ------------------------------------------------------------------ taxi screen faces
SCR_Q = {'taxi': np.float32([[483, 628], [715, 639], [707, 741], [480, 727]]), 'hug_taxi': np.float32([[246, 576], [525, 577], [507, 714], [240, 697]])}
def screen_mask(key):
    im = IM[key]; dark = (im.max(2) < 0.10).astype(np.uint8)
    n, lab = cv2.connectedComponents(dark)
    seed = {'taxi': (590, 690), 'hug_taxi': (330, 640)}[key]
    m = (lab == lab[seed[1], seed[0]]).astype(np.float32)
    return cv2.GaussianBlur(cv2.erode(m, np.ones((5, 5), np.uint8)), (0, 0), 1.5)
SCR_M = {k: screen_mask(k) for k in SCR_Q}
FW, FH = 800, 400
def face_canvas(kind, t, talk_open=False):
    """draw a glowing screen face on an FW x FH canvas (float RGB on black)."""
    c = np.zeros((FH, FW, 3), np.float32)
    cy_ = (0.45, 0.95, 1.0); red = (1.0, 0.25, 0.25); grn = (0.3, 1.0, 0.45); pink = (1.0, 0.45, 0.7)
    def col(m, rgb): return m[..., None] * np.array(rgb, np.float32)
    m = np.zeros((FH, FW), np.float32)
    if kind in ('smile', 'talk'):
        for ex in (270, 530): cv2.ellipse(m, (ex, 160), (32, 58), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
        if talk_open: cv2.ellipse(m, (400, 285), (70, 42), 0, 0, 180, 1.0, -1, cv2.LINE_AA)
        else: cv2.ellipse(m, (400, 265), (95, 50), 0, 15, 165, 1.0, 16, cv2.LINE_AA)
        c += col(m, cy_)
    elif kind == 'load':
        ang0 = (int(twos(t) * 12)) * (2 * math.pi / 12)
        for i in range(12):
            a = ang0 - i * 2 * math.pi / 12
            mm = np.zeros((FH, FW), np.float32)
            cv2.circle(mm, (int(400 + 120 * math.cos(a)), int(200 + 120 * math.sin(a))), 22, 1.0, -1, cv2.LINE_AA)
            c += col(mm, cy_) * (1 - i / 12) ** 1.5
    elif kind == 'x':
        for ex in (270, 530):
            cv2.line(m, (ex - 45, 115), (ex + 45, 205), 1.0, 18, cv2.LINE_AA); cv2.line(m, (ex + 45, 115), (ex - 45, 205), 1.0, 18, cv2.LINE_AA)
        pts = np.array([[300 + i * 20, 290 + (12 if i % 2 else -12)] for i in range(11)], np.int32)
        cv2.polylines(m, [pts], False, 1.0, 14, cv2.LINE_AA)
        c += col(m, red)
    elif kind == 'check':
        for ex in (270, 530): cv2.ellipse(m, (ex, 185), (52, 46), 0, 200, 340, 1.0, 16, cv2.LINE_AA)
        cv2.ellipse(m, (400, 255), (90, 55), 0, 15, 165, 1.0, 16, cv2.LINE_AA)
        c += col(m, grn)
    elif kind == 'heart':
        for ex in (250, 550): cv2.ellipse(m, (ex, 185), (48, 42), 0, 200, 340, 1.0, 15, cv2.LINE_AA)
        c += col(m, cy_)
        mm = np.zeros((FH, FW), np.float32)
        s = 95 * (1 + 0.08 * max(0, math.sin(2 * math.pi * twos(t) / 0.6)) ** 3)
        cv2.fillPoly(mm, [heart_poly(400, 230, s)], 1.0, cv2.LINE_AA)
        c += col(mm, pink)
    elif kind == 'blush':
        for ex, d in ((270, 1), (530, -1)):
            cv2.line(m, (ex - 40 * d, 130), (ex + 40 * d, 165), 1.0, 15, cv2.LINE_AA); cv2.line(m, (ex + 40 * d, 165), (ex - 40 * d, 200), 1.0, 15, cv2.LINE_AA)
        cv2.ellipse(m, (400, 275), (40, 28), 0, 0, 360, 1.0, 12, cv2.LINE_AA)
        c += col(m, cy_)
        mm = np.zeros((FH, FW), np.float32)
        for bx in (170, 630):
            for i in range(3): cv2.line(mm, (bx - 40 + i * 28, 260), (bx - 55 + i * 28, 290), 1.0, 9, cv2.LINE_AA)
        c += col(mm, pink)
    glow = cv2.GaussianBlur(c, (0, 0), 14) * 1.4
    return np.clip(c + glow, 0, 1)
def put_face(src, key, kind, t, talk_open=False, inset=0.10):
    q = SCR_Q[key].copy(); cen = q.mean(0); q = cen + (q - cen) * (1 - inset)
    Mp = cv2.getPerspectiveTransform(np.float32([[0, 0], [FW, 0], [FW, FH], [0, FH]]), q)
    f = cv2.warpPerspective(face_canvas(kind, t, talk_open), Mp, (src.shape[1], src.shape[0]), flags=cv2.INTER_LINEAR)
    m = SCR_M[key][..., None]
    return src * (1 - m) + np.maximum(src, f) * m

# ------------------------------------------------------------------ extra FX
def desat(img, s=0.25, tint=(1.04, 0.98, 0.88)):
    g = img.mean(2, keepdims=True)
    return np.clip((g + (img - g) * s) * np.array(tint, np.float32), 0, 1)
def grain(img, t, a=0.04):
    r = np.random.default_rng(fr(twos(t)))
    n = cv2.resize(r.normal(0, 1, (H // 3, W // 3)).astype(np.float32), (W, H))
    return np.clip(img + n[..., None] * a, 0, 1)
_SPOT = {}
def spot_mask(cx, cy, rx, ry):
    k = (cx, cy, rx, ry)
    if k not in _SPOT:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
        _SPOT[k] = np.clip(1.25 - r, 0, 1) ** 1.3
    return _SPOT[k]
def motes(img, t, area, n=40, seed=3):
    r = np.random.default_rng(seed); m = np.zeros((H, W), np.float32); tb = twos(t)
    for i in range(n):
        x = r.uniform(area[0], area[2]) + 25 * math.sin(tb * 0.5 + i); y = area[1] + ((r.uniform(0, 1) * (area[3] - area[1]) + 18 * tb * r.uniform(0.5, 1.5)) % (area[3] - area[1]))
        cv2.circle(m, (int(x), int(y)), int(r.uniform(1, 3)), 1.0, -1, cv2.LINE_AA)
    return over(img, np.array([1, 0.95, 0.8], np.float32), cv2.GaussianBlur(m, (0, 0), 0.8) * 0.6)
def leaf(img, t, t0, M):
    u = t - t0
    if u < 0 or u > 3.5: return img
    x = -60 + 620 * u; y = 260 + 90 * math.sin(u * 2.2) + 40 * u
    ang = 40 * math.sin(u * 4)
    m = np.zeros((H, W), np.float32)
    cv2.ellipse(m, (int(x), int(y)), (26, 12), ang, 0, 360, 1.0, -1, cv2.LINE_AA)
    img = over(img, np.array([0.85, 0.55, 0.15], np.float32), m)
    m2 = np.zeros((H, W), np.float32); c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    cv2.line(m2, (int(x - 26 * c), int(y - 26 * s)), (int(x + 30 * c), int(y + 30 * s)), 1.0, 2, cv2.LINE_AA)
    return over(img, np.array([0.45, 0.25, 0.05], np.float32), m2 * 0.8)
def glint(img, x, y, t, t0, s=70):
    u = (t - t0) / 0.45
    if u < 0 or u > 1: return img
    m = np.zeros((H, W), np.float32); star(m, x, y, s * math.sin(math.pi * u), 0.3)
    img = over(img, np.array([1, 0.95, 0.8], np.float32), cv2.GaussianBlur(m, (0, 0), 6) * 0.8)
    return over(img, np.ones(3, np.float32), m)
def rewind_fx(img, t, u):
    r = np.random.default_rng(fr(t))
    out = img.copy()
    for _ in range(3):   # VHS tracking bands
        y = int(r.uniform(0, H)); h = int(r.uniform(8, 30)); sh = int(r.uniform(-40, 40))
        out[y:y + h] = np.roll(out[y:y + h], sh, axis=1) * 0.85 + 0.15
    m, c = speed_lines_h(t, 50, 0.45 * u)
    out = over(out, c, m)
    lay = rgba_layer(lambda im, d: (d.polygon([(130, 70), (90, 100), (130, 130)], fill=(255, 255, 255, 240)), d.polygon([(175, 70), (135, 100), (175, 130)], fill=(255, 255, 255, 240))))
    return comp(out, lay, 1.0)

# ------------------------------------------------------------------ shots
def S_open(t, t0):
    if t < SPOT: return np.zeros((H, W, 3), np.float32)
    u = ease_io((t - SPOT) / (shot_end('open') - SPOT))
    img, M = view(IM['cage_wide'], lerp(768, 768, u), lerp(520, 500, u), lerp(1.0, 1.08, u))
    sx, sy = pt(M, 760, 640)
    m = spot_mask(int(sx), int(sy), 900, 560)
    k = smooth((t - SPOT) / 0.12)
    img = img * (0.18 + 0.82 * m[..., None]) * k
    img = motes(img, t, (500, 0, 1400, 900), 50, 5)
    if 0 <= t - SPOT < 0.12: img = flash(img, 0.45 * (1 - (t - SPOT) / 0.12))
    return img
def S_lei(t, t0):
    u = ease_io((t - t0) / (shot_end('lei') - t0))
    src = talk(t, 'lei_cage', '002')
    img, M = view(src, lerp(760, 750, u), lerp(400, 380, u), lerp(1.12, 1.22, u))
    img = motes(img, t, (400, 0, 1300, 800), 30, 7)
    return vig(img, 0.45)
def S_biao(t, t0):
    u = ease_io((t - t0) / (shot_end('biao') - t0))
    bob = 10 * abs(math.sin(math.pi * twos(t) / 0.42))
    src = talk(t, 'biao_cage', '003')
    img, M = view(src, lerp(740, 760, u), 430 - bob, lerp(1.12, 1.18, u))
    return vig(img, 0.4)
def S_logan(t, t0):
    u = ease_io((t - t0) / (shot_end('logan') - t0))
    bob = 5 * abs(math.sin(math.pi * twos(t) / 0.55))
    src = talk(t, 'logan_cage', '004', blinks=[L['004'] + 2.2])
    img, M = view(src, lerp(780, 790, u), 420 - bob, lerp(1.1, 1.2, u))
    ts = L['004'] + wt('004', '强壮') - 0.15
    if t > ts:
        k = t - ts; x, y = pt(M, 935, 205)
        img = sweat_drop(img, x, y + 20 * smooth((k - 0.3) / 0.8), 62 * back_out(k / 0.18))
    return vig(img, 0.4)
def S_freeze(t, t0):
    u = ease_io((t - t0) / (shot_end('freeze') - t0))
    z = 1.2 + 0.1 * min(1, (t - t0) * FPS / 2)    # snap zoom on the scratch
    img, M = view(IM['logan_cage'], 790, 400, z * lerp(1.0, 1.04, u), sh=shake(t, t0, 10, 0.2, 4))
    img = grain(desat(img), t)
    a = smooth((t - (L['005'] + wt('005', 'Logan') - 0.1)) / 0.3)
    if a > 0: img = comp(img, CARD_AN, a, dx=-30 * (1 - a))
    if 0 <= t - t0 < 1 / FPS * 2: img = flash(img, 0.35)
    return img
def S_biao_f(t, t0):
    # v4: frozen, desaturated 阿彪 (same freeze-frame world, no bounce, closed mouth) under "about to get his ass kicked"
    u = ease_io((t - t0) / (shot_end('biao_f') - t0))
    img, M = view(IM['biao_cage'], lerp(750, 745, u), lerp(400, 385, u), lerp(1.3, 1.4, u))
    return grain(desat(img), t)
def S_wide_f(t, t0):
    d = shot_end('wide_f') - t0
    u = ease_io(min(1, (t - t0) / d))
    img, M = view(IM['cage_wide'], 768, 500, lerp(1.25, 1.0, u))
    img = img * (0.25 + 0.75 * spot_mask(960, 620, 1000, 620)[..., None])
    img = grain(desat(img), t)
    if t >= BACKUP:
        uu = clamp01((t - BACKUP) / (FARM0 - BACKUP))
        img, M = view(IM['cage_wide'], 768 - 160 * uu, 500, 1.0 + 0.5 * uu ** 2, rot=-6 * uu)
        img = grain(desat(img * (0.25 + 0.75 * spot_mask(960, 620, 1000, 620)[..., None])), t)
        img = rewind_fx(img, t, uu)
    return img
def S_farm(t, t0):
    u = ease_io((t - t0) / (shot_end('farm') - t0))
    src = IM['farm_t'] if t >= COW else IM['farm']
    if t < COW:
        img, M = view(src, lerp(800, 860, u), lerp(520, 560, u), lerp(1.0, 1.08, u))
    else:   # snap zoom onto the cow's stare
        z = 1.0 + min(1, (t - COW) * FPS / 3)
        img, M = view(src, lerp(860, 790, z - 1), lerp(560, 640, z - 1), lerp(1.08, 2.6, z - 1))
    return img if t >= t0 + 0.08 else flash(img, 0.5)
def S_title(t, t0):
    if t >= DAYS0:
        a = smooth((t - DAYS0) / 0.3)
        return comp(np.zeros((H, W, 3), np.float32) + 0.03, DAYS_L, a)
    f = fr(t) - fr(t0)
    bg, M = view(IM['plane_land'], 800, 450, 1.25 + 0.03 * (t - t0))   # v3: title over the Xinhai touchdown
    bg = cv2.GaussianBlur(bg, (0, 0), 6) * 0.45
    m, c = focus_lines(t, 120, (0.55, 0.45), (1, 0.85, 0.4), 0.55, seed=21, width=(3, 12))
    bg = over(bg, c, m)
    k = back_out(min(1, (t - t0) / 0.18), 1.4)
    img = comp(bg, TITLE_L, 1.0, scale=1.6 - 0.6 * k)
    sh = shake(t, t0, 26, 0.45, 8)
    Ms = np.float32([[1, 0, sh[0]], [0, 1, sh[1]]]); img = cv2.warpAffine(img, Ms, (W, H), borderMode=cv2.BORDER_REFLECT)
    if f == 0: return invert_impact(img)
    if f == 1: return flash(img, 0.6)
    img = sparkles(img, t, 16, 9, (300, 250, 1620, 700), 10, 30, (1, 0.95, 0.75))
    return img * (1 - smooth((t - (DAYS0 - 0.25)) / 0.25))
def S_air(t, t0):
    u = ease_io((t - t0) / (shot_end('air') - t0))
    img, M = view(IM['air_plate'], lerp(640, 900, u), lerp(470, 500, u), lerp(1.12, 1.18, u))
    img = sparkles(img, t, 10, 13, (900, 50, 1900, 600), 6, 18, (1, 1, 1))
    return img if t > t0 + 0.3 else img * smooth((t - t0) / 0.3) + 0.03 * (1 - smooth((t - t0) / 0.3))
def S_hero(t, t0):
    u = ease_io((t - t0) / (shot_end('hero') - t0))
    src = sway(pick('logan_hero', b=blink(t, [t0 + 2.6])), 'logan_hero', t, 2.5, per=1.6, ramp=60)
    img, M = view(src, lerp(800, 790, u), lerp(470, 420, u), lerp(1.0, 1.1, u))
    img = leaf(img, t, t0 + 0.4, M)
    img = glint(img, *pt(M, 760, 195), t, t0 + 0.6, 60)
    m, c = speed_lines_h(t, 25, 0.18, seed=5)
    return over(img, c, m)
# ---- v3 backstory inserts (V.O. 006a-c)
CAT_XY = (1200, 600)   # the gold wireframe cat above the Lantern in apt_code
def S_apt(t, t0, tight=False):
    u = U_(t, t0)
    if not tight: img, M = view(IM['apt_code'], lerp(800, 780, u), lerp(500, 480, u), lerp(1.0, 1.08, u))
    else: img, M = view(IM['apt_code'], 1080, 660, lerp(1.7, 1.8, u))
    # the Lantern's hologram breathes (glow pulse only; the cat drawing itself is untouched)
    x, y = pt(M, *CAT_XY); m = np.zeros((H, W), np.float32)
    cv2.circle(m, (int(x), int(y)), int(70 * M[0, 0]), 1.0, -1, cv2.LINE_AA)
    k = 0.5 + 0.5 * math.sin(twos(t) * 2 * math.pi / 1.6)
    img = img + cv2.GaussianBlur(m, (0, 0), 40 * M[0, 0])[..., None] * np.array([1.0, 0.75, 0.25], np.float32) * (0.10 + 0.10 * k)
    img = sparkles(img, t, 6, 31, (x - 90 * M[0, 0], y - 110 * M[0, 0], x + 90 * M[0, 0], y + 60 * M[0, 0]), 4, 12, (1, 0.85, 0.4))
    return np.clip(img, 0, 1)
# 来中国 written on Siyu's blank sign (sign box x 412-1103, y 506-865 in the drawing; her hands cover the lower corners)
SIGN_L = rgba_layer(lambda im, d: text_c(d, (757, 625), '来中国', font('kai', 168), (190, 30, 35, 245)), size=(1536, 1024))
def S_call(t, t0):
    u = U_(t, t0)
    src = IM['video_call'].copy()
    src = comp(src, SIGN_L, 1.0)
    img, M = view(src, 760, lerp(520, 500, u), lerp(1.0, 1.1, u))
    return img
def S_pac(t, t0):
    u = U_(t, t0)
    img, M = view(IM['plane_pacific'], lerp(560, 900, u), lerp(420, 400, u), lerp(1.25, 1.15, u))
    return img
def S_land(t, t0):
    u = U_(t, t0)
    td = t0 + 0.6
    img, M = view(IM['plane_land'], lerp(1060, 960, u), lerp(560, 520, u), lerp(1.25, 1.12, u), sh=shake(t, td, 8, 0.4, 5))
    img = sparkles(img, t, 10, 37, (0, 0, W, H * 0.5), 6, 18, (1, 1, 1))
    return img
def U_(t, t0): return ease_io(clamp01((t - t0) / max(0.1, shot_end(shot_at(t)[0]) - t0)))

def S_taxi(t, t0, kind=None, z0=1.0, z1=1.06, jolt=True):
    u = U_(t, t0)
    if kind is None: kind = 'talk' if flap('010', t) else 'smile'
    src = put_face(IM['taxi'], 'taxi', 'smile' if kind == 'talk' else kind, t, talk_open=(kind == 'talk'))
    sh = shake(t, t0, 8, 0.3, 3) if (kind == 'x' and jolt) else (0, 0)
    img, M = view(src, lerp(620, 600, u), lerp(620, 640, u), lerp(z0, z1, u), sh=sh)
    if t0 == TAXI0 and t - t0 < 0.5: img = sparkles(img, t, 6, 17, (300, 400, 900, 800), 8, 20)
    return img
def S_cash(t, t0):
    # v5: he proudly fans out the paper bills: "我可以用现金付！" (bill flourish = a quick 0.3 s ease-in, not a snap)
    tx = t0 + 0.3
    z = 1.0 + 0.1 * smooth((t - tx) / 0.3)
    u = U_(t, t0)
    img, M = view(talk(t, 'logan_cash', 's13a'), lerp(760, 740, u), lerp(470, 450, u), z * lerp(1.0, 1.03, u), sh=shake(t, tx, 8, 0.2, 3))
    img = sparkles(img, t, 14, 23, (*pt(M, 160, 280), *pt(M, 740, 720)), 10, 30, (1, 0.97, 0.8))
    if tx <= t < tx + 0.5: img = emph_marks(img, *pt(M, 1010, 260), 80, t, 1.0)
    return img
def S_cashr(t, t0):
    # v4: the taxi mocks his cash; he holds the same pose and smile (closed mouth, no flap), one sweat drop
    u = U_(t, t0)
    img, M = view(IM['logan_cash'], lerp(800, 815, u), lerp(360, 345, u), lerp(1.45, 1.55, u))
    k = t - t0 - 0.9
    if k > 0: px, py = pt(M, 985, 215); img = sweat_drop(img, px, py + 30 * smooth((k - 0.2) / 1.0), 50 * back_out(k / 0.18))
    return img
def S_siyu(t, t0, lid='s10', card=True):
    u = U_(t, t0)
    src = talk(t, 'siyu_air', lid, blinks=[L[lid] + 2.0], hair=1.5)
    img, M = view(src, lerp(860, 880, u), lerp(470, 440, u), lerp(1.15, 1.25, u) if card else lerp(1.3, 1.38, u))
    img = sparkles(img, t, 5, 29, (*pt(M, 520, 50), *pt(M, 640, 170)), 8, 22)     # ring light shimmer
    img = chats(img, t, t0)
    if card:
        a = smooth((t - (t0 + 0.5)) / 0.3) * (1 - smooth((t - (shot_end('siyu') - 0.4)) / 0.3))
        if a > 0: img = comp(img, CARD_SI, a, dx=30 * (1 - a))
    return img
def S_plead(t, t0, tight=False):
    # Logan stands OUTSIDE the taxi, turned to Siyu (over her shoulder), pleading with the fanned bills
    u = U_(t, t0)
    src = talk(t, 'logan_plead', 's14')
    img, M = view(src, lerp(880, 930, u), lerp(470, 420, u), lerp(1.02, 1.2, u))   # v5: one slow push-in (the punch-in read as a random zoom)
    for i, (x, y) in enumerate([(1160, 175), (1000, 160)]):
        k = t - t0 - 0.2 - 0.5 * i
        if k > 0: px, py = pt(M, x, y); img = sweat_drop(img, px, py + 30 * smooth((k - 0.2) / 0.9), 48 * back_out(k / 0.18))
    return img
def S_ring(t, t0, lid='s12a'):
    u = U_(t, t0)
    src = talk(t, 'siyu_ring', lid, hair=1.2)
    img, M = view(src, lerp(820, 830, u), lerp(430, 420, u), lerp(1.1, 1.18, u))
    k = 0.5 + 0.5 * math.sin(twos(t) * 7) if lid == 's12a' else 1.0      # she fiddles with the ring light
    m = np.zeros((H, W), np.float32); x, y = pt(M, 560, 268); cv2.circle(m, (int(x), int(y)), int(95 * M[0, 0]), 1.0, 14, cv2.LINE_AA)
    img = over(img, np.array([1, 1, 0.95], np.float32), cv2.GaussianBlur(m, (0, 0), 18) * 0.5 * k)
    return img
def S_hug(t, t0, tight=False):
    u = U_(t, t0)
    src = talk(t, 'logan_hug', 's11')
    if not tight: img, M = view(src, lerp(770, 760, u), lerp(470, 430, u), lerp(1.0, 1.12, u))
    else: img, M = view(src, 768, lerp(300, 290, u), lerp(1.8, 1.9, u))
    img = sparkles(img, t, 20, 41, (0, 0, W, H * 0.6), 10, 30, (1, 0.95, 0.85))
    mm = np.zeros((H, W), np.float32)
    for i, (x, y) in enumerate([(683, 205), (820, 200)]):
        k = math.sin(math.pi * ((twos(t) * 1.3 + i * 0.5) % 1.0)) ** 2
        sx, sy = pt(M, x, y + 40); star(mm, sx, sy, 10 + 16 * k, 0.2)
    return over(img, np.ones(3, np.float32), mm)
def S_umm(t, t0):
    # v3 s12b: frozen mid-hug-pose, awkward; closed pursed mouth for "Ummm..." (no flap)
    u = U_(t, t0)
    img, M = view(IM['umm'], 768, lerp(330, 310, u), lerp(1.35, 1.45, u))
    k = t - t0 - 0.35
    if k > 0: px, py = pt(M, 870, 150); img = sweat_drop(img, px, py + 34 * smooth((k - 0.2) / 1.2), 52 * back_out(k / 0.18))
    return img
def S_hugt(t, t0):
    # the hug lands on SIYU (big Midwest bear hug); she stays stiff, still filming over his shoulder, and corrects him deadpan
    u = U_(t, t0)
    src = talk(t, 'hug_siyu', 's12')
    img, M = view(src, lerp(800, 830, u), lerp(470, 430, u), lerp(1.0, 1.1, u), sh=shake(t, t0, 18, 0.3, 9))
    if t - t0 < 0.1: img = flash(img, 0.5 * (1 - (t - t0) / 0.1))
    m, c = speed_lines_h(t, 40, 0.5 * (1 - clamp01((t - t0) / 0.35)), seed=9)
    img = over(img, c, m)
    if t - t0 < 0.6: img = emph_marks(img, *pt(M, 640, 560), 120, t, 1.0, col=(1, 1, 1))     # squeeze marks
    r1, r2 = L['s12'] + 0.05, L['s12'] + wt('s12', '你') - 0.05
    if t >= r1:
        row = 1 if t < r2 else 2; ts = r1 if row == 1 else r2
        k = back_out((t - ts) / 0.2)
        img = comp(img, HEHUO[row], 1.0, dx=1185, dy=500, scale=(0.9 + 0.1 * k) if row == 1 else 1.0, cx=390, cy=210)
    return img
def S_heart(t, t0):
    u = ease_io((t - t0) / (T_END - t0))
    kind = 'smile' if t < DOOR - 0.6 else 'heart'
    bounce = 6 * math.exp(-max(0, t - DOOR) * 5) * math.sin(max(0, t - DOOR) * 30) if t > DOOR else 0
    src = put_face(IM['taxi'], 'taxi', kind, t)
    img, M = view(src, lerp(600, 600, u), lerp(640, 680, u) - bounce, lerp(1.05, 1.32, u))   # v5: continues from the scan shot's framing (no jump zoom)
    if kind == 'heart':
        hm = np.zeros((H, W), np.float32); r = np.random.default_rng(3); k = t - (DOOR - 0.6)
        for i in range(6):
            x = W / 2 + r.uniform(-300, 300); y = H * 0.55 - 160 * k * r.uniform(0.6, 1.2)
            if k > i * 0.12: cv2.fillPoly(hm, [heart_poly(x, y, r.uniform(16, 30))], 1.0, cv2.LINE_AA)
        img = over(img, np.array([1, 0.45, 0.65], np.float32), hm * 0.9)
    return img

FN = {'open': S_open, 'lei': S_lei, 'biao': S_biao, 'logan': S_logan, 'freeze': S_freeze, 'wide_f': S_wide_f, 'farm': S_farm,
      'apt': S_apt, 'apt2': lambda t, t0: S_apt(t, t0, True), 'call': S_call, 'pac': S_pac, 'land': S_land,
      'title': S_title, 'air': S_air, 'hero': S_hero, 'siyu': S_siyu, 'hug': S_hug, 'hug2': lambda t, t0: S_hug(t, t0, True), 'hugt': S_hugt,
      'ring': S_ring, 'umm': S_umm, 'siyu2': lambda t, t0: S_siyu(t, t0, 's12c', card=False),
      'taxi': S_taxi, 'cash': S_cash, 'load': lambda t, t0: S_taxi(t, t0, 'load', 1.06, 1.09), 'fail': lambda t, t0: S_taxi(t, t0, 'x', 1.12, 1.17), 'cashr': S_cashr, 'fail2': lambda t, t0: S_taxi(t, t0, 'x', 1.2, 1.23, jolt=False),
      'biao_f': S_biao_f, 'rewind': lambda t, t0: S_wide_f(t, shot_start('wide_f')),
      'plead': S_plead, 'taxi2': lambda t, t0: S_taxi(t, t0, 'x', 1.2, 1.24, jolt=False), 'ring2': lambda t, t0: S_ring(t, t0, 's15'),
      'scan': lambda t, t0: S_taxi(t, t0, 'check', 1.0, 1.05), 'heart': S_heart}
REC_ON = SIYU0

def frame(t):
    name, t0 = shot_at(t)
    img = FN[name](t, t0)
    if t >= REC_ON: img = rec(img, t)
    fade = min(1.0, (T_END - t) / 0.8)
    return finish(img) * smooth(fade)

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
