# Ep03 scene 4 renderer ("Just wrestling": script rows 1-10).  Pipeline copied from ep02/scene3/scripts/render.py:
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

KEYS = ['phone', 'wipe', 'stance', 'windup', 'pillar', 'dashan_face', 'logan_close', 'knees', 'down', 'wide']
CAND = {'duck': 'ins_duck', 'drag': 'drag_C', 'deyes': 'ins_eyes', 'climb': 'back_C', 'back': 'back_D', 'hook': 'ins_hook', 'grip': 'ins_grip', 'stag': 'back_B',
        'feet': 'ins_feet', 'run': 'ins_run2', 'grit': 'ins_grit', 'fight': 'seq_fight', 'slide': 'seq_slide2', 'lock': 'rnc_C', 'rnc': 'rnc_G', 'rncs': 'rnc_J', 'knees': 'knees_B'}   # v2 picks (see qc/candidates_*.jpg)
IM = {}
for k in KEYS:
    if os.path.exists(G + k + '.png'): IM[k] = rd(G + k + '.png')
    else: print('MISSING KEY', k); IM[k] = np.zeros((1024, 1536, 3), np.float32)
for k, f in CAND.items(): IM[k] = rd(G + 'cand/' + f + '.png')
IM['disc'] = rd(G + 'disc_v2.png')                 # scene 3's crushed disc as a cutout on this scene's floor (scripts/prep_disc.py)
def flush(img, cx, cy, rx, ry, amt=0.75, xmin=0, xmax=99999):
    """Da Shan's skin stays beetroot after the face close-up: a colour grade (no geometry change) on skin-coloured pixels inside a soft ellipse."""
    h, w = img.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
    m = np.clip((1.15 - r) / 0.3, 0, 1) * (xx >= xmin) * (xx <= xmax)
    R, G_, B = img[..., 0], img[..., 1], img[..., 2]
    skin = np.clip((R - B - 0.08) / 0.10, 0, 1) * np.clip((R - 0.25) / 0.15, 0, 1) * np.clip((G_ - B + 0.02) / 0.06, 0, 1)
    m = cv2.GaussianBlur((m * skin).astype(np.float32), (0, 0), 2.0)[..., None] * amt
    lum = (0.3 * R + 0.59 * G_ + 0.11 * B)[..., None]
    tint = np.concatenate([lum * 1.04 + 0.02, lum * 0.62, lum * 0.74], 2)          # the purple-red of the face close-up at the same lightness
    return np.clip(img * (1 - m) + tint * m, 0, 1).astype(np.float32)
IM['logan_close'] = flush(IM['logan_close'], 150, 420, 420, 520, 0.7, xmax=500)     # row 8: the slice of his cheek and ear at frame left
# cams.py sets FL (centre x, centre y, rx, ry, amount, xmin, xmax per drawing): Da Shan's face only, never Logan's
OPEN = {'logan_close': 'lcl_open'}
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
# ------------------------------------------------------------------ cards + the corner counter (all text drawn in code)
CARD_NABEI = word_card(0, 0, 560, '拿背', 'ná bèi', 'Back Take', hsz=112, h=186)
CARD_LUOJIAO = word_card(0, 0, 700, '裸绞', 'luǒjiǎo', 'Rear Naked Choke', hsz=112, h=186)
def card_at(img, card, t, t0, x, y, w=720, h=186):
    """word cards are drawn at the origin; place the top-left corner at (x, y) with the usual pop-in."""
    if t < t0 or t >= (CARDB_END if card is CARD_NABEI else CARDR_END): return img
    k = back_out(clamp01((t - t0) / 0.22))
    M = np.array([[1, 0, x], [0, 1, y]], np.float32)
    lay = cv2.warpAffine(card, M, (W, H), flags=cv2.INTER_LINEAR)
    return comp(img, lay, min(1, k * 1.5), scale=0.9 + 0.1 * k, cx=x + w / 2, cy=y + h / 2)
CX, CY, CW = 1330, 60, 530
def mk_counter(two):
    """the series' corner counter (same style as ep02 scene 2): 假装听懂: 3; with two=True the box is taller and has room for a second row."""
    def dr(im, d):
        x, y, w, h = CX, CY, CW, (246 if two else 120)
        d.rounded_rectangle([x + 5, y + 7, x + w + 5, y + h + 7], 22, fill=(10, 5, 5, 120))
        d.rounded_rectangle([x, y, x + w, y + h], 22, fill=(40, 30, 60, 235), outline=(255, 205, 90, 255), width=4)
        f = font('hira', 52); d.text((x + 30, y + 18), '假装听懂', font=f, fill=(255, 245, 230, 255))
        cx_ = x + 30 + d.textlength('假装听懂', font=f) + 22
        dot(d, cx_, y + 36, 6, (255, 245, 230, 255)); dot(d, cx_, y + 62, 6, (255, 245, 230, 255))          # the colon, drawn as two dots
        d.text((x + 400, y + 6), '3', font=font('heavy', 88), fill=(255, 205, 90, 255))
        d.text((x + 30, y + 80), 'pretended to understand', font=font('song', 26), fill=(220, 210, 235, 255))
        if two: d.line([(x + 24, y + 124), (x + w - 24, y + 124)], fill=(120, 105, 150, 255), width=2)
    return rgba_layer(dr)
def mk_row2():
    def dr(im, d):
        x, y = CX, CY + 126
        f = font('hira', 52); d.text((x + 30, y + 18), '真的听懂', font=f, fill=(255, 245, 230, 255))
        cx_ = x + 30 + d.textlength('真的听懂', font=f) + 22
        dot(d, cx_, y + 36, 6, (255, 245, 230, 255)); dot(d, cx_, y + 62, 6, (255, 245, 230, 255))
        d.text((x + 400, y + 6), '1', font=font('heavy', 88), fill=(120, 230, 150, 255))
        d.text((x + 30, y + 80), 'really understood', font=font('song', 26), fill=(220, 210, 235, 255))
    return rgba_layer(dr)
COUNTER1, COUNTER2, ROW2 = mk_counter(False), mk_counter(True), mk_row2()
def counter(img, t):
    if t < CNT0 or t >= CNT_END: return img
    if t < CNT1:
        k = back_out(clamp01((t - CNT0) / 0.22))
        return comp(img, COUNTER1, min(1, k * 1.5), scale=0.9 + 0.1 * k, cx=CX + CW / 2, cy=CY + 60)
    img = comp(img, COUNTER2, 1.0)
    k = back_out(clamp01((t - CNT1 - 0.06) / 0.25), 3.0)
    if t >= CNT1 + 0.06: img = comp(img, ROW2, min(1, k * 1.5), scale=0.7 + 0.3 * k, cx=CX + 420, cy=CY + 126 + 56)
    img = sparkle_glint(img, CX + 470, CY + 150, t, CNT1 + 0.12, 70)
    return sparkle_glint(img, CX + 380, CY + 215, t, CNT1 + 0.26, 40)

# ------------------------------------------------------------------ code effects
def motes(img, t, n=46, seed=3, a=0.55, drift=(26, -7)):
    """chalk dust hanging in the air, drifting very slowly (slow motion): small opaque off-white specks, redrawn on twos."""
    r = np.random.default_rng(seed); m = np.zeros((H, W), np.float32); tb = twos(t)
    for i in range(n):
        x0, y0 = r.uniform(0, W), r.uniform(0, H * 0.8); s = r.uniform(1.5, 4.0); ph = r.uniform(0, 6.28)
        x = (x0 + drift[0] * tb + 6 * math.sin(tb * 0.8 + ph)) % W; y = (y0 + drift[1] * tb) % (H * 0.8)
        cv2.circle(m, (int(x), int(y)), max(1, int(s)), 1.0, -1, cv2.LINE_AA)
    return over(img, np.array([0.93, 0.95, 0.96], np.float32), np.clip(cv2.GaussianBlur(m, (0, 0), 0.8) * a, 0, 1))
def chips(img, t, t0, ox, oy, n=38, seed=6, s=1.0, life=0.9, spread=(-160, -20)):
    """concrete chips and grit thrown off an impact point: small opaque grey bits on ballistic paths."""
    u = t - t0
    if u < 0 or u > life: return img
    r = np.random.default_rng(seed); m = np.zeros((H, W), np.float32); e = np.zeros((H, W), np.float32)
    for i in range(n):
        ang = math.radians(r.uniform(*spread)); sp = r.uniform(250, 950) * s; rad = r.uniform(2, 7) * s
        x = ox + math.cos(ang) * sp * u; y = oy + math.sin(ang) * sp * u + 1500 * u * u
        if u > life * r.uniform(0.6, 1.0): continue
        cv2.circle(e, (int(x), int(y)), int(rad + 2), 1.0, -1, cv2.LINE_AA); cv2.circle(m, (int(x), int(y)), int(rad), 1.0, -1, cv2.LINE_AA)
    img = over(img, np.array([0.12, 0.13, 0.15], np.float32), e)
    return over(img, np.array([0.62, 0.65, 0.66], np.float32), m)
def dust_ring(img, t, t0, cx, cy, rx, ry, dur=0.6):
    """a flat ring of dust kicked out along the floor by a heavy fall (opaque pale strokes, on twos)."""
    u = (twos(t) - t0) / dur
    if u < 0 or u > 1: return img
    m = np.zeros((H, W), np.float32); r = np.random.default_rng(int(twos(t) * 24) + 5); k = ease_out(u)
    for i in range(26):
        a0 = r.uniform(0, 360); ln = r.uniform(8, 26)
        cv2.ellipse(m, (int(cx), int(cy)), (int(rx * (0.35 + 0.75 * k)), int(ry * (0.35 + 0.75 * k))), 0, a0, a0 + ln, 1.0, max(2, int(9 * (1 - u))), cv2.LINE_AA)
    return over(img, np.array([0.8, 0.83, 0.84], np.float32), m * (1 - u) ** 0.5)
def zzz(img, t, t0, x, y, period=2.6):
    """snoring: three Zs rising from the sleeper, one set per snore (font glyphs are letters, not punctuation)."""
    if t < t0: return img
    u = ((twos(t) - t0) % period) / period
    items = []
    for i, (dx, dy, sz) in enumerate(((0, 0, 44), (46, -52, 60), (104, -118, 80))):
        if u > 0.12 + i * 0.16 and u < 0.92: items.append(('Z', 'heavy', sz, (x + dx + 6 * math.sin(u * 6 + i), y + dy - 30 * u), (235, 240, 250, 255)))
    if not items: return img
    def dr(im, d):
        for s_, fk, sz, xy, col in items: d.text(xy, s_, font=font(fk, sz), fill=col, anchor='mm', stroke_width=5, stroke_fill=(20, 26, 40, 255))
    return comp(img, rgba_layer(dr), 1.0)
def impact2(img, t, t0, n=2):
    """the classic 2-frame inverted impact frame, built from the drawing itself."""
    return invert_impact(img) if 0 <= t - t0 < n / FPS - 1e-4 else img

# ------------------------------------------------------------------ shots
def cam(name, t, key, a, b, sh=(0, 0), lid=None, ease=True, img=None):
    u = U(name, t) if ease else (t - shot_start(name)) / (shot_end(name) - shot_start(name))
    src = img if img is not None else (talk(key, lid, t) if lid else IM[key])
    return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), sh=sh)
def S_disc(t, t0):
    img, M = cam('disc', t, 'disc', C['disc'][0], C['disc'][1], ease=False)
    return vig(img, 0.5)
def S_phone(t, t0):
    img, M = cam('phone', t, 'phone', C['phone'][0], C['phone'][1], ease=False)
    return vig(img, 0.5)
def S_wipe(t, t0):
    img, M = cam('wipe', t, 'wipe', C['wipe'][0], C['wipe'][1], ease=False)
    return vig(img, 0.35)
def S_stance(t, t0):
    tt = t - t0
    img, M = view(IM['stance'], *lerp3(C['stance'][0], C['stance'][1], ease_out(tt / 0.35)), sh=shake(t, t0, 8, 0.3, 3))
    return vig(img, 0.3)
def S_wind(t, t0):
    img, M = cam('wind', t, 'windup', C['wind'][0], C['wind'][1], ease=False)
    return vig(motes(img, t), 0.35)
def S_eyes(t, t0):
    img, M = cam('eyes', t, 'stance', C['eyes'][0], C['eyes'][1], ease=False)
    return vig(img, 0.55)
def S_palm(t, t0):
    u = clamp01((t - t0) / (DUCK0 - t0))
    img, M = view(IM['windup'], *lerp3(C['palm'][0], C['palm'][1], u ** 2.2))
    img = motes(img, t, seed=9)
    m_, c_ = focus_lines(t, alpha=0.25 + 0.6 * u, seed=11, inner=(0.9, 0.84), col=(0.9, 0.95, 1.0)); img = over(img, c_, m_)
    return vig(img, 0.35)
def bands(img, t, a=0.5, seed=4, keep=(150, 930)):
    """speed lines in the top and bottom bands of the frame only (ceiling and floor), tapered, on twos; never across the figures."""
    r = np.random.default_rng(seed * 31 + fr(twos(t))); m = np.zeros((H, W), np.float32)
    for _ in range(46):
        y = r.uniform(0, keep[0]) if r.uniform() < 0.5 else r.uniform(keep[1], H)
        x0 = r.uniform(-300, W); ln = r.uniform(350, 1100); th = r.uniform(2, 7)
        cv2.fillConvexPoly(m, np.array([[x0, y - th / 2], [x0, y + th / 2], [x0 + ln, y]], np.int32), 1.0, cv2.LINE_AA)
    return over(img, np.array([1, 1, 1], np.float32), cv2.GaussianBlur(m, (0, 0), 0.8) * a)
def whip(img, t, t0, n=2, k=91, vertical=False):
    """a 2-frame whole-frame motion smear at the head of a shot (a whip of the camera: every pixel moves together)."""
    f = int(round((t - t0) * FPS))
    if f < 0 or f >= n: return img
    kk = int(k * (1 - f / n)) | 1
    return cv2.blur(img, (1, kk) if vertical else (kk, 1))
def impact_bw(t, cx, cy, seed=1, inv=False):
    """a code-drawn impact frame with no bodies: black field, white burst and jagged crack lines from the hit point."""
    r = np.random.default_rng(seed); m = np.zeros((H, W), np.float32)
    for i in range(46):
        th = r.uniform(0, 2 * math.pi); r0 = r.uniform(40, 160); r1 = r.uniform(700, 2300); wd = r.uniform(0.01, 0.045)
        pts = np.array([[cx + math.cos(th) * r0, cy + math.sin(th) * r0], [cx + math.cos(th - wd) * r1, cy + math.sin(th - wd) * r1], [cx + math.cos(th + wd) * r1, cy + math.sin(th + wd) * r1]], np.int32)
        cv2.fillConvexPoly(m, pts, 1.0, cv2.LINE_AA)
    cv2.circle(m, (int(cx), int(cy)), 120, 1.0, -1, cv2.LINE_AA)
    for i in range(9):
        th = r.uniform(0, 2 * math.pi); x, y = cx, cy
        for sgm in range(7):
            th += r.uniform(-0.5, 0.5); ln = r.uniform(60, 190); x2, y2 = x + math.cos(th) * ln, y + math.sin(th) * ln
            cv2.line(m, (int(x), int(y)), (int(x2), int(y2)), 0.0 if sgm < 2 else 1.0, 5, cv2.LINE_AA); x, y = x2, y2
    if inv: m = 1 - m
    return np.dstack([m, m * 0.97, m])
def dustcloud(img, t, t0, cx, cy, n=18, seed=2, spread=260, life=1.1, col=(0.72, 0.75, 0.76), a=0.55):
    """puffs of concrete dust rolling out of an impact (soft pale blobs on twos; an effect layer, no drawing is moved)."""
    u = (twos(t) - t0) / life
    if u < 0 or u > 1: return img
    r = np.random.default_rng(seed); m = np.zeros((H // 2, W // 2), np.float32); k = ease_out(u)
    for i in range(n):
        ang = r.uniform(0, 2 * math.pi); d = r.uniform(0.2, 1.0) * spread * k; rad = r.uniform(18, 55) * (0.5 + k)
        cv2.circle(m, (int((cx + math.cos(ang) * d) / 2), int((cy + math.sin(ang) * d * 0.6 - 40 * k) / 2)), int(rad / 2), 1.0, -1, cv2.LINE_AA)
    m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 9), (W, H))
    return over(img, np.array(col, np.float32), np.clip(m, 0, 1) * a * (1 - u) ** 1.2)
def pulse(t, t0, period=0.9, amt=0.012):
    """the squeeze: a tiny whole-frame zoom throb with each heartbeat."""
    u = ((t - t0) % period) / period
    return amt * math.exp(-u * 6)
def S_duck(t, t0):
    tt = t - t0
    img, M = view(IM['duck'], *lerp3(C['duck'][0], C['duck'][1], ease_out(tt / 0.5)), sh=shake(t, t0, 14, 0.3, 21))
    img = whip(img, t, t0)
    return vig(img, 0.3)
def S_drag(t, t0):
    tt = t - t0
    img, M = view(IM['drag'], *lerp3(C['drag'][0], C['drag'][1], ease_out(tt / 0.45)), sh=shake(t, t0, 18, 0.4, 5))
    img = whip(img, t, t0, 2, 61)
    if tt < 0.5: img = emph_marks(img, *pt(M, *C['drag_miss']), 90, t, 1 - tt / 0.5, col=(1, 1, 1))     # the palm hits nothing
    return vig(img, 0.3)
def S_deyes(t, t0):
    tt = t - t0
    img, M = view(IM['deyes'], *lerp3(C['deyes'][0], C['deyes'][1], ease_out(tt / 0.25)), sh=shake(t, t0, 10, 0.25, 31))
    m_, c_ = focus_lines(t, alpha=0.5, seed=17, inner=(0.92, 0.8), col=(1, 1, 1)); img = over(img, c_, m_)
    return vig(img, 0.45)
def S_climb(t, t0):
    tt = t - t0
    img, M = view(IM['climb'], *lerp3(C['climb'][0], C['climb'][1], ease_out(tt / 1.2)), sh=shake(t, t0, 16, 0.35, 33))
    img = whip(img, t, t0, 2, 71, vertical=True)
    return vig(img, 0.3)
def S_back(t, t0):
    tt = t - t0
    img, M = view(IM['back'], *lerp3(C['back'][0], C['back'][1], ease_io(tt / 1.7)), sh=shake(t, t0, 14, 0.35, 7))
    if tt < 2 / FPS - 1e-4: img = invert_impact(img)
    img = vig(img, 0.3)
    return card_at(img, CARD_NABEI, t, CARDB, *C['card_b'], w=560)
def S_hook(t, t0):
    tt = t - t0
    img, M = view(IM['hook'], *lerp3(C['hook'][0], C['hook'][1], ease_out(tt / 0.4)), sh=shake(t, t0 + 0.05, 10, 0.3, 35))
    img = vig(img, 0.35)
    return card_at(img, CARD_NABEI, t, CARDB, *C['card_b'], w=560)
def S_grip(t, t0):
    tt = t - t0; sh = shake(t, t0, 12, 0.25, 37)
    s2 = shake(t, t0 + 0.55, 12, 0.25, 38)                                                   # he yanks twice; the grip holds
    img, M = view(IM['grip'], *lerp3(C['grip'][0], C['grip'][1], tt / 1.1), sh=s2 if s2 != (0.0, 0.0) else sh)
    return vig(img, 0.4)
def S_stag(t, t0):
    tt = t - t0; sh = (0.0, 0.0)
    for i, st in enumerate((t0, t0 + 0.45, t0 + 0.85)):
        s_ = shake(t, st, 12 + 4 * i, 0.22, 40 + i)
        if s_ != (0.0, 0.0): sh = s_
    img, M = view(IM['stag'], *lerp3(C['stag'][0], C['stag'][1], tt / 1.3), rot=1.2 * math.sin(tt * 4.2), sh=sh)     # the whole frame sways with him
    return vig(img, 0.3)
def S_feet(t, t0):
    tt = t - t0
    img, M = view(IM['feet'], *lerp3(C['feet'][0], C['feet'][1], tt / 0.7), sh=shake(t, t0, 20, 0.5, 44))
    img = whip(img, t, t0, 2, 71)
    return vig(img, 0.35)                                                                   # the drawing has its own streaked background
def S_run(t, t0):
    tt = t - t0; u = tt / (SLAM0 - t0); sh = (0.0, 0.0)
    for i, st in enumerate(RUN_STEPS):
        s_ = shake(t, st, 12 + 5 * i, 0.16, 20 + i)
        if s_ != (0.0, 0.0): sh = s_
    img, M = view(IM['run'], *lerp3(C['run'][0], C['run'][1], u ** 1.5), sh=sh)                # the camera races in on the pillar with them
    return vig(bands(img, t, 0.45, seed=5, keep=(55, 965)), 0.3)
def S_slam(t, t0):
    tt = t - t0; f = int(round(tt * FPS))
    if f < 3:                                                                               # three impact frames: white burst, the drawing inverted, black burst
        if f == 1:
            img, M = view(IM['pillar'], *C['slam'][0]); return invert_impact(img)
        return impact_bw(t, 700, 470, seed=3, inv=(f == 2))
    img, M = view(IM['pillar'], *lerp3(C['slam'][0], C['slam'][1], ease_out(tt / 0.6)), sh=shake(t, t0 + 3 / FPS, 40, 0.6, 9))
    img = chips(img, t, t0 + 3 / FPS, *pt(M, *C['slam_pt']), n=44, seed=6, s=1.1, life=1.0, spread=(-150, 40))
    img = dustcloud(img, t, t0 + 3 / FPS, *pt(M, *C['slam_pt']), seed=4, spread=200, life=1.2, a=0.3)
    return vig(img, 0.35)
def S_grit(t, t0):
    tt = t - t0
    img, M = view(IM['grit'], *lerp3(C['grit'][0], C['grit'][1], tt / 1.2), sh=shake(t, t0, 8, 0.3, 51))
    img = chips(img, t, t0 - 0.9, 300, 200, n=16, seed=12, s=0.8, life=2.0, spread=(40, 140))         # grit still raining down
    return vig(img, 0.45)
def S_fight(t, t0):
    tt = t - t0; sh = (0.0, 0.0)
    for i, st in enumerate((t0, t0 + 0.6, t0 + 1.15)):
        s_ = shake(t, st, 12, 0.22, 60 + i)
        if s_ != (0.0, 0.0): sh = s_
    img, M = view(IM['fight'], *lerp3(C['fight'][0], C['fight'][1], tt / 1.8), sh=sh)
    return vig(img, 0.35)
def S_slide(t, t0):
    tt = t - t0
    img, M = view(IM['slide'], *lerp3(C['slide'][0], C['slide'][1], ease_out(tt / 1.0)), sh=shake(t, t0, 12, 0.3, 64))
    img = whip(img, t, t0, 2, 51)
    return vig(img, 0.4)
def S_lock(t, t0):
    tt = t - t0
    img, M = view(IM['lock'], *lerp3(C['lock'][0], C['lock'][1], ease_out(tt / 0.5)), sh=shake(t, t0, 22, 0.4, 66))
    if tt < 2 / FPS - 1e-4: return invert_impact(img)
    if tt < 0.5: m_, c_ = focus_lines(t, alpha=0.6 * (1 - tt / 0.5), seed=23, inner=(0.75, 0.9), col=(1, 1, 1), cx=pt(M, *C['lock_pt'])[0], cy=pt(M, *C['lock_pt'])[1]); img = over(img, c_, m_)
    img = vig(img, 0.35)
    return card_at(img, CARD_LUOJIAO, t, CARDR, *C['card_r'], w=700)
def S_rnc(t, t0):
    tt = t - t0
    a, b = C['rnc']; z = lerp(a[2], b[2], tt / 1.8) + pulse(t, t0, 0.75)
    img, M = view(IM['rnc'], lerp(a[0], b[0], tt / 1.8), lerp(a[1], b[1], tt / 1.8), z, sh=shake(t, t0, 8, 0.25, 68))
    img = vig(img, 0.4)
    return card_at(img, CARD_LUOJIAO, t, CARDR, *C['card_r'], w=700)
def S_rncs(t, t0):
    tt = t - t0
    a, b = C['rncs']; z = lerp(a[2], b[2], tt / 1.5) + pulse(t, t0, 0.8)
    img, M = view(IM['rncs'], lerp(a[0], b[0], tt / 1.5), lerp(a[1], b[1], tt / 1.5), z)
    return vig(img, 0.45)
def S_face(t, t0):
    u = (t - t0) / (LCL0 - t0)
    img, M = view(IM['dashan_face'], *lerp3(C['face'][0], C['face'][1], (t - t0) / (HANDS0 - t0)))
    return vig(img, 0.45 + 0.3 * u)
def S_hands(t, t0):
    tt = t - t0
    img, M = view(IM['lock_fl'], *lerp3(C['hands'][0], C['hands'][1], tt / 1.0), sh=shake(t, t0, 6, 0.3, 71))     # the grip on the sleeve, weaker now
    return vig(img, 0.6)
def S_face2(t, t0):
    u = (t - t0) / (LCL0 - t0)
    img, M = view(IM['dashan_face'], *lerp3(C['face2'][0], C['face2'][1], u))
    return vig(img, 0.6 + 0.3 * u)
def S_lcl(t, t0):
    img, M = cam('lcl', t, 'logan_close', C['lcl'][0], C['lcl'][1], lid='08', ease=False)
    return vig(img, 0.4)
def S_sqz(t, t0):
    tt = t - t0; a, b = C['sqz']; z = lerp(a[2], b[2], tt / 1.1) + pulse(t, t0, 0.9, 0.018)
    img, M = view(IM['rnc_fl'], lerp(a[0], b[0], tt / 1.1), lerp(a[1], b[1], tt / 1.1), z)
    return vig(img, 0.7)
def S_sqz2(t, t0):
    tt = t - t0; a, b = C['sqz2']; z = lerp(a[2], b[2], tt / 1.0) + pulse(t, t0 - 0.2, 0.9, 0.018)
    img, M = view(IM['rncs_fl'], lerp(a[0], b[0], tt / 1.0), lerp(a[1], b[1], tt / 1.0), z)
    return vig(img, 0.8)
def S_eyer(t, t0):
    tt = t - t0; u = tt / 0.9
    img, M = view(IM['dashan_face'], *lerp3(C['eyer'][0], C['eyer'][1], u))
    img = img * (1 - 0.25 * u)                                                              # the lights go down for him
    return vig(img, 0.85 + 0.6 * u)
def S_knees(t, t0):
    tt = t - t0
    img, M = view(IM['knees'], *lerp3(C['knees'][0], C['knees'][1], ease_out(tt / 2.2)), sh=shake(t, t0 + 0.05, 22, 0.45, 11))
    if tt < 0.5: img = dust_ring(img, t, t0 + 0.05, *pt(M, *C['knees_pt']), 420, 60, 0.5)
    return vig(img, 0.4)
def S_down(t, t0):
    tt = t - t0
    br = math.sin(2 * math.pi * (t - t0) / 1.15) * 0.004 if tt > 0.9 else 0.0                # the camera breathes with him (a tiny whole-frame move)
    img, M = view(IM['down'], C['down'][0][0], C['down'][0][1], lerp(C['down'][0][2], C['down'][1][2], ease_out(tt / 3.4)) + br, sh=shake(t, t0, 44, 0.7, 13))
    if tt < 2 / FPS - 1e-4: return invert_impact(img)
    img = dustcloud(img, t, t0 + 2 / FPS, *pt(M, *C['down_pt']), seed=8, spread=420, life=1.2, a=0.4)
    return vig(img, 0.35)
def S_wide(t, t0):
    img, M = cam('wide', t, 'wide', C['wide'][0], C['wide'][1], ease=False)
    img = zzz(img, t, t0 + 0.7, *pt(M, *C['wide_z']))
    return vig(img, 0.3)
def lerp3(a, b, u): return (lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u))
RUN_STEPS = [RUN0 + 0.02, RUN0 + 0.3, RUN0 + 0.55, RUN0 + 0.78]

# camera table (source px: centre x, centre y, zoom); the v2 values live in cams.py
C = {'disc': ((960, 560, 1.25), (960, 580, 1.42)), 'phone': ((768, 560, 1.0), (790, 570, 1.06)), 'wipe': ((768, 480, 1.0), (760, 450, 1.08)),
     'stance': ((900, 512, 1.06), (900, 512, 1.0)), 'wind': ((768, 512, 1.0), (740, 480, 1.1)), 'eyes': ((1000, 250, 2.2), (1000, 245, 2.3)),
     'palm': ((400, 330, 1.5), (330, 300, 2.3)), 'slam': ((700, 480, 1.12), (720, 500, 1.02)), 'slam_pt': (330, 380),
     'face': ((768, 500, 1.0), (768, 470, 1.1)), 'lcl': ((700, 500, 1.0), (680, 490, 1.07)),
     'knees': ((768, 500, 1.1), (768, 520, 1.0)), 'knees_pt': (768, 930), 'down': ((768, 512, 1.0), (768, 512, 1.06)), 'down_pt': (620, 560),
     'wide': ((768, 520, 1.0), (760, 540, 1.08)), 'wide_z': (800, 600)}
FL = {}
_cp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cams.py')
if os.path.exists(_cp): exec(open(_cp).read())
for k, src in (('rnc_fl', 'rnc'), ('rncs_fl', 'rncs'), ('lock_fl', 'lock')):
    f = FL[k]; IM[k] = flush(IM[src], f[0], f[1], f[2], f[3], f[4], xmin=f[5], xmax=f[6])

FN = {'disc': S_disc, 'phone': S_phone, 'wipe': S_wipe, 'stance': S_stance, 'wind': S_wind, 'eyes': S_eyes, 'palm': S_palm, 'duck': S_duck, 'drag': S_drag,
      'deyes': S_deyes, 'climb': S_climb, 'back': S_back, 'hook': S_hook, 'grip': S_grip, 'stag': S_stag, 'feet': S_feet, 'run': S_run, 'slam': S_slam,
      'grit': S_grit, 'fight': S_fight, 'slide': S_slide, 'lock': S_lock, 'rnc': S_rnc, 'rncs': S_rncs, 'face': S_face, 'hands': S_hands, 'face2': S_face2,
      'lcl': S_lcl, 'sqz': S_sqz, 'sqz2': S_sqz2, 'eyer': S_eyer, 'knees': S_knees, 'down': S_down, 'wide': S_wide}

def frame(t):
    name, t0 = shot_at(t)
    out = finish(FN[name](t, t0))
    out = counter(out, t)
    return out * smooth(min(1.0, t / 0.4 + 0.3))        # short lift at the very start (no long black opening); hard cut at the end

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
