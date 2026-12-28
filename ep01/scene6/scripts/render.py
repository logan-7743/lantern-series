# Ep01 scene 6 renderer (beats 90-99d: the aftermath, the pharmacy tag, the van + Rex Calloway cliffhanger, title, learner end card).
# Held key drawings + camera moves, mouth flaps on twos from aligned masked-edit patches (crisp 1.5 px feather), code-drawn FX / cards / HUD /
# screens.  Rules from qc-lessons.md: no warps of drawings, props that move are rigid binary cutouts, gestures are separate keys, smears opaque,
# small punctuation drawn as shapes.  usage: render.py OUT_clean.mp4 [--preview t1,t2,...]
import sys, os, math, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from fx import *     # noqa
from lib3 import *   # noqa
from lib3 import _cup, _bin_alpha   # scene 3 helpers (underscore names need an explicit import)

def rd(p): return np.array(Image.open(p).convert('RGB')).astype(np.float32) / 255
def patch_on(img, k, d=None):
    d = d or G
    p = np.array(Image.open(d + f'layers/{k}.png')).astype(np.float32) / 255
    x, y = map(int, open(d + f'layers/{k}.txt').read().split())
    out = img.copy(); reg = out[y:y + p.shape[0], x:x + p.shape[1]]; a = p[..., 3:4]
    out[y:y + p.shape[0], x:x + p.shape[1]] = reg * (1 - a) + p[..., :3] * a
    return out

KEYS = ['lei_laugh', 'backslap', 'lei_hand', 'handshake', 'lei_blush', 'siyu_cage', 'logan_limp', 'siyu_phone', 'siyu_smile',
        'pharm_wide', 'ayi_cu', 'logan_ice', 'rex_screens', 'rex_face', 'apt_desk', 'apt_door', 'mat_insert']
IM = {}
for k in KEYS:
    IM[k] = rd(G + k + '.png') if os.path.exists(G + k + '.png') else np.full((1024, 1536, 3), 0.3, np.float32)
for k, p in (('v_ext', G3), ('v_int', G3), ('v_file', G3)): IM[k] = rd(p + k + '.png')
# continuity: the handshake key drew the bruise around his visible RIGHT eye (profile); an eye-only patch cleans it (the black eye is his LEFT)
if os.path.exists(G + 'layers/shake_eye.png'): IM['handshake'] = patch_on(IM['handshake'], 'shake_eye')
FLY = rd(E + 'scene5/gen/fly_freeze.png'); TRI = rd(E + 'scene5/gen/tri_locked.png'); SLAN = rd(E + 'scene5/gen/siyu_lantern.png')
MAT_SRC = rd(E + 'scene5/gen/logan_limp.png')           # the cage canvas, for the mat-level cup insert
OPEN = {'lei_hand': 'leihand_open', 'siyu_cage': 'scage_open', 'siyu_phone': 'sphone_open', 'siyu_smile': 'ssmile_open',
        'logan_limp': 'limp_open', 'ayi_cu': 'ayi_open', 'lei_laugh': 'laughc_open', 'handshake': 'shake_open', 'pharm_wide': 'pharm_open',
        'logan_ice': 'ice_open', 'rex_face': 'rex_open'}
for k, pk in OPEN.items():
    IM[k + '_o'] = patch_on(IM[k], pk) if os.path.exists(G + f'layers/{pk}.png') else IM[k]
def talk(key, lid, t): return IM[key + '_o'] if flap(lid, t) else IM[key]
def U(name, t): return ease_io((t - shot_start(name)) / max(0.05, shot_end(name) - shot_start(name)))
def card_in(img, card, t, t0, xy, a=1.0):
    if t < t0: return img
    k = back_out(clamp01((t - t0) / 0.22))
    return comp(img, card, min(1, k * 1.5) * a, scale=0.9 + 0.1 * k, cx=xy[0], cy=xy[1])

# ------------------------------------------------------------------ baked additions
def _van_text(img):
    lay = Image.new('L', (1536, 1024), 0); d = ImageDraw.Draw(lay)
    d.text((866, 486), '专业疏通下水道', font=font('heavy', 60), fill=255, anchor='mm')
    d.text((866, 566), '24小时上门    不通不收费', font=font('hei', 30), fill=255, anchor='mm')
    m = cv2.GaussianBlur(np.array(lay).astype(np.float32) / 255, (0, 0), 0.7)[..., None]
    lum = cv2.GaussianBlur(img.mean(2), (0, 0), 8)[..., None] / 0.82
    ink = np.array([0.12, 0.32, 0.7], np.float32) * np.clip(lum, 0.5, 1.1)
    return img * (1 - m) + ink * m
IM['v_ext'] = _van_text(IM['v_ext'])
LOGAN_PHOTO = rd(E + 'scene1/gen/logan_cash.png')[120:560, 640:1060]
def _file_base(img):
    x0, y0, x1, y1 = 470, 279, 648, 468
    out = img.copy(); out[y0:y1, x0:x1] = cv2.resize(LOGAN_PHOTO, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA) * 0.85 + 0.05
    return out
IM['v_file'] = _file_base(IM['v_file'])
def _seal(img):
    lay = Image.new('L', (1536, 1024), 0); d = ImageDraw.Draw(lay)
    d.text((566, 498), 'GFC', font=font('heavy', 30), fill=255, anchor='mm')
    d.ellipse([530, 462, 602, 534], outline=255, width=3)
    m = cv2.GaussianBlur(np.array(lay).astype(np.float32) / 255, (0, 0), 0.6)[..., None]
    return img * (1 - m) + np.array([0.78, 0.62, 0.26], np.float32) * m
if os.path.exists(G + 'mat_insert.png'): IM['mat_insert'] = _seal(IM['mat_insert'])
def viral_frame(w, h, t, which='fly', freeze=False):
    """the viral clip as a phone / monitor sees it: framed on the flying triangle (or the hologram shot), a slow push, cool video grade."""
    if which == 'fly': src, cx, cy, z0 = FLY, 560, 300, 1.6
    elif which == 'tri': src, cx, cy, z0 = TRI, 900, 300, 1.5
    else: src, cx, cy, z0 = SLAN, 720, 420, 1.15
    z = z0 if freeze else z0 * (1 + 0.04 * math.sin(t * 0.9))
    sw = 1536 / z; sh_ = sw * h / w
    x0, y0 = int(max(0, min(1536 - sw, cx - sw / 2))), int(max(0, min(1024 - sh_, cy - sh_ / 2)))
    c = cv2.resize(src[y0:y0 + int(sh_), x0:x0 + int(sw)], (w, h), interpolation=cv2.INTER_AREA)
    if which == 'holo':   # the gold Lantern hologram over the lamp on the table, in the background of Siyu's shot
        hl = np.zeros((h, w), np.float32)
        lx, ly = (750 - x0) / sw * w, (300 - y0) / sh_ * h
        s_ = 0.55 * h
        m = np.zeros((h, w), np.float32)
        for i in range(7):
            ph = (0 if freeze else t * 1.6) + i * math.pi / 7; pts = []
            for k in range(25):
                v = k / 24; yv = ly - s_ * 0.85 + v * s_ * 0.64
                r = s_ * 0.32 * math.sin(math.pi * (0.12 + 0.76 * v))
                pts.append([lx + r * math.cos(ph), yv + s_ * 0.03 * math.sin(ph)])
            cv2.polylines(m, [np.array(pts, np.int32)], False, 1.0, max(1, int(h / 260)), cv2.LINE_AA)
        for k in range(6):
            v = (k + 0.5) / 6; yv = ly - s_ * 0.85 + v * s_ * 0.64; r = s_ * 0.32 * math.sin(math.pi * (0.12 + 0.76 * v))
            cv2.ellipse(m, (int(lx), int(yv)), (int(r), max(1, int(s_ * 0.03))), 0, 0, 360, 1.0, max(1, int(h / 260)), cv2.LINE_AA)
        glow = cv2.GaussianBlur(m, (0, 0), max(2, h / 90))
        c = np.clip(c + (m + glow * 1.4)[..., None] * GOLDC, 0, 1)
    g = c.mean(2, keepdims=True)
    return np.clip(c * 0.85 + g * 0.15 + np.array([0.0, 0.01, 0.03], np.float32), 0, 1)

# ------------------------------------------------------------------ cards
def gold_word_card(zh, py, en, x, y, w=560, h=250, extra=None):
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 240), outline=(230, 180, 70, 255), width=5)
        d.text((x + 36, y + 26), zh, font=font('heavy', 120), fill=(220, 160, 30, 255))
        tx = x + 36 + d.textlength(zh, font=font('heavy', 120)) + 24
        d.text((tx, y + 44), py, font=font('song', 50), fill=DARK)
        d.text((tx, y + 106), en, font=font('song', 38), fill=MID)
        if extra: extra(d)
    return rgba_layer(dr)
def _check(d, x, y, s, col=(60, 170, 90, 255), w=10):
    d.line([(x, y + s * 0.5), (x + s * 0.38, y + s * 0.88), (x + s, y)], fill=col, width=w, joint='curve')
def _cross(d, x, y, s, col=(215, 60, 50, 255), w=10):
    d.line([(x, y), (x + s, y + s)], fill=col, width=w); d.line([(x + s, y), (x, y + s)], fill=col, width=w)
def mk_hetong():
    def dr(im, d):
        x, y, w, h = 1230, 70, 640, 270
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 240), outline=(230, 180, 70, 255), width=5)
        d.text((x + 36, y + 22), '合同', font=font('heavy', 104), fill=(220, 160, 30, 255))
        d.text((x + 290, y + 36), 'hétong', font=font('song', 50), fill=DARK)
        d.text((x + 290, y + 98), 'contract', font=font('song', 38), fill=MID)
        d.line([(x + 30, y + 170), (x + w - 30, y + 170)], fill=(225, 215, 200, 255), width=3)
        d.text((x + 36, y + 190), '先在十家店试试 · a 10-gym trial', font=font('hira', 32), fill=MID)
    return rgba_layer(dr)
CARD_HETONG = mk_hetong()
CARD_YOUZHONG = gold_word_card('有种', 'yǒuzhǒng', 'to have guts ("balls")', 1110, 70, w=760, h=230)   # v4
def mk_thanks():
    def dr(im, d):
        x, y, w, h = 1130, 90, 720, 300
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 240))
        d.rounded_rectangle([x, y, x + 16, y + h], 8, fill=(255, 150, 180, 255))
        d.text((x + 50, y + 26), '我爱你', font=font('heavy', 66), fill=(150, 140, 135, 255))
        d.text((x + 290, y + 40), 'wǒ ài nǐ  "I love you"', font=font('song', 34), fill=(150, 140, 135, 255))
        d.line([(x + 44, y + 64), (x + 270, y + 64)], fill=(215, 60, 50, 255), width=7)
        _cross(d, x + 640, y + 30, 46)
        d.text((x + 50, y + 130), '非常感谢您', font=font('heavy', 82), fill=(220, 160, 30, 255))
        d.text((x + 52, y + 230), 'fēicháng gǎnxiè nín · "thank you so much"', font=font('song', 30), fill=DARK)
        _check(d, x + 630, y + 140, 58)
    return rgba_layer(dr)
CARD_THANKS = mk_thanks()
def mk_bing():
    def dr(im, d):
        x, y, w, h = 1150, 80, 700, 330
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 242), outline=(230, 180, 70, 255), width=5)
        d.text((x + 40, y + 24), '冰', font=font('heavy', 130), fill=(220, 160, 30, 255))
        d.text((x + 200, y + 34), 'bīng  1st tone ˉ', font=font('song', 48), fill=DARK)
        d.text((x + 200, y + 96), '"ice"', font=font('song', 40), fill=MID)
        _check(d, x + 600, y + 50, 60)
        d.line([(x + 30, y + 178), (x + w - 30, y + 178)], fill=(225, 215, 200, 255), width=3)
        d.text((x + 40, y + 190), '病', font=font('heavy', 110), fill=(150, 140, 135, 255))
        d.text((x + 200, y + 206), 'bìng  4th tone ˋ', font=font('song', 44), fill=(150, 140, 135, 255))
        d.text((x + 200, y + 262), '"illness"', font=font('song', 36), fill=(150, 140, 135, 255))
        _cross(d, x + 606, y + 214, 50)
    return rgba_layer(dr)
CARD_BING = mk_bing()
def mk_counter(n):
    def dr(im, d):
        x, y, w, h = 1340, 80, 500, 130
        d.rounded_rectangle([x, y, x + w, y + h], 20, fill=(20, 24, 40, 225), outline=(150, 200, 255, 255), width=4)
        d.text((x + 30, y + 20), '假装听懂', font=font('heavy', 54), fill=(255, 255, 255, 255))
        d.text((x + 30, y + 86), 'pretend-understood count', font=font('song', 26), fill=(190, 205, 235, 255))
        d.text((x + w - 40, y + h / 2), str(n), font=font('heavy', 92), fill=(255, 205, 90, 255), anchor='rm')
    return rgba_layer(dr)
COUNTER = {1: mk_counter(1), 2: mk_counter(2)}
def mk_rex_card():
    def dr(im, d):
        x, y, w, h = 70, 60, 900, 220
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 20, fill=(0, 0, 0, 140))
        d.rounded_rectangle([x, y, x + w, y + h], 20, fill=(14, 14, 20, 235), outline=(200, 160, 60, 255), width=4)
        d.rounded_rectangle([x, y, x + 16, y + h], 8, fill=(200, 160, 60, 255))
        d.text((x + 50, y + 22), 'Rex Calloway', font=font('song', 76), fill=(240, 215, 140, 255))
        d.text((x + 52, y + 118), '全球格斗冠军赛 GFC  ·  老板', font=font('hira', 44), fill=(235, 235, 240, 255))
        d.text((x + 52, y + 174), 'Global Fighting Championship  ·  the boss', font=font('song', 28), fill=(170, 170, 185, 255))
    return rgba_layer(dr)
CARD_REX = mk_rex_card()
APT_TIME = rgba_layer(lambda im, d: (d.rounded_rectangle([80, 60, 470, 200], 22, fill=(10, 14, 30, 170)),
                                     d.text((275, 112), '凌晨 2:00', font=font('heavy', 62), fill=(235, 240, 255, 255), anchor='mm'),
                                     d.text((275, 170), '2 a.m.', font=font('song', 34), fill=(190, 200, 230, 255), anchor='mm')))

# ------------------------------------------------------------------ shots: aftermath
def S_laugh(t, t0):
    u = U('laugh', t)
    lid = '090'; tl = t - L[lid]
    # HAHAHA on the open-mouth key; from 我喜欢 the mouth flaps (closed grin patch <-> open)
    ws = wt(lid, '这个')
    src = IM['lei_laugh']
    if tl >= ws - 0.05: src = IM['lei_laugh'] if flap(lid, t) else IM['lei_laugh_o']
    sh = shake(t, HA0, 5, HA_D + 0.05, 3) if tl < ws else (0, 0)
    img, M = view(src, lerp(760, 750, u), lerp(470, 440, u), lerp(1.0, 1.1, u), sh=sh)
    if t >= HA0 and tl < ws: img = emph_marks(img, *pt(M, 560, 140), 90, t, 1.0, col=(1, 0.9, 0.6))
    return card_in(img, CARD_YOUZHONG, t, CARD_YZ0, (1490, 185))
def S_slap(t, t0):
    tt = t - t0
    sh = shake(t, t0 + 0.08, 26, 0.45, 5)
    # slap impact: 2 white-flash frames, then the stagger (camera lurches with him)
    img, M = view(IM['backslap'], lerp(780, 830, ease_out(tt / 1.1)), 500, lerp(1.05, 1.12, ease_out(tt / 1.1)), sh=sh)
    if 0.08 <= tt < 0.4:
        m_, c_ = focus_lines(t, alpha=0.75, seed=9); img = over(img, c_, m_)
    if 0.08 <= tt < 0.17: img = flash(img, 0.55)
    if 0.1 <= tt < 0.5: img = emph_marks(img, *pt(M, 640, 420), 110, t, 1 - (tt - 0.1) / 0.4, col=(1, 1, 1))
    return img
def S_hand(t, t0):
    u = U('hand', t)
    img, M = view(talk('lei_hand', '091', t), lerp(760, 740, u), lerp(470, 450, u), lerp(1.02, 1.1, u))
    return card_in(img, CARD_HETONG, t, L['091'] + 0.05, (1540, 205))
def S_shake(t, t0):
    u = U('shake', t); tl = t - L['091a']
    sh = (math.sin(twos(t) * 26) * 4, 0)        # the handshake pumps on and on (camera judder on twos)
    img, M = view(talk('handshake', '091a', t), lerp(770, 790, u), lerp(470, 460, u), lerp(1.05, 1.16, u), sh=sh)
    tw = [w[0] for w in J['091a']['words'] if '爱' in w[2]][0]
    if tl > tw + 0.2: m_, c_ = focus_lines(t, alpha=0.4, seed=4, col=(1, 0.75, 0.85)); img = over(img, c_, m_)
    return img
def S_blush(t, t0):
    tt = t - t0; u = U('blush', t)
    img, M = view(IM['lei_blush'], 760, lerp(400, 380, u), lerp(1.25, 1.4, ease_out(tt / 0.6)))
    if tt < 0.4: img = emph_marks(img, *pt(M, 560, 150), 80, t, 1 - tt / 0.4, col=(1, 1, 1))
    for (x, y) in ((690, 300), (905, 300)):   # blush hatching on both cheeks (code-drawn, drawn over the key's own blush)
        m = np.zeros((H, W), np.float32); X, Y = pt(M, x, y); s_ = M[0, 0]
        for i in range(4): cv2.line(m, (int(X - 30 * s_ + i * 16 * s_), int(Y + 10 * s_)), (int(X - 18 * s_ + i * 16 * s_), int(Y - 10 * s_)), 1.0, max(2, int(3 * s_)), cv2.LINE_AA)
        img = over(img, np.array([0.95, 0.35, 0.4], np.float32), m * smooth(tt / 0.3))
    return img
CUP_FALL = 0.12
CUP_RGB, CUP_A = _cup()
def S_gfloor(t, t0):
    """mat-level insert: a second paper cup drops into frame, splashes on the cage canvas (callback to the guard in scene 3)."""
    tt = t - t0
    img, M = view(MAT_SRC, 1180, 860, 2.4, sh=shake(t, t0 + 0.45, 6, 0.2, 7))
    land = (W * 0.52, H * 0.66)
    k = clamp01((tt - CUP_FALL) / 0.33)
    if tt < CUP_FALL + 0.33:
        y = lerp(-140, land[1], k * k); rot = 160 * k
        img = paste(img, CUP_RGB, CUP_A, land[0] - 40 * (1 - k), y, 3.2, rot)
    else:
        img = puddle(img, land[0] + 30, land[1] + 30, clamp01((tt - 0.45) / 0.35), 1.6)
        img = paste(img, CUP_RGB, CUP_A, land[0] + 130, land[1] + 10, 3.2, 100)
        img = splash_brown(img, t, t0 + 0.45, land[0], land[1], 40, 6, 1.6)
    return img
def S_siyu(t, t0):
    u = U('siyu', t)
    img, M = view(talk('siyu_cage', '091c', t), lerp(800, 790, u), lerp(420, 410, u), lerp(1.15, 1.22, u))
    tc = L['091c'] + 0.1
    if t > tc - 0.3: img = sweat_drop(img, *pt(M, 640, 200), 46 * M[0, 0], 1.0)
    return card_in(img, CARD_THANKS, t, tc, (1490, 240))
LIMP_STEPS = [0.0, 0.55, 1.1, 1.65, 2.2, 2.75, 3.3]
def limp_bob(t, t0):
    tt = t - t0; b = 0.0
    for i, s in enumerate(LIMP_STEPS):   # heavy step (good leg) / dip (bad leg): the camera bobs with his uneven gait
        d = tt - s
        if 0 <= d < 0.4: b += (14 if i % 2 else 6) * math.sin(math.pi * d / 0.4)
    return b
def S_limp(t, t0):
    u = U('limp', t)
    img, M = view(IM['logan_limp'], lerp(780, 790, u), lerp(560, 580, u), 1.0, sh=(0, limp_bob(t, LIMP0)))
    return img
def S_limpc(t, t0):
    u = U('limpc', t)
    img, M = view(talk('logan_limp', '093', t), 805, lerp(250, 240, u), lerp(2.0, 2.1, u), sh=(0, limp_bob(t, LIMP0) * 0.5))
    return img
PHONE_Q = np.float32([(522, 246), (696, 236), (726, 602), (556, 626)])      # siyu_phone's blank screen (TL TR BR BL, source px)
def phone_screen(t, t0):
    sw, sh_ = 540, 1120
    vid = viral_frame(sw, 640, t, 'fly')
    im = Image.new('RGBA', (sw, sh_), (14, 14, 18, 255)); d = ImageDraw.Draw(im)
    lay = np.array(im).astype(np.float32) / 255
    lay[150:790, :, :3] = vid
    im = Image.fromarray((lay * 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    d.text((24, 60), '@丝雨 Siyu', font=font('hira', 34), fill=(255, 255, 255, 255))
    d.rounded_rectangle([400, 56, 516, 104], 18, fill=(255, 60, 90, 255)); d.text((458, 80), '热门', font=font('hira', 30), fill=(255, 255, 255, 255), anchor='mm')
    tt = max(0.0, t - t0 - 0.3); n = int(min(1.0, (tt / 2.4) ** 0.7) * 1_280_000) + 120
    d.text((24, 812), f'▶ {n:,}', font=font('heavy', 64), fill=(255, 255, 255, 255))
    d.text((24, 890), '播放 views', font=font('hira', 28), fill=(190, 190, 200, 255))
    tags = ['#柔术老外', '#飞身三角']
    for i, tg in enumerate(tags):
        if tt > 0.5 + 0.35 * i:
            d.rounded_rectangle([24 + 250 * i, 950, 24 + 250 * i + 236, 1010], 22, fill=(40, 40, 52, 255))
            d.text((24 + 250 * i + 118, 980), tg, font=font('hira', 30), fill=(255, 215, 110, 255), anchor='mm')
    if tt > 1.0:   # v4: third tag, on its own row under the first two
        d.rounded_rectangle([24, 1026, 24 + 300, 1086], 22, fill=(40, 40, 52, 255))
        d.text((24 + 150, 1056), '#老外差点勒死人', font=font('hira', 30), fill=(255, 215, 110, 255), anchor='mm')
    for i in range(3):   # hearts float up the right edge
        ph = (tt * 0.8 + i / 3) % 1.0
        if tt > 0.2:
            hx, hy = 470 + 20 * math.sin(ph * 6 + i), 760 - ph * 520
            d.polygon([tuple(p) for p in heart_poly(hx, hy, 28)], fill=(255, 70, 110, int(255 * (1 - ph))))
    a = np.array(im).astype(np.float32) / 255
    Mp = cv2.getPerspectiveTransform(np.float32([(0, 0), (sw, 0), (sw, sh_), (0, sh_)]), PHONE_Q)
    return a, Mp
def S_phone(t, t0):
    u = U('phone', t)
    a, Mp = phone_screen(t, t0)
    wa = cv2.warpPerspective(a, Mp, (1536, 1024), flags=cv2.INTER_LINEAR)
    src = IM['siyu_phone_o'] if flap('094', t) else IM['siyu_phone']
    src = src * (1 - wa[..., 3:4]) + wa[..., :3] * wa[..., 3:4]
    img, M = view(src, lerp(720, 700, u), lerp(470, 450, u), lerp(1.15, 1.25, u))
    tv = L['094'] + wt('094', '视频')
    if t > tv: img = sparkles(img, t, 8, 31, (int(pt(M, 500, 220)[0]), int(pt(M, 500, 220)[1]), int(pt(M, 760, 640)[0]), int(pt(M, 760, 640)[1])), 8, 22, (1, 0.9, 0.6))
    return img
def S_smile(t, t0):
    u = U('smile', t)
    img, M = view(talk('siyu_smile', '095', t), 880, lerp(420, 410, u), lerp(1.3, 1.42, u))
    te = end('095') - 0.1
    if t > te: img = sparkle_glint(img, *pt(M, 960, 470), t, te, 50)
    return img

# ------------------------------------------------------------------ shots: pharmacy (TAG 1)
def S_pharm(t, t0):
    u = U('pharm', t)
    img, M = view(talk('pharm_wide', '100', t), lerp(760, 770, u), 520, lerp(1.0, 1.06, u))
    tb = L['100'] + wt('100', '很多')
    if t > tb: img = emph_marks(img, *pt(M, 1150, 250), 90, t, 1.0, col=(0.25, 0.12, 0.08))
    return img
def S_ayi(t, t0):
    u = U('ayi', t)
    img, M = view(talk('ayi_cu', '101', t), lerp(700, 690, u), lerp(440, 430, u), lerp(1.15, 1.22, u))
    return card_in(img, CARD_BING, t, L['101'] + wt('101', '冰') - 0.05, (1500, 245))
def S_ice(t, t0):
    tt = t - t0; u = U('ice', t)
    img, M = view(talk('logan_ice', '102', t), 770, lerp(460, 450, u), lerp(1.08, 1.14, u))
    img = sparkle_glint(img, *pt(M, 520, 300), t, t0 + 0.2, 60)
    n = 2 if tt > 0.55 else 1
    img = comp(img, COUNTER[n], 1.0)
    if 0.55 <= tt < 0.8: img = emph_marks(img, 1760, 145, 80, t, 1.0, col=(1, 0.85, 0.4))
    return img

# ------------------------------------------------------------------ shots: the van (night)
VINT = {}
for po in (0, 1):
    for so in (0, 1):
        x = IM['v_int'].copy()
        x[86:188, 874:1028] = x[86:188, 874:1028] * 0.15 + viral_frame(154, 102, 0, 'fly', True) * 0.85   # monitor 3: the viral clip
        if po: x = patch_on(x, 'pang_open', G3)
        if so: x = patch_on(x, 'shou_open', G3)
        VINT[(po, so)] = x
def S_van(t, t0):
    u = U('van', t)
    img, M = view(IM['v_ext'], lerp(740, 760, u), lerp(560, 540, u), lerp(1.02, 1.1, u))
    return img
WY = 512   # v4: the weight line moves down one ruled line to make room for weakness 3
def file_ink(img, M, t):
    """handwriting on the dossier page (source-px positions on v_file), each line written on its word."""
    items = [(L['097'] - 0.6, (800, 262), '安守仁：弱点', 32),
             (L['097'] + wt('097', '小腿') - 0.25, (800, 400), '1. 小腿', 30),
             (L['097'] + wt('097', '中文') - 0.25, (800, 436), '2. 中文 (!)', 30),
             (L['097'] + wt('097', '脑子') - 0.25, (800, 472), '3. 脑子', 30),      # v4
             (L['099'] - 0.1, (800, WY), '体重：', 30)]
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for ts, (x, y), s, sz in items:
        if t < ts: continue
        k = clamp01((t - ts) / 0.5); X, Y = pt(M, x, y); f = font('kai', int(sz * M[0, 0]))
        full_w = d.textlength(s, font=f)
        tmp = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(tmp).text((X, Y), s, font=f, fill=(25, 35, 90, 255))
        a = np.array(tmp); a[:, int(X + full_w * k):] = 0
        lay = Image.alpha_composite(lay, Image.fromarray(a))
    t80 = L['099'] - 0.1
    if t > t80:
        d = ImageDraw.Draw(lay); f = font('kai', int(30 * M[0, 0])); X, Y = pt(M, 880, WY)
        d.text((X, Y), '80kg', font=f, fill=(25, 35, 90, 255))
        tw = L['099'] + wt('099', '七十八')
        if t > tw:   # strike out 80kg, write 78kg
            k = clamp01((t - tw) / 0.25); wd = d.textlength('80kg', font=f)
            d.line([(X - 4, Y + 18 * M[0, 0]), (X - 4 + (wd + 8) * k, Y + 14 * M[0, 0])], fill=(200, 40, 40, 255), width=max(2, int(3 * M[0, 0])))
            if t > tw + 0.3: d.text((X + wd + 14 * M[0, 0], Y - 2), '78kg!', font=f, fill=(200, 40, 40, 255))
    return comp(img, np.array(lay).astype(np.float32) / 255, 1.0)
def file_monitor(img, M, t):
    x0, y0, x1, y1 = 505, 0, 826, 70          # top monitor in v_file: the viral clip loops
    p0, p1 = pt(M, x0, y0), pt(M, x1, y1)
    X0, Y0, X1, Y1 = int(p0[0]), int(max(0, p0[1])), int(p1[0]), int(p1[1])
    if X1 - X0 > 4 and Y1 - Y0 > 4:
        img = img.copy(); img[Y0:Y1, X0:X1] = img[Y0:Y1, X0:X1] * 0.2 + viral_frame(X1 - X0, Y1 - Y0, t, 'fly') * 0.8
    return img
def S_file(t, t0):
    u = U('file', t)
    img, M = view(IM['v_file'], lerp(860, 880, u), lerp(360, 380, u), lerp(1.35, 1.45, u))
    return file_ink(file_monitor(img, M, t), M, t)
def S_file2(t, t0):
    img, M = view(IM['v_file'], 900, 450, 2.1)
    return file_ink(img, M, t)
def S_vint(t, t0, lidp=None, lids=None, cx=760, cy=440, z=(1.0, 1.04)):
    u = (t - t0) / max(0.1, shot_end(shot_at(t)[0]) - t0)
    img, M = view(VINT[(int(flap(lidp, t)), int(flap(lids, t)))], cx, cy, lerp(*z, ease_io(u)))
    return monitors(img, M, t)
def S_shou(t, t0): return S_vint(t, t0, lids='098', cx=1140, cy=330, z=(1.75, 1.82))
def S_pang(t, t0): return S_vint(t, t0, lidp='099', cx=440, cy=320, z=(1.7, 1.78))
def S_pang3(t, t0): return S_vint(t, t0, lidp='097', cx=440, cy=320, z=(1.7, 1.78))   # v4: 弱点三：脑子。
def S_pang2(t, t0):
    img = S_vint(t, t0, lidp='099', cx=760, cy=430, z=(1.08, 1.14))
    return img

# ------------------------------------------------------------------ shots: the skybox reveal
SCREENS = [(347, 52, 615, 230), (634, 52, 905, 230), (922, 52, 1195, 230),
           (347, 252, 615, 428), (634, 252, 905, 428), (922, 252, 1195, 428),
           (347, 452, 615, 620), (634, 452, 905, 620), (922, 452, 1195, 620)]
_lum = IM['rex_screens'].mean(2)
SCR_M = cv2.GaussianBlur(((_lum > 0.62) & (IM['rex_screens'][..., 2] > 0.7)).astype(np.float32), (0, 0), 0.8)   # only the lit screen pixels (his head stays in front)
FREEZE = REX0 + 1.75
WALL = (347, 52, 1195, 620)
def S_rex(t, t0):
    tt = t - t0; u = U('rex', t)
    src = IM['rex_screens'].copy(); fill = np.zeros_like(src)
    if t < FREEZE:
        for i, (x0, y0, x1, y1) in enumerate(SCREENS):
            which = ('fly', 'tri', 'holo')[(i + int(tt * 1.4)) % 3]
            fill[y0:y1, x0:x1] = viral_frame(x1 - x0, y1 - y0, t + i * 0.7, which)
    else:   # freeze: the whole wall becomes ONE frozen frame of the hologram shot, gold lines blooming
        x0, y0, x1, y1 = WALL
        fill[y0:y1, x0:x1] = viral_frame(x1 - x0, y1 - y0, FREEZE, 'holo', True)
    src = src * (1 - SCR_M[..., None]) + fill * SCR_M[..., None]
    img, M = view(src, lerp(770, 770, u), lerp(420, 380, u), lerp(1.0, 1.12, ease_io(u)))
    if FREEZE <= t < FREEZE + 0.08: img = flash(img, 0.4)
    if t >= FREEZE:
        m = np.zeros((H, W), np.float32)   # a gold scan frame locks onto the hologram
        X0, Y0 = pt(M, 640, 120); X1, Y1 = pt(M, 900, 430)
        k = smooth((t - FREEZE) / 0.3)
        for (a, b) in (((X0, Y0), (X0 + 60, Y0)), ((X0, Y0), (X0, Y0 + 60)), ((X1, Y1), (X1 - 60, Y1)), ((X1, Y1), (X1, Y1 - 60)),
                       ((X1, Y0), (X1 - 60, Y0)), ((X1, Y0), (X1, Y0 + 60)), ((X0, Y1), (X0 + 60, Y1)), ((X0, Y1), (X0, Y1 - 60))):
            cv2.line(m, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), 1.0, 5, cv2.LINE_AA)
        img = over(img, GOLDC, m * k)
    return img
def S_rexw(t, t0):
    """v4: cut back to the frozen wall (the hologram frame, gold lock-on brackets) for "Get me his address."; the camera carries on from where S_rex stopped."""
    u = U('rexw', t)
    src = IM['rex_screens'].copy(); fill = np.zeros_like(src)
    x0, y0, x1, y1 = WALL
    fill[y0:y1, x0:x1] = viral_frame(x1 - x0, y1 - y0, FREEZE, 'holo', True)
    src = src * (1 - SCR_M[..., None]) + fill * SCR_M[..., None]
    img, M = view(src, 770, lerp(380, 372, u), lerp(1.12, 1.17, u))
    m = np.zeros((H, W), np.float32)
    X0, Y0 = pt(M, 640, 120); X1, Y1 = pt(M, 900, 430)
    for (a, b) in (((X0, Y0), (X0 + 60, Y0)), ((X0, Y0), (X0, Y0 + 60)), ((X1, Y1), (X1 - 60, Y1)), ((X1, Y1), (X1, Y1 - 60)),
                   ((X1, Y0), (X1 - 60, Y0)), ((X1, Y0), (X1, Y0 + 60)), ((X0, Y1), (X0 + 60, Y1)), ((X0, Y1), (X0, Y1 - 60))):
        cv2.line(m, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), 1.0, 5, cv2.LINE_AA)
    return over(img, GOLDC, m)
def S_rexf(t, t0):
    tt = t - REXF0; k = ease_io(clamp01(tt / (APT0 - REXF0)))
    img, M = view(talk('rex_face', '099b', t), 770, lerp(470, 420, k), lerp(1.0, 1.45, k))
    img = img * lerp(0.25, 1.0, smooth(tt / 0.9))
    img = card_in(img, CARD_REX, t, REXF0 + 0.4, (520, 170))
    return img

# ------------------------------------------------------------------ shots: 2 a.m.
def S_apt(t, t0):
    tt = t - t0; u = U('apt', t)
    img, M = view(IM['apt_desk'], lerp(760, 780, u), lerp(500, 490, u), lerp(1.02, 1.08, u))
    img = comp(img, APT_TIME, smooth(tt / 0.3) * (1 - smooth((t - BELL + 0.2) / 0.3)))
    if t > BELL:
        img = emph_marks(img, W * 0.9, H * 0.3, 110, t, 1.0, col=(1, 1, 1))
        img = comp(img, rgba_layer(lambda im, d: d.text((W * 0.86, H * 0.18), '叮咚', font=font('heavy', 90), fill=(255, 255, 255, 255), anchor='mm', stroke_width=6, stroke_fill=(20, 20, 40, 255))), smooth((t - BELL) / 0.1))
    return img
MAT_SEAL = None
def S_mat(t, t0):
    u = U('mat', t)
    img, M = view(IM['mat_insert'], 768, lerp(540, 520, u), lerp(1.08, 1.18, u))
    return img
def S_door(t, t0):
    u = U('door', t)
    img, M = view(IM['apt_door'], lerp(640, 1000, ease_io(u)), 330, lerp(1.32, 1.42, ease_io(u)))
    flick = 1.0 if int(t * 7) % 5 else 0.82     # the hallway tube flickers (whole-frame light level only)
    return img * flick
BLACK = np.zeros((H, W, 3), np.float32)
TITLE = shadowed([('未完待续……', 'kai', 110, (W / 2, H * 0.4), CREAM),
                  ('第2集：《八千八》', 'heavy', 84, (W / 2, H * 0.58), (255, 205, 90, 255)),
                  ('To be continued…  Episode 2: "8,888"', 'song', 40, (W / 2, H * 0.69), (225, 225, 230, 255))])
WORDS = [('合伙人', 'héhuǒrén', 'business partner'), ('倒时差', 'dǎo shíchā', 'get over jet lag'), ('投资', 'tóuzī', 'investment'),
         ('抱腿', 'bào tuǐ', 'grab the legs (takedown)'), ('认输', 'rènshū', 'give up, tap out'), ('冰', 'bīng', 'ice (1st tone)'), ('合同', 'hétong', 'contract')]
def mk_endcard(k):
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im, 'RGBA')
    if True:
        for y in range(H): d.line([(0, y), (W, y)], fill=(int(16 + 10 * y / H), int(18 + 12 * y / H), int(34 + 26 * y / H), 255))
        d.text((W / 2 - 40, 92), '第1集', font=font('heavy', 66), fill=(255, 205, 90, 255), anchor='rm'); d.ellipse([W / 2 - 8, 84, W / 2 + 8, 100], fill=(255, 205, 90, 255))
        d.text((W / 2 + 40, 92), '金色词汇', font=font('heavy', 66), fill=(255, 205, 90, 255), anchor='lm')
        d.text((W / 2, 156), 'Episode 1 · gold words', font=font('song', 36), fill=(210, 210, 225, 255), anchor='mm')
        for i, (zh, py, en) in enumerate(WORDS):
            if i >= k: break
            y = 230 + i * 112
            d.rounded_rectangle([300, y, 1620, y + 96], 20, fill=(255, 250, 242, 30), outline=(230, 180, 70, 160), width=2)
            d.text((340, y + 48), zh, font=font('heavy', 68), fill=(255, 205, 90, 255), anchor='lm')
            d.text((760, y + 48), py, font=font('song', 48), fill=(245, 245, 250, 255), anchor='lm')
            d.text((1150, y + 48), en, font=font('song', 38), fill=(200, 205, 225, 255), anchor='lm')
    return np.array(im).astype(np.float32) / 255
ENDCARDS = [mk_endcard(k) for k in range(len(WORDS) + 1)]
def S_title(t, t0):
    return comp(BLACK.copy(), TITLE, smooth((t - t0 - 0.15) / 0.5))
def S_endc(t, t0):
    k = min(len(WORDS), int((t - t0 - 0.25) / 0.18) + 1) if t - t0 > 0.25 else 0
    img = ENDCARDS[k]
    return sparkles(img.copy(), t, 10, 41, (260, 200, 1660, 1040), 6, 16, (1, 0.85, 0.45)) if k == len(WORDS) else img

FN = {'laugh': S_laugh, 'slap': S_slap, 'hand': S_hand, 'shake': S_shake, 'blush': S_blush, 'siyu': S_siyu,
      'limp': S_limp, 'limpc': S_limpc, 'phone': S_phone, 'smile': S_smile,
      'pharm': S_pharm, 'ayi': S_ayi, 'ice': S_ice,
      'van': S_van, 'file': S_file, 'vint': S_shou, 'pang': S_pang, 'file2': S_file2, 'pang2': S_pang2, 'pang3': S_pang3,
      'rex': S_rex, 'rexf': S_rexf, 'rexw': S_rexw, 'rexf2': S_rexf,
      'apt': S_apt, 'mat': S_mat, 'door': S_door, 'black': lambda t, t0: BLACK, 'title': S_title, 'endc': S_endc}

def frame(t):
    name, t0 = shot_at(t)
    img = FN[name](t, t0)
    if name in ('black', 'title', 'endc'): out = np.clip(img, 0, 1)
    else: out = finish(img)
    fade = min(1.0, (T_END - t) / 0.6)
    return out * smooth(fade)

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
