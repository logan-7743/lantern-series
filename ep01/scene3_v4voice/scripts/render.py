# Ep01 scene 3 renderer, v3 story (beats 28-45a: spy van cutaway for the shadow boss, the steps outside Iron Fist, the pitch).  Held key drawings + camera moves, mouth flaps on twos from
# aligned masked-edit patches, code-drawn FX / cards / HUD / slides.  Rules from qc-lessons.md: no mesh or soft warps of any drawing
# (background pixels only move with the camera); props that move are binary cutouts moved rigidly; gestures are separate drawn keys
# (different shots), never masked pose-B edits.  usage: render.py OUT_clean.mp4 [--preview t1,t2,...]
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
def _bin_alpha(m, edge=0.8): return cv2.GaussianBlur(m.astype(np.float32), (0, 0), edge)[..., None]

KEYS = ['v_ext', 'v_int', 'v_file', 'hq_wide', 'lei_a', 'lei_ecu', 'lei_boss', 'cake', 'siyu_seat',
        'logan_pitch', 'logan_shady', 'dev_table',
        'boss_sky', 'van_phone', 'ext_steps', 'siyu_steps', 'logan_thumbs', 'lei_watch', 'lei_stare',
        'logan_rise', 'logan_finger', 'lei_frown', 'lei_wow', 'asst_walk', 'asst_slip1', 'asst_slip2']
IM = {k: rd(G + k + '.png') for k in KEYS}
OPEN = {'lei_a': 'leia_open', 'lei_ecu': 'leiecu_open', 'siyu_seat': 'siyu_open', 'logan_pitch': 'pitch_open', 'logan_shady': 'shady_open',
        'siyu_steps': 'ssteps_open', 'logan_thumbs': 'thumbs_open', 'lei_watch': 'watch_open',
        'logan_finger': 'finger_open', 'lei_frown': 'frown_open', 'logan_rise': 'rise_open'}

# ------------------------------------------------------------------ baked source-space additions (static, drawn once)
def draw_src(img, fn):
    im = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).convert('RGBA')
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); fn(ImageDraw.Draw(lay))
    return np.array(Image.alpha_composite(im, lay).convert('RGB')).astype(np.float32) / 255
def _van_text(img):
    """专业疏通下水道 painted on the van's blank side panel, shaded by the panel's own lighting."""
    lay = Image.new('L', (1536, 1024), 0); d = ImageDraw.Draw(lay)
    d.text((866, 486), '专业疏通下水道', font=font('heavy', 60), fill=255, anchor='mm')
    d.text((866, 566), '24小时上门  ·  不通不收费', font=font('hei', 30), fill=255, anchor='mm')
    m = cv2.GaussianBlur(np.array(lay).astype(np.float32) / 255, (0, 0), 0.7)[..., None]
    lum = cv2.GaussianBlur(img.mean(2), (0, 0), 8)[..., None] / 0.82
    ink = np.array([0.12, 0.32, 0.7], np.float32) * np.clip(lum, 0.5, 1.1)
    return img * (1 - m) + ink * m
IM['v_ext'] = _van_text(IM['v_ext'])
LOGAN_PHOTO = rd(E + 'scene1/gen/logan_cash.png')[120:560, 640:1060]
def _file_photo(img):
    x0, y0, x1, y1 = 470, 279, 648, 468
    ph = cv2.resize(LOGAN_PHOTO, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA) * 0.85 + 0.05
    out = img.copy(); out[y0:y1, x0:x1] = ph
    return draw_src(out, lambda d: d.text((800, 356), '体重：', font=font('hiral', 24), fill=(70, 70, 80, 230)))
IM['v_file'] = _file_photo(IM['v_file'])
# the delivery robot's camera feed (scene 2's key of Logan asleep at the noodle stall), as the robot sees it
FEED_SRC = rd(E + 'scene2/gen/n_asleep.png')
def feed_img(w, h, cx=700, cy=560, z=2.0):
    """robot-cam view: framed on the table, cool desaturated, red-tinted shadows (static colour grade, no warp)."""
    sw, sh_ = 1536 / z, 1536 / z * h / w
    x0, y0 = int(cx - sw / 2), int(cy - sh_ / 2)
    c = cv2.resize(FEED_SRC[max(0, y0):y0 + int(sh_), max(0, x0):x0 + int(sw)], (w, h), interpolation=cv2.INTER_AREA)
    g = c.mean(2, keepdims=True)
    return np.clip(c * 0.45 + g * np.array([0.95, 0.62, 0.6], np.float32) * 0.65, 0, 1)
def _vint_feed(img):
    x0, y0, x1, y1 = 874, 86, 1028, 188      # monitor 3 (top right) shows the feed
    out = img.copy(); out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * 0.2 + feed_img(x1 - x0, y1 - y0, z=2.2) * 0.8
    return out
IM['v_int'] = _vint_feed(IM['v_int'])
def _sign(img):
    # v3: channel letters mounted ON the dark fascia panel, mapped into its perspective (corners measured on ext_steps.png)
    FW, FH = 2400, 324
    quad = np.float32([[665, 222], [1460, 4], [1460, 112], [662, 330]])     # TL TR BR BL of the panel's front face
    Hm = cv2.getPerspectiveTransform(np.float32([[0, 0], [FW, 0], [FW, FH], [0, FH]]), quad)
    lay = Image.new('L', (FW, FH), 0); d = ImageDraw.Draw(lay)
    d.text((1200, 132), "铁拳健身", font=font('heavy', 212), fill=255, anchor='mm')
    d.text((1200, 274), "IRON  FIST  FITNESS", font=font('hei', 62), fill=255, anchor='mm')
    let = cv2.GaussianBlur(np.array(lay).astype(np.float32) / 255, (0, 0), 1.4)   # pre-filter: the warp shrinks it ~3x
    sh = np.roll(np.roll(let, 10, 0), 7, 1)                         # cast shadow of the raised letters on the panel
    side = np.clip(np.roll(let, 5, 0) - let, 0, 1)                  # letter thickness (lower return edge)
    wp = lambda a: cv2.warpPerspective(a, Hm, (1536, 1024), flags=cv2.INTER_LINEAR)[..., None]
    L, S, D = wp(let), wp(sh), wp(side)
    shade = np.linspace(1.0, 0.82, 1536)[None, :, None].astype(np.float32)   # far end a touch darker
    img = img * (1 - 0.55 * S)
    img = img * (1 - D) + np.array([0.55, 0.38, 0.12], np.float32) * D
    face = np.array([0.98, 0.79, 0.34], np.float32) * shade
    return img * (1 - L) + face * L
IM['ext_steps'] = _sign(IM['ext_steps'])
IM['boss_sky'] = IM['boss_sky'] ** 0.82   # lift the silhouette a touch so it reads on phones
for k, pk in OPEN.items(): IM[k + '_o'] = patch_on(IM[k], pk)
VINT = {}
for po in (0, 1):
    for so in (0, 1):
        for lk in (0, 1):
            x = IM['v_int']
            if lk: x = patch_on(patch_on(x, 'pang_look'), 'shou_look')
            if po: x = patch_on(x, 'pang_open')
            if so: x = patch_on(x, 'shou_open')
            VINT[(po, so, lk)] = x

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
def panel(src, cx, cy, k, pw, sh=(0, 0)):
    """camera on a drawing for a split-screen panel pw wide (k = source->screen scale)."""
    M = np.array([[k, 0, pw / 2 - k * cx + sh[0]], [0, k, H / 2 - k * cy + sh[1]]], np.float32)
    return cv2.warpAffine(src, M, (pw, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT), M

# ------------------------------------------------------------------ cards, HUD, slides
GOLD = (255, 205, 90, 255); CREAM = (255, 248, 235, 255); DARK = (45, 30, 25, 255); MID = (110, 80, 65, 255)
def card_layer(lines, x, y, w, h, accent=(255, 150, 180)):
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 20, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 20, fill=(255, 250, 242, 238))
        d.rounded_rectangle([x, y, x + 16, y + h], 8, fill=accent + (255,))
        for s, fk, sz, col, dx, dy in lines: d.text((x + 40 + dx, y + dy), s, font=font(fk, sz), fill=col)
    return rgba_layer(dr)
def mk_weight_card():
    def dr(im, d):
        x, y, w, h = 60, 50, 760, 250
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 240), outline=(196, 140, 20, 255), width=5)
        d.text((x + 34, y + 22), '权重', font=font('hira', 66), fill=(196, 140, 20, 255))
        d.text((x + 200, y + 28), 'quánzhòng', font=font('song', 36), fill=(110, 70, 45, 255))
        d.text((x + 200, y + 72), '= model weights (AI)', font=font('song', 28), fill=(110, 80, 60, 255))
        d.line([(x + 30, y + 128), (x + w - 30, y + 128)], fill=(210, 180, 150, 255), width=3)
        d.text((x + 34, y + 144), '体重', font=font('hira', 66), fill=(200, 70, 60, 255))
        d.text((x + 200, y + 150), 'tǐzhòng', font=font('song', 36), fill=(110, 70, 45, 255))
        d.text((x + 200, y + 194), '= body weight (kg)', font=font('song', 28), fill=(110, 80, 60, 255))
    return rgba_layer(dr)
CARD_WEIGHT = mk_weight_card()
def coin(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(245, 195, 60, 255), outline=(150, 100, 10, 255), width=4)
    d.text((cx, cy), '¥', font=font('heavy', int(r * 1.3)), fill=(150, 100, 10, 255), anchor='mm')
def shades(d, cx, cy, s):
    d.rounded_rectangle([cx - s, cy - s * 0.35, cx - s * 0.12, cy + s * 0.35], int(s * 0.2), fill=(20, 20, 25, 255))
    d.rounded_rectangle([cx + s * 0.12, cy - s * 0.35, cx + s, cy + s * 0.35], int(s * 0.2), fill=(20, 20, 25, 255))
    d.line([(cx - s * 0.15, cy - s * 0.15), (cx + s * 0.15, cy - s * 0.15)], fill=(20, 20, 25, 255), width=max(3, int(s * 0.1)))
def mk_touzi_card():
    def dr(im, d):
        x, y, w, h = 60, 50, 780, 270
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 240), outline=(196, 140, 20, 255), width=5)
        d.text((x + 34, y + 20), '投资', font=font('hira', 70), fill=(212, 150, 20, 255))
        d.text((x + 210, y + 22), 'tóuzī', font=font('song', 40), fill=(110, 70, 45, 255)); coin(d, x + 370, y + 46, 26)
        d.text((x + 210, y + 74), '= investment', font=font('song', 30), fill=(110, 80, 60, 255))
        d.line([(x + 690, y + 56), (x + 712, y + 84), (x + 750, y + 32)], fill=(50, 160, 70, 255), width=10, joint='curve')
        d.line([(x + 30, y + 136), (x + w - 30, y + 136)], fill=(210, 180, 150, 255), width=3)
        d.text((x + 34, y + 154), '头子', font=font('hira', 70), fill=(200, 70, 60, 255))
        d.text((x + 210, y + 156), 'tóuzi', font=font('song', 40), fill=(110, 70, 45, 255)); shades(d, x + 380, y + 180, 30)
        d.text((x + 210, y + 208), '= gang boss', font=font('song', 30), fill=(110, 80, 60, 255))
        d.line([(x + 700, y + 160), (x + 745, y + 215)], fill=(210, 50, 45, 255), width=10); d.line([(x + 745, y + 160), (x + 700, y + 215)], fill=(210, 50, 45, 255), width=10)
    return rgba_layer(dr)
CARD_TOUZI = mk_touzi_card()
def mk_cake_card():
    def dr(im, d):
        x, y, w, h = 60, 50, 820, 270
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 240), outline=(196, 140, 20, 255), width=5)
        d.text((x + 34, y + 18), '"piece of cake"', font=font('song', 40), fill=(110, 70, 45, 255))
        d.text((x + 34, y + 72), '一块蛋糕', font=font('hira', 56), fill=(200, 70, 60, 255))
        d.text((x + 300, y + 84), 'yí kuài dàngāo  (literal)', font=font('song', 28), fill=(110, 80, 60, 255))
        d.line([(x + 730, y + 80), (x + 775, y + 130)], fill=(210, 50, 45, 255), width=10); d.line([(x + 775, y + 80), (x + 730, y + 130)], fill=(210, 50, 45, 255), width=10)
        d.line([(x + 30, y + 150), (x + w - 30, y + 150)], fill=(210, 180, 150, 255), width=3)
        d.text((x + 34, y + 166), '小菜一碟', font=font('hira', 56), fill=(50, 150, 70, 255))
        d.text((x + 300, y + 168), 'xiǎocài yì dié', font=font('song', 32), fill=(110, 70, 45, 255))
        d.text((x + 300, y + 210), '= "a small side dish" (easy)', font=font('song', 26), fill=(110, 80, 60, 255))
        d.line([(x + 730, y + 196), (x + 752, y + 224), (x + 790, y + 172)], fill=(50, 160, 70, 255), width=10, joint='curve')
    return rgba_layer(dr)
CARD_CAKE = mk_cake_card()
CARD_REX = card_layer([('???', 'heavy', 70, (200, 160, 60, 255), 0, 10), ('神秘老板', 'hira', 56, DARK, 150, 18),
                       ('mystery boss', 'song', 30, MID, 150, 92)], 70, 60, 520, 150, accent=(40, 40, 50))
LEI_PHOTO = rd(G + 'lei_a.png')[60:420, 590:950]
def mk_lei_card():
    """Siyu's photo card of the client: photo + who he is + why he matters."""
    x, y, w, h = 300, 170, 1320, 600
    def dr(im, d):
        d.rounded_rectangle([x + 10, y + 14, x + w + 10, y + h + 14], 30, fill=(10, 5, 5, 120))
        d.rounded_rectangle([x, y, x + w, y + h], 30, fill=(255, 250, 242, 245), outline=(196, 140, 20, 255), width=6)
        d.rectangle([x + 44, y + 50, x + 504, y + 550], fill=(60, 45, 35, 255))
        d.text((x + 560, y + 52), '雷总', font=font('heavy', 110), fill=(45, 30, 25, 255))
        d.text((x + 830, y + 92), 'Léi zǒng', font=font('song', 44), fill=MID)
        d.text((x + 560, y + 200), '铁拳健身 · 两百家拳馆', font=font('hira', 54), fill=DARK)
        d.text((x + 560, y + 272), 'Iron Fist Fitness · 200 gyms', font=font('song', 34), fill=MID)
        d.line([(x + 560, y + 340), (x + w - 50, y + 340)], fill=(210, 180, 150, 255), width=3)
        d.text((x + 560, y + 372), '我们的第一个', font=font('hira', 58), fill=(196, 140, 20, 255))
        d.text((x + 560, y + 446), '大客户？', font=font('heavy', 66), fill=(196, 140, 20, 255))
        d.text((x + 560, y + 530), 'our first big client?', font=font('song', 32), fill=MID)
    lay = rgba_layer(dr)
    ph = cv2.resize(LEI_PHOTO, (448, 488), interpolation=cv2.INTER_AREA)
    lay[y + 56:y + 544, x + 50:x + 498, :3] = ph; lay[y + 56:y + 544, x + 50:x + 498, 3] = 1.0
    return lay
CARD_LEI = mk_lei_card()
STAMP_C = (630, 650)      # card-space centre: over the photo's lower-right corner (photo x 350-798, y 226-714), well inside the card (x 300-1620, y 170-770)
def _stamp():
    im = Image.new('RGBA', (360, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([20, 20, 340, 130], 18, fill=(255, 250, 242, 200), outline=(200, 60, 50, 255), width=7)
    d.text((180, 75), '约了3个月', font=font('heavy', 54), fill=(200, 60, 50, 255), anchor='mm')
    im = im.rotate(8, resample=Image.BICUBIC, expand=True)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lay.paste(im, (STAMP_C[0] - im.width // 2, STAMP_C[1] - im.height // 2), im)
    return np.array(lay).astype(np.float32) / 255
STAMP = _stamp()
DAY2 = shadowed([('第二天', 'kai', 120, (W * 0.15, H * 0.13), CREAM), ('the next day', 'song', 44, (W * 0.15, H * 0.24), (245, 240, 230, 240))])
DAY2_BG = rgba_layer(lambda im, d: d.rounded_rectangle([90, 50, 500, 300], 26, fill=(15, 15, 25, 150)))
REC_TXT = rgba_layer(lambda im, d: d.text((1742, 44), 'REC', font=font('hira', 40), fill=(255, 255, 255, 240), stroke_width=3, stroke_fill=(0, 0, 0, 150)))
def rec(img, t):
    img = comp(img, REC_TXT, 1.0)
    if (int(t * 1.5) % 2) == 0:
        m = np.zeros((H, W), np.float32); cv2.circle(m, (1716, 68), 17, 1.0, -1, cv2.LINE_AA)
        img = over(img, np.array([0.95, 0.12, 0.12], np.float32), m)
    return img
def hud_layer(lines, x, y, w, h, col=(255, 205, 90), bg=(20, 14, 8)):
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 14, fill=bg + (200,), outline=col + (255,), width=3)
        for (sx, sy) in ((x - 8, y - 8), (x + w + 8, y - 8), (x - 8, y + h + 8), (x + w + 8, y + h + 8)):
            dx = 30 if sx < x else -30; dy = 30 if sy < y else -30
            d.line([(sx, sy), (sx + dx, sy)], fill=col + (255,), width=4); d.line([(sx, sy), (sx, sy + dy)], fill=col + (255,), width=4)
        for s, fk, sz, c, dy in lines: d.text((x + 28, y + dy), s, font=font(fk, sz), fill=c)
    return rgba_layer(dr)
HUD_SLIP = hud_layer([('预测：滑倒 · 咖啡掉落 · 3秒 · 96%', 'hira', 46, (255, 215, 110, 255), 16),
                      ('prediction: slip · coffee falls · in 3 s · 96%', 'song', 26, (240, 225, 190, 255), 80)], 990, 130, 860, 130)

def draw_lantern(d, cx, cy, s, col, w=6, tilt=0.0):
    """Lantern AI logo: a paper-lantern outline with ribs, caps and a tassel."""
    def P(x, y):
        c, sn = math.cos(tilt), math.sin(tilt)
        return (cx + x * c - y * sn, cy + x * sn + y * c)
    body = [P(s * 0.5 * math.sin(math.pi * (0.1 + 0.8 * v)) * (1 if k == 0 else -1), -s * 0.45 + v * s * 0.9) for k in (0, 1) for v in (np.linspace(0, 1, 30) if k == 0 else np.linspace(1, 0, 30))]
    d.line(body + [body[0]], fill=col, width=w, joint='curve')
    for f in (-0.55, -0.2, 0.2, 0.55):
        d.line([P(s * 0.5 * f * math.sin(math.pi * (0.1 + 0.8 * v)), -s * 0.45 + v * s * 0.9) for v in np.linspace(0, 1, 20)], fill=col, width=max(2, w // 2))
    d.line([P(-s * 0.18, -s * 0.5), P(s * 0.18, -s * 0.5)], fill=col, width=w * 2)
    d.line([P(-s * 0.18, s * 0.5), P(s * 0.18, s * 0.5)], fill=col, width=w * 2)
    d.line([P(0, s * 0.52), P(0, s * 0.72)], fill=col, width=w)
def mk_slide(kind):
    sw, sh = 1340, 754
    im = Image.new('RGBA', (sw, sh), (0, 0, 0, 255)); d = ImageDraw.Draw(im)
    for y in range(sh): d.line([(0, y), (sw, y)], fill=(int(18 + 14 * y / sh), int(22 + 16 * y / sh), int(40 + 30 * y / sh), 255))
    if kind == 'lantern':
        draw_lantern(d, 360, 360, 360, (255, 205, 90, 255), 8)
        d.text((640, 250), '灯笼AI', font=font('heavy', 140), fill=(255, 248, 235, 255))
        d.text((646, 430), 'Lantern AI', font=font('song', 54), fill=(255, 215, 120, 255))
        d.text((646, 510), '动作预测 · 看见下一步', font=font('hira', 42), fill=(220, 215, 230, 255))
    return np.array(im.convert('RGB')).astype(np.float32) / 255
SLIDES = {'lantern': mk_slide('lantern')}
HQ_BLUR = cv2.GaussianBlur(cv2.resize(IM['hq_wide'], (W, H)), (0, 0), 14) * 0.45
def slide_frame(kind, t, t0, push=(1.0, 1.04)):
    """the conference-room wall screen, framed full: blurred room behind, a TV bezel, the slide."""
    u = clamp01((t - t0) / 3.0); z = lerp(*push, ease_io(u))
    sl = SLIDES[kind]; sh_, sw_ = sl.shape[:2]
    img = HQ_BLUR.copy()
    canvas = img.copy()
    bx0, by0 = (W - sw_) // 2, 50
    cv2.rectangle(canvas, (bx0 - 22, by0 - 22), (bx0 + sw_ + 22, by0 + sh_ + 22), (0.04, 0.04, 0.05), -1)
    canvas[by0:by0 + sh_, bx0:bx0 + sw_] = sl
    gl = np.zeros((H, W), np.float32); cv2.line(gl, (bx0 + 200, by0), (bx0 + 700, by0 + sh_), 1.0, 160)
    canvas = canvas + cv2.GaussianBlur(gl, (0, 0), 60)[..., None] * 0.05
    M = np.float32([[z, 0, W / 2 * (1 - z)], [0, z, (by0 + sh_ / 2) * (1 - z)]])
    return cv2.warpAffine(canvas, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

def paste(img, rgb, a, x, y, scale=1.0, rot=0.0):
    """rigid cutout composite at (x, y) = centre (scale / rotation about the centre)."""
    h, w = rgb.shape[:2]
    M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, scale); M[0, 2] += x - w / 2; M[1, 2] += y - h / 2
    r = cv2.warpAffine(rgb, M, (W, H), flags=cv2.INTER_LINEAR)
    al = cv2.warpAffine(a[..., 0] if a.ndim == 3 else a, M, (W, H), flags=cv2.INTER_LINEAR)[..., None]
    return img * (1 - al) + r * al

# guard's coffee cup: the key's cup is half covered by his fingers, so the falling cup is a clean drawn sprite in the same design
# (white tapered paper cup, grey lid, ink outline), binary alpha.
def _cup():
    S = 4; w, h = 64 * S, 96 * S
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    body = [(8 * S, 18 * S), (56 * S, 18 * S), (50 * S, 92 * S), (14 * S, 92 * S)]
    d.polygon(body, fill=(222, 220, 214, 255), outline=(40, 36, 34, 255), width=2 * S)
    d.polygon([(40 * S, 20 * S), (54 * S, 20 * S), (49 * S, 90 * S), (38 * S, 90 * S)], fill=(190, 188, 184, 255))
    d.line([(14 * S, 26 * S), (17 * S, 86 * S)], fill=(250, 250, 248, 255), width=3 * S)
    d.rounded_rectangle([3 * S, 8 * S, 61 * S, 20 * S], 4 * S, fill=(176, 176, 182, 255), outline=(40, 36, 34, 255), width=2 * S)
    d.rounded_rectangle([10 * S, 2 * S, 54 * S, 10 * S], 3 * S, fill=(200, 200, 206, 255), outline=(40, 36, 34, 255), width=2 * S)
    im = im.resize((64, 96), Image.LANCZOS); a = np.array(im).astype(np.float32) / 255
    return a[..., :3], _bin_alpha(a[..., 3] > 0.5, 0.7)
CUP_RGB, CUP_A = _cup()

# Lei wireframe (gold edges, masked to his body) for the scan
def _edges(img, fgp, lo=35, hi=95):
    g = cv2.GaussianBlur(cv2.cvtColor((img * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY), (0, 0), 1.5)
    e = cv2.Canny(g, lo, hi).astype(np.float32) / 255
    fg = cv2.imread(fgp, 0) > 127
    fg = cv2.dilate(fg.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32)
    return e * fg
GOLDC = np.array([1.0, 0.8, 0.35], np.float32)

def holo_layer(t, cx, cy, s, a=1.0, flare=0.0):
    """gold wireframe lantern hologram rising from (cx, cy) (screen px), height ~ s. (from scene 2)"""
    m = np.zeros((H, W), np.float32); beam = np.zeros((H, W), np.float32)
    top = cy - s
    cv2.fillPoly(beam, [np.array([[cx - 14, cy], [cx + 14, cy], [cx + s * 0.42, top + s * 0.1], [cx - s * 0.42, top + s * 0.1]], np.int32)], 1.0)
    rot = twos(t) * 1.6; rx, ry = s * 0.32, s * 0.07; cyc = top + s * 0.45
    for i in range(7):
        ph = rot + i * math.pi / 7; pts = []
        for k in range(25):
            v = k / 24; yv = cyc - s * 0.32 + v * s * 0.64
            r = rx * math.sin(math.pi * (0.12 + 0.76 * v)) * 1.05
            pts.append([cx + r * math.cos(ph), yv + ry * 0.4 * math.sin(ph)])
        cv2.polylines(m, [np.array(pts, np.int32)], False, 0.85, 2, cv2.LINE_AA)
    for k in range(6):
        v = (k + 0.5) / 6; yv = cyc - s * 0.32 + v * s * 0.64
        r = rx * math.sin(math.pi * (0.12 + 0.76 * v)) * 1.05
        cv2.ellipse(m, (int(cx), int(yv)), (int(r), int(max(2, ry * 0.5))), 0, 0, 360, 0.9, 2, cv2.LINE_AA)
    cv2.ellipse(m, (int(cx), int(cyc - s * 0.34)), (int(rx * 0.4), int(ry * 0.3)), 0, 0, 360, 1.0, 3, cv2.LINE_AA)
    cv2.ellipse(m, (int(cx), int(cyc + s * 0.34)), (int(rx * 0.4), int(ry * 0.3)), 0, 0, 360, 1.0, 3, cv2.LINE_AA)
    yy = (twos(t) * 0.8) % 1.0
    cv2.line(m, (int(cx - rx * 1.2), int(cyc - s * 0.32 + yy * s * 0.64)), (int(cx + rx * 1.2), int(cyc - s * 0.32 + yy * s * 0.64)), 1.0, 2, cv2.LINE_AA)
    beam = cv2.GaussianBlur(beam, (0, 0), 18) * (0.22 + 0.4 * flare)
    glow = cv2.GaussianBlur(m, (0, 0), 6) * 1.2
    return np.clip((m + glow) * a * (1 + 1.5 * flare) + beam * a, 0, 1)

# ------------------------------------------------------------------ small FX
def shell(img, x, y, s, rot):
    """a black-and-white striped sunflower seed shell (opaque)."""
    m = np.zeros((H, W), np.float32); st = np.zeros_like(m)
    cv2.ellipse(m, (int(x), int(y)), (max(2, int(s)), max(1, int(s * 0.45))), rot, 0, 360, 1.0, -1, cv2.LINE_AA)
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    for f in (-0.18, 0.18):
        cv2.line(st, (int(x - c * s * 0.8 - sn * s * f), int(y - sn * s * 0.8 + c * s * f)), (int(x + c * s * 0.8 - sn * s * f), int(y + sn * s * 0.8 + c * s * f)), 1.0, max(1, int(s * 0.12)), cv2.LINE_AA)
    img = over(img, np.array([0.08, 0.08, 0.09], np.float32), m)
    return over(img, np.array([0.85, 0.85, 0.8], np.float32), st * m)
def shell_arc(img, t, t0, p0, p1, h, dur, s, seed=0):
    u = (t - t0) / dur
    if u < 0: return img
    u = min(u, 1.0)
    x = lerp(p0[0], p1[0], u); y = lerp(p0[1], p1[1], u) - h * 4 * u * (1 - u)
    return shell(img, x, y, s, (seed * 50 + 720 * u * (1 if u < 1 else 0)) % 360)
def monitors(img, M, t):
    """blank van monitors get scanlines + live audio waveforms (screen-only change)."""
    rects = [(532, 84, 684, 190), (698, 84, 860, 190), (872, 84, 1030, 190), (532, 206, 684, 306), (698, 206, 860, 306), (872, 206, 1030, 306)]
    m = np.zeros((H, W), np.float32); r = np.random.default_rng(fr(twos(t)))
    for i, (x0, y0, x1, y1) in enumerate(rects):
        if i in (1, 4):
            pts = []
            for k in range(40):
                xx = x0 + 10 + (x1 - x0 - 20) * k / 39
                yy = (y0 + y1) / 2 + (y1 - y0) * 0.3 * math.sin(k * 0.9 + twos(t) * 9 + i) * r.uniform(0.2, 1)
                pts.append(pt(M, xx, yy))
            cv2.polylines(m, [np.array(pts, np.int32)], False, 1.0, 2, cv2.LINE_AA)
        elif i == 2:
            sx, sy = pt(M, x0 + 18, y0 + 18)
            if int(t * 1.5) % 2 == 0: cv2.circle(m, (int(sx), int(sy)), 6, 1.0, -1, cv2.LINE_AA)
    return over(img, np.array([0.75, 0.95, 1.0], np.float32), m * 0.9)
def sparkle_glint(img, x, y, t, t0, s=60):
    u = (t - t0) / 0.45
    if u < 0 or u > 1: return img
    m = np.zeros((H, W), np.float32); star(m, x, y, s * math.sin(math.pi * u), 0.3)
    img = over(img, np.array([1, 0.95, 0.8], np.float32), cv2.GaussianBlur(m, (0, 0), 6) * 0.8)
    return over(img, np.ones(3, np.float32), m)
def money_marks(img, x, y, t):
    """little rubbing arcs + a coin glint beside the 'money' fingers."""
    m = np.zeros((H, W), np.float32); j = (fr(twos(t)) // 2) % 2
    for i, r0 in enumerate((40, 62)):
        cv2.ellipse(m, (int(x), int(y)), (r0 + 4 * j, int(r0 * 0.45)), -20, 200 + 15 * j, 300 + 15 * j, 1.0, 5, cv2.LINE_AA)
    return over(img, np.array([1, 0.92, 0.6], np.float32), m)
def splash_brown(img, t, t0, ox, oy, n=36, seed=4, s=1.0):
    u = t - t0
    if u < 0 or u > 0.55: return img
    r = np.random.default_rng(seed); m = np.zeros((H, W), np.float32)
    for i in range(n):
        ang = math.radians(-90 + r.normal(0, 55)); sp = r.uniform(400, 1100) * s
        x = ox + math.cos(ang) * sp * u; y = oy + math.sin(ang) * sp * u + 2200 * u * u
        if y > oy + 20: continue
        cv2.circle(m, (int(x), int(y)), int(r.uniform(4, 11) * s), 1.0, -1, cv2.LINE_AA)
    img = over(img, np.array([0.25, 0.13, 0.06], np.float32), cv2.dilate(m, np.ones((3, 3), np.uint8)))
    return over(img, np.array([0.55, 0.33, 0.16], np.float32), cv2.GaussianBlur(m, (0, 0), 0.7))
def puddle(img, ox, oy, k, s=1.0):
    if k <= 0: return img
    m = np.zeros((H, W), np.float32); rg = np.random.default_rng(3)
    rx, ry = 190 * s * ease_out(k), 46 * s * ease_out(k)
    cv2.ellipse(m, (int(ox), int(oy)), (int(rx), int(ry)), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
    for i in range(6):
        a = rg.uniform(0, 2 * math.pi)
        cv2.circle(m, (int(ox + math.cos(a) * rx * 0.9), int(oy + math.sin(a) * ry * 0.9)), int(rg.uniform(18, 34) * s * ease_out(k)), 1.0, -1, cv2.LINE_AA)
    img = over(img, np.array([0.22, 0.11, 0.05], np.float32), cv2.GaussianBlur(m, (0, 0), 1.0) * 0.95)
    hi = np.zeros_like(m); cv2.ellipse(hi, (int(ox - rx * 0.3), int(oy - ry * 0.2)), (int(rx * 0.3), int(ry * 0.15)), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
    return over(img, np.array([0.7, 0.5, 0.35], np.float32), cv2.GaussianBlur(hi, (0, 0), 3) * m * 0.6)
def thought_frame(img, t, col=(1, 0.95, 0.98)):
    """fantasy framing: soft cloud vignette ring (drawn over the frame edges, nothing in the drawing moves)."""
    fill, out = cloud_bubble(W / 2, H / 2, W * 0.47, H * 0.44, seed=6)
    ring = 1 - cv2.GaussianBlur(fill, (0, 0), 3)
    img = over(img, np.array(col, np.float32), ring * 0.92)
    return over(img, np.array([0.55, 0.45, 0.6], np.float32), out * 0.6)
def grain(img, t, a=0.06):
    r = np.random.default_rng(fr(twos(t)) + 77)
    n = cv2.resize(r.normal(0, 1, (H // 3, W // 3)).astype(np.float32), (W, H))
    return np.clip(img + n[..., None] * a, 0, 1)

# ------------------------------------------------------------------ shots: spy van
def S_van(t, t0):
    u = U('van', t)
    img, M = view(IM['v_ext'], lerp(740, 760, u), lerp(560, 540, u), lerp(1.02, 1.12, u))
    for i, ts in enumerate((0.55, 0.95, 1.3)):   # shells flicked out of the cracked rear window onto the pile
        img = shell_arc(img, t, t0 + ts, pt(M, 1110, 470), pt(M, 790 + 25 * i, 772), 70, 0.45, 9 * M[0, 0], seed=i)
    return img
def S_vint(t, t0, lidp=None, lids=None, cx=760, cy=440, z=(1.0, 1.04), look=False):
    u = (t - t0) / max(0.1, shot_end(shot_at(t)[0]) - t0)
    src = VINT[(int(flap(lidp, t)), int(flap(lids, t)), int(look))]
    img, M = view(src, cx, cy, lerp(*z, ease_io(u)))
    img = monitors(img, M, t)
    return img, M
def S_vint_wide(t, t0):
    img, M = S_vint(t, t0)
    tc = t0 + 0.3   # Fat Bro cracks a seed: shell pops off his lips onto the desk
    img = shell_arc(img, t, tc, pt(M, 425, 330), pt(M, 330, 835), 60, 0.42, 8 * M[0, 0], seed=3)
    if 0 <= t - tc < 0.25: img = emph_marks(img, *pt(M, 470, 300), 60, t, 1.0, col=(1, 1, 1))
    return img
def S_shou(t, t0): return S_vint(t, t0, lids='029', cx=1140, cy=330, z=(1.75, 1.82))[0]
def S_shou2(t, t0): return S_vint(t, t0, lids='031b', cx=1140, cy=330, z=(1.8, 1.86))[0]
def S_pang(t, t0):
    img, M = S_vint(t, t0, lidp='030', cx=440, cy=320, z=(1.7, 1.8))
    tw = L['030'] + wt('030', '很')
    if t > tw: img = comp(img, rgba_layer(lambda im, d: None), 0)   # (placeholder no-op)
    return img
def split_frame(left, right):
    img = np.concatenate([left, right], 1)
    img[:, 954:966] = np.array([0.95, 0.93, 0.88], np.float32)
    return img
def monitors_panel(p, M, t):
    full = np.zeros((H, W, 3), np.float32); full[:, :p.shape[1]] = p
    return monitors(full, M, t)[:, :p.shape[1]]
WRITE_D = 0.7
def S_file(t, t0):
    u = U('file', t)
    src = IM['v_file']
    img, M = view(src, lerp(860, 900, u), lerp(420, 400, u), lerp(1.35, 1.5, u))
    k = clamp01((t - WRITE0) / WRITE_D)
    if k > 0:
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        x, y = pt(M, 878, 340); d.text((x, y), '80kg', font=font('kai', int(52 * M[0, 0])), fill=(25, 35, 90, 255))
        a = np.array(lay).astype(np.float32) / 255
        x1 = int(x + (pt(M, 1000, 0)[0] - x) * k); a[:, x1:] = 0
        img = comp(img, a, 1.0)
        if k >= 1 and t - WRITE0 - WRITE_D > 0.15:   # confident circle
            c = clamp01((t - WRITE0 - WRITE_D - 0.15) / 0.3); m = np.zeros((H, W), np.float32)
            cx, cy = pt(M, 935, 372)
            cv2.ellipse(m, (int(cx), int(cy)), (int(100 * M[0, 0]), int(42 * M[0, 0])), -4, 0, 360 * c, 1.0, max(2, int(4 * M[0, 0])), cv2.LINE_AA)
            img = over(img, np.array([0.1, 0.14, 0.35], np.float32), m)
    return img
# ------------------------------------------------------------------ shots: Iron Fist HQ
THUDS = [HQ0 + 0.15, HQ0 + 0.6]
def S_hq(t, t0):
    u = U('hq', t)
    sh = (0, 0)
    for b in THUDS: s_ = shake(t, b, 6, 0.18, int(b * 10)); sh = (sh[0] + s_[0], sh[1] + s_[1])
    img, M = view(IM['hq_wide'], lerp(800, 820, u), lerp(560, 540, u), lerp(1.0, 1.08, u), sh=sh)
    return img
def S_lei(t, t0):
    u = U('lei', t)
    img, M = view(talk('lei_a', '033', t), 770, lerp(470, 440, u), lerp(1.05, 1.14, u))
    tz = L['033']
    if 0 <= t - tz < 0.3: img = emph_marks(img, *pt(M, 640, 560), 80, t, 1 - (t - tz) / 0.3, col=(1, 1, 1))   # wrap snap
    return img
def S_siyu(t, t0, lid, z=(1.12, 1.18), card=None, card_xy=(470, 185)):
    u = (t - t0) / max(0.1, shot_end(shot_at(t)[0]) - t0)
    img, M = view(talk('siyu_seat', lid, t), lerp(820, 830, ease_io(u)), 420, lerp(*z, ease_io(u)))
    if card is not None:
        k = back_out(clamp01((t - t0 - 0.25) / 0.22))
        img = comp(img, card, min(1, k * 1.5), scale=0.9 + 0.1 * k, cx=card_xy[0], cy=card_xy[1])
    return img
def S_pitch(t, t0, lid, z=(1.1, 1.16), cx=(760, 760)):
    u = (t - t0) / max(0.1, shot_end(shot_at(t)[0]) - t0)
    img, M = view(talk('logan_pitch', lid, t), lerp(*cx, ease_io(u)), 420, lerp(*z, ease_io(u)))
    return img, M
def S_pitch2(t, t0):
    # 4.6 s line: medium for 对对对/投资, hard punch-in at 我们的技术 (no single hold > 3 s)
    tc = L['041a'] + wt('041a', '我们') - 0.08   # v4voice test: was + 1.70 (the Azure take's 我们 at 1.78)
    if t < tc:
        u = (t - t0) / max(0.1, tc - t0)
        img, M = view(talk('logan_pitch', '041a', t), 760, 420, lerp(1.06, 1.10, ease_io(u)))
    else:
        u = (t - tc) / max(0.1, shot_end('pitch2') - tc)
        img, M = view(talk('logan_pitch', '041a', t), lerp(770, 765, ease_io(u)), lerp(345, 335, ease_io(u)), lerp(1.45, 1.56, ease_io(u)))
    return img
def S_slide1(t, t0):
    img = slide_frame('lantern', t, t0)
    if t - t0 < 0.12: img = flash(img, 0.25, (1, 0.95, 0.85))
    return img
def S_lecu(t, t0, lid):
    u = (t - t0) / max(0.1, shot_end(shot_at(t)[0]) - t0)
    img, M = view(talk('lei_ecu', lid, t), 780, lerp(520, 480, ease_io(u)), lerp(1.0, 1.08, ease_io(u)))
    return img
def S_shady(t, t0):
    u = U('shady', t)
    img, M = view(talk('logan_shady', '040', t), lerp(720, 700, u), 470, lerp(1.08, 1.14, u))
    img = money_marks(img, *pt(M, 520, 470), t)
    img = sparkle_glint(img, *pt(M, 600, 300), t, t0 + 0.2, 60)
    return img
def S_boss(t, t0):
    u = U('boss', t)
    img, M = view(IM['lei_boss'], 770, lerp(350, 330, u), lerp(1.4, 1.46, u))
    g = img.mean(2, keepdims=True); img = np.clip((img * 0.35 + g * np.array([1.0, 0.82, 0.6], np.float32) * 0.75) * 1.45, 0, 1)
    img = grain(img, t, 0.05)
    img = vig(img, 0.55)
    img[:96] = 0; img[-96:] = 0
    k = clamp01((t - t0) / 0.2)
    if t - t0 < 0.1: img = flash(img, 0.3)
    return img * (0.4 + 0.6 * k)
def S_cake(t, t0):
    u = U('cake', t)
    img, M = view(IM['cake'], lerp(760, 780, u), 480, lerp(1.05, 1.12, u))
    m = np.zeros((H, W), np.float32)   # candle flames flicker (glow only, on twos)
    for (x, y) in [(653, 410), (713, 425), (781, 438), (856, 433), (937, 445), (1029, 478)]:
        sx, sy = pt(M, x, y); cv2.circle(m, (int(sx), int(sy)), int(26 + 6 * math.sin(twos(t) * 17 + x)), 1.0, -1, cv2.LINE_AA)
    img = img + cv2.GaussianBlur(m, (0, 0), 14)[..., None] * np.array([1, 0.7, 0.3], np.float32) * 0.25
    img = sparkles(img, t, 14, 41, (200, 100, 1700, 800), 10, 30, (1, 0.9, 0.95))
    return thought_frame(np.clip(img, 0, 1), t)
DEV_LENS = (850, 462)
def S_dev(t, t0):
    tt = t - t0; u = U('dev', t)
    img, M = view(IM['dev_table'], lerp(860, 850, u), lerp(560, 500, u), lerp(1.1, 1.2, u))
    if tt < 0.35: img = emph_marks(img, *pt(M, 975, 715), 70, t, 1.0 - tt / 0.35, col=(1, 0.95, 0.8))   # cable click
    rise = ease_out(clamp01((tt - 0.6) / 0.7))
    lx, ly = pt(M, *DEV_LENS)
    if rise > 0: img = img + holo_layer(t, lx, ly - 8, 520 * M[0, 0] * rise / 1.2, rise)[..., None] * GOLDC
    if 0.6 <= tt < 0.7: img = flash(img, 0.2, (1, 0.9, 0.6))
    return np.clip(img, 0, 1)
# ------------------------------------------------------------------ v3 demo: the assistant, the gold ghost slip, the real slip
# All three assistant keys share one camera (slip keys aligned to asst_walk by one global homography, prep_slip.py).
# The ghost = the slip keys' own line art (Canny edges inside the person mask) drawn as a gold hologram over the walk key:
# nothing in any drawing is warped; the real slip is hard cuts between drawn keys with one 2-frame smear.
IM['asst_slip1'] = rd(G + 'asst_slip1a.png'); IM['asst_slip2'] = rd(G + 'asst_slip2a.png')
def _mask(k, img):
    m = cv2.imread(G + f'layers/m_asst_{k}.png', 0) > 127
    refl = (img[..., 0] > 0.42) & (img[..., 2] < 0.4) & (img[..., 0] - img[..., 2] > 0.18)   # orange floor reflections are not him
    refl[:690] = False
    m = m & ~cv2.dilate(refl.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    return cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2)
AM = {k: _mask(k, IM['asst_' + k]) for k in ('walk', 'slip1', 'slip2')}
def _edges_m(img, m, lo=45, hi=120):
    g = cv2.GaussianBlur(cv2.cvtColor((img * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY), (0, 0), 1.3)
    return cv2.Canny(g, lo, hi).astype(np.float32) / 255 * (m > 0.5)
AE = {'walk': _edges_m(IM['asst_walk'], AM['walk']), 'slip1': _edges_m(IM['asst_slip1'], AM['slip1']), 'slip2': _edges_m(IM['asst_slip2'], AM['slip2'])}
CUP_LAND = (1020, 880)                 # where the cup lands upside down (walk/slip2 px, floor level)
ASST_VIEW = dict(cx=760, cy=560)
def ghost(img, M, k, a=1.0, fill=0.22):
    """gold hologram of pose k (source-space edges + soft fill) in screen space."""
    e = cv2.warpAffine(AE[k], M, (W, H)); m = cv2.warpAffine(AM[k], M, (W, H))
    glow = cv2.GaussianBlur(e, (0, 0), 4)
    img = img + (m * fill + e * 0.95 + glow * 0.9)[..., None] * GOLDC * a
    return np.clip(img, 0, 1)
def ghost_smear(img, M, a=1.0):
    """2-frame smear between ghost keys: both poses stretched along the fall (directional blur of the gold lines only)."""
    e = np.maximum(cv2.warpAffine(AE['slip1'], M, (W, H)), cv2.warpAffine(AE['slip2'], M, (W, H)))
    ker = np.zeros((41, 41), np.float32); cv2.line(ker, (5, 5), (35, 35), 1.0, 1); ker /= ker.sum()
    s = cv2.filter2D(e, -1, ker) * 6
    return np.clip(img + (np.clip(s, 0, 1) * 0.8 + cv2.GaussianBlur(s, (0, 0), 6) * 0.6)[..., None] * GOLDC * a, 0, 1)
def floor_ring(img, M, t, a=1.0, pulse=True, col=GOLDC):
    x, y = pt(M, *CUP_LAND); s = M[0, 0]
    k = 1 + (0.06 * math.sin(twos(t) * 9) if pulse else 0)
    m = np.zeros((H, W), np.float32)
    cv2.ellipse(m, (int(x), int(y)), (int(120 * s * k), int(32 * s * k)), 0, 0, 360, 1.0, max(2, int(5 * s)), cv2.LINE_AA)
    cv2.ellipse(m, (int(x), int(y)), (int(70 * s * k), int(18 * s * k)), 0, 0, 360, 1.0, max(1, int(3 * s)), cv2.LINE_AA)
    for sx in (-1, 1): cv2.line(m, (int(x + sx * 150 * s), int(y)), (int(x + sx * 125 * s), int(y)), 1.0, max(2, int(4 * s)), cv2.LINE_AA)
    return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 6) * 1.2)[..., None] * col * a, 0, 1)
def ghost_splash(img, M, t, t0):
    """gold particle splash where the ghost cup lands."""
    u = t - t0
    if u < 0 or u > 0.5: return img
    x0, y0 = pt(M, *CUP_LAND); r = np.random.default_rng(9); m = np.zeros((H, W), np.float32)
    for i in range(26):
        ang = math.radians(-90 + r.normal(0, 60)); sp = r.uniform(250, 700) * M[0, 0]
        x = x0 + math.cos(ang) * sp * u; y = y0 + math.sin(ang) * sp * u + 1800 * u * u * M[0, 0]
        if y > y0 + 10: continue
        cv2.circle(m, (int(x), int(y)), max(2, int(r.uniform(3, 7) * M[0, 0])), 1.0, -1, cv2.LINE_AA)
    return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 4))[..., None] * GOLDC, 0, 1)
def scan_reveal(img, M, tt, k='walk', t_on=0.25, dur=0.7):
    """the Lantern's light sweeps left->right; behind the sweep the assistant is a gold wireframe."""
    sw = clamp01((tt - t_on) / dur)
    if sw <= 0: return img
    e = cv2.warpAffine(AE[k], M, (W, H)); m = cv2.warpAffine(AM[k], M, (W, H))
    xx = np.arange(W, dtype=np.float32)[None, :]
    rev = np.clip((sw * (W + 200) - xx) / 140, 0, 1)
    img = img * (1 - 0.25 * (m * rev)[..., None]) + ((e * 0.95 + cv2.GaussianBlur(e, (0, 0), 3) * 0.6) * rev)[..., None] * GOLDC
    if sw < 1:
        lx = sw * (W + 200) - 70; b = np.zeros((H, W), np.float32); cv2.line(b, (int(lx), 0), (int(lx), H), 1.0, 5, cv2.LINE_AA)
        img = img + cv2.GaussianBlur(b, (0, 0), 10)[..., None] * GOLDC * 0.9
    return np.clip(img, 0, 1)
def S_asst(t, t0):
    tt = t - t0; u = U('asst', t)
    img, M = view(IM['asst_walk'], 768, lerp(468, 478, u), lerp(1.0, 1.03, u))
    img = scan_reveal(img, M, tt, t_on=SCAN_ON, dur=SCAN_DUR)
    g0, gs, gl = GHOST0 - t0, GSMEAR0 - t0, GLAND0 - t0
    if tt >= g0 - 0.12:                                   # the ghost steps out ahead of him
        if tt < g0: img = ghost(img, M, 'walk', 0.6 * (tt - g0 + 0.12) / 0.12, 0.1)
        elif tt < gs and int((tt - g0) * 12) == 0: img = ghost(img, M, 'walk', 0.75, 0.12)   # ghost steps forward first
        elif tt < gs: img = ghost(img, M, 'slip1', 0.9)
        elif tt < gl: img = ghost_smear(img, M, 0.9)
        else:
            img = ghost(img, M, 'slip2', 0.85 + 0.1 * math.sin(twos(t) * 8), 0.07)
            img = ghost_splash(img, M, t, GLAND0)
            img = floor_ring(img, M, t, smooth((tt - gl) / 0.2))
            k = back_out(clamp01((tt - gl - 0.12) / 0.22))
            img = comp(img, HUD_SLIP, min(1, k * 1.5), scale=0.9 + 0.1 * k, cx=1420, cy=195)
    return img
def S_frown(t, t0):
    u = U('frown', t)
    img, M = view(talk('lei_frown', '044a', t), lerp(770, 775, u), lerp(470, 430, ease_io(u)), lerp(1.05, 1.16, ease_io(u)))
    m = np.zeros((H, W), np.float32); x, y = pt(M, 770, 1060)     # hologram light from below, breathing
    cv2.ellipse(m, (int(x), int(y)), (int(520 * M[0, 0]), int(260 * M[0, 0])), 0, 0, 360, 1.0, -1)
    img = np.clip(img + cv2.GaussianBlur(m, (0, 0), 90)[..., None] * GOLDC * (0.08 + 0.04 * math.sin(twos(t) * 7)), 0, 1)
    tq = L['044a'] + 0.25
    if t > tq: img = qmark(img, *pt(M, 1060, 170), 110 * back_out(clamp01((t - tq) / 0.2)), 1.0)
    return img
def S_finger(t, t0):
    tt = t - t0; u = U('finger', t)
    img, M = view(talk('logan_finger', '044b', t), lerp(800, 790, u), lerp(470, 440, ease_io(u)), lerp(1.08, 1.16, ease_io(u)))
    img = sparkle_glint(img, *pt(M, 484, 338), t, t0 + 0.1, 70)
    return img
def S_real(t, t0):
    tt = t - t0; u = U('real', t)
    img, M = view(IM['asst_walk'], 780, 478, lerp(1.015, 1.02, u))
    img = floor_ring(img, M, t, 0.9)                     # the predicted spot is still marked on the floor
    n = 3 - min(2, int(tt / COUNT_STEP))
    img = comp(img, rgba_layer(lambda im, d: d.text((1716, 210), str(n), font=font('heavy', 120), fill=(255, 215, 110, 230), anchor='mm', stroke_width=4, stroke_fill=(40, 25, 5, 200))), 1.0)
    return img
SLIP_V = (780, 478, 1.02)
def S_slip1(t, t0):
    tt = t - t0
    img, M = view(IM['asst_slip1'], *SLIP_V, sh=shake(t, t0, 9, 0.25, 4))
    img = floor_ring(img, M, t, 0.9)
    if tt < 0.3: img = emph_marks(img, *pt(M, 620, 120), 90, t, 1.0, col=(1, 1, 1))
    m, c = focus_lines(t, 70, (0.62, 0.55), (1, 1, 1), 0.35, seed=8); img = over(img, c, m)
    return img
def S_smear(t, t0):
    """2-frame smear: key 1's figure dragged along the fall over its own background (opaque, no blend with key 2 = no see-through double)."""
    k1 = IM['asst_slip1']
    ker = np.zeros((61, 61), np.float32); cv2.line(ker, (30, 30), (44, 58), 1.0, 3); ker /= ker.sum()   # one-sided drag down-right
    fs = cv2.filter2D(k1, -1, ker)
    mu = np.clip(cv2.filter2D(AM['slip1'], -1, ker) * 2.2, 0, 1)[..., None]
    src = k1 * (1 - mu) + fs * mu
    img, M = view(src, *SLIP_V)
    m, c = speed_lines_h(t, 40, 0.5, seed=12); img = over(img, c, m * 0.6)
    return img
def S_slip2(t, t0):
    tt = t - t0; u = U('slip2', t)
    img, M = view(IM['asst_slip2'], lerp(SLIP_V[0], 800, u), lerp(SLIP_V[1], 520, u), lerp(SLIP_V[2], 1.12, u), sh=shake(t, t0, 14, 0.3, 6))
    x, y = pt(M, CUP_LAND[0], CUP_LAND[1] - 40)
    img = splash_brown(img, t, t0, x, y, 40, 7, 1.2 * M[0, 0])
    if tt < 0.1: img = flash(img, 0.25)
    img = floor_ring(img, M, t, 1.0 if tt > 0.15 else 0.0, pulse=False)
    if tt > 0.15 and int(twos(t) * 8) % 2 == 0: img = floor_ring(img, M, t, 0.5, pulse=False, col=np.array([1, 1, 1], np.float32))
    if tt < 0.35: img = emph_marks(img, *pt(M, 1020, 700), 90, t, 1.0, col=(1, 1, 1))
    return img
SBS_LBL = rgba_layer(lambda im, d: (d.text((490, 96), '预测  PREDICTION', font=font('hira', 46), fill=(255, 215, 110, 255), anchor='mm', stroke_width=3, stroke_fill=(20, 12, 4, 200)),
                                    d.text((1430, 96), '现实  REALITY', font=font('hira', 46), fill=(245, 245, 250, 255), anchor='mm', stroke_width=3, stroke_fill=(20, 12, 4, 200))))
SBS_OK = rgba_layer(lambda im, d: (d.rounded_rectangle([700, 930, 1220, 1040], 22, fill=(20, 14, 6, 210), outline=(255, 215, 110, 255), width=4),
                                   d.text((960, 985), '吻合 · MATCH', font=font('heavy', 56), fill=(255, 215, 110, 255), anchor='mm')))
def _panel(src, k, cx, cy, pw=W // 2):
    M = np.float32([[k, 0, pw / 2 - k * cx], [0, k, 600 - k * cy]])
    return cv2.warpAffine(src, M, (pw, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=(0.03, 0.03, 0.04)), M
def S_sbs(t, t0):
    """split screen: the gold ghost's landing pose vs the real landing, same framing, both ringed."""
    tt = t - t0; u = U('sbs', t)
    k = lerp(0.93, 0.97, u); cx, cy = 680, 690
    real, M = _panel(IM['asst_slip2'], k, cx, cy)
    gh = np.zeros((H, W // 2, 3), np.float32) + np.array([0.03, 0.035, 0.06], np.float32)   # hologram display: dark grid
    for gx in range(0, W // 2, 60): gh[:, gx:gx + 1] += np.array([0.05, 0.04, 0.015], np.float32)
    for gy in range(0, H, 60): gh[gy:gy + 1] += np.array([0.05, 0.04, 0.015], np.float32)
    e = cv2.warpAffine(AE['slip2'], M, (W // 2, H)); m = cv2.warpAffine(AM['slip2'], M, (W // 2, H))
    gh = np.clip(gh + (cv2.GaussianBlur(m, (0, 0), 6) * 0.08 + e * 1.1 + cv2.GaussianBlur(e, (0, 0), 4) * 0.9)[..., None] * GOLDC, 0, 1)
    def ring(img, M):
        x, y = pt(M, *CUP_LAND); r = np.zeros(img.shape[:2], np.float32)
        cv2.ellipse(r, (int(x), int(y)), (int(120 * k), int(32 * k)), 0, 0, 360, 1.0, 4, cv2.LINE_AA)
        cv2.ellipse(r, (int(x), int(y)), (int(70 * k), int(18 * k)), 0, 0, 360, 1.0, 3, cv2.LINE_AA)
        return np.clip(img + (r + cv2.GaussianBlur(r, (0, 0), 5))[..., None] * GOLDC, 0, 1)
    img = np.concatenate([ring(gh, M), ring(real, M)], 1)
    img[:, W // 2 - 4:W // 2 + 4] = GOLDC
    img = comp(img, SBS_LBL, 1.0)
    if tt < 0.1: img = flash(img, 0.2, (1, 0.9, 0.6))
    kk = back_out(clamp01((tt - 0.6) / 0.25))
    return comp(img, SBS_OK, min(1, kk * 1.5), scale=1.3 - 0.3 * kk, cx=960, cy=985)
WOW_FG = cv2.GaussianBlur((cv2.imread(G + 'layers/fg_lei_wow.png', 0) > 127).astype(np.float32), (0, 0), 2)
def S_wow(t, t0, vw=None):
    """45b anime happy-surprised: hard cut, sparkle burst + rays behind him (masked to the background), shimmering star eyes."""
    tt = t - shot_start('wow'); u = U('wow', t)
    if vw is None: img, M = view(IM['lei_wow'], 770, lerp(430, 410, u), lerp(1.08, 1.14, u), sh=shake(t, t0, 8, 0.25, 3))
    else: img, M = vw
    fgm = cv2.warpAffine(WOW_FG, M, (W, H))
    cx_, cy_ = pt(M, 840, 230)
    rays = np.zeros((H, W), np.float32); r = np.random.default_rng(fr(twos(t)) + 5)
    for i in range(28):
        a = 2 * math.pi * i / 28 + twos(t) * 0.4; L_ = 1500
        a2 = a + 0.05
        cv2.fillConvexPoly(rays, np.array([[cx_, cy_], [cx_ + math.cos(a) * L_, cy_ + math.sin(a) * L_], [cx_ + math.cos(a2) * L_, cy_ + math.sin(a2) * L_]], np.int32), 1.0, cv2.LINE_AA)
    burst = smooth(tt / 0.15)
    img = img + (rays * (1 - fgm) * 0.22 * burst)[..., None] * np.array([1, 0.85, 0.55], np.float32)
    img = sparkles(np.clip(img, 0, 1), t, 30, 61, (100, 60, W - 100, H - 200), 14, 46, (1, 0.95, 0.8))
    for ex, ey in ((775, 197), (865, 197)):               # star highlights in his eyes twinkle
        img = sparkle_glint(img, *pt(M, ex, ey), t, t0 + 0.05 + 0.5 * ((fr(t) // 10) % 3), 40)
    if tt < 0.12: img = flash(img, 0.3, (1, 0.95, 0.8))
    return np.clip(img, 0, 1)
def _card_wc():
    """v4 row 45c CARD: 卧槽 wòcào = "holy sh—" + a red 'rude' tag (same design as the ep02 scene 2 card; the dash is drawn as a shape)."""
    x, y, w, h = WC_XY[0], WC_XY[1], 620, 190
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 34, y + h / 2 - 4), '卧槽', font=font('heavy', 104), fill=(220, 160, 30, 255), anchor='lm')
        tx = x + 34 + d.textlength('卧槽', font=font('heavy', 104)) + 28
        d.text((tx, y + h / 2 - 34), 'wòcào', font=font('song', 50), fill=DARK, anchor='lm')
        f = font('song', 34); yy = y + h / 2 + 34
        d.text((tx, yy), '"holy sh', font=f, fill=MID, anchor='lm'); x2 = tx + d.textlength('"holy sh', font=f)
        d.line([(x2 + 3, yy + 3), (x2 + 31, yy + 3)], fill=MID, width=3)
        d.text((x2 + 35, yy), '"', font=f, fill=MID, anchor='lm'); x3 = x2 + 35 + d.textlength('"', font=f) + 14
        d.rounded_rectangle([x3, yy - 20, x3 + 92, yy + 22], 12, fill=(215, 60, 50, 255))
        d.text((x3 + 46, yy), 'rude', font=font('song', 30), fill=(255, 250, 242, 255), anchor='mm')
    return rgba_layer(dr)
WC_XY = (70, 70); WC_VIEW = (800, 330, 345, (1.42, 1.5))
CARD_WC = _card_wc()
def S_wowc(t, t0):
    """v4 row 45c: 卧槽。  Same sparkly-eyed drawing; hard punch-in on the word (emphasis), then a slow push.  His mouth is already wide open in
    the drawing, so it is held (no flap).  CARD 卧槽 from the cut to the end of the shot."""
    tt = t - t0; u = U('wowc', t)
    vw = view(IM['lei_wow'], WC_VIEW[0], lerp(WC_VIEW[1], WC_VIEW[2], u), lerp(*WC_VIEW[3], u), sh=shake(t, t0, 7, 0.22, 5))
    img = S_wow(t, t0, vw)
    k = back_out(clamp01((tt - 0.04) / 0.22))
    return comp(img, CARD_WC, min(1, k * 1.5), scale=0.9 + 0.1 * k, cx=WC_XY[0] + 310, cy=WC_XY[1] + 95)
def S_rise(t, t0):
    tt = t - t0; u = U('rise', t)
    img, M = view(talk('logan_rise', '033a', t), 760, lerp(470, 420, ease_out(u)), lerp(1.12, 1.2, u), sh=shake(t, t0 + 0.05, 5, 0.2, 2))
    if tt < 0.3: img = emph_marks(img, *pt(M, 700, 260), 70, t, 1.0, col=(1, 1, 1))
    return img
def S_pitch33a(t, t0):
    img, M = S_pitch(t, t0, None, z=(1.08, 1.14))
    tc = SLIDE1_0 - 0.2
    if 0 <= t - tc < 0.3: img = emph_marks(img, *pt(M, 600, 600), 60, t, 1.0, col=(1, 1, 1))   # click
    return img
def S_pitchc(t, t0):
    u = U('pitchc', t)
    img, M = view(talk('logan_pitch', '037', t), lerp(770, 765, ease_io(u)), lerp(345, 335, ease_io(u)), lerp(1.45, 1.56, ease_io(u)))
    return img

# ------------------------------------------------------------------ v2 shots
FEED_HUD = rgba_layer(lambda im, d: (d.text((90, 66), '送餐机器人 07 · 面馆门口', font=font('hira', 46), fill=(255, 235, 235, 240), stroke_width=3, stroke_fill=(0, 0, 0, 160)),
                                     d.text((90, 128), 'DELIVERY BOT 07 · CAM 1 · noodle stall', font=font('hei', 28), fill=(255, 200, 200, 230), stroke_width=2, stroke_fill=(0, 0, 0, 160)),
                                     d.text((1620, 66), 'LIVE', font=font('heavy', 44), fill=(255, 70, 60, 255), stroke_width=3, stroke_fill=(0, 0, 0, 160))))
def S_feed(t, t0):
    """the robot's red-eye camera feed on the van monitor: scanlines, noise, a target box on Logan."""
    tt = t - t0; u = ease_io(clamp01(tt / max(0.1, shot_end('feed') - t0)))
    bg = cv2.GaussianBlur(cv2.resize(IM['v_int'], (W, H)), (0, 0), 12) * 0.35
    fw, fh = 1640, 922; fx, fy = (W - fw) // 2, (H - fh) // 2
    f = feed_img(fw, fh, cx=lerp(700, 690, u), cy=lerp(560, 575, u), z=lerp(1.9, 2.05, u))
    r = np.random.default_rng(fr(twos(t)))
    f = f + cv2.resize(r.normal(0, 0.035, (fh // 4, fw // 4)).astype(np.float32), (fw, fh))[..., None]
    f[::3] *= 0.86
    yy = np.linspace(-1, 1, fh)[:, None]; xx = np.linspace(-1, 1, fw)[None, :]
    f = f * np.clip(1.15 - 0.55 * (xx ** 2 + yy ** 2), 0.3, 1)[..., None] + np.array([0.12, 0, 0], np.float32) * (xx ** 2 + yy ** 2)[..., None]
    img = bg.copy(); cv2.rectangle(img, (fx - 24, fy - 24), (fx + fw + 24, fy + fh + 24), (0.05, 0.05, 0.06), -1)
    img[fy:fy + fh, fx:fx + fw] = np.clip(f, 0, 1)
    img = comp(img, FEED_HUD, 1.0)
    m = np.zeros((H, W), np.float32)
    if int(t * 1.5) % 2 == 0: cv2.circle(m, (1592, 92), 15, 1.0, -1, cv2.LINE_AA)
    k = clamp01((tt - 0.5) / 0.3)                   # target box locks on to the sleeping target
    if k > 0:
        bx, by, s_ = 820, 470, lerp(330, 230, ease_out(k))
        for sx in (-1, 1):
            for sy in (-1, 1):
                cv2.line(m, (int(bx + sx * s_), int(by + sy * s_ * 0.7)), (int(bx + sx * s_ * 0.6), int(by + sy * s_ * 0.7)), 1.0, 4, cv2.LINE_AA)
                cv2.line(m, (int(bx + sx * s_), int(by + sy * s_ * 0.7)), (int(bx + sx * s_), int(by + sy * s_ * 0.4)), 1.0, 4, cv2.LINE_AA)
    img = over(img, np.array([1.0, 0.2, 0.15], np.float32), m)
    if k >= 1:
        img = comp(img, rgba_layer(lambda im, d: d.text((bx - 230, by + 175), '目标 TARGET', font=font('hira', 34), fill=(255, 90, 80, 255), stroke_width=2, stroke_fill=(0, 0, 0, 160))), 1.0)
    return img
PHONE_Q = np.float32([(700, 198), (962, 252), (735, 768), (426, 668)])    # the blank screen of van_phone (source px)
def phone_ui(t, t0, ended=False):
    """call screen for the speakerphone: unknown caller, speaker on, live voice bars (screen-only change)."""
    sw, sh_ = 540, 1080
    im = Image.new('RGBA', (sw, sh_), (16, 18, 24, 255)); d = ImageDraw.Draw(im)
    d.ellipse([170, 170, 370, 370], fill=(40, 42, 52, 255)); d.text((270, 270), '?', font=font('heavy', 140), fill=(200, 160, 60, 255), anchor='mm')
    d.text((270, 450), '未知号码', font=font('hira', 64), fill=(240, 240, 245, 255), anchor='mm')
    d.text((270, 520), 'UNKNOWN', font=font('hei', 34), fill=(160, 165, 180, 255), anchor='mm')
    if ended: d.text((270, 590), '通话结束  00:' + f'{int(max(0, HANG0 - t0)):02d}', font=font('hira', 34), fill=(235, 90, 80, 255), anchor='mm')   # v4
    else: d.text((270, 590), '通话中  00:' + f'{int(max(0, t - t0)):02d}', font=font('hira', 34), fill=(120, 220, 140, 255), anchor='mm')
    r = np.random.default_rng(fr(twos(t))); live = (L['031'] <= t <= end('031') + 0.05) and not ended
    for i in range(11):
        hb = (r.uniform(20, 120) if live else 8); x = 120 + i * 30
        d.rounded_rectangle([x, 720 - hb / 2, x + 16, 720 + hb / 2], 6, fill=(110, 112, 122, 255) if ended else (120, 220, 140, 255))
    d.ellipse([200, 860, 340, 1000], fill=(90, 92, 102, 255) if ended else (70, 200, 110, 255)); d.text((270, 930), '免提', font=font('hira', 40), fill=(255, 255, 255, 255), anchor='mm')
    a = np.array(im).astype(np.float32) / 255
    Mp = cv2.getPerspectiveTransform(np.float32([(0, 0), (sw, 0), (sw, sh_), (0, sh_)]), PHONE_Q)
    return a, Mp
def S_phone(t, t0):
    tt = t - t0; u = U('phone', t)
    a, Mp = phone_ui(t, t0)
    src = IM['van_phone'].copy()
    wa = cv2.warpPerspective(a, Mp, (1536, 1024), flags=cv2.INTER_LINEAR)
    on = smooth(tt / 0.15)                       # screen lights up as the call connects
    src = src * (1 - wa[..., 3:4] * on) + wa[..., :3] * wa[..., 3:4] * on
    glow = cv2.GaussianBlur(wa[..., 3], (0, 0), 40)[..., None] * np.array([0.25, 0.3, 0.35], np.float32) * on
    src = np.clip(src + glow * 0.5, 0, 1)
    img, M = view(src, lerp(700, 690, u), lerp(500, 480, u), lerp(1.1, 1.2, u), sh=shake(t, t0, 4, 0.5, 11))
    if tt < 0.5: img = emph_marks(img, *pt(M, 980, 300), 80, t, 1.0 - tt / 0.5, col=(0.75, 0.95, 1.0))   # buzz
    return img
RING = (1213, 597)
def S_sky(t, t0):
    tt = t - t0; u = U('sky', t)
    img, M = view(IM['boss_sky'], lerp(820, 860, u), lerp(520, 500, u), lerp(1.02, 1.1, u))
    for w in ('MODEL', 'weights'):                 # the ring taps the glass on the key words (tap marks + a glint, the hand is held)
        tw = L['031'] + wt('031', w)
        if 0 <= t - tw < 0.3: img = emph_marks(img, *pt(M, RING[0] + 20, RING[1] - 40), 60, t, 1.0 - (t - tw) / 0.3, col=(1, 0.85, 0.4))
        img = sparkle_glint(img, *pt(M, *RING), t, tw - 0.05, 50)
    k = back_out(clamp01((tt - 0.3) / 0.22))
    return comp(img, CARD_REX, min(1, k * 1.5), scale=0.9 + 0.1 * k, cx=330, cy=135)
def S_vint2(t, t0):
    img, M = S_vint(t, t0, lidp='031a', cx=760, cy=430, z=(1.12, 1.18), look=True)
    if t - t0 < 0.45: img = emph_marks(img, *pt(M, 760, 230), 60, t, 1.0, col=(1, 1, 1))
    for i, (x, y) in enumerate(((430, 120), (1150, 110))):
        tq = L['031a'] + 0.25 + 0.2 * i
        if t > tq: img = qmark(img, *pt(M, x, y), 90 * back_out((t - tq) / 0.2), 1.0)
    return img
def S_pang2(t, t0): return S_vint(t, t0, lidp='031a', cx=440, cy=320, z=(1.8, 1.9), look=True)[0]
def sigh_puff(img, x, y, t, t0, s=1.0):
    """anime sigh puff: a little cloud of breath drifting out (FX over the drawing)."""
    u = (t - t0) / 1.2
    if u < 0 or u > 1: return img
    fill, out = cloud_bubble(x + 160 * u * s, y - 40 * u * s, 70 * s * (0.5 + u), 38 * s * (0.5 + u), seed=12)
    a = min(1, (1 - u) * 1.4)
    img = over(img, np.array([0.95, 0.97, 1.0], np.float32), fill * a)
    return over(img, np.array([0.4, 0.42, 0.5], np.float32), out * a)
def S_sigh(t, t0):
    tt = t - t0; u = U('sigh', t)
    img, M = view(IM['boss_sky'], lerp(560, 575, u), lerp(300, 310, u), lerp(1.45, 1.55, u))
    if tt > 0.25: img = gloom_lines(img, t, t0, seed=31, col=(0.6, 0.65, 0.9), a=0.4 * smooth((tt - 0.25) / 0.4), avoid=(0, 0))   # tired-sigh lines
    k = back_out(clamp01((t - WCARD0) / 0.22))    # v4: the click moved to after row 31c (S_hang); the card now pops at WCARD0
    return comp(img, CARD_WEIGHT, min(1, k * 1.5), scale=0.9 + 0.1 * k, cx=440, cy=175)
def S_vint3(t, t0):
    """v4 row 31c: the two spies while the boss insults them down the speakerphone.  Existing two-shot drawing (they look at each other), held,
    slow push-in; nobody in frame speaks so no mouth moves."""
    return S_vint(t, t0, cx=760, cy=450, z=(1.12, 1.2), look=True)[0]
def S_hang(t, t0):
    """v4: 'then the click', shown on the existing phone insert: the call screen flips from 通话中 to 通话结束 on the click (screen-only change)."""
    u = U('hang', t); ended = t >= HANG0
    a, Mp = phone_ui(t, PHONE0, ended=ended)
    src = IM['van_phone'].copy()
    wa = cv2.warpPerspective(a, Mp, (1536, 1024), flags=cv2.INTER_LINEAR)
    src = src * (1 - wa[..., 3:4]) + wa[..., :3] * wa[..., 3:4]
    glow = cv2.GaussianBlur(wa[..., 3], (0, 0), 40)[..., None] * np.array([0.25, 0.3, 0.35], np.float32) * (0.45 if ended else 1.0)
    src = np.clip(src + glow * 0.5, 0, 1)
    img, M = view(src, 690, lerp(480, 474, u), lerp(1.2, 1.25, u), sh=shake(t, HANG0, 3, 0.15, 13) if ended else (0.0, 0.0))
    if 0 <= t - HANG0 < 0.3: img = emph_marks(img, *pt(M, 980, 300), 70, t, 1.0 - (t - HANG0) / 0.3, col=(1, 0.8, 0.75))   # click
    return img
def S_ext(t, t0):
    tt = t - t0; u = U('ext', t)
    sh = shake(t, t0 + 0.9, 3, 0.15, 7)
    img, M = view(IM['ext_steps'], lerp(780, 790, u), lerp(590, 440, ease_io(u)), lerp(1.0, 1.02, u), sh=sh)
    a = smooth((tt - 0.1) / 0.35) * (1 - smooth((t - (shot_end('ext') - 0.45)) / 0.35))
    return comp(comp(img, DAY2_BG, a * 0.8), DAY2, a)
def S_siyust(t, t0, lid, z=(1.6, 1.66), cy=(400, 390)):
    u = (t - t0) / max(0.1, shot_end(shot_at(t)[0]) - t0)
    img, M = view(talk('siyu_steps', lid, t), lerp(1000, 990, ease_io(u)), lerp(*cy, ease_io(u)), lerp(*z, ease_io(u)))
    return img
def S_lcard(t, t0):
    tt = t - t0; u = U('lcard', t)
    bg, _ = view(IM['ext_steps'], 820, 470, 1.1)
    bg = cv2.GaussianBlur(bg, (0, 0), 12) * 0.5
    k = back_out(clamp01(tt / 0.25))
    th = L['032a'] + wt('032a', '三')                # "three months" stamp: inked over the photo's lower-right corner, inside the card
    card = CARD_LEI
    if t > th:
        q = back_out(clamp01((t - th) / 0.2))
        M = np.array([[1.4 - 0.4 * q, 0, 0], [0, 1.4 - 0.4 * q, 0]], np.float32); M[:, 2] = np.array(STAMP_C) * (1 - M[0, 0])
        st = cv2.warpAffine(STAMP, M, (W, H), flags=cv2.INTER_LINEAR)
        a = st[..., 3:4] * min(1, q * 1.5)
        card = card.copy(); card[..., :3] = card[..., :3] * (1 - a) + st[..., :3] * a; card[..., 3:4] = np.maximum(card[..., 3:4], a)
    img = comp(bg, card, min(1, k * 1.5), scale=(0.9 + 0.1 * k) * lerp(1.0, 1.04, u), cx=W / 2, cy=H / 2 - 20)
    return img
def S_thumbs(t, t0):
    tt = t - t0; u = U('thumbs', t)
    img, M = view(talk('logan_thumbs', '032c', t), lerp(800, 790, u), lerp(420, 400, u), lerp(1.12, 1.2, u))
    img = sparkle_glint(img, *pt(M, 592, 318), t, t0 + 0.15, 90)
    img = sparkle_glint(img, *pt(M, 880, 190), t, t0 + 0.35, 60)
    return img
def S_unsure(t, t0):
    tt = t - t0; u = U('unsure', t)
    img, M = view(IM['siyu_steps'], 945, 330, lerp(2.3, 2.4, u))
    img = sweat_drop(img, *pt(M, 1060, 250), 46 * back_out(clamp01((tt - 0.25) / 0.18)))
    n = min(3, int(max(0, tt - 0.1) / 0.18))
    if n:   # "..." drawn as round dots (the font's middle-dot glyph rendered as square blocks = the "missing pixels" glitch)
        img = comp(img, rgba_layer(lambda im, d: [d.ellipse([1560 + 62 * i - 15, 190 - 15, 1560 + 62 * i + 15, 190 + 15], fill=(252, 250, 246, 255), outline=(45, 32, 30, 255), width=4) for i in range(n)]), 1.0)
    return img
def S_watch(t, t0):
    tt = t - t0; u = U('watch', t)
    img, M = view(talk('lei_watch', '042', t), lerp(760, 750, u), lerp(470, 440, u), lerp(1.05, 1.13, u))
    for tk in (0.25, 0.6, 0.95):                     # tap tap tap on the watch face
        if 0 <= tt - tk < 0.2: img = emph_marks(img, *pt(M, 770, 600), 50, t, 1.0 - (tt - tk) / 0.2, col=(1, 1, 1))
    return img
def S_siyu45(t, t0):
    u = U('siyu45', t)
    return view(talk('siyu_seat', '045a', t), lerp(860, 870, u), lerp(360, 350, u), lerp(1.45, 1.55, u))[0]
def S_final(t, t0):
    tt = t - t0; u = U('final', t)
    img, M = view(IM['lei_stare'], lerp(770, 775, u), lerp(470, 400, ease_io(u)), lerp(1.05, 1.22, ease_io(u)))
    m = np.zeros((H, W), np.float32); x, y = pt(M, 768, 1050)        # the hologram's light breathing on his face
    cv2.ellipse(m, (int(x), int(y)), (int(520 * M[0, 0]), int(260 * M[0, 0])), 0, 0, 360, 1.0, -1)
    img = np.clip(img + cv2.GaussianBlur(m, (0, 0), 90)[..., None] * GOLDC * (0.1 + 0.05 * math.sin(twos(t) * 7)), 0, 1)
    return sparkles(img, t, 8, 23, (int(x - 500), int(y - 520), int(x + 500), int(y - 60)), 4, 10, (1, 0.85, 0.45))

FN = {'van': S_van, 'vint': S_vint_wide, 'feed': S_feed, 'shou': S_shou, 'pang': S_pang, 'phone': S_phone, 'sky': S_sky,
      'vint2': S_vint2, 'pang2': S_pang2, 'shou2': S_shou2, 'file': S_file, 'sigh': S_sigh, 'vint3': S_vint3, 'hang': S_hang,
      'ext': S_ext, 'siyust': lambda t, t0: S_siyust(t, t0, '032a'), 'lcard': S_lcard,
      'siyust2': lambda t, t0: S_siyust(t, t0, '032b', z=(1.8, 1.86), cy=(370, 360)), 'thumbs': S_thumbs, 'unsure': S_unsure,
      'hq': S_hq, 'lei': S_lei, 'rise': S_rise, 'pitch': S_pitch33a,
      'slide1': S_slide1, 'pitchb': lambda t, t0: S_pitch(t, t0, '037', z=(1.25, 1.3), cx=(740, 750))[0], 'pitchc': S_pitchc,
      'lecu': lambda t, t0: S_lecu(t, t0, '039'), 'shady': S_shady, 'boss': S_boss,
      'siyu41': lambda t, t0: S_siyu(t, t0, '041', card=CARD_TOUZI), 'pitch2': S_pitch2,
      'lecu2': lambda t, t0: S_lecu(t, t0, '041b'), 'cake': S_cake, 'siyu41c': lambda t, t0: S_siyu(t, t0, '041c', card=CARD_CAKE, card_xy=(500, 185)),
      'watch': S_watch, 'pitch3': lambda t, t0: S_pitch(t, t0, '043', z=(1.15, 1.2))[0],
      'dev': S_dev, 'asst': S_asst, 'frown': S_frown, 'finger': S_finger, 'real': S_real, 'slip1': S_slip1, 'smear': S_smear, 'slip2': S_slip2,
      'sbs': S_sbs, 'wow': S_wow, 'wowc': S_wowc,
      'siyu45': S_siyu45, 'final': S_final}
# REC = Siyu is filming: on outside Iron Fist and in the HQ; off in the van / skybox, the fantasies, slides and cards
NO_REC = {'van', 'vint', 'feed', 'shou', 'pang', 'phone', 'sky', 'vint2', 'pang2', 'shou2', 'file', 'sigh', 'vint3', 'hang', 'ext', 'lcard', 'hq', 'slide1', 'boss', 'cake', 'sbs'}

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
