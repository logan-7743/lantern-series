# Ep01 scene 4 renderer (beats 48-58c: "prove it in the cage").  Held key drawings + camera moves, mouth flaps on twos from aligned
# masked-edit patches (face only), code-drawn FX / cards / HUD / the ashi diagram.  Rules from qc-lessons.md: no mesh or soft warps of any
# drawing (background pixels only move with the camera); every gesture is a separately drawn key of its own shot joined by hard cuts; the glasses
# handoff is its own insert; nothing see-through.   usage: render.py OUT_clean.mp4 [--preview t1,t2,...]
import sys, os, math, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from fx import *     # noqa

def rd(p): return np.array(Image.open(p).convert('RGB')).astype(np.float32) / 255
def patch_on(img, k):
    p = np.array(Image.open(G + f'layers/{k}.png')).astype(np.float32) / 255
    x, y = map(int, open(G + f'layers/{k}.txt').read().split())
    out = img.copy(); reg = out[y:y + p.shape[0], x:x + p.shape[1]]; a = p[..., 3:4]
    out[y:y + p.shape[0], x:x + p.shape[1]] = reg * (1 - a) + p[..., :3] * a
    return out

KEYS = ['lei_up', 'lei_circle', 'coaches_laugh', 'coaches_stare', 'logan_calm', 'lei_fold', 'lei_point', 'biao_stare', 'lei_ecu', 'siyu_seat',
        'siyu_steps', 'logan_steps', 'ext_out', 'cage_packed', 'logan_cnerd', 'glasses_hand', 'logan_toss', 'fair_photo', 'logan_reveal', 'lei_cage',
        'biao_cage', 'logan_point', 'biao_confused', 'siyu_cage', 'hq_wide']
IM = {k: rd(G + k + '.png') if os.path.exists(G + k + '.png') else np.full((1024, 1536, 3), 0.3, np.float32) for k in KEYS}   # grey = not generated yet (previews only)
OPEN = {'lei_up': 'leiup_open', 'lei_circle': 'leicir_open', 'logan_calm': 'calm_open', 'lei_fold': 'fold_open', 'lei_ecu': 'leiecu_open',
        'siyu_steps': 'ssteps_open', 'logan_steps': 'steps_open', 'logan_cnerd': 'cnerd_open', 'logan_point': 'point_open',
        'biao_confused': 'bconf_open', 'siyu_cage': 'scage_open', 'siyu_seat': 'siyu_open'}
# the gym seen from the meeting room is at dusk: grade the Biao close-up to the same evening light (static colour grade, no warp)
IM['biao_stare'] = np.clip(IM['biao_stare'] ** 1.18 * np.array([0.92, 0.9, 1.0], np.float32), 0, 1)
for k, pk in OPEN.items(): IM[k + '_o'] = patch_on(IM[k], pk) if os.path.exists(G + f'layers/{pk}.png') else IM[k]
IM['siyu_look'] = patch_on(IM['siyu_seat'], 'siyu_look')
IM['lei_cage_b'] = patch_on(IM['lei_cage'], 'lcage_brow')

# ------------------------------------------------------------------ mouths
OPEN_V = {1, 2, 3, 4, 5, 8, 9, 10, 11, 12, 13}
def flap(lid, t):
    if lid is None or lid not in L: return False
    v = J[lid]['visemes']; tl = twos(t) - L[lid]
    if tl < 0 or tl > speech_end(lid) + 0.05: return False
    cur = 0
    for ts, vid in v:
        if ts <= tl: cur = vid
        else: break
    n = int(round(twos(t) * FPS)) // 2
    if cur in (0, 21): return False
    if cur in OPEN_V: return n % 3 != 2
    return n % 2 == 0
def talk(key, lid, t): return IM[key + '_o'] if flap(lid, t) else IM[key]
def U(name, t): return ease_io((t - shot_start(name)) / max(0.05, shot_end(name) - shot_start(name)))

# ------------------------------------------------------------------ cards, HUD, REC
GOLD = (255, 205, 90, 255); CREAM = (255, 248, 235, 255); DARK = (45, 30, 25, 255); MID = (110, 80, 65, 255)
def card_layer(lines, x, y, w, h, accent=(255, 150, 180)):
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 20, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 20, fill=(255, 250, 242, 238))
        d.rounded_rectangle([x, y, x + 16, y + h], 8, fill=accent + (255,))
        for s, fk, sz, col, dx, dy in lines: d.text((x + 40 + dx, y + dy), s, font=font(fk, sz), fill=col)
    return rgba_layer(dr)
CARD_BIAO = card_layer([('阿彪', 'heavy', 76, DARK, 0, 14), ('Ā Biāo', 'song', 34, MID, 190, 40),
                        ('铁拳 · 雷总的徒弟', 'hira', 44, (200, 60, 50, 255), 0, 112), ("Iron Fist · Boss Lei's student", 'song', 28, MID, 0, 170)],
                       80, 70, 560, 222, accent=(200, 50, 45))
def mk_gandiao_card():   # v4: replaces the 打败 / 打开 card
    def dr(im, d):
        x, y, w, h = 60, 50, 800, 270
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 240), outline=(196, 140, 20, 255), width=5)
        d.text((x + 34, y + 20), '干掉', font=font('hira', 70), fill=(212, 150, 20, 255))
        d.text((x + 210, y + 22), 'gàndiào', font=font('song', 40), fill=(110, 70, 45, 255))
        d.text((x + 210, y + 74), '= to take out, to beat', font=font('song', 30), fill=(110, 80, 60, 255))
        d.line([(x + 700, y + 56), (x + 722, y + 84), (x + 760, y + 32)], fill=(50, 160, 70, 255), width=10, joint='curve')
        d.line([(x + 30, y + 136), (x + w - 30, y + 136)], fill=(210, 180, 150, 255), width=3)
        d.text((x + 34, y + 154), '干', font=font('hira', 70), fill=(200, 70, 60, 255))
        d.text((x + 210, y + 156), 'gàn', font=font('song', 40), fill=(110, 70, 45, 255))
        d.text((x + 210, y + 208), '= "to do" (very rude)', font=font('song', 30), fill=(110, 80, 60, 255))
        d.line([(x + 710, y + 160), (x + 755, y + 215)], fill=(210, 50, 45, 255), width=10); d.line([(x + 755, y + 160), (x + 710, y + 215)], fill=(210, 50, 45, 255), width=10)
    return rgba_layer(dr)
CARD_GANDIAO = mk_gandiao_card()
ZP_X, ZP_Y, ZP_W, ZP_H = 50, 50, 745, 150
def mk_zuipao_card():    # v4: 嘴炮 = "mouth cannon"
    def dr(im, d):
        x, y, w, h = ZP_X, ZP_Y, ZP_W, ZP_H
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 240), outline=(196, 140, 20, 255), width=5)
        d.text((x + 34, y + 30), '嘴炮', font=font('hira', 70), fill=(212, 150, 20, 255))
        d.text((x + 210, y + 26), 'zuǐpào', font=font('song', 40), fill=(110, 70, 45, 255))
        d.text((x + 210, y + 82), '= "mouth cannon": trash talk, all talk', font=font('song', 30), fill=(110, 80, 60, 255))
    return rgba_layer(dr)
CARD_ZUIPAO = mk_zuipao_card()
DAY3 = shadowed([('第三天', 'kai', 120, (W * 0.16, H * 0.13), CREAM), ('the next day', 'song', 44, (W * 0.16, H * 0.24), (245, 240, 230, 240))])
DAY3_BG = rgba_layer(lambda im, d: d.rounded_rectangle([90, 50, 540, 300], 26, fill=(15, 15, 25, 160)))
REC_TXT = rgba_layer(lambda im, d: d.text((1742, 44), 'REC', font=font('hira', 40), fill=(255, 255, 255, 240), stroke_width=3, stroke_fill=(0, 0, 0, 150)))
def rec(img, t):
    img = comp(img, REC_TXT, 1.0)
    if (int(t * 1.5) % 2) == 0:
        m = np.zeros((H, W), np.float32); cv2.circle(m, (1716, 68), 17, 1.0, -1, cv2.LINE_AA)
        img = over(img, np.array([0.95, 0.12, 0.12], np.float32), m)
    return img
def pop_in(img, lay, t, t0, cx, cy, dur=0.22):
    k = back_out(clamp01((t - t0) / dur))
    return comp(img, lay, min(1, k * 1.5), scale=0.9 + 0.1 * k, cx=cx, cy=cy) if t >= t0 else img
def tag(text, sub, x, y, col=(255, 205, 90)):
    """a little annotation tag (Lei's 'nerd checklist'): ONE rounded box holding the word, a drawn check mark and the gloss."""
    def dr(im, d):
        tw = d.textlength(text, font=font('hira', 46))
        w = max(tw + 22 + 14 + 44, d.textlength(sub, font=font('song', 26))) + 44
        d.rounded_rectangle([x, y, x + w, y + 104], 16, fill=(20, 14, 10, 215), outline=col + (255,), width=3)
        d.text((x + 22, y + 10), text, font=font('hira', 46), fill=col + (255,))
        cx0 = x + 22 + tw + 14
        d.line([(cx0, y + 36), (cx0 + 14, y + 52), (cx0 + 40, y + 18)], fill=(90, 210, 110, 255), width=7, joint='curve')
        d.text((x + 22, y + 66), sub, font=font('song', 26), fill=(240, 230, 210, 255))
    return rgba_layer(dr)
def stamp(text, x, y, ang=-12, col=(210, 50, 45)):
    S = 560; im = Image.new('RGBA', (S, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 10, S - 10, 250], 22, outline=col + (255,), width=10)
    d.text((S / 2, 105), text, font=font('heavy', 110), fill=col + (255,), anchor='mm')
    d.text((S / 2, 205), 'NERD', font=font('heavy', 46), fill=col + (255,), anchor='mm')
    im = im.rotate(ang, expand=True, resample=Image.BICUBIC)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lay.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))
    return np.array(lay).astype(np.float32) / 255
TAG_GLASSES = tag('眼镜', 'glasses', 1120, 210)
TAG_JACKET = tag('灯芯绒外套', 'corduroy jacket', 1120, 640)
STAMP_NERD = stamp('书呆子', 1300, 420)
def hud_layer(lines, x, y, w, h, col=(255, 205, 90), bg=(20, 14, 8)):
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 14, fill=bg + (200,), outline=col + (255,), width=3)
        for (sx, sy) in ((x - 8, y - 8), (x + w + 8, y - 8), (x - 8, y + h + 8), (x + w + 8, y + h + 8)):
            dx = 30 if sx < x else -30; dy = 30 if sy < y else -30
            d.line([(sx, sy), (sx + dx, sy)], fill=col + (255,), width=4); d.line([(sx, sy), (sx, sy + dy)], fill=col + (255,), width=4)
        for s, fk, sz, c, dy in lines: d.text((x + 28, y + dy), s, font=font(fk, sz), fill=c)
    return rgba_layer(dr)
HUD_ILLEGAL = hud_layer([('道服规则：收割膝盖 = 犯规', 'hira', 44, (255, 120, 100, 255), 16),
                         ('gi rules: reaping the knee = illegal (most belts)', 'song', 26, (240, 225, 190, 255), 76)], 1010, 70, 860, 124, col=(255, 110, 90))
GOLDC = np.array([1.0, 0.8, 0.35], np.float32)

# ------------------------------------------------------------------ the ashi diagram (gold = the attacker, pale blue = the opponent)
# Bird's-eye schematic, both players on the mat.  Opponent: hips at the top, legs down.  Attacker: hips at the bottom, legs up.  The trapped leg
# is the opponent's screen-left leg; it runs down BETWEEN the attacker's two legs in both versions.
#   INSIDE ashi : attacker's inside leg goes up between the opponent's legs, foot planted on the opponent's hip; the outside leg wraps the trapped
#                 leg from the outside and its foot hooks BEHIND the thigh (dashed) and stays on the inside line.  Both feet stay inside.
#   OUTSIDE ashi: same inside leg, but the outside leg CROSSES OVER the opponent's trapped thigh / hip to the far side (drawn on top), the
#                 knee line is reaped: red knee highlight, 收割膝盖.
OPP = {'hip': [(-80, 0), (80, 0)], 'legL': [(-80, 0), (-104, 165), (-118, 330)], 'legR': [(80, 0), (118, 155), (150, 300)]}
ATT_HIP = [(-140, 470), (20, 470)]
ATT_IN = [(20, 470), (30, 280), (-18, 44)]                    # inside leg: foot on the hip (between the opponent's legs)
ATT_OUT_IN = [(-140, 470), (-190, 255), (-136, 215)]          # outside leg wraps outside the trapped leg...
ATT_OUT_IN_HOOK = [(-136, 215), (-45, 228)]                   # ...foot hooks behind the thigh (dashed: under the opponent's leg)
ATT_OUT_OUT = [(-140, 470), (-205, 215), (-150, 70), (10, 60)]  # outside leg crosses OVER the thigh/hip to the far side
def _seg_len(p): return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(p, p[1:]))
def _partial(p, k):
    """the first fraction k of a polyline."""
    if k <= 0: return [p[0]]
    tot = _seg_len(p) * min(k, 1); out = [p[0]]
    for a, b in zip(p, p[1:]):
        l = math.hypot(b[0] - a[0], b[1] - a[1])
        if tot >= l: out.append(b); tot -= l
        else: out.append((a[0] + (b[0] - a[0]) * tot / l, a[1] + (b[1] - a[1]) * tot / l)); break
    return out
def diagram(img, ox, oy, s, kopp, katt, kout, mode, t, title=True, knee=0.0, a=1.0):
    """draw one ashi diagram centred at (ox, oy) (screen px), scale s.  k* = stroke progress 0..1 of opponent / attacker inside leg+hips / outside leg."""
    P = lambda q: (ox + q[0] * s, oy + q[1] * s - 150 * s)
    pale = np.zeros((H, W), np.float32); gold = np.zeros((H, W), np.float32); dash = np.zeros((H, W), np.float32); red = np.zeros((H, W), np.float32)
    lw = max(3, int(13 * s)); nr = max(4, int(15 * s))
    def poly(m, pts, k, w=lw, nodes=True):
        if k <= 0: return
        q = [P(p) for p in _partial(pts, k)]
        if len(q) > 1: cv2.polylines(m, [np.array(q, np.int32)], False, 1.0, w, cv2.LINE_AA)
        if nodes:
            for i, p in enumerate(pts):
                if _seg_len(pts[:i + 1]) <= _seg_len(pts) * k + 1e-3:
                    pp = P(p); cv2.circle(m, (int(pp[0]), int(pp[1])), nr, 1.0, -1, cv2.LINE_AA)
    for key in ('hip', 'legL', 'legR'): poly(pale, OPP[key], kopp)
    if kopp > 0.3:   # opponent torso + head (top), attacker torso stub (bottom)
        a0, a1 = P((0, 0)), P((0, -120)); hc = P((0, -158))
        cv2.line(pale, (int(a0[0]), int(a0[1])), (int(a1[0]), int(a1[1])), 1.0, lw, cv2.LINE_AA); cv2.circle(pale, (int(hc[0]), int(hc[1])), int(34 * s), 1.0, max(3, lw // 2), cv2.LINE_AA)
    if katt > 0.2:
        b0, b1 = P((-60, 470)), P((-60, 545))
        cv2.line(gold, (int(b0[0]), int(b0[1])), (int(b1[0]), int(b1[1])), 1.0, lw, cv2.LINE_AA)
    poly(gold, ATT_HIP, min(1, katt * 3)); poly(gold, ATT_IN, clamp01(katt * 1.4 - 0.2))
    if mode == 'in':
        poly(gold, ATT_OUT_IN, clamp01(kout * 1.5))
        k2 = clamp01(kout * 1.5 - 1.0) * 2
        q = [P(p) for p in _partial(ATT_OUT_IN_HOOK, k2)]
        if len(q) > 1:   # dashed: the hook passes UNDER the opponent's thigh
            x0, y0 = q[0]; x1, y1 = q[-1]; n = 6
            for i in range(n):
                if i % 2 == 0:
                    cv2.line(dash, (int(x0 + (x1 - x0) * i / n), int(y0 + (y1 - y0) * i / n)), (int(x0 + (x1 - x0) * (i + 1) / n), int(y0 + (y1 - y0) * (i + 1) / n)), 1.0, lw, cv2.LINE_AA)
        foot = P(ATT_IN[-1])   # foot-on-hip marker
        if katt >= 0.99:
            pulse = 0.5 + 0.5 * math.sin(twos(t) * 9)
            cv2.circle(gold, (int(foot[0]), int(foot[1])), int(nr * (2.0 + 0.4 * pulse)), 1.0, max(2, lw // 3), cv2.LINE_AA)
    else:
        poly(gold, ATT_OUT_OUT, kout)
    if knee > 0:   # the reaped knee line: red ring + sweep arrow around the trapped knee
        kx, ky = P(OPP['legL'][1]); r = int(46 * s)
        cv2.circle(red, (int(kx), int(ky)), r, 1.0, max(3, lw // 2), cv2.LINE_AA)
        cv2.ellipse(red, (int(kx), int(ky)), (int(r * 1.7), int(r * 1.7)), 0, 200, 200 + 140 * knee, 1.0, max(3, lw // 2), cv2.LINE_AA)
    pale_c = np.array([0.72, 0.85, 1.0], np.float32); red_c = np.array([1.0, 0.3, 0.25], np.float32)
    glow = cv2.GaussianBlur(gold + dash * 0.8, (0, 0), 8 * s + 2)
    img = img + glow[..., None] * GOLDC * 0.8 * a
    img = over(img, GOLDC, np.clip(dash, 0, 1) * a)              # the hook passes UNDER the trapped leg: dash first,
    img = over(img, pale_c, np.clip(pale, 0, 1) * 0.95 * a)       # then the opponent,
    img = over(img, GOLDC, np.clip(gold, 0, 1) * a)               # then the attacker's legs on top (the outside-ashi cross goes OVER)
    if knee > 0: img = over(img, red_c, np.clip(red, 0, 1) * a)
    return np.clip(img, 0, 1)
def diag_labels(mode, ox, oy, s, ok=1.0, knee=0.0):
    def dr(im, d):
        x, y = ox - 230 * s, oy - 470 * s
        if mode == 'in':
            d.text((x, y), '内侧阿希', font=font('heavy', int(64 * s)), fill=(255, 205, 90, 255))
            d.text((x, y + 74 * s), 'INSIDE ASHI', font=font('hei', int(30 * s)), fill=(245, 235, 210, 255))
            if ok >= 1: d.line([(x + 300 * s, y + 40 * s), (x + 325 * s, y + 70 * s), (x + 370 * s, y + 10 * s)], fill=(90, 210, 110, 255), width=int(10 * s), joint='curve')
            fx_, fy_ = ox - 18 * s, oy - 106 * s
            d.line([(fx_ + 20 * s, fy_ - 6 * s), (ox + 175 * s, oy - 170 * s)], fill=(255, 225, 150, 200), width=max(2, int(3 * s)))
            d.text((ox + 180 * s, oy - 200 * s), '脚踩髋', font=font('hira', int(32 * s)), fill=(255, 225, 150, 255))
            d.text((ox + 180 * s, oy - 160 * s), 'foot on hip', font=font('song', int(22 * s)), fill=(255, 225, 150, 255))
        else:
            d.text((x, y), '外侧阿希', font=font('heavy', int(64 * s)), fill=(255, 205, 90, 255))
            d.text((x, y + 74 * s), 'OUTSIDE ASHI', font=font('hei', int(30 * s)), fill=(245, 235, 210, 255))
            if knee > 0.5:
                d.text((ox - 330 * s, oy + 30 * s), '收割膝盖', font=font('heavy', int(40 * s)), fill=(255, 110, 95, 255))
                d.text((ox - 330 * s, oy + 80 * s), 'reaping the knee', font=font('song', int(24 * s)), fill=(255, 200, 190, 255))
                d.line([(x + 330 * s, y + 10 * s), (x + 375 * s, y + 60 * s)], fill=(220, 60, 50, 255), width=int(10 * s))
                d.line([(x + 375 * s, y + 10 * s), (x + 330 * s, y + 60 * s)], fill=(220, 60, 50, 255), width=int(10 * s))
        d.text((ox + 50 * s, oy - 345 * s), '对手 opponent', font=font('hira', int(26 * s)), fill=(190, 215, 255, 255))
        d.text((ox + 40 * s, oy + 330 * s), '我 me', font=font('hira', int(30 * s)), fill=(255, 205, 90, 255))
    return rgba_layer(dr)
_LAB = {}
def labels(mode, ox, oy, s, ok, knee):
    key = (mode, ox, oy, round(s, 3), ok >= 1, knee > 0.5)
    if key not in _LAB: _LAB[key] = diag_labels(mode, ox, oy, s, ok, knee)
    return _LAB[key]
def panel_bg(img, x0, y0, x1, y1, a=0.78):
    m = np.zeros((H, W), np.float32); cv2.rectangle(m, (int(x0), int(y0)), (int(x1), int(y1)), 1.0, -1)
    m = cv2.GaussianBlur(m, (0, 0), 3)
    img = img * (1 - m[..., None] * a) + np.array([0.03, 0.03, 0.06], np.float32) * m[..., None] * a
    e = np.zeros((H, W), np.float32); cv2.rectangle(e, (int(x0), int(y0)), (int(x1), int(y1)), 1.0, 3, cv2.LINE_AA)
    return over(img, GOLDC, e * 0.9)
def k_at(lid, word, d=0.6, off=0.0, nth=0):
    return lambda t: clamp01((t - (L[lid] + wt(lid, word, nth) + off)) / d)

# ------------------------------------------------------------------ small FX
def sparkle_glint(img, x, y, t, t0, s=60):
    u = (t - t0) / 0.45
    if u < 0 or u > 1: return img
    m = np.zeros((H, W), np.float32); star(m, x, y, s * math.sin(math.pi * u), 0.3)
    img = over(img, np.array([1, 0.95, 0.8], np.float32), cv2.GaussianBlur(m, (0, 0), 6) * 0.8)
    return over(img, np.ones(3, np.float32), m)
def eye_stars(img, pts, t, s=34):
    """anime sparkling eyes: little four-point stars pulsing over the eyes (on twos)."""
    m = np.zeros((H, W), np.float32)
    for i, (x, y) in enumerate(pts):
        k = 0.75 + 0.25 * math.sin(twos(t) * 10 + i * 2)
        star(m, x, y, s * k, 0.25); star(m, x - s * 0.55, y + s * 0.5, s * 0.35 * k, 0.1)
    img = over(img, np.array([1, 0.95, 0.75], np.float32), cv2.GaussianBlur(m, (0, 0), 5) * 0.9)
    return over(img, np.ones(3, np.float32), m)
def light_rays(img, cx, cy, t, a=0.25):
    m = np.zeros((H // 2, W // 2), np.float32); r = np.random.default_rng(4)
    for i in range(14):
        th = r.uniform(math.pi * 0.15, math.pi * 0.85) + 0.03 * math.sin(twos(t) * 2 + i)
        w = r.uniform(0.02, 0.05)
        pts = np.array([[cx / 2, cy / 2], [cx / 2 + math.cos(th - w) * 1400, cy / 2 + math.sin(th - w) * 1400], [cx / 2 + math.cos(th + w) * 1400, cy / 2 + math.sin(th + w) * 1400]], np.int32)
        cv2.fillConvexPoly(m, pts, 1.0, cv2.LINE_AA)
    m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 6), (W, H))
    return np.clip(img + m[..., None] * np.array([1, 0.85, 0.55], np.float32) * a, 0, 1)
def laugh_marks(img, x, y, t, s=70):
    m = np.zeros((H, W), np.float32); j = (fr(twos(t)) // 2) % 2
    for i, ang in enumerate((-150, -120, -60, -30)):
        c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang)); r0 = s * (0.8 + 0.1 * j)
        cv2.line(m, (int(x + c * r0), int(y + sn * r0)), (int(x + c * r0 * 1.6), int(y + sn * r0 * 1.6)), 1.0, 6, cv2.LINE_AA)
    return over(img, np.array([1, 1, 1], np.float32), m)

# ------------------------------------------------------------------ shots: the meeting room
def S_up(t, t0):
    tt = t - t0; u = U('up', t)
    img, M = view(talk('lei_up', '048', t), 768, lerp(470, 440, u), lerp(1.04, 1.12, u), sh=shake(t, t0, 14, 0.35, 3))
    if tt < 0.4:
        m, c = focus_lines(t, 90, (0.55, 0.5), (1, 1, 1), 0.6 * (1 - tt / 0.4), seed=2); img = over(img, c, m)
    img = sparkles(img, t, 16, 9, (100, 60, 1820, 600), 12, 36, (1, 0.92, 0.6))
    return img
def S_circ(t, t0):
    u = U('circ', t)
    return view(talk('lei_circle', '049', t), lerp(800, 780, u), lerp(470, 450, u), lerp(1.04, 1.1, u))[0]
def S_pov(t, t0):
    u = U('pov', t)
    img, M = view(talk('lei_circle', '049', t), lerp(560, 575, u), 215, lerp(2.6, 2.75, u))
    return pop_in(img, TAG_GLASSES, t, t0 + 0.2, 1300, 260)
def S_pov2(t, t0):
    tt = t - t0; u = U('pov2', t)
    img, M = view(IM['lei_circle'], lerp(560, 570, u), lerp(620, 600, u), lerp(1.9, 2.0, u))
    img = pop_in(img, TAG_JACKET, t, t0 + 0.15, 1350, 690)
    ts = t0 + 0.75   # the verdict stamp slams down
    if t >= ts:
        k = clamp01((t - ts) / 0.12)
        img = comp(img, STAMP_NERD, 1.0, scale=1.6 - 0.6 * k, cx=1300, cy=420)
    return img
def S_gran(t, t0):
    # v4: "look at you. my grandmother could make you cry" -- Lei's voice over the nerd being looked at (Logan, closed mouth)
    u = U('gran', t)
    return view(IM['logan_calm'], lerp(800, 815, u), lerp(455, 430, u), lerp(1.14, 1.24, u))[0]
def S_foldq(t, t0):
    u = U('foldq', t)
    return view(talk('lei_fold', '049', t), lerp(790, 795, u), lerp(330, 315, u), lerp(1.55, 1.68, u))[0]
def S_laugh(t, t0):
    tt = t - t0; u = U('laugh', t)
    bob = 7 * math.sin(twos(t) * 2 * math.pi * 3.2)   # the whole frame bounces with the laughter (camera move)
    img, M = view(IM['coaches_laugh'], lerp(760, 770, u), lerp(470, 450, u) + bob / 2, lerp(1.04, 1.1, u))
    img = laugh_marks(img, *pt(M, 570, 230), t, 70); img = laugh_marks(img, *pt(M, 1010, 200), t, 80)
    return img
def S_ecu(t, t0, z=(1.0, 1.06), cy=(520, 490), lid='049a'):
    u = (t - t0) / max(0.1, shot_end(shot_at(t)[0]) - t0)
    return view(talk('lei_ecu', lid, t), 780, lerp(*cy, ease_io(u)), lerp(*z, ease_io(u)))[0]
# Logan + the inside-ashi diagram drawing itself beside him
DX, DY, DS = 1430, 480, 0.8
def S_calm(t, t0, tight=False, panel=True):
    u = (t - t0) / max(0.1, shot_end(shot_at(t)[0]) - t0)
    if not tight: img, M = view(talk('logan_calm', '049b', t), lerp(960, 950, ease_io(u)), lerp(470, 460, ease_io(u)), lerp(1.08, 1.13, ease_io(u)))
    else: img, M = view(talk('logan_calm', '049b', t), lerp(980, 975, ease_io(u)), lerp(420, 410, ease_io(u)), lerp(1.32, 1.38, ease_io(u)))
    if not panel: return img
    img = panel_bg(img, DX - 330, 80, DX + 330, 815, 0.72)
    kopp = k_at('049b', 'Inside', 0.7)(t); katt = k_at('049b', 'my', 0.9)(t); kout = k_at('049b', 'between', 1.0)(t)
    img = diagram(img, DX, DY, DS, kopp, katt, kout, 'in', t)
    return comp(img, labels('in', DX, DY, DS, katt, 0), 1.0)
def S_diag(t, t0):
    u = U('diag', t)
    bg, _ = view(IM['hq_wide'], 800, 520, lerp(1.1, 1.14, u))
    img = cv2.GaussianBlur(bg, (0, 0), 14) * 0.35
    L1, L2 = 520, 1400
    img = diagram(img, L1, 500, 0.85, 1, 1, 1, 'in', t)
    img = comp(img, labels('in', L1, 500, 0.85, 1, 0), 1.0)
    kopp = clamp01((t - t0) / 0.5); katt = clamp01((t - t0 - 0.2) / 0.5)
    kout = k_at('049b', 'crosses', 0.8, -0.1)(t)
    knee = k_at('049b', 'reaping', 0.5, -0.05)(t)
    img = diagram(img, L2, 500, 0.85, kopp, katt, kout, 'out', t, knee=knee)
    img = comp(img, labels('out', L2, 500, 0.85, 1, knee), 1.0)
    m = np.zeros((H, W), np.float32); cv2.line(m, (960, 110), (960, 830), 1.0, 2, cv2.LINE_AA)
    return over(img, np.array([0.6, 0.5, 0.35], np.float32), m * 0.6)
def S_jaw(t, t0):
    tt = t - t0; u = U('jaw', t)
    img, M = view(IM['coaches_stare'], 768, lerp(450, 430, u), lerp(1.05, 1.12, u), sh=shake(t, t0, 10, 0.25, 6))
    if tt < 0.5:
        m, c = focus_lines(t, 90, (0.6, 0.55), (1, 1, 1), 0.55 * (1 - tt / 0.5), seed=7); img = over(img, c, m)
    return img
def S_calm2(t, t0):
    img = S_calm(t, t0, tight=True, panel=False)
    return pop_in(img, HUD_ILLEGAL, t, L['049b'] + wt('049b', 'Illegal') + 0.2, 1440, 132)
def S_fold(t, t0, lid='049c', z=(1.08, 1.15), cy=(420, 400), dx=0):
    u = (t - t0) / max(0.1, shot_end(shot_at(t)[0]) - t0)
    return view(talk('lei_fold', lid, t), lerp(800, 790, ease_io(u)) + dx, lerp(*cy, ease_io(u)), lerp(*z, ease_io(u)))[0]
def S_foldb(t, t0):
    # v4: punch-in on "可是嘴炮谁都会打" + the 嘴炮 vocab card (held to the end of the shot, >= 2.5 s)
    img = S_fold(t, t0, '049c', z=(1.34, 1.42), cy=(372, 362), dx=-70)
    return pop_in(img, CARD_ZUIPAO, t, ZUIPAO_T, ZP_X + ZP_W / 2, ZP_Y + ZP_H / 2)
def S_calm3(t, t0, tight=False):
    u = (t - t0) / max(0.1, shot_end(shot_at(t)[0]) - t0)
    if not tight: img, M = view(talk('logan_calm', '050', t), lerp(820, 830, ease_io(u)), lerp(450, 440, ease_io(u)), lerp(1.1, 1.16, ease_io(u)))
    else: img, M = view(talk('logan_calm', '050', t), lerp(860, 865, ease_io(u)), lerp(380, 372, ease_io(u)), lerp(1.55, 1.62, ease_io(u)))
    tw = L['050'] + wt('050', '练') + 0.15        # the first perfectly correct sentence: tiny gold sparkle
    img = sparkle_glint(img, *pt(M, 990, 250), t, tw, 70)
    img = sparkle_glint(img, *pt(M, 760, 210), t, tw + 0.2, 45)
    if tight: img = sparkles(img, t, 6, 33, (int(pt(M, 600, 0)[0]), 80, int(pt(M, 1150, 0)[0]), 500), 8, 22, (1, 0.88, 0.5))
    return img
def S_slook(t, t0):
    tt = t - t0; u = U('slook', t)
    img, M = view(IM['siyu_look'], lerp(850, 855, u), lerp(330, 325, u), lerp(1.6, 1.66, u))
    if tt < 0.35: img = emph_marks(img, *pt(M, 1010, 190), 60, t, 1.0, col=(1, 1, 1))
    return img
def S_point(t, t0):
    tt = t - t0; u = U('point', t)
    img, M = view(IM['lei_point'], lerp(820, 1100, u), lerp(470, 470, u), lerp(1.02, 1.5, u))
    for b in [b for b in (0.5, 1.15, 1.8, 2.45) if b < BSTARE0 - POINT0 - 0.2]:   # Biao keeps hammering the bag (impact marks on each hit)
        if 0 <= tt - b < 0.18: img = emph_marks(img, *pt(M, 1370, 500), 46 * M[0, 0] / 1.2, t, 1.0 - (tt - b) / 0.18, col=(1, 1, 1))
    return img
def S_bstare(t, t0):
    tt = t - t0; u = U('bstare', t)
    img, M = view(IM['biao_stare'], lerp(760, 720, u), lerp(440, 400, u), lerp(1.05, 1.18, u), sh=shake(t, t0, 6, 0.2, 9))
    if tt < 0.4:
        m, c = focus_lines(t, 80, (0.6, 0.55), (1, 1, 1), 0.4 * (1 - tt / 0.4), seed=8); img = over(img, c, m)
    return pop_in(img, CARD_BIAO, t, t0 + 0.2, 360, 180)
def S_threat(t, t0):
    # v4: "if you don't, call your own ambulance" -- back on Lei's ECU, speaking
    return S_ecu(t, t0, z=(1.12, 1.2), cy=(505, 485), lid='053')
# ------------------------------------------------------------------ shots: the steps
SIYU_EYES = [(925, 290), (1003, 284)]
def S_sst(t, t0, lid='055', z=(1.55, 1.62), cy=(400, 390), stars=True):
    u = (t - t0) / max(0.1, shot_end(shot_at(t)[0]) - t0)
    img, M = view(talk('siyu_steps', lid, t), lerp(1000, 990, ease_io(u)), lerp(*cy, ease_io(u)), lerp(*z, ease_io(u)))
    if stars: img = eye_stars(img, [pt(M, *p) for p in SIYU_EYES], t, 30 * M[0, 0] / 1.6)
    return img
def S_ext(t, t0):
    # establishing: out of the gym onto the steps, golden hour; slow push-in
    u = clamp01((t - t0) / max(0.1, shot_end('ext') - t0))
    return view(IM['ext_out'], lerp(780, 800, ease_io(u)), lerp(520, 500, ease_io(u)), lerp(1.0, 1.07, ease_io(u)))[0]
def S_lst(t, t0):
    u = U('lst', t)
    img, M = view(talk('logan_steps', '056', t), lerp(770, 765, u), lerp(400, 390, u), lerp(1.3, 1.36, u))
    return gloom_lines(img, t, t0, seed=12, col=(0.25, 0.3, 0.5), a=0.25, avoid=(500, 1400))
def S_lst2(t, t0):
    # v4: Logan's face as "...even more people watch" lands (closed mouth)
    tt = t - t0; u = U('lst2', t)
    img, M = view(IM['logan_steps'], lerp(758, 756, u), lerp(300, 292, u), lerp(1.72, 1.8, u))
    img = gloom_lines(img, t, t0, seed=14, col=(0.25, 0.3, 0.5), a=0.3, avoid=(560, 1360))
    return sweat_drop(img, *pt(M, 878, 172), 44 * back_out(clamp01((tt - 0.35) / 0.18)))
# ------------------------------------------------------------------ shots: the cage
def S_packed(t, t0):
    tt = t - t0; u = U('packed', t)
    img, M = view(IM['cage_packed'], lerp(770, 770, u), lerp(520, 470, u), lerp(1.0, 1.1, u))
    a = smooth((tt - 0.1) / 0.35) * (1 - smooth((t - (shot_end('packed') - 0.45)) / 0.35))
    return comp(comp(img, DAY3_BG, a * 0.8), DAY3, a)
def S_cnerd(t, t0):
    u = U('cnerd', t)
    return view(talk('logan_cnerd', '058', t), 768, lerp(460, 400, u), lerp(1.12, 1.35, u))[0]
def S_hand(t, t0):
    tt = t - t0; u = U('hand', t)
    img, M = view(IM['glasses_hand'], lerp(770, 760, u), 512, lerp(1.05, 1.1, u))
    if 0.1 < tt < 0.45: img = emph_marks(img, *pt(M, 650, 400), 60, t, 1.0, col=(1, 1, 1))
    return img
def S_toss(t, t0):
    tt = t - t0; u = U('toss', t)
    img, M = view(IM['logan_toss'], lerp(760, 790, u), 470, lerp(1.06, 1.1, u), sh=shake(t, t0, 10, 0.25, 4))
    if tt < 0.35:
        m, c = speed_lines_h(t, 34, 0.55 * (1 - tt / 0.35), seed=4); img = over(img, c, m)
    return img
def _photo_card():
    ph = IM['fair_photo'][44:996, 44:1494]; hh, ww = ph.shape[:2]   # inside the drawing's own aged border
    pw = 1040; phh = int(pw * hh / ww); bw = 40
    card = np.ones((phh + bw + 130, pw + 2 * bw, 4), np.float32); card[..., :3] = np.array([0.97, 0.95, 0.9], np.float32)
    card[bw:bw + phh, bw:bw + pw, :3] = cv2.resize(ph, (pw, phh), interpolation=cv2.INTER_AREA) * 0.9 + np.array([0.06, 0.04, 0.0], np.float32)
    im = Image.fromarray((card * 255).astype(np.uint8), 'RGBA'); d = ImageDraw.Draw(im)
    d.text((bw + 10, bw + phh + 30), '爱荷华 · 县集市', font=font('kai', 58), fill=(60, 50, 90, 255))
    d.text((bw + 470, bw + phh + 46), 'county fair, age 15', font=font('song', 34), fill=(90, 80, 110, 255))
    return np.array(im).astype(np.float32) / 255
PHOTO = None
def S_fair(t, t0):
    global PHOTO
    if PHOTO is None: PHOTO = _photo_card()
    tt = t - t0; u = U('fair', t)
    bg = cv2.GaussianBlur(view(IM['logan_toss'], 760, 470, 1.1)[0], (0, 0), 16) * 0.35
    k = back_out(clamp01(tt / 0.22))
    ph = PHOTO; h, w = ph.shape[:2]
    sc = (0.86 + 0.06 * u) * (0.85 + 0.15 * k)
    Mr = cv2.getRotationMatrix2D((w / 2, h / 2), lerp(-6, -3, u), sc); Mr[0, 2] += W / 2 - w / 2; Mr[1, 2] += H / 2 - h / 2 + 10
    lay = cv2.warpAffine(ph, Mr, (W, H), flags=cv2.INTER_LINEAR)       # the whole photo card moves rigidly (a cutout over a plain backdrop)
    sh = cv2.GaussianBlur(lay[..., 3], (0, 0), 14)
    img = bg * (1 - sh[..., None] * 0.6)
    img = img * (1 - lay[..., 3:4]) + lay[..., :3] * lay[..., 3:4]
    return img
def S_reveal(t, t0):
    tt = t - t0; u = U('reveal', t)
    img, M = view(IM['logan_reveal'], lerp(790, 780, u), lerp(470, 420, u), lerp(1.05, 1.14, u))
    img = light_rays(img, *pt(M, 768, 0), t, 0.18 + 0.1 * smooth(tt / 0.5))
    img = sparkle_glint(img, *pt(M, 800, 220), t, t0 + 0.15, 110)
    img = sparkle_glint(img, *pt(M, 1040, 360), t, t0 + 0.4, 70)
    img = sparkles(img, t, 10, 17, (200, 80, 1720, 700), 8, 24, (1, 0.9, 0.6))
    if tt < 0.12: img = flash(img, 0.3, (1, 0.95, 0.8))
    return img
def S_lbrow(t, t0):
    tt = t - t0; u = U('lbrow', t)
    src = IM['lei_cage_b'] if tt > 0.35 else IM['lei_cage']
    img, M = view(src, 760, lerp(330, 320, u), lerp(1.2, 1.26, u))
    if 0.35 <= tt < 0.7: img = emph_marks(img, *pt(M, 860, 110), 60, t, 1.0, col=(1, 1, 1))
    return img
def S_bfreeze(t, t0):
    tt = t - t0; u = U('bfreeze', t)
    fz = 0.45 <= tt < 0.45 + 3 / FPS       # stops bouncing for a beat (three frames), then bounces again
    bob = 0 if fz else 16 * abs(math.sin(twos(t) * math.pi * 2.4))
    img, M = view(IM['biao_cage'], 768, lerp(470, 460, u) + bob * 0.8, lerp(1.08, 1.12, u))
    if tt >= 0.45 and tt < 0.85: img = emph_marks(img, *pt(M, 900, 120), 60, t, 1.0, col=(1, 1, 1))
    return img
def S_lpoint(t, t0, tight=False):
    u = (t - t0) / max(0.1, shot_end(shot_at(t)[0]) - t0)
    if not tight: img, M = view(talk('logan_point', '058a', t), lerp(760, 770, ease_io(u)), lerp(460, 450, ease_io(u)), lerp(1.06, 1.12, ease_io(u)))
    else:
        img, M = view(talk('logan_point', '058a', t), lerp(760, 765, ease_io(u)), 330, lerp(1.6, 1.68, ease_io(u)), sh=shake(t, t0, 10, 0.25, 6))
        tt = t - t0
        if tt < 0.4:
            m, c = focus_lines(t, 90, (0.55, 0.5), (1, 1, 1), 0.6 * (1 - tt / 0.4), seed=3); img = over(img, c, m)
    return img
def S_bconf(t, t0):
    tt = t - t0; u = U('bconf', t)
    img, M = view(talk('biao_confused', '058b', t), lerp(800, 790, u), lerp(430, 420, u), lerp(1.08, 1.14, u))
    for i, (x, y) in enumerate(((1020, 120), (1130, 170))):
        tq = t0 + 0.3 + 0.2 * i
        if t > tq: img = qmark(img, *pt(M, x, y), 90 * back_out((t - tq) / 0.2), 1.0)
    return img
def S_scage(t, t0, tight=False):
    u = (t - t0) / max(0.1, shot_end(shot_at(t)[0]) - t0)
    if not tight: img, M = view(talk('siyu_cage', '058c', t), lerp(830, 840, ease_io(u)), lerp(470, 460, ease_io(u)), lerp(1.08, 1.13, ease_io(u)))
    else: img, M = view(talk('siyu_cage', '058c', t), lerp(925, 930, ease_io(u)), lerp(340, 330, ease_io(u)), lerp(1.7, 1.8, ease_io(u)))
    tc = L['058c'] + wt('058c', '干') + 0.1
    if t >= tc: img = pop_in(img, CARD_GANDIAO, t, tc, 470, 185)
    if tight:
        tt = t - t0; n = min(3, int(max(0, tt - 0.9) / 0.2))
        img = sweat_drop(img, *pt(M, 1010, 205), 40 * back_out(clamp01((tt - 0.3) / 0.18)))
    return img

FN = {'up': S_up, 'circ': S_circ, 'pov': S_pov, 'pov2': S_pov2, 'gran': S_gran, 'foldq': S_foldq, 'laugh': S_laugh,
      'ecu': S_ecu, 'ecu2': lambda t, t0: S_ecu(t, t0, z=(1.28, 1.34), cy=(470, 460)),
      'calm': S_calm, 'calmb': lambda t, t0: S_calm(t, t0, tight=True), 'diag': S_diag, 'jaw': S_jaw, 'calm2': S_calm2,
      'fold': S_fold, 'foldb': S_foldb, 'calm3': S_calm3, 'slook': S_slook, 'calm4': lambda t, t0: S_calm3(t, t0, tight=True),
      'fold2': lambda t, t0: S_fold(t, t0, '051', z=(1.3, 1.38), cy=(380, 370)), 'point': S_point, 'bstare': S_bstare, 'threat': S_threat,
      'ext': S_ext, 'sst': S_sst, 'lst': S_lst, 'lst2': S_lst2, 'sst2': lambda t, t0: S_sst(t, t0, '057b' if t >= L['057b'] - 0.02 else '057', z=(1.8, 1.86), cy=(370, 360), stars=False),
      'packed': S_packed, 'cnerd': S_cnerd, 'hand': S_hand, 'toss': S_toss, 'fair': S_fair, 'reveal': S_reveal, 'lbrow': S_lbrow,
      'bfreeze': S_bfreeze, 'lpoint': S_lpoint, 'lpoint2': lambda t, t0: S_lpoint(t, t0, tight=True), 'bconf': S_bconf,
      'scage': S_scage, 'scage2': lambda t, t0: S_scage(t, t0, tight=True)}
# REC = Siyu is filming: on in the meeting room, on the steps and cage-side; off for the full-screen diagram and the old snapshot
NO_REC = {'diag', 'fair', 'ext'}

def frame(t):
    name, t0 = shot_at(t)
    img = FN[name](t, t0)
    if name not in NO_REC: img = rec(img, t)
    fade = min(1.0, (T_END - t) / 0.6)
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
