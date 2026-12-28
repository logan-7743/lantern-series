# Ep01 scene 5 renderer (beats 59-89: THE FIGHT).  Limited animation written to the format: 3-4 drawn keys per action played hold-snap-hold,
# keys 2+ composited over key 1's ORIGINAL background with binary person masks (so the background never redraws between snaps), single-key
# smears (one opaque figure dragged along the motion, never a blend), 2-frame inverted impact frames, speed / focus lines, freeze frames with
# cards, reaction faces, chibi cutaway, the Lantern view (gold wireframe + ghost prediction + HUD).  Mouth flaps on twos from aligned masked
# face patches.  Rules from qc-lessons.md: no warps of any drawing; nothing see-through; prop / bruise continuity (Logan's black eye on his
# LEFT eye from the jab on).   usage: render.py OUT_clean.mp4 [--preview t1,t2,...]
import sys, os, math, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from fx import *     # noqa
G1 = E + 'scene1/gen/'

def rd(p): return np.array(Image.open(p).convert('RGB')).astype(np.float32) / 255
def patch_on(img, k):
    p = np.array(Image.open(G + f'layers/{k}.png')).astype(np.float32) / 255
    x, y = map(int, open(G + f'layers/{k}.txt').read().split())
    out = img.copy(); reg = out[y:y + p.shape[0], x:x + p.shape[1]]; a = p[..., 3:4]
    out[y:y + p.shape[0], x:x + p.shape[1]] = reg * (1 - a) + p[..., :3] * a
    return out
def has_patch(k): return os.path.exists(G + f'layers/{k}.png')

KEYS = ['cage_bell', 'lei_pop', 'lei_yes', 'lei_dance', 'siyu_lantern', 'siyu_yell', 'kick_chamber', 'kick_impact', 'kick_buckle', 'chibi_leg',
        'logan_limp', 'logan_shell', 'philly_roll', 'hook_pivot', 'hook_impact', 'logan_talk', 'jab_impact', 'logan_confused', 'dance1', 'dance2',
        'dance_close', 'double_leg', 'logan_top', 'knee_rise', 'fly_step', 'fly_freeze', 'tap_mat', 'logan_calm', 'logan_hand',
        'biao_ecu', 'logan_shake', 'release', 'bro_hug', 'trihero']
def load(k):
    for d in (G, G1):
        if os.path.exists(d + k + '.png'):
            im = rd(d + k + '.png')
            return cv2.resize(im, (1536, 1024), interpolation=cv2.INTER_AREA) if im.shape[:2] != (1024, 1536) else im
    return np.full((1024, 1536, 3), 0.3, np.float32)   # grey = not generated yet (previews only)
IM = {k: load(k) for k in KEYS + ['biao_cage', 'farm']}
IM['chibi_leg'] = cv2.resize(IM['chibi_leg'], (1024, 1024)) if IM['chibi_leg'].shape[0] != 1024 else IM['chibi_leg']
if os.path.exists(G + 'chibi_leg.png'): IM['chibi_leg'] = rd(G + 'chibi_leg.png')
# Logan's black eye is on his LEFT eye; in the profile bear-hug keys only his RIGHT eye shows, so the model's bruise there is painted out
for k, pk in (('dance1', 'd1_eye'), ('dance2', 'd2_eye')):
    if has_patch(pk): IM[k] = patch_on(IM[k], pk)

# ---- background lock: key 2+ of an action keeps key 1's background outside union(person masks)
def fgmask(k):
    p = G + f'fg/{k}.png'
    return (cv2.imread(p, 0) > 127).astype(np.uint8) if os.path.exists(p) else None
LOCK = {'kick_chamber': 'kick_impact', 'kick_buckle': 'kick_impact', 'hook_pivot': 'philly_roll', 'hook_impact': 'philly_roll',
        'jab_impact': 'logan_talk', 'dance2': 'dance1', 'knee_rise': 'fly_step'}
FG = {}
for k2, k1 in LOCK.items():
    a, b = fgmask(k1), fgmask(k2)
    if a is None or b is None: continue
    # depth masks drop feet on the floor (floor removal): add every blob where the two drawings differ strongly, so no stray foot from key 1 survives
    d = (np.abs(IM[k2] - IM[k1]).max(axis=2) > 0.14).astype(np.uint8)
    d = cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(d)
    d = np.isin(lab, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 150]).astype(np.uint8)
    m = cv2.dilate(np.maximum(np.maximum(a, b), cv2.dilate(d, np.ones((15, 15), np.uint8))), np.ones((11, 11), np.uint8))
    m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 0.9)[..., None]
    IM[k2] = IM[k2] * m + IM[k1] * (1 - m)
for k in ('kick_impact', 'philly_roll', 'double_leg', 'fly_step', 'fly_freeze', 'biao_cage', 'tri_locked', 'logan_talk'):
    f = fgmask(k)
    if f is not None: FG[k] = f

OPEN = {'lei_pop': 'leipop_open', 'lei_yes': 'leiyes_open', 'lei_dance': 'leidance_open', 'siyu_lantern': 'siyul_open', 'logan_confused': 'conf_open',
        'dance_close': 'dclose_open', 'logan_top': 'top_open', 'biao_ecu': 'becu_open', 'logan_shake': 'shake_open', 'bro_hug': 'hug_open', 'logan_calm': 'calm_open', 'logan_hand': 'hand_open'}
for k, pk in OPEN.items(): IM[k + '_o'] = patch_on(IM[k], pk) if has_patch(pk) else IM[k]
# dance_close was drawn with the bruise on his RIGHT eye; the eye-swap patch recoloured his iris (failed), so the close-up is mirrored instead
# (only A Biao's back is in frame, nothing asymmetric reads): the bruise lands on Logan's LEFT eye
for k in ('dance_close', 'dance_close_o'): IM[k] = np.ascontiguousarray(IM[k][:, ::-1])
# Siyu's scream key is drawn wide open: the flap alternates it with a half-open patch
IM['siyu_yell_o'] = IM['siyu_yell']; IM['siyu_yell'] = patch_on(IM['siyu_yell'], 'siyell_mid') if has_patch('siyell_mid') else IM['siyu_yell']

# ------------------------------------------------------------------ mouths
OPEN_V = {1, 2, 3, 4, 5, 8, 9, 10, 11, 12, 13}
V4_LINES = set(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v4_lines.json'))))   # lines re-voiced with ElevenLabs (mouth timing from loudness)
def flap(lid, t):
    if lid is None or lid not in L: return False
    v = J[lid]['visemes']; tl = twos(t) - L[lid]
    if tl < 0 or tl > speech_end(lid) + 0.05: return False
    cur = 0; b0 = 0.0
    for ts, vid in v:
        if ts <= tl:
            if vid not in (0, 21) and cur in (0, 21): b0 = ts      # start of the current burst of speech
            cur = vid
        else: break
    n = int(round(twos(t) * FPS)) // 2
    if lid in V4_LINES: n -= math.ceil((L[lid] + b0) * FPS / 2 - 1e-6)   # v4voice test: count the flap pattern from the start of each burst, so a short word always opens
    if cur in (0, 21): return False
    if cur in OPEN_V: return n % 3 != 2
    return n % 2 == 0
def talk(key, lid, t): return IM[key + '_o'] if flap(lid, t) else IM[key]
def U(name, t): return ease_io((t - shot_start(name)) / max(0.05, shot_end(name) - shot_start(name)))
def tin(name, t): return t - shot_start(name)

# ------------------------------------------------------------------ cards, HUD, REC
GOLD = (255, 205, 90, 255); CREAM = (255, 248, 235, 255); DARK = (45, 30, 25, 255); MID = (110, 80, 65, 255)
def card2(top, top_py, top_en, bot, bot_py, bot_en, x=60, y=50, w=860, h=280, ok_top=True, title=None):
    """two-row vocab card: correct word (gold, check) over the wrong one (red, cross)."""
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 240), outline=(196, 140, 20, 255), width=5)
        for row, (ch, py, en, good) in enumerate(((top, top_py, top_en, True), (bot, bot_py, bot_en, False))):
            yy = y + 20 + row * 134
            d.text((x + 34, yy), ch, font=font('hira', 70), fill=(212, 150, 20, 255) if good else (200, 70, 60, 255))
            d.text((x + 40 + 78 * len(ch), yy + 2), py, font=font('song', 40), fill=(110, 70, 45, 255))
            d.text((x + 40 + 78 * len(ch), yy + 54), en, font=font('song', 30), fill=(110, 80, 60, 255))
            if good: d.line([(x + w - 100, yy + 36), (x + w - 78, yy + 64), (x + w - 40, yy + 12)], fill=(50, 160, 70, 255), width=10, joint='curve')
            else:
                d.line([(x + w - 95, yy + 14), (x + w - 50, yy + 64)], fill=(210, 50, 45, 255), width=10)
                d.line([(x + w - 50, yy + 14), (x + w - 95, yy + 64)], fill=(210, 50, 45, 255), width=10)
        d.line([(x + 30, y + 136), (x + w - 30, y + 136)], fill=(210, 180, 150, 255), width=3)
    return rgba_layer(dr)
CARD_TUI = card2('腿', 'tuǐ  (3rd tone)', '= leg  →  抱腿 grab the legs', '退', 'tuì  (4th tone)', '= retreat  →  抱退 hug & back up')
CARD_REN = card2('认输', 'rènshū', '= to give up / tap out', '认识', 'rènshi', '= to know (someone)')
def title_card(cn, en, x, y, col=(255, 205, 90)):
    def dr(im, d):
        f1, f2 = font('heavy', 96), font('song', 40)
        w = max(d.textlength(cn, font=f1), d.textlength(en, font=f2)) + 80
        d.polygon([(x, y), (x + w, y), (x + w - 30, y + 170), (x - 30, y + 170)], fill=(15, 10, 8, 225))
        d.line([(x, y), (x + w, y)], fill=col + (255,), width=6); d.line([(x - 30, y + 170), (x + w - 30, y + 170)], fill=col + (255,), width=6)
        d.text((x + 30, y + 12), cn, font=f1, fill=col + (255,), stroke_width=2, stroke_fill=(60, 30, 0, 255))
        d.text((x + 34, y + 116), en, font=f2, fill=(245, 236, 220, 255))
    return rgba_layer(dr)
CARD_SHELL = title_card('肩滚防守', 'Philly Shell · shoulder roll (费城式)', 1060, 760)
CARD_FLY = title_card('飞身三角绞', 'Flying Triangle', 1080, 790)
def hud_layer(lines, x, y, w, h, col=(255, 205, 90), bg=(20, 14, 8)):
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 14, fill=bg + (205,), outline=col + (255,), width=3)
        for (sx, sy) in ((x - 8, y - 8), (x + w + 8, y - 8), (x - 8, y + h + 8), (x + w + 8, y + h + 8)):
            dx = 30 if sx < x else -30; dy = 30 if sy < y else -30
            d.line([(sx, sy), (sx + dx, sy)], fill=col + (255,), width=4); d.line([(sx, sy), (sx, sy + dy)], fill=col + (255,), width=4)
        for s, fk, sz, c, dy in lines: d.text((x + 28, y + dy), s, font=font(fk, sz), fill=c)
    return rgba_layer(dr)
HUD_RIGHT = hud_layer([('下一招：右直拳 · 0.9秒', 'hira', 46, GOLD, 14), ('next move: RIGHT STRAIGHT · 0.9 s', 'song', 28, (240, 225, 190, 255), 78)],
                      1060, 640, 780, 128)
HUD_LEGS = hud_layer([('建议：抱腿 · 成功率 89%', 'hira', 46, GOLD, 14), ('recommendation: LEG GRAB · 89% success', 'song', 28, (240, 225, 190, 255), 78)],
                     1000, 640, 840, 128)
HUD_ERR = hud_layer([('预测：？？？ · 无法预测', 'hira', 50, (255, 90, 80, 255), 14), ('prediction: ??? · UNPREDICTABLE', 'song', 30, (255, 200, 190, 255), 80)],
                    960, 640, 860, 134, col=(255, 80, 70), bg=(40, 6, 6))
LANT_TAG = rgba_layer(lambda im, d: (d.text((70, 52), '灯 · LANTERN', font=font('hira', 40), fill=GOLD),
                                     d.text((70, 104), 'motion forecast · live', font=font('song', 26), fill=(240, 225, 190, 220))))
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
GOLDC = np.array([1.0, 0.8, 0.35], np.float32)

# ------------------------------------------------------------------ FX
def impact(img, t, t0, n=2):
    """inverted impact frame for n frames (<= 2) starting at t0."""
    f = int(round((t - t0) * FPS))
    return invert_impact(img) if 0 <= f < n else img
def smear(src, mask, dx, dy, steps=10):
    """single-key smear: drag ONE figure along (dx, dy) with a one-sided directional trail inside its own swept mask, over its own background.
    Opaque: each trail copy is the same figure, binary-masked; the original figure is drawn last on top."""
    out = src.copy(); m = (mask > 0).astype(np.float32)
    for i in range(steps, 0, -1):
        u = i / steps; M = np.float32([[1, 0, -dx * u], [0, 1, -dy * u]])
        fs = cv2.warpAffine(src, M, (src.shape[1], src.shape[0]), borderMode=cv2.BORDER_REPLICATE)
        ms = cv2.warpAffine(m, M, (src.shape[1], src.shape[0]))
        ms = (cv2.GaussianBlur(ms, (0, 0), 0.8) > 0.5).astype(np.float32)[..., None]
        out = out * (1 - ms) + fs * ms
    m3 = cv2.GaussianBlur(m, (0, 0), 0.8)[..., None]
    return out * (1 - m3) + src * m3
def gold_aura(img, mask_screen, t, a=0.9):
    """golden aura flaring around a figure (mask in screen space): pulsing outer glow + flickering flame tips; figure itself untouched."""
    m = mask_screen.astype(np.float32)
    ring = cv2.GaussianBlur(cv2.dilate(m, np.ones((25, 25), np.uint8)), (0, 0), 14) * (1 - m)
    r = np.random.default_rng(fr(twos(t)))
    flick = cv2.GaussianBlur((r.random((H // 16, W // 16)) > 0.6).astype(np.float32), (0, 0), 1.2)
    flick = cv2.resize(flick, (W, H))
    g = np.clip(ring * (0.75 + 0.5 * flick) * a, 0, 1)
    return np.clip(img + g[..., None] * np.array([1.0, 0.75, 0.25], np.float32), 0, 1)
def warp_mask(mask, M):
    return cv2.warpAffine(mask.astype(np.float32), M, (W, H), flags=cv2.INTER_NEAREST)
def popcorn(img, t, t0, origin, n=46, seed=3, spread=1.0, up=1.0):
    """popcorn kernels flying out of the bucket (opaque little sprites with gravity)."""
    if t < t0: return img
    tt = t - t0; r = np.random.default_rng(seed)
    m = np.zeros((H, W), np.float32); sh = np.zeros((H, W), np.float32)
    for i in range(n):
        vx = r.uniform(-520, 520) * spread; vy = -r.uniform(500, 1150) * up; s = r.uniform(9, 17)
        x = origin[0] + vx * tt; y = origin[1] + vy * tt + 1300 * tt * tt
        if y > H + 40: continue
        for j in range(3):
            ang = r.uniform(0, 6.28); cx, cy = int(x + math.cos(ang) * s * 0.5), int(y + math.sin(ang) * s * 0.5)
            cv2.circle(m, (cx, cy), int(s * 0.62), 1.0, -1, cv2.LINE_AA); cv2.circle(sh, (cx + 2, cy + 3), int(s * 0.62), 1.0, -1, cv2.LINE_AA)
    img = over(img, np.array([0.55, 0.42, 0.25], np.float32), sh * (1 - m))
    return over(img, np.array([1.0, 0.95, 0.78], np.float32), m)
def spray(img, t, t0, origin, ang0, n=70, seed=9):
    """sweat spray flying off an impact toward ang0 (degrees, 0 = screen right), opaque streaks on twos."""
    u = twos(t) - t0
    if u < 0 or u > 0.7: return img
    r = np.random.default_rng(seed); m = np.zeros((H, W), np.float32)
    for i in range(n):
        a = math.radians(ang0 + r.normal(0, 22)); sp = r.uniform(900, 2400)
        dist = sp * (1 - math.exp(-u * 3)) / 3
        x = origin[0] + math.cos(a) * dist; y = origin[1] + math.sin(a) * dist + 400 * u * u
        L_ = r.uniform(6, 22); cv2.line(m, (int(x), int(y)), (int(x - math.cos(a) * L_), int(y - math.sin(a) * L_)), 1.0, int(r.uniform(2, 6)), cv2.LINE_AA)
    return over(img, np.array([0.88, 0.96, 1.0], np.float32), m * (1 - clamp01((u - 0.45) / 0.25)))
def music_notes(img, t, x, y, n=5, seed=4):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); r = np.random.default_rng(seed)
    for i in range(n):
        ph = (t * 0.6 + i / n) % 1.0
        xx = x + r.uniform(-260, 260) + 40 * math.sin(ph * 6.28 + i); yy = y - ph * 260
        sz = r.uniform(0.8, 1.2); a = int(255 * min(1, 3 * (1 - ph))); col = (255, 225, 150, a); ol = (80, 40, 10, a)
        heads = [(xx, yy)] if i % 2 else [(xx, yy), (xx + 46 * sz, yy - 12 * sz)]          # drawn notes (the fonts have no music glyphs)
        for ow, c in ((4, ol), (0, col)):
            for hx, hy in heads:
                d.ellipse([hx - 15 * sz - ow, hy - 11 * sz - ow, hx + 15 * sz + ow, hy + 11 * sz + ow], fill=c)
                d.line([(hx + 13 * sz, hy), (hx + 13 * sz, hy - 62 * sz)], fill=c, width=int(6 * sz) + 2 * ow)
            if len(heads) == 2: d.line([(xx + 13 * sz, yy - 62 * sz), (xx + 59 * sz, yy - 74 * sz)], fill=c, width=int(12 * sz) + 2 * ow)
            else: d.line([(xx + 13 * sz, yy - 62 * sz), (xx + 34 * sz, yy - 38 * sz)], fill=c, width=int(7 * sz) + 2 * ow)
    return comp(img, np.array(lay).astype(np.float32) / 255, 1.0)
def tears(img, t, pts, s=1.0):
    m = np.zeros((H, W), np.float32)
    for (x, y) in pts:
        for k in range(4):
            ph = (twos(t) * 2.2 + k / 4) % 1.0
            cv2.circle(m, (int(x + (k - 1.5) * 6 * s), int(y + ph * 150 * s)), int(9 * s), 1.0, -1, cv2.LINE_AA)
    return over(img, np.array([0.55, 0.8, 1.0], np.float32), m)

# ---- the Lantern view: the laptop's camera feed, darkened and tinted, people as gold wireframes, a ghost of the predicted move
def edges_of(img, mask, lo=40, hi=110):
    g = (cv2.cvtColor(np.clip(img, 0, 1), cv2.COLOR_RGB2GRAY) * 255).astype(np.uint8)
    e = cv2.Canny(cv2.GaussianBlur(g, (0, 0), 1.4), lo, hi)
    if mask is not None: e = e * (cv2.dilate(mask, np.ones((5, 5), np.uint8)) > 0)
    return cv2.dilate(e, np.ones((2, 2), np.uint8)).astype(np.float32) / 255
_EC = {}
def lantern_base(key, mask_key, cx, cy, zoom, t):
    img, M = view(IM[key], cx, cy, zoom)
    if key not in _EC: _EC[key] = edges_of(IM[key], FG.get(mask_key))
    e = warp_mask(_EC[key], M)
    feed = (cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)[..., None] * np.array([0.25, 0.36, 0.48], np.float32)) + 0.02
    fm = FG.get(mask_key)
    if fm is not None: feed = over(feed, np.array([0.55, 0.42, 0.18], np.float32), warp_mask(fm, M) * 0.28)
    feed = over(feed, GOLDC, cv2.GaussianBlur(e, (0, 0), 3) * 0.6)
    feed = over(feed, np.array([1.0, 0.92, 0.6], np.float32), e)
    # scan line sweep
    y = int((t * 0.9 % 1.0) * H); m = np.zeros((H, W), np.float32); m[max(0, y - 3):y + 3] = 1
    feed = over(feed, GOLDC, cv2.GaussianBlur(m, (0, 0), 6) * 0.5)
    return feed, M
def lantern_frame(img):
    m = np.zeros((H, W), np.float32); cv2.rectangle(m, (34, 34), (W - 34, H - 34), 1.0, 4)
    for (x, y, dx, dy) in ((34, 34, 1, 1), (W - 34, 34, -1, 1), (34, H - 34, 1, -1), (W - 34, H - 34, -1, -1)):
        cv2.line(m, (x, y), (x + 90 * dx, y), 1.0, 10); cv2.line(m, (x, y), (x, y + 90 * dy), 1.0, 10)
    img = over(img, GOLDC, m)
    return comp(img, LANT_TAG, 1.0)
# ghost = Biao's own line art from the right-straight key (philly_roll), cut out above the floor, placed ahead of him in the feed
def mk_ghost():
    src = IM['philly_roll']; fm = FG.get('philly_roll')
    if fm is None: return None
    m = fm.copy(); m[:, :820] = 0                          # Biao only (frame right in that key)
    e = edges_of(src, m, 30, 90)
    ys, xs = np.nonzero(m)
    if len(xs) == 0: return None
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    return e[y0:y1, x0:x1], m[y0:y1, x0:x1].astype(np.float32)
GHOST = mk_ghost()
def draw_ghost(img, cx_bottom, y_top, height, a=1.0, flip=False, col=GOLDC):
    if GHOST is None: return img
    e, m = GHOST; s = height / e.shape[0]
    e = cv2.resize(e, None, fx=s, fy=s); m = cv2.resize(m, None, fx=s, fy=s)
    if flip: e = e[:, ::-1]; m = m[:, ::-1]
    h, w = e.shape; x0 = int(cx_bottom - w / 2); y0 = int(y_top)
    E2 = np.zeros((H, W), np.float32); M2 = np.zeros((H, W), np.float32)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xb <= xa or yb <= ya: return img
    E2[ya:yb, xa:xb] = e[ya - y0:yb - y0, xa - x0:xb - x0]; M2[ya:yb, xa:xb] = m[ya - y0:yb - y0, xa - x0:xb - x0]
    img = over(img, col, M2 * 0.16 * a)
    img = over(img, col, cv2.GaussianBlur(E2, (0, 0), 4) * 0.7 * a)
    return over(img, np.array([1.0, 0.95, 0.7], np.float32), E2 * a)

# ------------------------------------------------------------------ shots
def S_bell(t, t0):
    u = U('bell', t)
    img, M = view(IM['cage_bell'], 768, lerp(560, 520, u), lerp(1.0, 1.12, u))
    if t - t0 < 0.4:
        m, c = focus_lines(t, 70, (0.7, 0.6), (1, 1, 1), 0.45 * (1 - (t - t0) / 0.4), seed=2); img = over(img, c, m)
    return img
def S_leigo(t, t0):
    u = U('leigo', t)
    return view(talk('lei_pop', '060', t), 820, lerp(330, 300, u), lerp(1.3, 1.42, u), sh=shake(t, L['060'], 8, 0.3))[0]
# --- calf kicks: same camera on all three keys; snaps on the cuts
KCAM = (768, 512, 1.0)            # full key: Logan's head sits near the top edge of these keys
def S_kch(t, t0, k='kick_chamber'):
    return view(IM[k], *KCAM)[0]
def S_kimp(t, t0, big=True):
    src = IM['kick_impact']
    if False:      # (smear disabled: the stepped copies read as a stack of shins; hard cut + impact frame instead)
        m = FG['kick_impact'].copy(); m[:, :430] = 0; m[:, 790:] = 0; m[:470] = 0     # Biao's kicking leg (now from frame left, onto the OUTSIDE of Logan's lead calf)
        src = smear(src, m, -150, -40)
    img, M = view(src, KCAM[0], KCAM[1], KCAM[2] + (0.06 if big else 0), sh=shake(t, t0, 26 if big else 16, 0.3, 4))
    m, c = focus_lines(t, 90, (0.45, 0.4), (1, 1, 1), 0.7, seed=5, cx=pt(M, 795, 760)[0], cy=pt(M, 795, 760)[1]); img = over(img, c, m)
    return impact(img, t, t0 + 1 / FPS, 1 if not big else 2)
def S_xray(t, t0):
    tt = t - t0
    img, M = view(IM['kick_impact'], 800, 760, 2.6)      # the contact: Biao's shin on the OUTSIDE of Logan's left calf
    g = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    x = (1 - g)[..., None] * np.array([0.3, 0.55, 0.85], np.float32) * 0.85 + 0.02
    # stylised bones (tibia + fibula) of the calf, and the red hit flash pulsing on the calf
    m = np.zeros((H, W), np.float32)
    cv2.line(m, (790, 180), (850, 1040), 1.0, 46, cv2.LINE_AA); cv2.line(m, (712, 200), (765, 1040), 1.0, 22, cv2.LINE_AA)   # tibia (inner) + fibula (outer side)
    x = over(x, np.array([0.92, 0.96, 1.0], np.float32), cv2.GaussianBlur(m, (0, 0), 5) * 0.75)
    p = 0.55 + 0.45 * math.sin(tt * 26)
    hm = np.zeros((H, W), np.float32); cv2.circle(hm, (720, 520), 230, 1.0, -1); hm = cv2.GaussianBlur(hm, (0, 0), 70)
    x = over(x, np.array([1.0, 0.12, 0.1], np.float32), hm * p * 0.85)
    m2, c = focus_lines(t, 60, (0.5, 0.45), (1, 0.4, 0.35), 0.4, seed=11, cx=720, cy=520)
    return over(x, c, m2)
def S_kbuck(t, t0):
    img, M = view(IM['kick_buckle'], KCAM[0], KCAM[1] + 20, KCAM[2] + 0.04, sh=shake(t, t0, 10, 0.25, 6))
    return emph_marks(img, *pt(M, 1040, 300), 70, t, 1.0, col=(1, 1, 1)) if t - t0 > 0.15 else img
def S_chibi(t, t0):
    src = IM['chibi_leg']; b = 8 * math.sin(twos(t) * 2 * math.pi * 2.4)
    img = np.ones((H, W, 3), np.float32) * np.array([0.98, 0.74, 0.8], np.float32)
    s = H / src.shape[0]; ch = cv2.resize(src, None, fx=s, fy=s)
    x0 = (W - ch.shape[1]) // 2; img[:, x0:x0 + ch.shape[1]] = ch
    M = np.float32([[1, 0, 0], [0, 1, b]]); img = cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_REPLICATE)   # whole-frame bob (camera)
    return tears(img, t, [(x0 + 395 * s, 230 * s + b), (x0 + 455 * s, 225 * s + b)], 1.1)
def S_limp(t, t0, tight=False):
    u = U(shot_at(t)[0], t); bob = 10 * abs(math.sin(twos(t) * math.pi * 1.6))
    if not tight: img, M = view(IM['logan_limp'], lerp(740, 770, u), 505 + bob, 1.02)
    else: img, M = view(IM['logan_limp'], lerp(722, 728, u), 200 + bob * 0.6, lerp(2.5, 2.65, u))
    if tight: img = vein(img, *pt(M, 750, 105), 50, 1.0)
    return img
def S_siyu(t, t0, lid, tight=False, yell=False):
    u = U(shot_at(t)[0], t)
    if yell:
        img, M = view(talk('siyu_yell', lid, t), lerp(820, 810, u), lerp(400, 380, u), lerp(1.45, 1.55, u), sh=shake(t, t0, 7, 0.35))
        return img
    if not tight: img, M = view(talk('siyu_lantern', lid, t), lerp(700, 720, u), 520, lerp(1.05, 1.1, u))
    else: img, M = view(talk('siyu_lantern', lid, t), lerp(860, 865, u), lerp(360, 350, u), lerp(2.0, 2.1, u), sh=shake(t, t0, 5, 0.25))
    return img
def S_scan(t, t0):
    tt = t - t0
    img, M = lantern_base('biao_cage', 'biao_cage', 760, 520, 1.0, t)
    # the ghost of the right straight plays out ahead of him, on twos, sliding forward
    k = clamp01((twos(t) - t0) / 0.55)
    bx, by = pt(M, 1060, 120); h = (pt(M, 0, 1000)[1] - pt(M, 0, 120)[1]) * 1.02
    img = draw_ghost(img, lerp(bx + 200, bx - 260, ease_out(k)), by, h, a=0.9, flip=True)
    img = lantern_frame(img)
    return pop_in(img, HUD_RIGHT, t, t0 + 0.2, 1450, 700)
def S_scan2(t, t0):
    img, M = lantern_base('biao_cage', 'biao_cage', 800, 480, 1.08, t)
    # target reticle on the legs
    m = np.zeros((H, W), np.float32); cx, cy = map(int, pt(M, 1090, 820))
    r = int(150 + 12 * math.sin(t * 12)); cv2.circle(m, (cx, cy), r, 1.0, 5, cv2.LINE_AA)
    cv2.line(m, (cx - r - 40, cy), (cx - r + 30, cy), 1.0, 5); cv2.line(m, (cx + r - 30, cy), (cx + r + 40, cy), 1.0, 5)
    img = over(img, GOLDC, m)
    img = lantern_frame(img)
    return pop_in(img, HUD_LEGS, t, t0 + 0.12, 1420, 700)
def S_shell(t, t0):
    u = U('shell', t)
    img, M = view(IM['logan_shell'], lerp(700, 690, u), lerp(430, 420, u), lerp(1.25, 1.32, u), sh=shake(t, t0, 12, 0.2))
    if t - t0 < 0.35:
        m, c = focus_lines(t, 100, (0.5, 0.45), (1, 1, 1), 0.7, seed=8); img = over(img, c, m)
    img = sparkles(img, t, 5, 41, (350, 150, 1150, 700), 10, 26, (1, 0.88, 0.5))
    return pop_in(img, CARD_SHELL, t, t0 + 0.25, 1400, 840)
PCAM = (768, 512, 1.0)
def S_roll(t, t0):
    src = IM['philly_roll']
    if False:        # (smear disabled: its 10 stepped copies read as a stack of arms)
        m = FG['philly_roll'].copy(); m[:, :560] = 0; m[:, 1000:] = 0; m[400:] = 0
        src = smear(src, m, -170, 0)
    img, M = view(src, *PCAM)
    m, c = focus_lines(t, 70, (0.5, 0.45), (1, 1, 1), 0.45, seed=12, cx=pt(M, 560, 170)[0], cy=pt(M, 560, 170)[1])
    return over(img, c, m)
def S_pivot(t, t0): return view(IM['hook_pivot'], PCAM[0], PCAM[1], PCAM[2] + 0.03)[0]
def S_hook(t, t0):
    img, M = view(IM['hook_impact'], PCAM[0] + 50, 470, 1.1, sh=shake(t, t0, 30, 0.35, 9))
    m, c = focus_lines(t, 110, (0.42, 0.38), (1, 1, 1), 0.75, seed=13, cx=pt(M, 1200, 220)[0], cy=pt(M, 1200, 220)[1]); img = over(img, c, m)
    img = spray(img, t, t0, pt(M, 1230, 230), 0, 70, 17)
    return impact(img, t, t0, 2)
LEI_BUCKET = (940, 585)          # bucket mouth in lei_yes key coords (checked on the key; lei_pop bucket is at 850,600)
def S_lei(t, t0, key, lid, z=(1.2, 1.3), cy=(420, 400), cx=820, burst=None, shake_amp=0):
    u = U(shot_at(t)[0], t)
    img, M = view(talk(key, lid, t), cx, lerp(*cy, u), lerp(*z, u), sh=shake(t, t0, shake_amp, 0.35) if shake_amp else (0, 0))
    if burst is not None:
        img = popcorn(img, t, t0 + burst[0], pt(M, *burst[1]), n=burst[2], seed=int(t0 * 10), spread=burst[3], up=burst[4])
    return img
def blood(img, t, t0, origin, n=6, seed=71):
    """v4: a few stylised blood droplets flying off the jab's impact point.  Rigid opaque teardrops (dark outline + red body + small highlight) on
    short ballistic arcs, on twos, each alive 8-12 frames and shrinking (still opaque) over its last 3 frames; all gone before the shot's cut."""
    u = twos(t) - t0
    if u < 0: return img
    r = np.random.default_rng(seed); mo = np.zeros((H, W), np.float32); mb = np.zeros((H, W), np.float32); mh = np.zeros((H, W), np.float32)
    for i in range(n):     # fan up and up-right: over the dark background, never across his face
        a = math.radians(-102 + 64 * (i + r.uniform(0.15, 0.85)) / n); sp = r.uniform(620, 1150); s = r.uniform(8, 14); life = r.integers(4, 7) * 2 / FPS
        if u >= life: continue
        s *= min(1.0, (life - u) * FPS / 6 + 0.34)
        vx, vy = math.cos(a) * sp, math.sin(a) * sp
        x = origin[0] + math.cos(a) * 34 + vx * u; y = origin[1] + math.sin(a) * 34 + vy * u + 900 * u * u
        dx, dy = vx, vy + 1800 * u; d = math.hypot(dx, dy) or 1; dx, dy = dx / d, dy / d; nx, ny = -dy, dx
        for m, k in ((mo, 1.0), (mb, 0.68)):
            rr = s * k
            cv2.circle(m, (int(round(x)), int(round(y))), max(1, int(round(rr))), 1.0, -1, cv2.LINE_AA)
            tail = np.array([[x + nx * rr * 0.9, y + ny * rr * 0.9], [x - nx * rr * 0.9, y - ny * rr * 0.9], [x - dx * rr * 2.6, y - dy * rr * 2.6]], np.int32)
            cv2.fillConvexPoly(m, tail, 1.0, cv2.LINE_AA)
        cv2.circle(mh, (int(round(x + dx * s * 0.15 - nx * s * 0.22)), int(round(y + dy * s * 0.15 - ny * s * 0.22))), max(1, int(round(s * 0.2))), 1.0, -1, cv2.LINE_AA)
    img = over(img, np.array([0.30, 0.0, 0.03], np.float32), mo)
    img = over(img, np.array([0.86, 0.07, 0.10], np.float32), mb)
    return over(img, np.array([1.0, 0.62, 0.60], np.float32), mh * mb)
def S_ltalk(t, t0):
    u = U('ltalk', t)
    return view(IM['logan_talk'], 760, lerp(420, 410, u), lerp(1.12, 1.16, u))[0]
def S_jab(t, t0):
    img, M = view(IM['jab_impact'], 760, 400, 1.2, sh=shake(t, t0, 34, 0.4, 3))
    m, c = focus_lines(t, 120, (0.38, 0.34), (1, 1, 1), 0.8, seed=14, cx=pt(M, 900, 300)[0], cy=pt(M, 900, 300)[1]); img = over(img, c, m)
    img = spray(img, t, t0, pt(M, 820, 300), 180, 60, 23)
    if t - t0 > 0.2: img = star_ring(img, t, *pt(M, 830, 180))
    img = impact(img, t, t0, 2)
    return blood(img, t, t0, pt(M, 512, 196))      # v4 row 71: drawn after the inverted impact frame so the drops stay red on it
def star_ring(img, t, x, y, n=5, r=95):
    m = np.zeros((H, W), np.float32)
    for i in range(n):
        a = twos(t) * 5 + i * 2 * math.pi / n
        star(m, x + math.cos(a) * r, y + math.sin(a) * r * 0.35, 30, a)
    return over(img, np.array([1.0, 0.9, 0.35], np.float32), m)
def S_lconf(t, t0):
    u = U('lconf', t)
    img, M = view(talk('logan_confused', '073', t), lerp(760, 770, u), lerp(360, 350, u), lerp(1.45, 1.55, u))
    if t > L['073'] + wt('073', '退') - 0.05: img = qmark(img, *pt(M, 1010, 160), 90)
    return img
def S_dance(t, t0):
    k = 'dance1' if int((t - t0) / 0.5) % 2 == 0 else 'dance2'     # hold-snap: one shuffle step every half second
    sway = 14 * math.sin((t - t0) * math.pi)
    img, M = view(IM[k], 768 + sway, 512, 1.0, rot=0.0)
    img = music_notes(img, t, *pt(M, 780, 160))
    m = np.zeros((H, W), np.float32)
    return img
def S_dclose(t, t0):
    u = U('dclose', t)
    return view(talk('dance_close', '076', t), lerp(606, 596, u), lerp(420, 410, u), lerp(1.4, 1.5, u), sh=shake(t, L['076'] + wt('076', 'ENGLISH'), 8, 0.3))[0]
def S_siyu5(t, t0, tight=False):
    img = S_siyu(t, t0, '077', tight=tight)
    return pop_in(img, CARD_TUI, t, L['077'] + 0.25, 490, 190)
DCAM = (768, 512, 1.0)
def S_shoot(t, t0):
    # drawing 1 of 2: Logan in the double-leg position IN FRONT of Biao (head at his hip, arms behind both knees); gold aura builds
    src = IM['double_leg']; tt = t - t0
    img, M = view(src, DCAM[0] - 20, 500, lerp(1.08, 1.13, clamp01(tt / 0.8)), sh=shake(t, t0, 18, 0.3))
    if 'double_leg' in FG and tt > 0.2:
        fm = FG['double_leg'].copy(); fm[:, :470] = 0
        img = gold_aura(img, warp_mask(fm, M), t, clamp01((tt - 0.2) / 0.3))
    m, c = speed_lines_h(t, 50, 0.55, 7)
    return over(img, c, m)
def S_slam(t, t0):
    # the takedown happens off the drawings: one impact frame + speed lines + dust over the blurred landing key, then drawing 2 (on the ground)
    tt = t - t0
    base = cv2.GaussianBlur(IM['logan_top'], (0, 0), 22) * 0.6
    img, M = view(base, 768, 560, 1.05, sh=shake(t, t0, 50, 0.4, 5))
    m, c = focus_lines(t, 130, (0.3, 0.26), (1, 1, 1), 0.9, seed=33); img = over(img, c, m)
    m, c = speed_lines_h(t, 70, 0.7, 9); img = over(img, c, m)
    return impact(img, t, t0, 2)
def S_lift(t, t0):
    img, M = view(IM['lift'], DCAM[0], DCAM[1] - 40, DCAM[2] + 0.05, sh=shake(t, t0, 10, 0.3))
    if 'lift' in FG: img = gold_aura(img, warp_mask(FG['lift'], M), t)
    return img
def S_farm(t, t0):
    img, M = view(IM['farm'], 768, 512, 1.0 + 0.05 * (t - t0) / 0.17)
    return flash(img, 0.25 * (1 - (t - t0) / 0.17), (1, 0.85, 0.4))
def S_top(t, t0, tight=False):
    u = U(shot_at(t)[0], t)
    if not tight: img, M = view(talk('logan_top', '079', t), 768, 512, lerp(1.0, 1.04, u), sh=shake(t, t0, 34, 0.45, 2))
    else: img, M = view(talk('logan_top', '079', t), lerp(700, 690, u), lerp(260, 250, u), lerp(1.85, 1.95, u))
    if not tight:     # (no impact frame here: the slam shot just before already flashes; two in a row read as strobing)
        img = sparkles(img, t, 10, 51, (300, 60, 1500, 700), 12, 30, (1, 0.88, 0.5))
    else:
        img = light_rays(img, *pt(M, 560, 40), t, 0.22)
    return img
def light_rays(img, cx, cy, t, a=0.25):
    m = np.zeros((H, W), np.float32)
    for i in range(14):
        th = i * 2 * math.pi / 14 + t * 0.4; w = 0.06
        p = np.array([[cx, cy], [cx + math.cos(th - w) * 2600, cy + math.sin(th - w) * 2600], [cx + math.cos(th + w) * 2600, cy + math.sin(th + w) * 2600]], np.int32)
        cv2.fillConvexPoly(m, p, 1.0, cv2.LINE_AA)
    return over(img, np.array([1.0, 0.9, 0.6], np.float32), cv2.GaussianBlur(m, (0, 0), 6) * a)
FCAM = (760, 520, 1.06)
def S_knee(t, t0):
    u = (t - t0) / 0.7
    img, M = view(IM['knee_rise'], FCAM[0], FCAM[1], lerp(FCAM[2], FCAM[2] + 0.06, u))
    return vig(img, 0.55, (0.05, 0.03, 0.0))
def S_step(t, t0):
    img, M = view(IM['fly_step'], FCAM[0], FCAM[1] - 60, FCAM[2] + 0.1, sh=shake(t, t0, 10, 0.25))
    if 'fly_step' in FG: img = gold_aura(img, warp_mask(FG['fly_step'], M), t, 0.7)
    return img
def S_freeze(t, t0):
    u = U('freeze', t)
    img, M = view(IM['fly_freeze'], 760, lerp(470, 450, u), lerp(1.04, 1.1, u))
    if 'fly_freeze' in FG: img = gold_aura(img, warp_mask(FG['fly_freeze'], M), t, 1.0)
    m, c = focus_lines(t, 120, (0.5, 0.45), (1, 0.92, 0.7), 0.6, seed=19, cx=pt(M, 760, 300)[0], cy=pt(M, 760, 300)[1]); img = over(img, c, m)
    img = sparkles(img, t, 14, 61, (100, 40, 1800, 900), 12, 34, (1, 0.88, 0.5))
    if t - t0 < 2 / FPS: img = flash(img, 0.55, (1, 0.95, 0.8))
    return pop_in(img, CARD_FLY, t, t0 + 0.35, 1400, 870)
def S_glitch(t, t0):
    img, M = lantern_base('fly_freeze', 'fly_freeze', 760, 470, 1.04, t)
    r = np.random.default_rng(fr(twos(t)))
    # the forecaster's ghosts scatter in every direction (it can't read him)
    bx, by = pt(M, 760, 40); h = (pt(M, 0, 1000)[1] - pt(M, 0, 40)[1]) * 0.75
    for i in range(6):
        img = draw_ghost(img, bx + r.uniform(-700, 700), by + r.uniform(-120, 220), h * r.uniform(0.6, 1.0), a=0.55, flip=bool(i % 2),
                         col=np.array([1.0, 0.35, 0.3], np.float32) if i % 2 else GOLDC)
    # red glitch bars (screen-space overlay bars, the picture itself is not displaced)
    m = np.zeros((H, W), np.float32)
    for i in range(7):
        y = int(r.uniform(0, H)); hh = int(r.uniform(4, 26)); m[y:y + hh] = r.uniform(0.3, 0.8)
    img = over(img, np.array([1.0, 0.15, 0.12], np.float32), m)
    img = lantern_frame(img)
    return pop_in(img, HUD_ERR, t, t0 + 0.15, 1390, 707) if int(twos(t) * 12) % 5 else img
# ---- the locked triangle. The image model can't draw interlocked grappling, so the lock itself is ONLY shown as a Lantern hologram built from
# the Blender mannequin (holo.py); everything else is simple inserts: mat tap, Biao's red face, Logan's calm face, his offered hand.
import holo as HOLO
HP, HL = HOLO.load()
HOLO_LAB = {
 'status': hud_layer([('三角绞 · 锁定', 'hira', 50, GOLD, 12), ('成功率 99%  ·  TRIANGLE LOCKED', 'song', 30, (240, 225, 190, 255), 80)], 1080, 70, 760, 132),
 'arm': hud_layer([('一只手臂在里面', 'hira', 42, (255, 120, 100, 255), 12), ('one arm trapped inside', 'song', 26, (255, 210, 200, 255), 66)],
                  90, 800, 560, 112, col=(255, 110, 90), bg=(40, 8, 6)),
 'lock': hud_layer([('脚踝锁在膝盖后', 'hira', 42, GOLD, 12), ('ankle locked behind the knee', 'song', 26, (240, 225, 190, 255), 66)],
                   1080, 250, 600, 112),
}
# drawn check mark after 锁定 (the fonts have no ✓ glyph), and name tags so the mannequins read as the two fighters
_ck = rgba_layer(lambda im, d: d.line([(1478, 112), (1500, 136), (1546, 84)], fill=(120, 230, 120, 255), width=9, joint='curve'))
HOLO_LAB['status'] = np.clip(HOLO_LAB['status'] * (1 - _ck[..., 3:4]) + _ck * _ck[..., 3:4], 0, 1)
HOLO_TAGS = rgba_layer(lambda im, d: (d.text((1000, 455), '阿彪', font=font('hira', 34), fill=(255, 190, 170, 255), stroke_width=3, stroke_fill=(30, 10, 5, 255)),
                                      d.text((1560, 980), '安守仁', font=font('hira', 34), fill=(255, 230, 150, 255), stroke_width=3, stroke_fill=(30, 20, 5, 255))))
HOLO_DX, HOLO_DY = 40, 40                 # the mannequin plate is shifted a little right/down to make room for the Lantern tag
HOLO_PTS = {'arm': ((650, 856), (787, 462)), 'lock': ((1080, 306), (600, 255))}
def S_holo(t, t0):
    tt = t - t0
    p = HOLO.holo_plate(HP, HL, tt)
    M = np.float32([[1, 0, HOLO_DX], [0, 1, HOLO_DY]]); p = cv2.warpAffine(p, M, (1536, 1024), borderMode=cv2.BORDER_REPLICATE)
    s = 1.0 + 0.04 * ease_io(clamp01(tt / 1.6))
    img = cv2.resize(p, (W, H))
    img, _ = view(img * 1.0, W / 2, H / 2, s)
    sx = W / 1536
    for k, d in (('lock', 0.45), ('arm', 0.8)):
        if tt < d: continue
        (lx, ly), (px, py) = HOLO_PTS[k]
        px, py = (px + HOLO_DX) * sx, (py + HOLO_DY) * sx
        px, py = (px - W / 2) * s + W / 2, (py - H / 2) * s + H / 2
        u = clamp01((tt - d) / 0.18); qx, qy = lx + (px - lx) * u, ly + (py - ly) * u
        m = np.zeros((H, W), np.float32); cv2.line(m, (int(lx), int(ly)), (int(qx), int(qy)), 1.0, 4, cv2.LINE_AA)
        if u >= 1: cv2.circle(m, (int(px), int(py)), 14, 1.0, 4, cv2.LINE_AA); cv2.circle(m, (int(px), int(py)), 5, 1.0, -1, cv2.LINE_AA)
        img = over(img, GOLDC if k == 'lock' else np.array([1.0, 0.45, 0.35], np.float32), m)
        img = pop_in(img, HOLO_LAB[k], t, t0 + d, lx + (300 if k == 'lock' else -280), ly)
    img = comp(img, HOLO_TAGS, clamp01(tt / 0.3))
    img = pop_in(img, HOLO_LAB['status'], t, t0 + 0.15, 1460, 136)
    return lantern_frame(img)
def S_trihero(t, t0):
    """hero hold on the locked triangle: slow push-in toward the lock (head + shin), faint focus lines, a breath of sweat glints."""
    tt = t - t0; u = ease_io(clamp01(tt / 1.7))
    img, M = view(IM['trihero'], lerp(768, 700, u), lerp(512, 480, u), lerp(1.0, 1.07, u))
    m, c = focus_lines(t, 110, (0.66, 0.56), (1, 1, 1), 0.3 * clamp01(tt / 0.3), seed=33); img = over(img, c, m)
    return img
def S_crash(t, t0):
    """crash to the mat: no bodies, just the impact: an inverted frame, a dust ring and speed lines over the blurred canvas."""
    tt = t - t0
    base = cv2.GaussianBlur(IM['tap_mat'], (0, 0), 25) * 0.55 if 'tap_mat' in IM else np.full((1024, 1536, 3), 0.25, np.float32)
    img, M = view(base, 768, 512, 1.0, sh=shake(t, t0, 50, 0.4, 5))
    m, c = focus_lines(t, 130, (0.3, 0.26), (1, 1, 1), 0.85, seed=21); img = over(img, c, m)
    r = 120 + 900 * ease_out(clamp01(tt / 0.4)); dm = np.zeros((H, W), np.float32)
    rng = np.random.default_rng(5)
    for i in range(70):
        a = rng.uniform(0, 2 * math.pi); rr = r * rng.uniform(0.55, 1.0)
        cv2.circle(dm, (int(W / 2 + math.cos(a) * rr), int(H * 0.62 + math.sin(a) * rr * 0.45)), int(rng.uniform(14, 46)), 1.0, -1, cv2.LINE_AA)
    img = over(img, np.array([0.82, 0.74, 0.62], np.float32), cv2.GaussianBlur(dm, (0, 0), 12) * 0.55 * (1 - clamp01(tt / 0.42) * 0.6))
    return impact(img, t, t0, 2)
def S_tapc(t, t0, frantic=False):
    # ONE held drawing (no edited 'up' frame, nothing warps the background): each slap = a tiny whole-frame jolt + impact marks;
    # between slaps, code-drawn white motion arcs above the hand
    per = 2 if frantic else 4; f = int(round((t - t0) * FPS)); ph = f % per
    jolt = 7 if ph == 0 else (3 if ph == 1 else 0)
    img, M = view(IM['tap_mat'], 768, 512 - jolt, lerp(1.0, 1.06, U(shot_at(t)[0], t)))
    if ph == 0: return emph_marks(img, *pt(M, *TAP_PT), 140, t, 1.0, col=(1, 1, 1))
    m = np.zeros((H, W), np.float32); x, y = pt(M, *TAP_PT)
    for i, (rx, ry, a0, a1) in enumerate(((330, 150, 165, 200), (380, 185, 168, 197), (330, 150, 340, 375), (380, 185, 343, 372))):   # vibration arcs either side of the hand, clear of it
        cv2.ellipse(m, (int(x), int(y - 30)), (rx, ry), 0, a0, a1, 1.0, 6 - (i % 2) * 2, cv2.LINE_AA)
    return over(img, np.array([1.0, 1.0, 1.0], np.float32), cv2.GaussianBlur(m, (0, 0), 1.2) * 0.85)
TAP_PT = (760, 640)
def S_becu(t, t0, lid, z=(1.0, 1.06)):
    u = U(shot_at(t)[0], t)
    img, M = view(talk('biao_ecu', lid, t), 768, lerp(520, 540, u), lerp(*z, u), sh=shake(t, t0, 6, 2.0))
    redden = clamp01((t - shot_start('becu2')) / 4.0) * 0.18                      # face going purple
    img = img * (1 - redden * np.array([0.0, 0.35, 0.05], np.float32))
    return vein(img, *pt(M, 640, 330), 70, 1.0)
def S_shake(t, t0, tight=False):
    # Logan, calm, flat on his back (head-and-shoulders insert); shake2 = the same camera, his gloved hand offered for a handshake
    u = U(shot_at(t)[0], t); k = 'logan_hand' if tight else 'logan_calm'
    img, M = view(talk(k, '085', t), 768, lerp(512, 505, u), lerp(1.0, 1.05, u))
    if tight: img = sparkles(img, t, 6, 71, (900, 500, 1500, 1000), 10, 24, (1, 1, 1))
    return img
def S_release(t, t0):
    u = U('release', t)
    img, M = view(IM['release'], 768, lerp(520, 500, u), lerp(1.02, 1.08, u))
    return pop_in(img, CARD_REN, t, t0 + 0.4, 490, 190)
def S_hug(t, t0, tight=False):
    u = U(shot_at(t)[0], t)
    if not tight: img, M = view(talk('bro_hug', '089', t), 768, lerp(480, 470, u), lerp(1.02, 1.06, u))
    else: img, M = view(talk('bro_hug', '089', t), lerp(760, 770, u), lerp(380, 370, u), lerp(1.4, 1.48, u))
    return sweat_drop(img, *pt(M, 1010, 250), 40) if tight else img

FN = {'bell': S_bell, 'leigo': S_leigo,
      'kch': S_kch, 'kimp': S_kimp, 'xray': S_xray, 'kch2': S_kch, 'kimp2': lambda t, t0: S_kimp(t, t0, False), 'kch3': S_kch,
      'kimp3': lambda t, t0: S_kimp(t, t0, False), 'kbuck': S_kbuck, 'chibi': S_chibi,
      'limp': S_limp, 'limp2': lambda t, t0: S_limp(t, t0, True),
      'siyu1': lambda t, t0: S_siyu(t, t0, '064'), 'siyu2': lambda t, t0: S_siyu(t, t0, '064', tight=True), 'scan': S_scan,
      'shell': S_shell, 'roll': S_roll, 'pivot': S_pivot, 'hook': S_hook,
      'leiyes': lambda t, t0: S_lei(t, t0, 'lei_yes', '067', z=(1.15, 1.22), burst=(0.0, LEI_BUCKET, 50, 1.0, 1.0), shake_amp=10),
      'leipop': lambda t, t0: S_lei(t, t0, 'lei_pop', '067', z=(1.4, 1.5), cy=(330, 320)),
      'siyu3': lambda t, t0: S_siyu(t, t0, '070'), 'ltalk': S_ltalk, 'jab': S_jab,
      'scan2': S_scan2, 'siyu4': lambda t, t0: S_siyu(t, t0, '072', tight=True), 'lconf': S_lconf, 'dance': S_dance,
      'leidance': lambda t, t0: S_lei(t, t0, 'lei_dance', '074', z=(1.25, 1.32), cy=(380, 370)), 'danceb': S_dance,
      'yell': lambda t, t0: S_siyu(t, t0, '075', yell=True), 'dclose': S_dclose, 'siyu5': S_siyu5, 'siyu5b': lambda t, t0: S_siyu5(t, t0, True),
      'shoot': S_shoot, 'farm': S_farm, 'slam': S_slam, 'top': S_top, 'top2': lambda t, t0: S_top(t, t0, True),
      'leiknee': lambda t, t0: S_lei(t, t0, 'lei_pop', '080', z=(1.3, 1.42), cy=(360, 330), shake_amp=6),
      'knee': S_knee, 'step': S_step, 'freeze': S_freeze, 'glitch': S_glitch,
      'leifly': lambda t, t0: S_lei(t, t0, 'lei_yes', '082', z=(1.1, 1.2), burst=(0.15, LEI_BUCKET, 90, 1.6, 1.3), shake_amp=14),
      'crash': S_crash, 'trihero': S_trihero, 'holo': S_holo, 'tapc2': S_tapc, 'tapc3': lambda t, t0: S_tapc(t, t0, True), 'shake': S_shake, 'shake2': lambda t, t0: S_shake(t, t0, True),
      'becu2': lambda t, t0: S_becu(t, t0, '086', z=(1.1, 1.16)), 'tapc': S_tapc, 'becu3': lambda t, t0: S_becu(t, t0, '086', z=(1.3, 1.36)),
      'siyu6': lambda t, t0: S_siyu(t, t0, '087', yell=True), 'release': S_release, 'hug': S_hug, 'hug2': lambda t, t0: S_hug(t, t0, True)}
# REC = Siyu's camera: off for the Lantern screen, the x-ray, the chibi cutaway and the cornfield flash
NO_REC = {'scan', 'scan2', 'glitch', 'xray', 'chibi', 'farm', 'holo'}

def frame(t):
    name, t0 = shot_at(t)
    img = FN[name](t, t0)
    if name not in NO_REC: img = rec(img, t)
    fade = min(1.0, (T_END - t) / 0.5)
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
