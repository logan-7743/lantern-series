# Ep05 scene 4 renderer ("拉": the run to the toilet, script rows 1-20).
# Pipeline copied from ep04/scene5/scripts/render.py (cards, Lantern HUD, POV frame, status corner, REC pill, line-art ghost) and
# ep03/scene4/scripts/render.py v2 (whip blurs, black-and-white impact frames, bands, zoom pulses, chips, dust); body-traced speed lines from ep02/scene1.
# Held key drawings + camera moves, hard cuts between fresh drawings, mouth flaps on twos from aligned masked-edit patches, everything readable drawn in code.
# No warps of drawings, no crossfades between states.   usage: render.py OUT_clean.mp4 [--preview t1,t2,...]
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
    if not os.path.exists(G + f'layers/{k}.png'): print('MISSING PATCH', k); return img
    p = np.array(Image.open(G + f'layers/{k}.png')).astype(np.float32) / 255
    x, y = map(int, open(G + f'layers/{k}.txt').read().split())
    out = img.copy(); reg = out[y:y + p.shape[0], x:x + p.shape[1]]; a = p[..., 3:4]
    out[y:y + p.shape[0], x:x + p.shape[1]] = reg * (1 - a) + p[..., :3] * a
    return out
KEYS = ['logan_pale', 'rail_back', 'logan_shout', 'pov_siyu', 'pov_path', 'run_side', 'feet', 'pov_group', 'squeeze', 'out_flag', 'caps_chase', 'keeper_stop',
        'past_keeper', 'pov_bamboo', 'luye_jab', 'burst', 'light_broken', 'pov_spin', 'kick', 'luye_close', 'logan_rigid', 'luye_face', 'luye_point',
        'run_toilet', 'toilet_a', 'toilet_q']
IM = {}
for k in KEYS:
    if os.path.exists(G + k + '.png'): IM[k] = rd(G + k + '.png')
    else: print('MISSING KEY', k); IM[k] = np.full((1024, 1536, 3), 0.3, np.float32)
_cp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cams.py')
exec(open(_cp).read())                                  # C (camera table), measured points, polygons: everything that is read off the drawings
IM['logan_shout_c'] = patch_on(IM['logan_shout'], 'shout_closed')      # logan_shout is drawn with the mouth OPEN; _c = closed (rest)
IM['pov_siyu_o'] = patch_on(IM['pov_siyu'], 'siyu_open')
IM['squeeze_c'] = patch_on(IM['squeeze'], 'sqz_closed')                # squeeze and luye_point are drawn with the mouth OPEN; _c = closed (rest)
IM['luye_point_c'] = patch_on(IM['luye_point'], 'point_closed')
IM['luye_close_o'] = patch_on(IM['luye_close'], 'lclose_open') if os.path.exists(G + 'layers/lclose_open.png') else IM['luye_close']
def U(name, t): return ease_io((t - shot_start(name)) / max(0.05, shot_end(name) - shot_start(name)))
def UL(name, t): return clamp01((t - shot_start(name)) / max(0.05, shot_end(name) - shot_start(name)))
def lerp3(a, b, u): return (lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u))
def mv(src, a, b, u, sh=(0, 0), dz=0.0, rot=0.0):
    c = lerp3(a, b, u); return view(src, c[0], c[1], c[2] + dz, rot=rot, sh=sh)
def card_in(img, card, t, t0, xy, a=1.0, t1=1e9):
    if t < t0 or t >= t1: return img
    k = back_out(clamp01((t - t0) / 0.22))
    return comp(img, card, min(1, k * 1.5) * a, scale=0.9 + 0.1 * k, cx=xy[0], cy=xy[1])
def dot(d, x, y, r, col): d.ellipse([x - r, y - r, x + r, y + r], fill=col)
def _check(d, x, y, s, col=(60, 170, 90, 255), w=10):
    d.line([(x, y + s * 0.5), (x + s * 0.38, y + s * 0.88), (x + s, y)], fill=col, width=w, joint='curve')
def _cross(d, x, y, s, col=(215, 60, 50, 255), w=10):
    d.line([(x, y), (x + s, y + s)], fill=col, width=w); d.line([(x + s, y), (x, y + s)], fill=col, width=w)

# ------------------------------------------------------------------ cards (cream, gold edge: the look of ep03 / ep04)
def pair_card(x, y, w, good, good_py, good_en, bad, bad_py, bad_en, gsz=120, bsz=84):
    h = 340
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 36, y + 22), good, font=font('heavy', gsz), fill=(220, 160, 30, 255))
        tx = x + 36 + d.textlength(good, font=font('heavy', gsz)) + 26
        d.text((tx, y + 36), good_py, font=font('song', 46), fill=DARK)
        d.text((tx, y + 104), good_en, font=font('song', 28), fill=MID)
        _check(d, x + w - 92, y + 38, 58)
        d.line([(x + 30, y + 186), (x + w - 30, y + 186)], fill=(225, 215, 200, 255), width=3)
        grey = (150, 140, 135, 255)
        d.text((x + 36, y + 206), bad, font=font('heavy', bsz), fill=grey)
        bw = d.textlength(bad, font=font('heavy', bsz)); tx = x + 36 + bw + 26
        d.line([(x + 30, y + 206 + bsz * 0.62), (x + 42 + bw, y + 206 + bsz * 0.62)], fill=(215, 60, 50, 255), width=7)
        d.text((tx, y + 212), bad_py, font=font('song', 40), fill=grey)
        d.text((tx, y + 266), bad_en, font=font('song', 28), fill=grey)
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
def name_card(x, y, w=700, h=214):
    """row 12: 陆野 Lù Yě · GFC 雏量级 · 粉丝 812万 (the middle dots are drawn shapes)."""
    gold = (220, 160, 30, 255)
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 34, y + 66), '陆野', font=font('heavy', 100), fill=gold, anchor='lm')
        tx = x + 34 + d.textlength('陆野', font=font('heavy', 100)) + 26
        d.text((tx, y + 72), 'Lù Yě', font=font('song', 54), fill=DARK, anchor='lm')
        f = font('hei', 44); cx = x + 36; yy = y + 150
        d.text((cx, yy), 'GFC 雏量级', font=f, fill=DARK, anchor='lm'); cx += d.textlength('GFC 雏量级', font=f)
        dot(d, cx + 22, yy + 2, 6, gold); cx += 44
        d.text((cx, yy), '粉丝 812万', font=f, fill=DARK, anchor='lm')
        d.text((x + 36, y + 190), 'GFC bantamweight  ·  8.12 million followers', font=font('song', 26), fill=MID, anchor='lm')
    return rgba_layer(dr)
CARD_LA = pair_card(CARD_LA_XY[0], CARD_LA_XY[1], 760, '拉肚子', 'lā dùzi', 'to have diarrhoea  (拉 lā: 1st tone)', '辣', 'là', 'spicy  (4th tone)', gsz=84, bsz=78)
CARD_JIE = word_card(CARD_JIE_XY[0], CARD_JIE_XY[1], 800, '借过', 'jièguò', 'excuse me, coming through', hsz=104, h=184)
CARD_DUO = word_card(CARD_DUO_XY[0], CARD_DUO_XY[1], 520, '躲', 'duǒ', 'to dodge', hsz=116, h=190)
CARD_LUYE = name_card(*CARD_LUYE_XY)

# ------------------------------------------------------------------ Lantern HUD (dark panel, gold outline, corner ticks: ep03 scene 2 / ep04)
TXT = (255, 240, 200, 255); HTXT = (255, 240, 200, 255); RED = (255, 110, 85)
def panel(x, y, w, rows, en=None, col=(255, 205, 90), sz=56, rh=80, icon=False):
    """rows: list of rows; a row is a list of items: str, ('dot',), ('colon',), ('c', str, rgb), ('pct', str), ('check',), ('times',)."""
    h = 24 + len(rows) * rh + (46 if en else 6)
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 14, fill=(20, 14, 8, 224), outline=col + (255,), width=3)
        for (sx, sy) in ((x - 8, y - 8), (x + w + 8, y - 8), (x - 8, y + h + 8), (x + w + 8, y + h + 8)):
            dx = 30 if sx < x else -30; dy = 30 if sy < y else -30
            d.line([(sx, sy), (sx + dx, sy)], fill=col + (255,), width=4); d.line([(sx, sy), (sx, sy + dy)], fill=col + (255,), width=4)
        f = font('heavy', sz); cy = y + 22 + rh / 2
        for r_i, row in enumerate(rows):
            cx = x + 30
            if icon and r_i == 0: draw_lantern(d, x + 56, cy, sz, col + (255,), 4); cx = x + 108
            for it in row:
                if isinstance(it, str): d.text((cx, cy), it, font=f, fill=TXT, anchor='lm'); cx += d.textlength(it, font=f)
                elif it[0] == 'dot': dot(d, cx + 26, cy + 2, 7, col + (255,)); cx += 52
                elif it[0] == 'colon': dot(d, cx + 16, cy - sz * 0.23, 6, TXT); dot(d, cx + 16, cy + sz * 0.27, 6, TXT); cx += 36
                elif it[0] == 'c': d.text((cx, cy), it[1], font=f, fill=tuple(it[2]) + (255,), anchor='lm'); cx += d.textlength(it[1], font=f)
                elif it[0] == 'pct': d.text((cx, cy), it[1], font=f, fill=col + (255,), anchor='lm'); cx += d.textlength(it[1], font=f)
                elif it[0] == 'check': _check(d, cx + 22, cy - sz * 0.46, sz * 0.9, (110, 220, 130, 255), 9); cx += sz * 1.5
                elif it[0] == 'times':                                                                   # the multiplication sign, as two strokes
                    s_ = sz * 0.22; d.line([(cx + 14, cy - s_), (cx + 14 + 2 * s_, cy + s_)], fill=col + (255,), width=6); d.line([(cx + 14 + 2 * s_, cy - s_), (cx + 14, cy + s_)], fill=col + (255,), width=6); cx += 2 * s_ + 26
            cy += rh
        if en: d.text((x + 30, y + h - 30), en, font=font('song', 30), fill=(215, 200, 170, 255), anchor='lm')
    return rgba_layer(dr), h
_PC = {}
def P(key, *a, **k):
    """panels are cached by key; a counting panel is rebuilt only when its number changes (one layer kept per slot)."""
    slot = key[0] if isinstance(key, tuple) else key
    if _PC.get(slot, (None,))[0] != key: _PC[slot] = (key, panel(*a, **k)[0])
    return _PC[slot][1]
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
def pov(img, a=1.0, status=True):
    """through the glasses: soft dark lens edge, gold corner ticks, the lantern mark top-left, the status corner bottom-left."""
    img = img * (1 - LENSV)
    img = comp(img, POVLAY, a)
    return glow_layer(img, STATUS, a, 0.4) if status else img
def rec_pill(img, t):
    if t < REC_ON: return img
    x, y, w, h = 1510, 54, 350, 84
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 42, fill=(10, 10, 12, 170))
        r = 17 + 1.5 * math.sin(twos(t) * 6)
        d.ellipse([x + 44 - r, y + h / 2 - r, x + 44 + r, y + h / 2 + r], fill=(235, 45, 40, 255))
        d.text((x + 76, y + h / 2), 'REC', font=font('heavy', 40), fill=(255, 255, 255, 255), anchor='lm')
        d.text((x + w - 26, y + h / 2), f'00:{int(t - REC_ON):02d}', font=font('hira', 34), fill=(255, 255, 255, 255), anchor='rm')
    img = comp(img, rgba_layer(dr), 1.0)
    if t - REC_ON < 0.3:
        u = (t - REC_ON) / 0.3; m = np.zeros((H, W), np.float32); cv2.circle(m, (x + 44, int(y + h / 2)), int(16 + 40 * u), 1.0, 3, cv2.LINE_AA)
        img = over(img, np.array([1, 0.35, 0.3], np.float32), m * (1 - u))
    return img
# distance to the toilet, counting down through the run (script: 340, 310, 280; the shortcut takes 120 off)
DPTS = [(PATH0, 340), (RUN0, 340), (GRP0, 310), (GRP0 + 0.4, 310), (SQZ0, 304), (OUT0, 292), (CHASE0, 280), (CHASE0 + 0.5, 280), (KEEP0, 262), (PAST0, 246), (BAM0, 228),
        (DIVE0, 212), (DIVE0 + 0.02, 92), (JAB0, 80), (BURST0, 46), (CRASH0, 38), (KICK0, 38), (TOIL0, 24), (DOOR0 - 0.3, 0), (T_END, 0)]
def dist(t): return int(round(np.interp(twos(t), [p[0] for p in DPTS], [p[1] for p in DPTS])))
def chip(img, t, a=1.0, x=1500, y=52):
    """the run's clock: a small Lantern chip, top right: 厕所 · NNN米."""
    n = dist(t); f = font('heavy', 46)
    def dr(im, d):
        w = 370; h = 80
        d.rounded_rectangle([x, y, x + w, y + h], 12, fill=(20, 14, 8, 215), outline=GOLD, width=3)
        draw_lantern(d, x + 42, y + h / 2 - 3, 40, GOLD, 3)
        d.text((x + 78, y + h / 2), '厕所', font=f, fill=HTXT, anchor='lm'); cx = x + 78 + d.textlength('厕所', font=f)
        dot(d, cx + 20, y + h / 2 + 1, 6, GOLD)
        d.text((x + w - 22, y + h / 2), '米', font=f, fill=HTXT, anchor='rm')
        d.text((x + w - 24 - d.textlength('米', font=f), y + h / 2), str(n), font=f, fill=GOLD, anchor='rm')
    return glow_layer(img, rgba_layer(dr), a, 0.4)

def edges_of(img, mask=None, lo=40, hi=110):
    g = (cv2.cvtColor(np.clip(img, 0, 1), cv2.COLOR_RGB2GRAY) * 255).astype(np.uint8)
    e = cv2.Canny(cv2.GaussianBlur(g, (0, 0), 1.4), lo, hi)
    if mask is not None: e = e * (cv2.dilate(mask.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0)
    return cv2.dilate(e, np.ones((2, 2), np.uint8)).astype(np.float32) / 255
def gc_mask(key, rect=None, poly=None, name=None, scale=0.5):
    p = G + f'layers/m_{name or key}.png'; os.makedirs(G + 'layers', exist_ok=True)
    if os.path.exists(p) and os.path.getmtime(p) > os.path.getmtime(G + key + '.png'): return (cv2.imread(p, 0) > 127).astype(np.float32)
    im8 = cv2.resize((IM[key] * 255).astype(np.uint8)[..., ::-1], None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    m = np.full(im8.shape[:2], cv2.GC_BGD, np.uint8); bgd = np.zeros((1, 65)); fgd = np.zeros((1, 65))
    if poly is not None:
        pm = np.zeros(im8.shape[:2], np.uint8); cv2.fillPoly(pm, [np.int32(np.array(poly) * scale)], 1)
        m[pm > 0] = cv2.GC_PR_FGD; m[cv2.erode(pm, np.ones((15, 15), np.uint8)) > 0] = cv2.GC_FGD
        cv2.grabCut(im8, m, None, bgd, fgd, 4, cv2.GC_INIT_WITH_MASK)
    else:
        x0, y0, x1, y1 = [int(v * scale) for v in rect]; cv2.grabCut(im8, m, (x0, y0, x1 - x0, y1 - y0), bgd, fgd, 4, cv2.GC_INIT_WITH_RECT)
    mm = ((m == 1) | (m == 3)).astype(np.uint8)
    mm = cv2.morphologyEx(mm, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)); mm = cv2.morphologyEx(mm, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(mm)
    if n > 1: mm = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
    cs, _ = cv2.findContours(mm, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(mm, cs, -1, 1, -1)
    mm = cv2.resize(mm, (IM[key].shape[1], IM[key].shape[0]), interpolation=cv2.INTER_NEAREST)
    cv2.imwrite(p, mm * 255); return mm.astype(np.float32)

# ------------------------------------------------------------------ things added to drawings in code, in the drawing's own space
def put_sign(img, quad, s, ink=(0.16, 0.2, 0.3)):
    """a character painted on a blank wall plate: mapped into the plate's four measured corners (TL, TR, BR, BL, source px), shaded by the plate."""
    cs = 240; lay = Image.new('L', (cs, cs), 0); ImageDraw.Draw(lay).text((cs / 2, cs / 2 - 6), s, font=font('heavy', 180), fill=255, anchor='mm')
    Mp = cv2.getPerspectiveTransform(np.float32([[0, 0], [cs, 0], [cs, cs], [0, cs]]), np.float32(quad))
    m = cv2.warpPerspective(np.array(lay).astype(np.float32) / 255, Mp, (img.shape[1], img.shape[0]), flags=cv2.INTER_AREA)
    plate = ((img.max(2) - img.min(2) < 0.09) & (img.mean(2) > 0.3) & (img.mean(2) < 0.8)).astype(np.float32)      # only on the grey plate itself: anything drawn in front of it (hair, a phone) stays in front
    m = (cv2.GaussianBlur(m, (0, 0), 0.5) * cv2.erode(plate, np.ones((3, 3), np.uint8)))[..., None]
    lum = np.clip(cv2.GaussianBlur(img.mean(2), (0, 0), 5)[..., None] / 0.8, 0.5, 1.1)
    return (img * (1 - m) + np.array(ink, np.float32) * lum * m).astype(np.float32)
def put_module(img, x, y, ln=15, th=7, ang=0.0):
    """the ribbed gold barrel on HIS RIGHT temple arm, where a drawing left it off (a tiny opaque shape on the arm, drawn in the drawing's own space)."""
    def fn(d):
        c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        def R(u, v): return (x + u * c - v * s, y + u * s + v * c)
        d.polygon([R(-ln / 2, -th / 2), R(ln / 2, -th / 2), R(ln / 2, th / 2), R(-ln / 2, th / 2)], fill=(214, 168, 62, 255), outline=(96, 66, 20, 255))
        for k in (-0.3, 0.0, 0.3): d.line([R(ln * k, -th / 2), R(ln * k, th / 2)], fill=(120, 86, 26, 255), width=1)
        d.line([R(-ln / 2 + 1, -th / 2 + 1.5), R(ln / 2 - 1, -th / 2 + 1.5)], fill=(250, 222, 140, 255), width=1)
    return draw_src(img, fn)
for _k, _v in MODULE.items(): IM[_k] = put_module(IM[_k], *_v)
for _k in ('toilet_a', 'toilet_q'):
    for _q, _c in SIGN[_k]: IM[_k] = put_sign(IM[_k], _q, _c)

# ------------------------------------------------------------------ code effects
def whip(img, t, t0, n=2, k=91, vertical=False):
    """a 2-frame whole-frame motion smear at the head of a shot (a whip of the camera: every pixel moves together)."""
    f = int(round((t - t0) * FPS))
    if f < 0 or f >= n: return img
    kk = int(k * (1 - f / n)) | 1
    return cv2.blur(img, (1, kk) if vertical else (kk, 1))
def bands(img, t, a=0.5, seed=4, keep=(150, 930), n=46):
    """speed lines in the top and bottom bands of the frame only, tapered, on twos; never across the figures."""
    r = np.random.default_rng(seed * 31 + fr(twos(t))); m = np.zeros((H, W), np.float32)
    for _ in range(n):
        y = r.uniform(0, keep[0]) if r.uniform() < 0.5 else r.uniform(keep[1], H)
        x0 = r.uniform(-300, W); ln = r.uniform(350, 1100); th = r.uniform(2, 7)
        cv2.fillConvexPoly(m, np.array([[x0, y - th / 2], [x0, y + th / 2], [x0 + ln, y]], np.int32), 1.0, cv2.LINE_AA)
    return over(img, np.array([1, 1, 1], np.float32), cv2.GaussianBlur(m, (0, 0), 0.8) * a)
def impact_bw(cx, cy, seed=1, inv=False):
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
def chips(img, t, t0, ox, oy, n=38, seed=6, s=1.0, life=0.9, spread=(-160, -20), col=(0.92, 0.93, 0.95)):
    """small opaque bits thrown off an impact point on ballistic paths (here: white plastic from the ring light)."""
    u = t - t0
    if u < 0 or u > life: return img
    r = np.random.default_rng(seed); m = np.zeros((H, W), np.float32); e = np.zeros((H, W), np.float32)
    for i in range(n):
        ang = math.radians(r.uniform(*spread)); sp = r.uniform(250, 950) * s; rad = r.uniform(2, 7) * s
        x = ox + math.cos(ang) * sp * u; y = oy + math.sin(ang) * sp * u + 1500 * u * u
        if u > life * r.uniform(0.6, 1.0): continue
        cv2.circle(e, (int(x), int(y)), int(rad + 2), 1.0, -1, cv2.LINE_AA); cv2.circle(m, (int(x), int(y)), int(rad), 1.0, -1, cv2.LINE_AA)
    img = over(img, np.array([0.12, 0.13, 0.15], np.float32), e)
    return over(img, np.array(col, np.float32), m)
def dustcloud(img, t, t0, cx, cy, n=18, seed=2, spread=260, life=1.1, col=(0.78, 0.8, 0.78), a=0.55):
    """puffs of dust rolling out of an impact (soft pale blobs on twos; an effect layer, no drawing is moved)."""
    u = (twos(t) - t0) / life
    if u < 0 or u > 1: return img
    r = np.random.default_rng(seed); m = np.zeros((H // 2, W // 2), np.float32); k = ease_out(u)
    for i in range(n):
        ang = r.uniform(0, 2 * math.pi); d = r.uniform(0.2, 1.0) * spread * k; rad = r.uniform(18, 55) * (0.5 + k)
        cv2.circle(m, (int((cx + math.cos(ang) * d) / 2), int((cy + math.sin(ang) * d * 0.6 - 40 * k) / 2)), int(rad / 2), 1.0, -1, cv2.LINE_AA)
    m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 9), (W, H))
    return over(img, np.array(col, np.float32), np.clip(m, 0, 1) * a * (1 - u) ** 1.2)
BPM = 168.0; BT = 60 / BPM
def beat(t, amt=0.02):
    """a small whole-frame zoom throb on every beat of the run music (RUN0 .. KICK0; each music section restarts its bar on a cut: MUS in times.py)."""
    if t < RUN0 or t >= KICK0: return 0.0
    u = ((t - max(m for m in MUS if m <= t + 1e-6)) % BT) / BT
    return amt * math.exp(-u * 5)
def bob(t, amp=9, f=19.0): return (0.0, math.sin(twos(t) * f) * amp)             # running: the whole frame bobs with his steps, on twos
def povshake(t, amp=14):
    """his own head, running: the whole view jolts with each step and sways (a camera move on a held drawing)."""
    tq_ = twos(t); return (math.sin(tq_ * 9.3) * amp * 0.6, abs(math.sin(tq_ * 13.5)) * amp - amp * 0.5)
def leaf(m, e, x, y, s, rot):
    c, sn = math.cos(rot), math.sin(rot)
    pts = np.array([[x + c * s, y + sn * s], [x - sn * s * 0.22, y + c * s * 0.22], [x - c * s, y - sn * s], [x + sn * s * 0.22, y - c * s * 0.22]], np.int32)
    cv2.fillConvexPoly(e, pts, 1.0, cv2.LINE_AA); cv2.fillConvexPoly(m, (pts * 1.0).astype(np.int32), 1.0, cv2.LINE_AA)
    cv2.polylines(e, [pts], True, 1.0, 3, cv2.LINE_AA)
def leaves(img, t, t0, n=24, seed=3, origin=None, speed=(300, 900), grav=500.0, life=1.4, size=(14, 34), area=None, drift=None):
    """bamboo leaves: opaque green slivers with a dark outline, on twos.  origin=(x, y): thrown out from a point; area=(x0, y0, x1, y1) + drift: hanging in the air, falling slowly."""
    u = twos(t) - t0
    if u < 0: return img
    r = np.random.default_rng(seed); m = np.zeros((H, W), np.float32); e = np.zeros((H, W), np.float32)
    for i in range(n):
        s = r.uniform(*size); rot0 = r.uniform(0, 6.28); spin = r.uniform(-5, 5)
        if origin is not None:
            ang = r.uniform(0, 2 * math.pi); sp = r.uniform(*speed); lf = life * r.uniform(0.6, 1.0)
            if u > lf: continue
            x = origin[0] + math.cos(ang) * sp * u; y = origin[1] + math.sin(ang) * sp * u * 0.7 + grav * u * u
        else:
            x0, y0 = r.uniform(area[0], area[2]), r.uniform(area[1], area[3]); ph = r.uniform(0, 6.28)
            x = x0 + drift[0] * u + 14 * math.sin(u * 1.7 + ph); y = y0 + drift[1] * u * r.uniform(0.6, 1.3); spin *= 0.25
        leaf(m, e, x, y, s, rot0 + spin * u)
    img = over(img, np.array([0.1, 0.2, 0.08], np.float32), e)
    return over(img, np.array([0.5, 0.72, 0.28], np.float32), cv2.erode(m, np.ones((3, 3), np.uint8)))
def trail_edge(key, rect):
    """the runner's trailing edge, traced off the drawing itself: for every row of his cut-out, the leftmost figure pixel (he runs to the right)."""
    m = gc_mask(key, rect=rect); ys = []; xs = []
    for y in range(0, m.shape[0], 8):
        row = np.nonzero(m[y])[0]
        if len(row) > 6: ys.append(y); xs.append(row.min())
    return np.array(ys, np.float32), np.array(xs, np.float32)
def trail_lines(t, M, edge, n=30, alpha=0.5, seed=5):
    """speed lines that come off the body: each is born just behind the traced trailing edge and flows away from him, tapering to a point."""
    ys, xs = edge; r = np.random.default_rng(seed * 31); m = np.zeros((H, W), np.float32); tq_ = twos(t)
    for _ in range(n):
        ysrc = r.uniform(ys.min(), ys.max())
        gap = r.uniform(8, 40) if r.uniform() < 0.75 else r.uniform(40, 150)
        ln = r.uniform(140, 420); th = r.uniform(1.5, 4.5); per = r.uniform(0.3, 0.55); ph = r.uniform(); travel = r.uniform(140, 400)
        age = (tq_ / per + ph) % 1.0
        x1, y1 = pt(M, float(np.interp(ysrc, ys, xs)) - gap, ysrc)
        x1 -= age * travel
        Ln = ln * min(1.0, 0.25 + age * 3); a = min(1.0, age * 8) * (1 - age) ** 0.8
        cv2.fillConvexPoly(m, np.array([[x1, y1 - th], [x1, y1 + th], [x1 - Ln, y1]], np.int32), float(a), cv2.LINE_AA)
    return cv2.GaussianBlur(m, (0, 0), 0.8) * alpha * 1.6
def route(img, M, pts, k, t, a=1.0):
    """the Lantern's route: a gold ribbon lying on the ground along measured points (x, y, half-width, source px), unrolling to fraction k, with chevrons running along it."""
    if k <= 0: return img
    p = np.array(pts, np.float32); seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p[:, :2], axis=0), axis=1))]; n = 90
    ss = np.linspace(0, seg[-1] * k, max(2, int(n * k)))
    xs = np.interp(ss, seg, p[:, 0]); ys = np.interp(ss, seg, p[:, 1]); ws = np.interp(ss, seg, p[:, 2])
    dx = np.gradient(xs); dy = np.gradient(ys); nn = np.hypot(dx, dy) + 1e-6; nx, ny = -dy / nn, dx / nn
    m = np.zeros((H, W), np.float32); ch = np.zeros((H, W), np.float32)
    Lp = [pt(M, xs[i] + nx[i] * ws[i], ys[i] + ny[i] * ws[i]) for i in range(len(ss))]; Rp = [pt(M, xs[i] - nx[i] * ws[i], ys[i] - ny[i] * ws[i]) for i in range(len(ss))]
    for i in range(len(ss) - 1):
        quad = np.array([Lp[i], Lp[i + 1], Rp[i + 1], Rp[i]], np.int32); cv2.fillConvexPoly(m, quad, 1.0, cv2.LINE_AA)
        if int((ss[i] / seg[-1]) * 26 - twos(t) * 5) % 2 == 0: cv2.fillConvexPoly(ch, quad, 1.0, cv2.LINE_AA)
    edge = np.clip(cv2.dilate(m, np.ones((5, 5), np.uint8)) - cv2.erode(m, np.ones((5, 5), np.uint8)), 0, 1)
    img = np.clip(img + (m * 0.28 + ch * 0.3 + edge * 0.7 + cv2.GaussianBlur(m, (0, 0), 12) * 0.35)[..., None] * GOLDC * a, 0, 1)
    return img
def scanline(img, t, t0, d=0.6):
    u = (t - t0) / d
    if u < 0 or u > 1: return img
    y = int(u * H); m = np.zeros((H, W), np.float32); m[max(0, y - 4):y + 4] = 1
    return np.clip(img + (cv2.GaussianBlur(m, (0, 0), 10) * 0.8)[..., None] * GOLDC, 0, 1)
def brackets(img, x0, y0, x1, y1, a=1.0, ln=46, col=GOLDC, th=5):
    m = np.zeros((H, W), np.float32)
    for (x, y, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        cv2.line(m, (int(x), int(y)), (int(x + sx * ln), int(y)), 1.0, th, cv2.LINE_AA); cv2.line(m, (int(x), int(y)), (int(x), int(y + sy * ln)), 1.0, th, cv2.LINE_AA)
    return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 5) * 0.8)[..., None] * col * a, 0, 1)

# ------------------------------------------------------------------ the corner counter (the series' own, ep04 scene 2 look): 假装听懂: 5 / 真的听懂: 2 -> 3
LX, LY_, LW, LH = 56, 40, 600, 214
def mk_listen(real):
    def dr(im, d):
        x, y, w, h = LX, LY_, LW, LH
        d.rounded_rectangle([x + 5, y + 7, x + w + 5, y + h + 7], 22, fill=(10, 5, 5, 120))
        d.rounded_rectangle([x, y, x + w, y + h], 22, fill=(40, 30, 60, 235), outline=(255, 205, 90, 255), width=4)
        f = font('hira', 52)
        for i, (lab, n, en, col) in enumerate((('假装听懂', 5, 'pretended to understand', (200, 190, 215, 255)), ('真的听懂', real, 'really understood', (255, 205, 90, 255)))):
            yy = y + 12 + i * 100
            d.text((x + 28, yy + 4), lab, font=f, fill=(255, 245, 230, 255))
            cx_ = x + 28 + d.textlength(lab, font=f) + 20
            dot(d, cx_, yy + 22, 6, (255, 245, 230, 255)); dot(d, cx_, yy + 48, 6, (255, 245, 230, 255))
            if n is not None: d.text((cx_ + 30, yy - 8), str(n), font=font('heavy', 80), fill=col)
            d.text((x + 28, yy + 66), en, font=font('song', 25), fill=(220, 210, 235, 255))
        d.line([(x + 24, y + 108), (x + w - 24, y + 108)], fill=(120, 105, 150, 255), width=2)
    return rgba_layer(dr)
LISTEN = {2: mk_listen(2), 0: mk_listen(None)}
def _num3():
    def dr(im, d):
        f = font('hira', 52); cx_ = LX + 28 + d.textlength('真的听懂', font=f) + 20
        d.text((cx_ + 30, LY_ + 12 + 100 - 8), '3', font=font('heavy', 80), fill=(120, 230, 150, 255))
    return rgba_layer(dr)
NUM3 = _num3(); CNT_END = CNT1 + 2.9
def counter(img, t):
    if t < CNT0 or t >= CNT_END: return img
    if t < CNT1:
        k = back_out(clamp01((t - CNT0) / 0.22))
        return comp(img, LISTEN[2], min(1, k * 1.5), scale=0.9 + 0.1 * k, cx=LX + LW / 2, cy=LY_ + LH / 2)
    img = comp(img, LISTEN[0], 1.0)
    k = back_out(clamp01((t - CNT1) / 0.25), 3.0)
    img = comp(img, NUM3, min(1, k * 1.5), scale=0.6 + 0.4 * k, cx=LX + 330, cy=LY_ + 150)
    img = sparkle_glint(img, LX + 400, LY_ + 130, t, CNT1 + 0.08, 70)
    return sparkle_glint(img, LX + 300, LY_ + 190, t, CNT1 + 0.24, 40)

# ------------------------------------------------------------------ row 14: the gold ghost of the kick (陆野's own leg, line art from the kick drawing)
def _leg():
    lm = np.zeros(IM['kick'].shape[:2], np.uint8); cv2.fillPoly(lm, [np.int32(LEG_POLY)], 1)
    gm = gc_mask('kick', poly=LEG_POLY, name='kick_leg')
    e = edges_of(IM['kick'], gm, 30, 90); xs = [p[0] for p in LEG_POLY]; ys = [p[1] for p in LEG_POLY]
    x0, x1, y0, y1 = int(min(xs)) - 6, int(max(xs)) + 6, int(min(ys)) - 6, int(max(ys)) + 6
    return np.ascontiguousarray(e[y0:y1, x0:x1][:, ::-1]), np.ascontiguousarray(gm[y0:y1, x0:x1][:, ::-1]), (x1 - LEG_HIP[0], LEG_HIP[1] - y0)     # mirrored: it comes from HIS left = the viewer's right
LEG_E, LEG_M, LEG_PIV = _leg()
def ghost_leg(img, M, ang, a=1.0, fill=0.09):
    """the leg's line art, rigid, pivoting about his hip (source px GHOST_HIP in pov_spin); ang = degrees below its final position."""
    hx, hy = pt(M, *GHOST_HIP); s = GHOST_S * M[0, 0]
    Mx = cv2.getRotationMatrix2D(LEG_PIV, -ang, s); Mx[0, 2] += hx - LEG_PIV[0]; Mx[1, 2] += hy - LEG_PIV[1]
    E2 = cv2.warpAffine(LEG_E, Mx, (W, H), flags=cv2.INTER_LINEAR); M2 = cv2.warpAffine(LEG_M, Mx, (W, H), flags=cv2.INTER_LINEAR)
    img = over(img, GOLDC, M2 * fill * a)
    img = np.clip(img + (cv2.GaussianBlur(E2, (0, 0), 5) * 0.8 * a)[..., None] * GOLDC, 0, 1)
    return over(img, np.array([1.0, 0.93, 0.62], np.float32), np.clip(E2 * 1.3, 0, 1) * a)

# ------------------------------------------------------------------ shots: rows 1-4
def S_pale(t, t0):
    img, M = mv(IM['logan_pale'], *C['pale'], UL('pale', t), sh=shake(t, GURGLE, 7, 0.7, 3))
    return vig(img, 0.3)
def S_rail(t, t0):
    img, M = mv(IM['rail_back'], *C['rail'], UL('rail', t))
    return vig(img, 0.25)
def S_pale2(t, t0):
    img, M = mv(IM['logan_pale'], *C['pale2'], UL('pale2', t), sh=shake(t, t0 + 0.05, 9, 0.35, 5))
    return vig(img, 0.35)
def S_shout(t, t0):
    tt = t - t0
    src = IM['logan_shout'] if flap('03', t) else IM['logan_shout_c']
    sh = (0.0, 0.0)
    for i, w in enumerate((0, 2)):
        s_ = shake(t, L['03'] + wi('03', w), 12, 0.3, 11 + i)
        if s_ != (0.0, 0.0): sh = s_
    img, M = view(src, *lerp3(C['shout'][0], C['shout'][1], ease_out(tt / 0.3)), sh=sh)
    t1 = L['03'] + wi('03', 4)                                                     # 一声！: marks off the flat hand
    if 0 <= t - t1 < 0.7: img = emph_marks(img, *pt(M, *SHOUT_HAND), 90, t, 1.0, col=(1, 1, 1))
    return vig(img, 0.3)
def S_pov4(t, t0):
    src = IM['pov_siyu_o'] if flap('04', t) else IM['pov_siyu']
    img, M = mv(src, *C['pov4'], UL('pov4', t))
    img = pov(img)
    if t >= STAMP:
        img = card_in(img, P('stamp', STAMP_XY[0], STAMP_XY[1], 560, [['发音', ('colon',), '正确', ('check',)]], 'pronunciation: correct', sz=64, rh=96, icon=True), t, STAMP, (STAMP_XY[0] + 280, STAMP_XY[1] + 80))
        img = sparkle_glint(img, STAMP_XY[0] + 470, STAMP_XY[1] + 60, t, STAMP + 0.1, 60)
    return card_in(img, CARD_LA, t, CARDL, (CARD_LA_XY[0] + 380, CARD_LA_XY[1] + 170))
def S_path(t, t0):
    img, M = mv(IM['pov_path'], *C['path'], UL('path', t))
    img = route(img, M, ROUTE_PATH, ease_io((t - ROUTE) / 1.1), t)
    img = pov(img)
    if t >= HUD4:
        n = dist(t)
        img = card_in(img, P(('hud4', n), 1010, 150, 850, [['最近的厕所', ('colon',), ('pct', f'{n}米')], ['预测', ('colon',), '来得及', ('dot',), ('pct', '51%')]],
                              'nearest toilet: 340 m  ·  you make it: 51%', sz=56, icon=True), t, HUD4, (1435, 280))
    return img
# ------------------------------------------------------------------ shots: rows 5-11, the path
def S_run(t, t0):
    u = UL('run', t)
    img, M = mv(IM['run_side'], *C['run'], u, sh=bob(t, 8), dz=beat(t))
    img = over(img, np.array([1, 1, 1], np.float32), trail_lines(t, M, EDGE_RUN, n=34, alpha=0.6, seed=5))
    img = whip(img, t, t0, 3, 121)
    return chip(vig(img, 0.25), t)
def S_feet(t, t0):
    img, M = mv(IM['feet'], *C['feet'], UL('feet', t), sh=bob(t, 12, 26.0), dz=beat(t))
    img = bands(img, t, 0.4, seed=7, keep=(70, 1000), n=30)
    img = whip(img, t, t0, 2, 71)
    return chip(vig(img, 0.3), t)
def S_grp(t, t0):
    tt = t - t0
    img, M = mv(IM['pov_group'], *C['grp'], ease_out(tt / 1.6), sh=povshake(t, 14), dz=beat(t, 0.012))
    img = whip(img, t, t0, 2, 61)
    img = scanline(img, t, t0 + 0.15, 0.5)
    img = pov(img)
    if tt >= 0.45:
        n = dist(t)
        img = card_in(img, P(('grp', n), 1085, 140, 790, [['人', ('times',), '31', ('dot',), '会让路吗', ('colon',), '不会'], [('pct', f'{n}米')]],
                              'people ×31  ·  will they move? no', sz=54, icon=True), t, t0 + 0.45, (1450, 260))
    return img
def S_sqz(t, t0):
    sh = (0.0, 0.0)
    for i, w in enumerate((0, 2, 4)):
        s_ = shake(t, L['07'] + wi('07', w), 20, 0.3, 21 + i)
        if s_ != (0.0, 0.0): sh = s_
    img, M = mv(IM['squeeze'] if flap('07', t) else IM['squeeze_c'], *C['sqz'], UL('sqz', t), sh=sh, dz=beat(t), rot=1.4 * math.sin((t - t0) * 5.2))
    img = whip(img, t, t0, 2, 91)
    img = vig(img, 0.3)
    img = card_in(img, CARD_JIE, t, CARDJ, (CARD_JIE_XY[0] + 400, CARD_JIE_XY[1] + 92))
    return chip(img, t)
def S_out(t, t0):
    tt = t - t0
    img, M = mv(IM['out_flag'], *C['out'], ease_io(tt / 1.3), sh=bob(t, 7), dz=beat(t))
    img = whip(img, t, t0, 2, 91)
    if t >= EH and int(twos(t) * 8) % 2 == 0: img = emph_marks(img, *pt(M, *GUIDE_FIST), 60, t, 1.0, col=(1, 1, 1))
    return chip(vig(img, 0.25), t)
def S_chase(t, t0):
    tt = t - t0
    img, M = mv(IM['caps_chase'], *C['chase'], UL('chase', t), sh=bob(t, 9), dz=beat(t))
    m_, c_ = focus_lines(t, n=70, alpha=0.4, seed=31, inner=(1.02, 1.0), col=(1, 1, 1)); img = over(img, c_, m_)
    img = whip(img, t, t0, 2, 71, vertical=True)
    img = vig(img, 0.25)
    if tt >= 0.3:
        n = dist(t)
        img = card_in(img, P(('chase', n), CHASE_XY[0], CHASE_XY[1], 400, [['跟着你的人'], [('times',), '31', ('dot',), ('pct', f'{n}米')]], 'following you: 31', sz=50, rh=76, icon=False), t, t0 + 0.3, (CHASE_XY[0] + 200, CHASE_XY[1] + 110))
    return img
def S_keep(t, t0):
    tt = t - t0
    img, M = mv(IM['keeper_stop'], *C['keep'], ease_out(tt / 1.2) ** 0.8, sh=povshake(t, 12), dz=beat(t, 0.012))      # he does not slow down: she rushes up at the camera
    img = whip(img, t, t0, 2, 61)
    if 0 <= t - L['09'] < dur('09') and int(twos(t) * 10) % 2 == 0: img = emph_marks(img, *pt(M, *KEEP_HORN), 110, t, 1.0, col=(1, 1, 1))
    return chip(pov(img), t)
def S_past(t, t0):
    tt = t - t0
    img, M = mv(IM['past_keeper'], *C['past'], UL('past', t), sh=bob(t, 8), dz=beat(t))
    img = whip(img, t, t0, 3, 121)
    img = bands(img, t, 0.3, seed=9, keep=(60, 1010), n=26)
    img = sparkle_glint(img, *pt(M, *PAST_SPARK), t, SPARK, 46)                        # right word, right tone, right province
    return chip(vig(img, 0.25), t)
def S_bam(t, t0):
    tt = t - t0
    img, M = mv(IM['pov_bamboo'], *C['bam'], ease_io(tt / 2.0), sh=povshake(t, 10), dz=beat(t, 0.012))
    img = whip(img, t, t0, 2, 61)
    img = route(img, M, ROUTE_BAM, ease_io((t - PING11) / 0.8), t)
    img = pov(img)
    if t >= PING11 + 0.35:
        img = card_in(img, P('bam', 1000, 150, 860, [['近路', ('dot',), '省120米'], ['预测', ('colon',), '来得及', ('dot',), ('pct', '78%')]],
                              'shortcut  ·  saves 120 m  ·  you make it: 78%', sz=56, icon=True), t, PING11 + 0.35, (1430, 280))
    return img
def S_dive(t, t0):
    u = clamp01((t - t0) / (JAB0 - DIVE0))
    c = lerp3(C['bam'][1], C['dive'], u ** 1.6)
    img, M = view(IM['pov_bamboo'], c[0], c[1], c[2], sh=povshake(t, 22))
    k = int(9 + 60 * u) | 1; img = cv2.addWeighted(cv2.blur(img, (k, 1)), 0.5, cv2.blur(img, (1, k)), 0.5, 0)       # the whole view smears as he hits the wall
    m_, c_ = focus_lines(t, n=90, alpha=0.5 + 0.4 * u, seed=41, inner=(0.5, 0.45), col=(0.85, 1.0, 0.8)); img = over(img, c_, m_)
    img = leaves(img, t, t0, n=40, seed=8, origin=(960, 520), speed=(900, 2600), grav=0, life=0.6, size=(24, 70))
    return pov(img)
# ------------------------------------------------------------------ shots: rows 12-15, the clearing
def S_jab(t, t0):
    tt = t - t0
    img, M = mv(IM['luye_jab'], *C['jab'], UL('jab', t))
    if t > BURST0 - 0.75:                                                               # the bamboo wall behind the ring light starts to thrash
        img = leaves(img, t, BURST0 - 0.75, n=14, seed=12, origin=pt(M, *JAB_WALL), speed=(120, 520), grav=300, life=0.9, size=(10, 22))
    img = vig(img, 0.25)
    if t >= CARDY:                                                                      # shown at 0.78 so it sits in the bamboo between his hair and the assistant's hat
        k = back_out(clamp01((t - CARDY) / 0.22)); img = comp(img, CARD_LUYE, min(1, k * 1.5), scale=0.78 * (0.9 + 0.1 * k), cx=CARD_LUYE_XY[0] + 350, cy=CARD_LUYE_XY[1] + 107)
    return img
def S_burst(t, t0):
    u = clamp01((t - t0) / (CRASH0 - BURST0))
    img, M = mv(IM['burst'], *C['burst'], u ** 0.8, sh=shake(t, t0, 18, 0.3, 51))
    img = bands(img, t, 0.5, seed=13, keep=(110, 960), n=40)
    img = whip(img, t, t0, 3, 151)
    img = leaves(img, t, t0, n=22, seed=14, origin=pt(M, *BURST_HOLE), speed=(500, 1500), grav=400, life=0.9, size=(14, 36))
    return vig(img, 0.25)
def S_crash(t, t0):
    f = int(round((t - t0) * FPS))
    if f == 0: return np.ones((H, W, 3), np.float32)
    if f == 1: return impact_bw(*CRASH_PT, seed=3)
    if f == 2: return impact_bw(*CRASH_PT, seed=3, inv=True)
    img, M = view(IM['light_broken'], *C['broken'][0]); return invert_impact(img)
def S_broken(t, t0):
    tt = t - t0
    img, M = mv(IM['light_broken'], *C['broken'], ease_out(tt / 1.2), sh=shake(t, t0, 46, 0.6, 9))
    img = chips(img, t, t0, *pt(M, *BROKEN_PT), n=40, seed=6, s=1.2, life=1.0, spread=(-170, -10))
    img = dustcloud(img, t, t0, *pt(M, *BROKEN_PT), seed=4, spread=300, life=1.2, a=0.35)
    img = leaves(img, t, t0 - 0.3, n=10, seed=17, area=(200, -200, 1700, 300), drift=(20, 260), size=(16, 30))
    return vig(img, 0.4)
def _count(t): return f'{max(0.0, min(0.3, KICK0 - twos(t))):.1f}'
def S_spin(t, t0):
    tt = t - t0
    img, M = mv(IM['pov_spin'], *C['spin'], UL('spin', t) ** 0.7)
    img = whip(img, t, t0, 3, 121)
    img = img * (1 - 0.18 * smooth((t - HUDK) / 0.4))                                   # time slows down: the view dims a little under the HUD
    if t >= HUDK - 0.1:
        k = ease_out(clamp01((twos(t) - (HUDK - 0.1)) / 0.55)); a = min(1.0, (t - HUDK + 0.1) / 0.12)
        for j, back in enumerate((46, 30, 15)):                                         # after-images lower down: where the leg has been predicted to pass
            if k > 0.25 + 0.2 * j: img = ghost_leg(img, M, GHOST_SWEEP * (1 - k) + back * min(1.0, k * 1.3), 0.22 * a, fill=0.0)
        img = ghost_leg(img, M, GHOST_SWEEP * (1 - k), 0.95 * a)
        if k >= 1:
            tx, ty = pt(M, *GHOST_HIT); m = np.zeros((H, W), np.float32)
            cv2.circle(m, (int(tx), int(ty)), 58, 1.0, 5, cv2.LINE_AA); cv2.circle(m, (int(tx), int(ty)), 20, 1.0, 4, cv2.LINE_AA)
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): cv2.line(m, (int(tx + dx * 70), int(ty + dy * 70)), (int(tx + dx * 96), int(ty + dy * 96)), 1.0, 5, cv2.LINE_AA)
            img = np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 5) * 0.8)[..., None] * GOLDC, 0, 1)
    img = pov(img, status=False)                                                        # the corner would sit on his shins here; the HUD has one job in this shot
    if t >= HUDK:
        v = _count(t)
        img = card_in(img, P(('next', v), HUDK_XY[0], HUDK_XY[1], 700, [['下一招', ('colon',), '高扫腿'], ['右边', ('dot',), ('pct', v + '秒')]], 'next move: high roundhouse  ·  right  ·  ' + v + ' s', sz=56, icon=True), t, HUDK, (HUDK_XY[0] + 350, HUDK_XY[1] + 110))
    if t >= STILL:
        img = card_in(img, P('still', STILL_XY[0], STILL_XY[1], 640, [['建议', ('colon',), '别动']], "advice: DON'T MOVE", sz=104, rh=140, icon=False), t, STILL, (STILL_XY[0] + 320, STILL_XY[1] + 100))
        if int(twos(t) * 6) % 2 == 0: img = brackets(img, STILL_XY[0] - 26, STILL_XY[1] - 26, STILL_XY[0] + 666, STILL_XY[1] + 236, 1.0)
    return img
def S_kick(t, t0):
    tt = t - t0; f = int(round(tt * FPS))
    img, M = mv(IM['kick'], *C['kick'], ease_io(tt / 3.4), sh=shake(t, t0, 26, 0.35, 61))
    if f < 2: return invert_impact(img)                                                 # the kick arrives: two black-and-white frames, then dead still
    if tt < 0.5:                                                                        # the wind of it: streaks past his head, away from the foot
        r = np.random.default_rng(fr(twos(t))); m = np.zeros((H, W), np.float32); fx_, fy_ = pt(M, *KICK_FOOT)
        for _ in range(26):
            y = fy_ + r.uniform(-150, 190); x1 = fx_ - r.uniform(40, 260); ln = r.uniform(260, 800); th = r.uniform(2, 6)
            cv2.fillConvexPoly(m, np.array([[x1, y - th], [x1, y + th], [x1 - ln, y]], np.int32), 1.0, cv2.LINE_AA)
        img = over(img, np.array([1, 1, 1], np.float32), cv2.GaussianBlur(m, (0, 0), 0.8) * 0.75 * (1 - tt / 0.5))
    img = leaves(img, t, t0 + 0.1, n=9, seed=23, area=(300, 60, 1650, 620), drift=(-26, 34), size=(12, 24))      # leaves hang in the air between them
    return vig(img, 0.3 + 0.15 * smooth(tt / 2.5))
# ------------------------------------------------------------------ shots: rows 16-20
def S_lclose(t, t0):
    src = IM['luye_close_o'] if flap('16', t) else IM['luye_close']
    img, M = mv(src, *C['lclose'], UL('lclose', t))
    img = vig(img, 0.35)
    return card_in(img, CARD_DUO, t, CARDD, (CARD_DUO_XY[0] + 260, CARD_DUO_XY[1] + 95))
def S_rigid(t, t0):
    tr = (math.sin(twos(t) * 61) * 1.6, math.sin(twos(t) * 47) * 1.2)                   # he is holding everything in: the whole frame trembles a little
    img, M = mv(IM['logan_rigid'], *C['rigid'], UL('rigid', t), sh=tr)
    return vig(img, 0.4)
def S_lface(t, t0):
    tt = t - t0
    img, M = mv(IM['luye_face'], *C['lface'], ease_out(tt / 0.5), sh=shake(t, L['17'] + wi('17', 6), 10, 0.4, 71))
    if tt > 0.7: img = gloom_lines(img, t, t0 + 0.7, seed=21, a=0.4, avoid=GLOOM_AVOID)
    return vig(img, 0.45)
def S_point(t, t0):
    tt = t - t0
    img, M = mv(IM['luye_point'] if flap('18', t) else IM['luye_point_c'], *C['point'], ease_out(tt / 0.5), sh=shake(t, t0, 14, 0.3, 73))
    img = whip(img, t, t0, 2, 91)
    return vig(img, 0.25)
def S_toil(t, t0):
    tt = t - t0
    img, M = mv(IM['run_toilet'], *C['toil'], UL('toil', t), sh=bob(t, 5))
    img = whip(img, t, t0, 2, 71)
    m_, c_ = focus_lines(t, n=60, alpha=0.3, seed=51, inner=(0.95, 0.95), col=(1, 1, 1), cx=pt(M, *TOIL_VP)[0], cy=pt(M, *TOIL_VP)[1]); img = over(img, c_, m_)
    return chip(vig(img, 0.25), t)
def S_door(t, t0):
    tt = t - t0
    img, M = mv(IM['toilet_a'], *C['door'], UL('door', t), sh=shake(t, SLAM, 30, 0.45, 81))
    if 0 <= t - SLAM < 2 / FPS - 1e-4: return invert_impact(img)
    img = dustcloud(img, t, SLAM, *pt(M, *DOOR_PT), n=10, seed=6, spread=120, life=0.9, a=0.3)
    if 0 <= t - SLAM < 0.5: img = emph_marks(img, *pt(M, DOOR_PT[0] + 40, DOOR_PT[1] - 150), 100, t, 1 - (t - SLAM) / 0.5, col=(1, 1, 1))
    return vig(img, 0.3)
def S_queue(t, t0):
    img, M = mv(IM['toilet_q'], *C['queue'], UL('queue', t))
    img = vig(img, 0.3)
    return rec_pill(img, t)
FN = {'pale': S_pale, 'rail': S_rail, 'pale2': S_pale2, 'shout': S_shout, 'pov4': S_pov4, 'path': S_path, 'run': S_run, 'feet': S_feet, 'grp': S_grp, 'sqz': S_sqz,
      'out': S_out, 'chase': S_chase, 'keep': S_keep, 'past': S_past, 'bam': S_bam, 'dive': S_dive, 'jab': S_jab, 'burst': S_burst, 'crash': S_crash, 'broken': S_broken,
      'spin': S_spin, 'kick': S_kick, 'lclose': S_lclose, 'rigid': S_rigid, 'lface': S_lface, 'point': S_point, 'toil': S_toil, 'door': S_door, 'queue': S_queue}
RAW = ('crash',)
def frame(t):
    name, t0 = shot_at(t)
    img = FN[name](t, t0)
    out = np.clip(img, 0, 1) if (name in RAW or (name == 'kick' and t - t0 < 2 / FPS - 1e-4) or (name == 'door' and 0 <= t - SLAM < 2 / FPS - 1e-4)) else finish(img)
    out = counter(out, t)
    return out * smooth(min(1.0, t / 0.4 + 0.3))        # short lift at the very start; hard cut at the end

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
