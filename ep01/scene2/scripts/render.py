# Ep01 scene 2 renderer (beats 17-27: the noodle shop).  Held key drawings + camera moves, mouth flaps on twos from aligned masked-edit
# patches, blinks, pose swaps between separately drawn keys (hold - snap - hold) for hand / prop motion, and code-drawn FX / cards / UI.
# Fix pass: no mesh / soft warps anywhere; background pixels only ever move with the camera.
# Same limited-animation approach as scene 1.  No AI video, no frame interpolation.
# usage: render.py OUT_clean.mp4 [--preview t1,t2,...]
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

KEYS = ['n_wide', 'n_owner', 'n_siyu', 'n_siyu2', 'n_tired', 'n_sink', 'n_nerd', 'n_device', 'n_phone', 'n_napkin', 'n_faceplant',
        'n_asleep', 'n_pull', 'n_panic', 'n_egg', 'n_robot', 'n_fork', 'n_offend', 'n_fist', 'n_scissor', 'n_spoon', 'n_pluck', 'n_wide_empty', 'n_panic2', 'n_yawn', 'n_jet', 'n_thank', 'n_pokeplant']
IM = {k[2:]: rd(G + k + '.png') for k in KEYS}
# round 4: jet lag shows on his face all scene: tired-eye patches (heavier lids + under-eye bags), applied BEFORE the mouth patches
EYEP = {'tired': ['tired_bagL_eyes', 'tired_bagR_eyes'], 'fork': ['fork_eyes'], 'fist': ['fist_eyes'], 'nerd': ['nerd_bagL_eyes', 'nerd_bagR_eyes']}
for _k, _ps in EYEP.items():
    for _p in _ps:
        if os.path.exists(G + f'layers/{_p}.png'): IM[_k] = patch_on(IM[_k], _p)
        else: print('no eye patch', _p)
IM['empty'] = patch_on(IM['nerd'], 'nerd_empty')
# v3: Logan's mouth patches redone (*_open2): the old open ellipses were narrower than the closed mouth and left of centre, so the
# screen-right corner never opened.  New ones span the full closed-mouth line, corner to corner.
OPEN = {'owner': 'owner_open', 'siyu': 'siyu_open', 'siyu2': 'siyu2_open', 'nerd': 'nerd_open2', 'tired': 'tired_open2', 'pull': 'pull_open',
        'panic2': 'panic2_open', 'fork': 'fork_open2', 'offend': 'offend_open', 'empty': 'nerd_open2', 'jet': 'jet_open2', 'thank': 'thank_open2'}
for k, pk in OPEN.items():
    if k != 'empty': IM[k + '_o'] = patch_on(IM[k], pk)
IM['siyu_b'] = patch_on(IM['siyu'], 'siyu_blink')

def _inpaint(img, box, fn, dil=3):
    x0, y0, x1, y1 = box
    reg = (img[y0:y1, x0:x1] * 255).astype(np.uint8)
    m = fn(reg.astype(np.float32) / 255).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((dil, dil), np.uint8))
    out = img.copy(); out[y0:y1, x0:x1] = cv2.inpaint(reg, m, 5, cv2.INPAINT_TELEA).astype(np.float32) / 255
    return out
# hanging noodle in the scissor-grip close-up: removed for the "flick" (pale strand between the chopstick tips and the bowl)
# delivery robot key came out near-photoreal: push it toward the painted look of the other keys (edge-preserving flatten + ink lines)
def _paintify(img):
    u8 = (img * 255).astype(np.uint8)
    st = cv2.stylization(u8, sigma_s=40, sigma_r=0.25).astype(np.float32) / 255
    g = cv2.GaussianBlur(cv2.cvtColor(u8, cv2.COLOR_RGB2GRAY), (0, 0), 1.2)
    ed = cv2.Canny(g, 40, 110).astype(np.float32) / 255
    out = img * 0.35 + st * 0.65
    return out * (1 - cv2.GaussianBlur(ed, (0, 0), 0.7)[..., None] * 0.45)
IM['robot'] = _paintify(IM['robot'])
def _inpaint_mask(img, m, r=7):
    u8 = (img * 255).astype(np.uint8)
    return cv2.inpaint(u8, m, r, cv2.INPAINT_TELEA).astype(np.float32) / 255
# two semi-transparent chopstick stubs left outside the empty-hand edit (above the hand, over the lantern)
_m = np.zeros(IM['empty'].shape[:2], np.uint8)
cv2.line(_m, (242, 175), (287, 232), 255, 22); cv2.line(_m, (276, 138), (317, 205), 255, 22)
IM['empty'] = _inpaint_mask(IM['empty'], _m, 9)
IM['empty_o'] = patch_on(IM['empty'], 'nerd_open2')
# Fix pass 2 (strict A/B review): the hand-pose swaps (tired wave, fork stab, chopstick point, spoon drop) FAILED side-by-side QC
# (hand mismatch, doubled cuff, bare forearm, ghost chopsticks, see-through spoon) and are dropped: those shots hold pose A and
# use camera framing (push-in / punch-in cut) instead.  Remaining drawn-key changes use binary masks (1-2 px edge) only.
# noodle drop (fix pass 3): NO paint-out of the key (that left seams).  Hold the noodle close-up (key A, untouched), then
# hard-cut to a tight insert of the bowl (existing bowl key, no hand in frame); the tail of the REAL noodle (binary cutout
# of key A) plunges in over 2 drawings, then an opaque crown splash + ripple.
def _bin_alpha(m, edge=0.7):
    return cv2.GaussianBlur(m.astype(np.float32), (0, 0), edge)[..., None]
_nm = cv2.imread(G + 'layers/noodle_mask.png', 0) > 127
_y0, _y1, _x0, _x1 = 700, 944, 770, 870
_ns = 0.6
_rgb = cv2.resize(IM['scissor'][_y0:_y1, _x0:_x1], None, fx=_ns, fy=_ns, interpolation=cv2.INTER_AREA)
_al = cv2.resize(_nm[_y0:_y1, _x0:_x1].astype(np.float32), None, fx=_ns, fy=_ns, interpolation=cv2.INTER_AREA) > 0.5
NOODLE_T = (_rgb, _al)
INS_C = (700, 820, 2.0)          # insert framing on the spoon key's bowl (spoon/hand out of frame above)
IMP_XY = (640, 664)              # broth surface point (source px of the bowl key)
def insert_src(dy=None):
    out = IM['spoon'].copy()
    if dy is None: return out
    rgb, al = NOODLE_T; h, w = al.shape
    x0 = IMP_XY[0] - w // 2; y0 = IMP_XY[1] - h + dy
    a = al.copy(); rows = np.arange(h) + y0; a[rows > IMP_XY[1]] = False     # under the surface: gone
    a = _bin_alpha(a)
    reg = out[y0:y0 + h, x0:x0 + w]
    out[y0:y0 + h, x0:x0 + w] = reg * (1 - a) + rgb * a
    return out
# background lock (sink flick): keep key A's pixels wherever both images are background; take the edit only on people.
def bg_lock(base, edit, kb, ke):
    fb = cv2.imread(G + f'layers/fg_{kb}.png', 0) > 127; fe = cv2.imread(G + f'layers/fg_{ke}.png', 0) > 127
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    person = (cv2.dilate(fb.astype(np.uint8), k) > 0) | (cv2.dilate(fe.astype(np.uint8), k) > 0)
    a = _bin_alpha(person, 1.0)
    return edit * a + base * (1 - a)
IM['sink_f'] = bg_lock(IM['sink'], patch_on(IM['sink'], 'sink_flick'), 'sink', 'sink_flick')
IM['wipe'] = rd(G + 'n_wipe.png')
if os.path.exists(G + 'layers/wipe_eyes.png'): IM['wipe'] = patch_on(IM['wipe'], 'wipe_eyes')
IM['wipe_o'] = patch_on(IM['wipe'], 'wipe_open2')

# ------------------------------------------------------------------ mouths, blinks
OPEN_V = {1, 2, 3, 4, 5, 8, 9, 10, 11, 12, 13}
def flap(lid, t):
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
def blink(t, times, n=3): return any(0 <= fr(t) - fr(b) < n for b in times)
def pick(key, o=False, b=False):
    if b and key + '_b' in IM: return IM[key + '_b']
    if o and key + '_o' in IM: return IM[key + '_o']
    return IM[key]
def hair_mask(img, box):
    g = img.mean(2); warm = img[..., 0] - img[..., 2]
    m = ((g < 0.36) & (warm > 0.03)).astype(np.float32)
    bm = np.zeros_like(m); bm[box[1]:box[3], box[0]:box[2]] = 1
    return cv2.GaussianBlur(m, (0, 0), 5) * cv2.GaussianBlur(bm, (0, 0), 30)
HB = {'siyu': ((560, 120, 1060, 760), 300), 'siyu2': ((640, 60, 1120, 800), 330)}
HM = {k: (hair_mask(IM[k], b), y0) for k, (b, y0) in HB.items()}
_YX = {}
def grid(h, w):
    if (h, w) not in _YX: _YX[(h, w)] = np.mgrid[0:h, 0:w].astype(np.float32)
    return _YX[(h, w)]
def sway(src, key, t, amp=1.5, per=2.4, ramp=380):
    return src   # disabled in the fix pass: background pixels must only move with the camera
    if key not in HM: return src
    m, y0 = HM[key]; yy, xx = grid(*src.shape[:2])
    dx = m * amp * np.sin(2 * math.pi * twos(t) / per - yy / 260.0) * np.clip((yy - y0) / ramp, 0, 1)
    return cv2.remap(src, xx - dx, yy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def talk(t, key, lid, blinks=(), hair=0.0):
    src = pick(key, flap(lid, t) if lid else False, blink(t, blinks))
    return sway(src, key, t, hair) if hair else src
# ------------------------------------------------------------------ text layers / cards / UI
GOLD = (255, 205, 90, 255); CREAM = (255, 248, 235, 255); DARK = (45, 30, 25, 255); MID = (110, 80, 65, 255)
def card_layer(lines, x, y, w, h, accent=(255, 150, 180)):
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 20, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 20, fill=(255, 250, 242, 238))
        d.rounded_rectangle([x, y, x + 16, y + h], 8, fill=accent + (255,))
        for s, fk, sz, col, dy in lines: d.text((x + 40, y + dy), s, font=font(fk, sz), fill=col)
    return rgba_layer(dr)
DAY_L = shadowed([('第一天 · 晚上', 'kai', 96, (W * 0.72, H * 0.2), CREAM), ('day one · night', 'song', 40, (W * 0.72, H * 0.31), (235, 225, 210, 235))])
CARD_LANT = card_layer([('灯  Lantern', 'hira', 58, (196, 140, 20, 255), 18), ('动作预测模型', 'hira', 40, DARK, 92),
                        ('dòngzuò yùcè móxíng  ·  motion-prediction model', 'song', 26, MID, 148)], 70, 70, 720, 200, accent=(230, 170, 40))
CARD_SRH = card_layer([('说人话', 'hira', 64, (200, 70, 110, 255), 16), ('shuō rénhuà', 'song', 32, MID, 98),
                       ('= "say it in plain words"', 'song', 32, DARK, 140)], 70, 70, 520, 200)
def mk_lei_card():
    def dr(im, d):
        x, y, w, h = 70, 60, 640, 300
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 240), outline=(196, 140, 20, 255), width=5)
        d.text((x + 36, y + 22), '累死了', font=font('hira', 74), fill=(50, 150, 70, 255))
        d.text((x + 300, y + 30), 'lèi sǐ le', font=font('song', 42), fill=(110, 70, 45, 255))
        d.text((x + 300, y + 88), '= "dead tired"', font=font('song', 32), fill=(110, 80, 60, 255))
        d.line([(x + 560, y + 60), (x + 585, y + 92), (x + 625, y + 36)], fill=(50, 160, 70, 255), width=10, joint='curve')
        d.line([(x + 30, y + 160), (x + w - 30, y + 160)], fill=(210, 180, 150, 255), width=3)
        d.text((x + 36, y + 180), '我要死了', font=font('hira', 60), fill=(200, 70, 60, 255))
        d.text((x + 300, y + 186), 'wǒ yào sǐ le', font=font('song', 38), fill=(110, 70, 45, 255))
        d.text((x + 300, y + 236), '= "I\'m about to die"', font=font('song', 28), fill=(110, 80, 60, 255))
        d.line([(x + 565, y + 190), (x + 615, y + 245)], fill=(210, 50, 45, 255), width=10); d.line([(x + 615, y + 190), (x + 565, y + 245)], fill=(210, 50, 45, 255), width=10)
    return rgba_layer(dr)
CARD_LEI = mk_lei_card()
def mk_counter(n):
    def dr(im, d):
        x, y, w, h = 1330, 70, 520, 120
        d.rounded_rectangle([x + 5, y + 7, x + w + 5, y + h + 7], 22, fill=(10, 5, 5, 120))
        d.rounded_rectangle([x, y, x + w, y + h], 22, fill=(40, 30, 60, 235), outline=(255, 205, 90, 255), width=4)
        d.text((x + 30, y + 18), '假装听懂：', font=font('hira', 52), fill=(255, 245, 230, 255))
        d.text((x + 400, y + 6), str(n), font=font('heavy', 88), fill=(255, 205, 90, 255))
        d.text((x + 30, y + 80), 'pretended to understand', font=font('song', 26), fill=(220, 210, 235, 255))
    return rgba_layer(dr)
COUNTER = mk_counter(1)
REC_TXT = rgba_layer(lambda im, d: d.text((1742, 44), 'REC', font=font('hira', 40), fill=(255, 255, 255, 240), stroke_width=3, stroke_fill=(0, 0, 0, 150)))
def rec(img, t):
    img = comp(img, REC_TXT, 1.0)
    if (int(t * 1.5) % 2) == 0:
        m = np.zeros((H, W), np.float32); cv2.circle(m, (1716, 68), 17, 1.0, -1, cv2.LINE_AA)
        img = over(img, np.array([0.95, 0.12, 0.12], np.float32), m)
    return img
CHATS = [('哈哈哈', 0.2), ('CEO好困', 0.9), ('他快睡着了', 1.6), ('加油！', 2.3)]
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
        if u < 0 or u > 3.0: continue
        a = min(1, u / 0.2) * (1 - smooth((u - 2.4) / 0.6))
        k = back_out(min(1, u / 0.25))
        y = int(820 - 95 * (u * 1.25)); x = 60 + int(20 * math.sin(u * 2 + dt))
        if y < 120: continue
        bb = cv2.resize(b, (max(2, int(b.shape[1] * k)), max(2, int(b.shape[0] * k))))
        hh, ww = bb.shape[:2]
        reg = img[y:y + hh, x:x + ww]; al = bb[..., 3:4] * a
        img[y:y + hh, x:x + ww] = reg * (1 - al) + bb[..., :3] * al
    return img
def paste_rgba(img, lay, x, y, a=1.0):
    h, w = lay.shape[:2]; x, y = int(x), int(y)
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return img
    l = lay[y0 - y:y1 - y, x0 - x:x1 - x]; al = l[..., 3:4] * a
    img[y0:y1, x0:x1] = img[y0:y1, x0:x1] * (1 - al) + l[..., :3] * al
    return img

# phone notes app (beat 25): she types the video title
TITLE_S = '老外用中文路演，结果……'
def notes_layer(n):
    im = Image.new('RGBA', (560, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([6, 10, 556, 356], 36, fill=(0, 0, 0, 110))
    d.rounded_rectangle([0, 0, 550, 346], 36, fill=(250, 246, 232, 250), outline=(40, 40, 44, 255), width=10)
    d.text((40, 34), '备忘录', font=font('hira', 34), fill=(225, 160, 30, 255))
    d.line([(40, 86), (510, 86)], fill=(220, 210, 190, 255), width=2)
    d.text((40, 100), '视频标题：', font=font('hiral', 28), fill=(130, 120, 110, 255))
    s = TITLE_S[:n]
    lines = [s[:8], s[8:]]
    for i, ln in enumerate(lines): d.text((40, 150 + i * 70), ln, font=font('hira', 50), fill=(40, 35, 30, 255))
    return np.array(im).astype(np.float32) / 255
NOTES = [notes_layer(n) for n in range(len(TITLE_S) + 1)]

# ------------------------------------------------------------------ props: Lei photo, magazine, napkin chart, phone score
LEI_SHEET = rd(G0 + 'sheet_lei.png')
LEI_PHOTO = LEI_SHEET[20:560, 40:480]            # full-figure pose (arms crossed, posing)
LEI_ROAR = LEI_SHEET[165:648, 1092:1420]          # open-mouth roar head
def phone_quad():
    im = IM['phone']; dark = ((im.max(2) < 0.28) & (im.max(2) - im.min(2) < 0.12)).astype(np.uint8)
    n, lab = cv2.connectedComponents(dark)
    m = (lab == lab[400, 790]).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    c = max(cs, key=cv2.contourArea)
    q = cv2.boxPoints(cv2.minAreaRect(c)).astype(np.float32)
    s = q.sum(1); d = q[:, 0] - q[:, 1]
    tl, br = q[np.argmin(s)], q[np.argmax(s)]
    rest = [p for p in q if not (np.allclose(p, tl) or np.allclose(p, br))]
    tr, bl = (rest[0], rest[1]) if rest[0][0] - rest[0][1] > rest[1][0] - rest[1][1] else (rest[1], rest[0])
    return np.float32([tl, tr, br, bl]), cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.5)
PH_Q, PH_M = phone_quad()
def phone_with_photo():
    q = PH_Q.copy(); cen = q.mean(0); q = cen + (q - cen) * 0.97
    # portrait photo: long side of the quad = photo height
    e01 = np.linalg.norm(q[1] - q[0]); e12 = np.linalg.norm(q[2] - q[1])
    ph = LEI_PHOTO; h, w = ph.shape[:2]
    if e12 >= e01: src = np.float32([[0, 0], [w, 0], [w, h], [0, h]])
    else: src = np.float32([[0, h], [0, 0], [w, 0], [w, h]])
    Mp = cv2.getPerspectiveTransform(src, q)
    canvas = np.zeros((h, w, 3), np.float32) + 0.0
    f = cv2.warpPerspective(ph * 0.92 + 0.04, Mp, (IM['phone'].shape[1], IM['phone'].shape[0]), flags=cv2.INTER_AREA)
    a = cv2.warpPerspective(np.ones((h, w), np.float32), Mp, (IM['phone'].shape[1], IM['phone'].shape[0]))
    m = (PH_M * a)[..., None]
    out = IM['phone'] * (1 - m) + f * m
    gl = np.zeros_like(a); cv2.line(gl, tuple(q[0].astype(int)), tuple(q[2].astype(int)), 1.0, 40)
    return out + cv2.GaussianBlur(gl, (0, 0), 30)[..., None] * m * 0.12
IM['phone_p'] = phone_with_photo()

def mk_magazine():
    cw, ch = 760, 1000
    im = Image.new('RGBA', (cw, ch), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for y in range(ch):
        u = y / ch; d.line([(0, y), (cw, y)], fill=(int(150 - 90 * u), int(20 + 10 * u), int(25 + 15 * u), 255))
    roar = Image.fromarray((LEI_ROAR * 255).astype(np.uint8)).convert('RGB')
    rw = cw; rh = int(roar.height * rw / roar.width)
    roar = roar.resize((rw, rh), Image.LANCZOS)
    msk = Image.new('L', (rw, rh), 255)
    im.paste(roar, (0, ch - rh), msk)
    d = ImageDraw.Draw(im)
    for i in range(14): d.line([(0, ch - rh + i), (cw, ch - rh + i)], fill=(150, 20, 25, int(255 * (1 - i / 14))))
    d.text((cw / 2, 120), '铁拳', font=font('heavy', 190), fill=(255, 214, 90, 255), anchor='mm', stroke_width=8, stroke_fill=(40, 5, 5, 255))
    d.text((cw / 2, 245), 'IRON FIST · FIGHT MONTHLY', font=font('song', 30), fill=(255, 240, 225, 255), anchor='mm')
    d.rounded_rectangle([40, 600, 420, 690], 12, fill=(255, 214, 90, 240))
    d.text((60, 612), '两百家店', font=font('heavy', 60), fill=(60, 10, 10, 255))
    d.text((40, 712), '下一步：', font=font('heavy', 66), fill=(255, 255, 255, 255), stroke_width=5, stroke_fill=(30, 0, 0, 255))
    d.text((40, 800), 'AI?', font=font('heavy', 120), fill=(120, 230, 255, 255), stroke_width=6, stroke_fill=(10, 20, 60, 255))
    d.rectangle([0, 0, cw - 1, ch - 1], outline=(250, 245, 235, 255), width=10)
    return np.array(im).astype(np.float32) / 255
MAG = mk_magazine()

NAP = (300, 330, 1355, 885)   # napkin area in n_napkin (source px)
def napkin_chart(img_src, u, skull):
    """chili-oil burn-rate chart on the napkin, drawn progressively (u 0..1) in source space."""
    out = img_src.copy(); x0, y0, x1, y1 = NAP
    m = np.zeros(out.shape[:2], np.float32)
    ax, ay = x0 + 110, y0 + 70; bx, by = x1 - 90, y1 - 90
    if u > 0:   # axes first
        a = clamp01(u / 0.25)
        cv2.line(m, (ax, ay), (ax, int(ay + (by - ay) * a)), 1.0, 9, cv2.LINE_AA)
        cv2.line(m, (ax, by), (int(ax + (bx - ax) * a), by), 1.0, 9, cv2.LINE_AA)
    if u > 0.25:   # the line: a slightly wobbly slope down to zero
        a = clamp01((u - 0.25) / 0.75); n = int(60 * a) + 2
        pts = []
        for i in range(n):
            v = i / 59
            x = ax + 30 + (bx - ax - 140) * v
            y = ay + 40 + (by - ay - 40) * (v ** 1.15) + 9 * math.sin(v * 17)
            pts.append([x, min(y, by)])
        cv2.polylines(m, [np.array(pts, np.int32)], False, 1.0, 16, cv2.LINE_AA)
    m = cv2.GaussianBlur(m, (0, 0), 1.6)
    soak = cv2.GaussianBlur(m, (0, 0), 9) * 0.35   # oil soaking into the paper
    oil = np.array([0.72, 0.12, 0.05], np.float32)
    out = over(out, np.array([0.9, 0.55, 0.35], np.float32), np.clip(soak, 0, 1))
    out = over(out, oil, np.clip(m * 1.2, 0, 1))
    if skull > 0:
        sx, sy, s = bx - 105, by - 60, 62 * back_out(skull)
        sk = np.zeros(out.shape[:2], np.float32); ho = np.zeros_like(sk)
        cv2.circle(sk, (int(sx), int(sy - s * 0.15)), int(s * 0.75), 1.0, -1, cv2.LINE_AA)
        cv2.rectangle(sk, (int(sx - s * 0.42), int(sy + s * 0.3)), (int(sx + s * 0.42), int(sy + s * 0.72)), 1.0, -1)
        for ex in (-0.3, 0.3): cv2.circle(ho, (int(sx + ex * s), int(sy - s * 0.12)), int(s * 0.2), 1.0, -1, cv2.LINE_AA)
        for tx in (-0.2, 0.0, 0.2): cv2.line(ho, (int(sx + tx * s), int(sy + s * 0.38)), (int(sx + tx * s), int(sy + s * 0.72)), 1.0, 4, cv2.LINE_AA)
        out = over(out, oil, cv2.GaussianBlur(sk, (0, 0), 1.2))
        out = over(out, np.array([0.97, 0.93, 0.86], np.float32), cv2.GaussianBlur(ho, (0, 0), 1.0))
    return out
def napkin_labels(img, M, u, skull):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x0, y0, x1, y1 = NAP
    if u > 0.2:
        x, y = pt(M, x0 + 40, y0 + 60); d.text((x, y), '钱', font=font('kai', int(70 * M[0, 0])), fill=(170, 30, 15, 235))
    if skull > 0:
        x, y = pt(M, x1 - 190, y1 - 250); d.text((x, y), '30天', font=font('kai', int(64 * M[0, 0])), fill=(170, 30, 15, int(235 * min(1, skull * 2))))
    return comp(img, np.array(lay).astype(np.float32) / 255, 1.0)

def score_layer(score, pop):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([560, 210, 1360, 330], 26, fill=(15, 15, 20, 215))
    s1 = '美国人 vs 筷子：'
    f = font('heavy', 64); tw = d.textlength(s1, font=f)
    x = 960 - (tw + 60) / 2
    d.text((x, 238), s1, font=f, fill=(255, 250, 240, 255))
    d.text((x + tw, 238), f'0:{score}', font=f, fill=(255, 90, 80, 255))
    return np.array(im).astype(np.float32) / 255
SCORES = [score_layer(s, 0) for s in range(4)]

# ------------------------------------------------------------------ hologram
def holo_layer(t, cx, cy, s, a=1.0, flare=0.0):
    """gold wireframe lantern hologram rising from (cx, cy) (screen px), height ~ s."""
    m = np.zeros((H, W), np.float32); beam = np.zeros((H, W), np.float32)
    top = cy - s
    cv2.fillPoly(beam, [np.array([[cx - 14, cy], [cx + 14, cy], [cx + s * 0.42, top + s * 0.1], [cx - s * 0.42, top + s * 0.1]], np.int32)], 1.0)
    rot = twos(t) * 1.6
    rx, ry = s * 0.32, s * 0.07
    cyc = top + s * 0.45
    for i in range(7):   # meridians of a lantern-shaped wireframe, rotating
        ph = rot + i * math.pi / 7
        pts = []
        for k in range(25):
            v = k / 24; yv = cyc - s * 0.32 + v * s * 0.64
            r = rx * math.sin(math.pi * (0.12 + 0.76 * v)) * 1.05
            pts.append([cx + r * math.cos(ph), yv + ry * 0.4 * math.sin(ph)])
        cv2.polylines(m, [np.array(pts, np.int32)], False, 0.85, 2, cv2.LINE_AA)
    for k in range(6):   # latitude rings
        v = (k + 0.5) / 6; yv = cyc - s * 0.32 + v * s * 0.64
        r = rx * math.sin(math.pi * (0.12 + 0.76 * v)) * 1.05
        cv2.ellipse(m, (int(cx), int(yv)), (int(r), int(max(2, ry * 0.5))), 0, 0, 360, 0.9, 2, cv2.LINE_AA)
    cv2.ellipse(m, (int(cx), int(cyc - s * 0.34)), (int(rx * 0.4), int(ry * 0.3)), 0, 0, 360, 1.0, 3, cv2.LINE_AA)
    cv2.ellipse(m, (int(cx), int(cyc + s * 0.34)), (int(rx * 0.4), int(ry * 0.3)), 0, 0, 360, 1.0, 3, cv2.LINE_AA)
    yy = (twos(t) * 0.8) % 1.0   # scan line
    cv2.line(m, (int(cx - rx * 1.2), int(cyc - s * 0.32 + yy * s * 0.64)), (int(cx + rx * 1.2), int(cyc - s * 0.32 + yy * s * 0.64)), 1.0, 2, cv2.LINE_AA)
    beam = cv2.GaussianBlur(beam, (0, 0), 18) * (0.22 + 0.4 * flare)
    glow = cv2.GaussianBlur(m, (0, 0), 6) * 1.2
    return np.clip((m + glow) * a * (1 + 1.5 * flare) + beam * a, 0, 1)
GOLDC = np.array([1.0, 0.8, 0.35], np.float32)

# owner wireframe (edges of the pull key, masked to the man) + "ghost" arms of the predicted next stretch
def _pull_edges():
    g = cv2.GaussianBlur(cv2.cvtColor((IM['pull'] * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY), (0, 0), 1.6)
    e = cv2.Canny(g, 35, 90).astype(np.float32) / 255
    body = np.zeros_like(e); cv2.ellipse(body, (600, 520), (470, 470), 0, 0, 360, 1.0, -1); body[860:] = 0
    return cv2.GaussianBlur(e * cv2.GaussianBlur(body, (0, 0), 25), (0, 0), 0.8)
PULL_E = _pull_edges()
ARMS_BOX = (170, 470, 1110, 700)
def ghost_arms(src_shape, u):
    """arms + dough region edges, stretched outward (u: 0..1 of the predicted stretch), source space."""
    x0, y0, x1, y1 = ARMS_BOX
    e = np.zeros(src_shape[:2], np.float32); e[y0:y1, x0:x1] = PULL_E[y0:y1, x0:x1]
    cx = (x0 + x1) / 2; s = 1 + 0.35 * u
    Mg = np.float32([[s, 0, cx - s * cx], [0, 1, -40 * math.sin(math.pi * u)]])
    return cv2.warpAffine(e, Mg, (src_shape[1], src_shape[0]))

# ------------------------------------------------------------------ small FX
def lens_overlay(img, M, lenses, a, col=(0.93, 0.95, 0.97), blur=10):
    if a <= 0: return img
    m = np.zeros((H, W), np.float32)
    for (x, y, rx, ry) in lenses:
        sx, sy = pt(M, x, y); cv2.ellipse(m, (int(sx), int(sy)), (int(rx * M[0, 0]), int(ry * M[0, 0])), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
    return over(img, np.array(col, np.float32), cv2.GaussianBlur(m, (0, 0), blur) * a)
def chili_spots(img, M, pts, s=1.0, a=1.0):
    m = np.zeros((H, W), np.float32)
    for (x, y, r) in pts:
        sx, sy = pt(M, x, y); cv2.circle(m, (int(sx), int(sy)), max(2, int(r * M[0, 0] * s)), 1.0, -1, cv2.LINE_AA)
    m = cv2.GaussianBlur(m, (0, 0), 1.2)
    img = over(img, np.array([0.78, 0.15, 0.05], np.float32), m * 0.85 * a)
    return over(img, np.array([1, 0.8, 0.6], np.float32), cv2.GaussianBlur(m, (0, 0), 0.6) * 0.0)
def splash(img, t, t0, ox, oy, n=40, seed=4, col=(0.9, 0.7, 0.4), up=1.0, dur=0.6):
    u = t - t0
    if u < 0 or u > dur: return img
    r = np.random.default_rng(seed); m = np.zeros((H, W), np.float32)
    for i in range(n):
        ang = math.radians(-90 + r.normal(0, 38)); sp = r.uniform(500, 1300) * up
        x = ox + math.cos(ang) * sp * u; y = oy + math.sin(ang) * sp * u + 1700 * u * u
        cv2.circle(m, (int(x), int(y)), int(r.uniform(3, 9)), 1.0, -1, cv2.LINE_AA)
    return over(img, np.array(col, np.float32), cv2.GaussianBlur(m, (0, 0), 0.8))   # opaque droplets, pop off at dur
def puff(img, x, y, t, t0, s=120, dur=0.6, a=0.5):
    u = (t - t0) / dur
    if u < 0 or u > 1: return img
    m = np.zeros((H, W), np.float32); r = np.random.default_rng(7)
    for i in range(7):
        ang = r.uniform(0, 2 * math.pi); d = s * ease_out(u) * r.uniform(0.4, 1.0)
        cv2.circle(m, (int(x + math.cos(ang) * d), int(y + math.sin(ang) * d * 0.5 - 60 * u)), int(s * 0.35 * (0.6 + u)), 1.0, -1, cv2.LINE_AA)
    return over(img, np.ones(3, np.float32), cv2.GaussianBlur(m, (0, 0), 14) * a * (1 - u))
def zzz(img, t, t0, x, y):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(3):
        u = ((t - t0) * 0.7 + i / 3) % 1.0
        s = int(40 + 50 * u); al = int(255 * math.sin(math.pi * u))
        d.text((x + 90 * u + 20 * math.sin(u * 6), y - 220 * u), 'Z', font=font('heavy', s), fill=(235, 240, 255, al), stroke_width=4, stroke_fill=(40, 50, 90, al))
    return comp(img, np.array(lay).astype(np.float32) / 255, 1.0)
def play_pupils(img, M, eyes, k):
    m = np.zeros((H, W), np.float32); tri = np.zeros_like(m)
    for (x, y) in eyes:
        sx, sy = pt(M, x, y); r = 30 * M[0, 0] * back_out(k)
        cv2.circle(m, (int(sx), int(sy)), int(r), 1.0, -1, cv2.LINE_AA)
        p = np.array([[sx - r * 0.35, sy - r * 0.5], [sx - r * 0.35, sy + r * 0.5], [sx + r * 0.55, sy]], np.int32)
        cv2.fillPoly(tri, [p], 1.0, cv2.LINE_AA)
    img = over(img, np.array([0.95, 0.2, 0.25], np.float32), cv2.GaussianBlur(m, (0, 0), 1.0))
    img = over(img, np.array([1, 0.5, 0.55], np.float32), cv2.GaussianBlur(m, (0, 0), 14) * 0.5)
    return over(img, np.ones(3, np.float32), tri)
def neon_flicker(img, t):   # very slight brightness breathing (no strobe)
    return img * (1 + 0.012 * math.sin(twos(t) * 3.1))

# ------------------------------------------------------------------ shots
def U(name, t): return ease_io((t - shot_start(name)) / (shot_end(name) - shot_start(name)))
CARD_DSC = card_layer([('倒时差', 'hira', 64, (196, 140, 20, 255), 16), ('dǎo shíchā', 'song', 32, MID, 98),
                       ('= jet lag', 'song', 32, DARK, 140)], 70, 70, 470, 200, accent=(230, 170, 40))
def S_yawn(t, t0):
    # 16x: he drags his carry-on to the tiny stool and gives a huge yawn (held key, slow pan toward him), 第一天·晚上 card
    u = U('yawn', t)
    img, M = view(IM['yawn'], lerp(900, 760, u), lerp(520, 480, u), lerp(1.08, 1.16, u))
    sx, sy = pt(M, 160, 230); img = steam(img, t, sx, sy, 90, 260, 0.25, seed=2)
    a = smooth((t - 0.15) / 0.35) * (1 - smooth((t - 1.6) / 0.35))   # v5: yawn shot is 2.15 s
    img = comp(img * (1 - 0.15 * a), DAY_L, a)
    return neon_flicker(img, t)
def S_siya(t, t0):
    # 16y: Siyu (before the food: framed tight so the bowl in her key is out of shot)
    u = U('siya', t)
    src = talk(t, 'siyu', '016y1', hair=1.4)
    img, M = view(src, 820, lerp(400, 390, u), lerp(1.32, 1.38, u))
    return img
def S_jet(t, t0, tight=False):
    u = U('jet2' if tight else 'jet', t)
    src = talk(t, 'jet', '016y2', blinks=[L['016y2'] + 1.6])
    if not tight: img, M = view(src, lerp(1000, 990, u), lerp(500, 480, u), lerp(1.05, 1.12, u))
    else: img, M = view(src, 860, lerp(340, 350, u), lerp(1.7, 1.78, u))
    return img
def S_wide(t, t0):
    u = U('wide', t)
    img, M = view(IM['wide_empty'], lerp(760, 790, u), lerp(560, 600, u), lerp(1.0, 1.1, u))   # v3: empty table (no bowls yet)
    for (x, y, s) in [(370, 470, 1.0)]:                                                         # kitchen pot steam only
        sx, sy = pt(M, x, y); img = steam(img, t, sx, sy, 70 * s * M[0, 0], 200 * s * M[0, 0], 0.22, seed=x)
    tc = L['016z'] + 0.05
    if t >= tc:
        k = back_out(clamp01((t - tc) / 0.2))
        img = comp(img, CARD_DSC, min(1, k * 1.5), scale=0.9 + 0.1 * k, cx=300, cy=170)
    return neon_flicker(img, t)
def S_owner(t, t0):
    # bowls come down: camera rides the slam (drop + shake), steam bursts
    pre = clamp01((SLAM - t) / 0.22)
    src = talk(t, 'owner', '017a')
    img, M = view(src, 760, 560 - 60 * ease_io(pre), 1.06 + 0.04 * U('owner', t), sh=shake(t, SLAM, 22, 0.35, 3))
    for (x, y) in [(710, 700), (1030, 690)]:
        sx, sy = pt(M, x, y); img = steam(img, t, sx, sy, 80, 230, 0.3, seed=x)
        img = puff(img, sx, sy + 30, t, SLAM, 140, 0.5, 0.45)
    if 0 <= t - SLAM < 0.25: img = emph_marks(img, *pt(M, 870, 790), 170, t, 1.0, col=(1, 0.95, 0.85))
    return img
def S_siyu(t, t0, lid, key='siyu', z=(1.08, 1.16), chat=False, blinks=()):
    u = (t - t0) / max(0.1, shot_end(shot_at(t)[0]) - t0)
    src = talk(t, key, lid, blinks=blinks, hair=1.4)
    img, M = view(src, lerp(800, 810, ease_io(u)), lerp(470, 440, ease_io(u)), lerp(*z, ease_io(u)))
    if chat: img = chats(img, t, t0)
    return img
def S_tired(t, t0):
    u = U('tired', t)
    img, M = view(IM['tired'], lerp(780, 770, u), lerp(500, 480, u), lerp(1.05, 1.14, u))   # held key, slow push-in
    return img
def mk_kiss_card():
    # v4: 请问 qǐng wèn = excuse me, may I ask ✓  /  请吻 qǐng wěn = please kiss ✗   (tick and cross drawn as shapes, not glyphs)
    def dr(im, d):
        x, y, w, h = 50, 60, 700, 300
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 240), outline=(196, 140, 20, 255), width=5)
        d.text((x + 36, y + 22), '请问', font=font('hira', 74), fill=(50, 150, 70, 255))
        d.text((x + 230, y + 30), 'qǐng wèn', font=font('song', 42), fill=(110, 70, 45, 255))
        d.text((x + 230, y + 88), '= excuse me, may I ask', font=font('song', 32), fill=(110, 80, 60, 255))
        d.line([(x + 615, y + 60), (x + 640, y + 92), (x + 680, y + 36)], fill=(50, 160, 70, 255), width=10, joint='curve')
        d.line([(x + 30, y + 160), (x + w - 30, y + 160)], fill=(210, 180, 150, 255), width=3)
        d.text((x + 36, y + 176), '请吻', font=font('hira', 74), fill=(200, 70, 60, 255))
        d.text((x + 230, y + 184), 'qǐng wěn', font=font('song', 42), fill=(110, 70, 45, 255))
        d.text((x + 230, y + 242), '= please kiss', font=font('song', 32), fill=(110, 80, 60, 255))
        d.line([(x + 622, y + 196), (x + 672, y + 251)], fill=(210, 50, 45, 255), width=10); d.line([(x + 672, y + 196), (x + 622, y + 251)], fill=(210, 50, 45, 255), width=10)
    return rgba_layer(dr)
CARD_KISS_L = mk_kiss_card()
def S_fork(t, t0):
    img = S_fork0(t, t0)
    if t >= CARD_KISS:      # v4: screen-space card, top-left (clear of his face in both the wide framing and the punch-in)
        k = back_out(clamp01((t - CARD_KISS) / 0.2))
        img = comp(img, CARD_KISS_L, min(1, k * 1.5), scale=0.9 + 0.1 * k, cx=400, cy=210)
    return img
def S_react(t, t0):
    # v4, 17b2 second half: the owner (off screen) "你怎么不要个奶瓶？" lands on Logan.  Existing fork key, mouth closed, tight on his face
    # (a new framing of that drawing; the offend shot sits between this and the fork shot).  One code-drawn sweat drop; no pose change.
    u = U('react', t)
    img, M = view(IM['fork'], 830, lerp(335, 345, u), lerp(1.62, 1.7, u))
    k = t - t0 - 0.15
    if k > 0: px, py = pt(M, 1015, 205); img = sweat_drop(img, px, py + 34 * smooth((k - 0.2) / 0.9), 50 * back_out(k / 0.18))
    return img
def S_fork0(t, t0):
    u = U('fork', t)
    ts = L['017b1'] + wt('017b1', '叉子') - 0.3
    src = IM['fork' + ('_o' if flap('017b1', t) else '')]
    if t > ts and t < ts + 1.1:     # punch-in CUT to a tight framing on "叉子" (same drawing, different framing; no pose swap)
        img, M = view(src, 640, 430, 1.6, sh=shake(t, ts, 8, 0.2, 3))
        img = emph_marks(img, *pt(M, 560, 600), 90, t, 1.0, col=(1, 1, 1))
    else:
        img, M = view(src, lerp(800, 790, u), lerp(470, 450, u), lerp(1.05, 1.12, u))
    return img
def S_offend(t, t0):
    u = U('offend', t)
    src = talk(t, 'offend', '017b2')
    tv = VEIN
    img, M = view(src, lerp(760, 820, u), lerp(470, 480, u), lerp(1.05, 1.1, u), sh=shake(t, L['017b2'], 8, 0.25, 5))
    if t > tv:
        k = t - tv; x, y = pt(M, 650, 160); img = vein(img, x, y, 60 * back_out(k / 0.18))
    if t > SLURP:   # background customer slurps: little speed lines + steam at his bowl
        k = t - SLURP
        x, y = pt(M, 1050, 590)
        m = np.zeros((H, W), np.float32)
        for i in range(5):
            ang = math.radians(-160 + i * 18); r0 = 50 + 12 * math.sin(twos(t) * 20 + i)
            cv2.line(m, (int(x + math.cos(ang) * r0), int(y + math.sin(ang) * r0)), (int(x + math.cos(ang) * (r0 + 45)), int(y + math.sin(ang) * (r0 + 45))), 1.0, 5, cv2.LINE_AA)
        img = over(img, np.array([1, 1, 1], np.float32), m * (1 - clamp01((k - 0.6) / 0.3)))
    return img
def S_fist(t, t0):
    u = U('fist', t)
    j = math.sin(twos(t) * 46)
    img, M = view(IM['fist'], lerp(760, 750, u), lerp(560, 580, u), lerp(1.1, 1.18, u), sh=(4 * j, 3 * abs(j)))   # struggle = camera jitter only
    img = sweat_drop(img, *pt(M, 950, 260), 46 * back_out((t - t0 - 0.2) / 0.18)) if t > t0 + 0.2 else img
    img = splash(img, t, t0 + 0.75, *pt(M, 720, 860), 18, 3, (0.85, 0.55, 0.25), 0.5, 0.45)
    return img
IMPACT = FLICK + 4 / FPS
def S_scis(t, t0):
    u = U('scis', t)
    j = math.sin(twos(t) * 40)
    k = t - FLICK
    if k < 0:   # noodle-hanging close-up: key A, held, struggle jitter
        img, M = view(IM['scissor'], 800, lerp(470, 450, u), lerp(1.05, 1.1, u), sh=(4 * j, 2 * j))
        if (t - t0) > 0.4: img = sweat_drop(img, *pt(M, 1010, 260), 48 * back_out((t - t0 - 0.4) / 0.18))
        return img
    # hard CUT: insert on the bowl surface
    src = insert_src(0) if k < 2 / FPS else (insert_src(90) if k < 4 / FPS else insert_src())
    hit = t >= IMPACT
    img, M = view(src, *INS_C, sh=shake(t, IMPACT, 10, 0.2, 9) if hit else (0, 0))
    if hit:
        q = t - IMPACT
        img = crown(img, M, IMP_XY[0], IMP_XY[1], q, 0.6)
        img = splash(img, t, IMPACT, *pt(M, IMP_XY[0], IMP_XY[1] - 6), 22, 5, (0.8, 0.3, 0.1), 0.9, 0.3)
        if q < 0.25: img = emph_marks(img, *pt(M, IMP_XY[0], IMP_XY[1] - 10), 170, t, 1.0, col=(1, 1, 1))
    sx, sy = pt(M, 700, 640); img = steam(img, t, sx, sy, 80, 220, 0.2, seed=5)
    return img
def crown(img, M, x, y, q, sc=1.0):
    """broth splash crown + ripple ring: fully opaque, held 5 frames, drawn on the frame (no blending of the object body)."""
    f = int(q * FPS)
    if f > 4: return img
    s = M[0, 0] * sc; cx, cy = pt(M, x, y)
    m = np.zeros((H, W), np.float32); hi = np.zeros_like(m); ring = np.zeros_like(m)
    rr = (34 + 26 * f) * s
    cv2.ellipse(ring, (int(cx), int(cy)), (int(rr), int(rr * 0.26)), 0, 0, 360, 1.0, max(2, int(3.5 * s)), cv2.LINE_AA)
    if f == 0: cv2.ellipse(ring, (int(cx), int(cy)), (int(rr * 0.5), int(rr * 0.13)), 0, 0, 360, 1.0, max(2, int(3 * s)), cv2.LINE_AA)
    rg = np.random.default_rng(11)
    if f <= 1:   # jagged crown of broth
        w = (26 + 14 * f) * s; hmax = (34 + 18 * f) * s; N = 9
        top = []
        for i in range(N + 1):
            x = cx + (i / N - 0.5) * 2 * w * (1 + 0.25 * abs(i / N - 0.5))
            hh = hmax * (rg.uniform(0.75, 1.0) if i % 2 == 0 else rg.uniform(0.3, 0.5)) * (0.55 + 0.45 * math.sin(math.pi * i / N))
            top.append((x, cy - hh))
        bot = [(cx + w * 0.8 * math.cos(th), cy + w * 0.2 * math.sin(th)) for th in np.linspace(0, math.pi, 12)]
        cv2.fillPoly(m, [np.int32(top + bot)], 1.0, cv2.LINE_AA)
        for i in range(0, N + 1, 2):   # beads on the spike tips
            x, y = top[i]; r0 = rg.uniform(4, 6.5) * s
            cv2.circle(m, (int(x), int(y - r0 * (1 + f))), int(r0), 1.0, -1, cv2.LINE_AA)
            cv2.circle(hi, (int(x - r0 * 0.3), int(y - r0 * (1.3 + f))), max(1, int(r0 * 0.35)), 1.0, -1, cv2.LINE_AA)
        cv2.line(hi, (int(cx - w * 0.4), int(cy - hmax * 0.2)), (int(cx - w * 0.5), int(cy - hmax * 0.6)), 1.0, max(2, int(2.5 * s)), cv2.LINE_AA)
    else:        # crown collapsed: beads arcing outward and falling
        for i in range(10):
            side = -1 if i % 2 else 1; sp = rg.uniform(0.5, 1.0)
            tt = (f - 1) / 3
            x = cx + side * (20 + 70 * sp * tt * 1.6) * s; y = cy - (60 * sp * (1 - (2 * tt - 0.6) ** 2) + 5) * s
            r0 = rg.uniform(3, 6) * s
            cv2.circle(m, (int(x), int(y)), max(2, int(r0)), 1.0, -1, cv2.LINE_AA)
            cv2.circle(hi, (int(x - r0 * 0.3), int(y - r0 * 0.3)), max(1, int(r0 * 0.35)), 1.0, -1, cv2.LINE_AA)
    img = over(img, np.array([0.36, 0.14, 0.05], np.float32), cv2.dilate(m, np.ones((4, 4), np.uint8)))   # dark outline
    img = over(img, np.array([0.80, 0.42, 0.16], np.float32), m)
    img = over(img, np.array([0.88, 0.62, 0.36], np.float32), ring)
    return over(img, np.array([1.0, 0.95, 0.85], np.float32), hi)
def S_score(t, t0):
    u = (t - t0) / (shot_end('score') - t0)
    # Siyu's phone screen (her livestream view): the scissor close-up, framed in a phone, REC + score
    bg, _ = view(IM['wide'], 800, 600, 1.3)
    bg = cv2.GaussianBlur(bg, (0, 0), 10) * 0.45
    live, _ = view(IM['scissor'], 800, 470, 1.05 + 0.03 * u)
    pw, ph = 1240, 700; px, py = (W - pw) // 2, (H - ph) // 2 + 20
    img = bg.copy()
    cv2.rectangle(img, (px - 26, py - 26), (px + pw + 26, py + ph + 26), (0.06, 0.06, 0.07), -1)
    small = cv2.resize(live, (pw, ph), interpolation=cv2.INTER_AREA)
    img[py:py + ph, px:px + pw] = small
    s = 1   # v3: 0:1
    k = back_out(clamp01((t - t0 - 0.15) / 0.22))
    img = comp(img, SCORES[s], 1.0, scale=0.85 + 0.15 * k, cx=960, cy=270)
    # phone REC dot inside the screen
    m = np.zeros((H, W), np.float32); cv2.circle(m, (px + 50, py + 50), 14, 1.0, -1, cv2.LINE_AA)
    if int(t * 2) % 2 == 0: img = over(img, np.array([0.95, 0.12, 0.12], np.float32), m)
    z = 1.0 + 0.07 * ease_io(u)                         # slow push-in over the (now 2.6 s) hold
    Mz = np.float32([[z, 0, W / 2 * (1 - z)], [0, z, H * 0.42 * (1 - z)]])
    return cv2.warpAffine(img, Mz, (W, H), flags=cv2.INTER_LINEAR)
def S_spoon(t, t0):
    u = U('spoon', t)
    img, M = view(IM['spoon'], 780, lerp(500, 520, u), lerp(1.06, 1.12, u))   # held key: boss holds the spoon out (no drop swap)
    sx, sy = pt(M, 750, 620); img = steam(img, t, sx, sy, 80, 220, 0.25, seed=3)
    return img
def S_thank(t, t0):
    u = U('thank', t)
    # round 4: half-lidded, mumbled, holding the spoon (new key n_thank), slow sleepy nod (camera drifts down)
    src = talk(t, 'thank', '017b3')
    img, M = view(src, lerp(700, 705, u), lerp(400, 425, u), lerp(1.3, 1.36, u))
    return img   # v5: no chili specks on his lenses/cheek (read as lantern light spots; user: clean face)
def S_sink(t, t0):
    u = U('sink', t)
    img, M = view(IM['sink'], 760, lerp(470, 430, u), lerp(1.05, 1.16, u), rot=lerp(0, -1.5, u))
    fog = smooth((t - t0 - 0.6) / 2.6)
    img = lens_overlay(img, M, [(640, 540, 64, 45), (815, 500, 58, 48)], 0.9 * fog)
    for (x, y) in [(640, 690), (820, 690), (730, 680)]:
        sx, sy = pt(M, x, y); img = steam(img, t, sx, sy, 90, 330, 0.28 + 0.15 * fog, seed=x)
    return img
def S_plant17(t, t0):
    # v3 17c: "...睡觉……" -> his face drops into the bowl: tight framing of the faceplant key (different framing from the 26b
    # ending), camera jolt on impact, opaque broth splash + steam puff, fog on the glasses implied (face hidden in the bowl).
    u = U('plant17', t)
    pre = clamp01((SPL17 - t) / 0.25)
    img, M = view(IM['faceplant'], 800, lerp(470, 490, u) - 40 * ease_io(pre), lerp(1.55, 1.62, u), sh=shake(t, SPL17, 18, 0.35, 11))
    img = splash(img, t, SPL17, *pt(M, 815, 525), 40, 14, (0.85, 0.6, 0.3), 1.2, 0.6)     # broth splashes up both sides of his face
    img = splash(img, t, SPL17, *pt(M, 935, 525), 40, 15, (0.85, 0.6, 0.3), 1.2, 0.6)
    sx, sy = pt(M, 870, 510); img = puff(img, sx, sy, t, SPL17, 220, 0.6, 0.55)
    img = steam(img, t, sx, sy, 90, 260, 0.3, seed=17)
    if 0 <= t - SPL17 < 0.3: img = emph_marks(img, *pt(M, 830, 520), 150, t, 1.0, col=(1, 0.95, 0.85))
    return img
def S_flick2(t, t0):
    # round 4: he is still FACE-DOWN in the bowl (continuity with plant17): her finger pokes the top of his head, twice; the
    # next cut (wipe) is the jolt up.
    u = ease_io(clamp01((t - t0) / (shot_end('flick2') - t0)))
    k = sum(1 for tp in POKES if t >= tp)
    pk = POKES[k - 1] if k else t0
    img, M = view(IM['pokeplant'], lerp(880, 890, u), lerp(470, 460, u), lerp(1.22, 1.3, u), sh=shake(t, pk, 12, 0.3, 3 + k) if k else (0, 0))
    sx, sy = pt(M, 870, 540); img = steam(img, t, sx, sy, 80, 220, 0.25, seed=21)
    for tp in POKES:
        if 0 <= t - tp < 0.3: img = emph_marks(img, *pt(M, 1010, 283), 90, t, 1.0 - (t - tp) / 0.3, col=(1, 1, 1))
    return img
def S_wipe(t, t0):
    u = U('wipe', t)
    src = talk(t, 'wipe', '017d2')
    z = 1.08 + 0.06 * (1 - ease_out(clamp01((t - t0) / 0.15)))
    img, M = view(src, 780, 470, z * lerp(1.0, 1.05, u), sh=shake(t, t0, 18, 0.3, 4))
    if t - t0 < 0.45:
        m, c = focus_lines(t, 90, (0.6, 0.5), (1, 1, 1), 0.6 * (1 - (t - t0) / 0.45), seed=4)
        img = over(img, c, m)
    if t - t0 > 0.3: img = sweat_drop(img, *pt(M, 900, 220), 48 * back_out((t - t0 - 0.3) / 0.18))
    sx, sy = pt(M, 760, 900); img = steam(img, t, sx, sy, 80, 200, 0.2, seed=4)
    return img
def S_jolt(t, t0):
    u = U('jolt', t)
    src = talk(t, 'nerd', '018')
    z = 1.12 + 0.08 * (1 - ease_out(clamp01((t - t0) / 0.15)))
    img, M = view(src, 780, 440, z * lerp(1.0, 1.04, u), sh=shake(t, t0, 18, 0.3, 4))
    if t - t0 < 0.5:
        m, c = focus_lines(t, 90, (0.6, 0.5), (1, 1, 1), 0.7 * (1 - (t - t0) / 0.5), seed=4)
        img = over(img, c, m)
    if t - t0 < 0.07: img = flash(img, 0.4)
    return img
def S_nap(t, t0):
    u = U('nap', t)
    t_a = L['018'] + wt('018', '我们') - 0.1; t_b = L['018'] + wt('018', '三十天') - 0.05
    du = clamp01((t - t_a) / (t_b - t_a))
    skull = clamp01((t - t_b) / 0.25)
    src = napkin_chart(IM['napkin'], du, skull)
    img, M = view(src, lerp(820, 860, u), lerp(600, 620, u), lerp(1.12, 1.25, u), sh=shake(t, t_b, 8, 0.25, 6))
    img = napkin_labels(img, M, du, skull)
    return img
def S_phone(t, t0):
    u = U('phone', t)
    s = ease_out(clamp01((t - t0) / 0.45))   # the slide: camera follows the phone across the table
    img, M = view(IM['phone_p'], lerp(980, 800, s) + 20 * u, lerp(560, 470, s), lerp(1.1, 1.3, u))
    return img
def S_mag(t, t0):
    u = U('mag', t)
    bg, _ = view(IM['wide'], 1200, 300, 1.6 + 0.05 * u)
    bg = cv2.GaussianBlur(bg, (0, 0), 12) * 0.4
    m, c = focus_lines(t, 70, (0.55, 0.62), (1, 0.85, 0.5), 0.35, seed=12)
    bg = over(bg, c, m)
    k = back_out(clamp01((t - t0) / 0.22), 1.6)
    lay = MAG; h, w = lay.shape[:2]; sc = (0.7 + 0.04 * u) * (1.5 - 0.5 * k)
    Mm = cv2.getRotationMatrix2D((w / 2, h / 2), -4 + 2 * u, sc); Mm[0, 2] += 960 - w / 2; Mm[1, 2] += 455 - h / 2
    L4 = cv2.warpAffine(lay, Mm, (W, H), flags=cv2.INTER_LINEAR)
    img = bg * (1 - L4[..., 3:4]) + L4[..., :3] * L4[..., 3:4]
    img = cv2.warpAffine(img, np.float32([[1, 0, 0], [0, 1, 0]]) + np.float32([[0, 0, shake(t, t0 + 0.18, 14, 0.3)[0]], [0, 0, 0]]), (W, H), borderMode=cv2.BORDER_REFLECT)
    return sparkles(img, t, 10, 31, (600, 100, 1320, 820), 8, 24, (1, 0.95, 0.75))
DEV_LENS = (845, 470)
def S_dev(t, t0, flare=0.0):
    tt = t - t0
    u = ease_io(clamp01(tt / max(0.1, shot_end(shot_at(t)[0]) - t0)))
    img, M = view(IM['device'], lerp(860, 850, u), lerp(560, 470, u), lerp(1.12, 1.22, u) + 0.1 * flare)
    if flare == 0 and tt < 0.35:   # click: plug seated, spark at the port
        img = emph_marks(img, *pt(M, 705, 865), 70, t, 1.0 - tt / 0.35, col=(1, 0.95, 0.8))
    rise = ease_out(clamp01((tt - 0.25) / 0.6)) if flare == 0 else 1.0
    lx, ly = pt(M, *DEV_LENS)
    if rise > 0:
        h = holo_layer(t, lx, ly - 8, 430 * M[0, 0] * rise / 1.2, rise, flare)
        img = img + h[..., None] * GOLDC
    if flare > 0:
        k = clamp01(tt / 0.85)
        m, c = focus_lines(t, 90, (0.45, 0.45), (1, 0.85, 0.4), 0.6 * (1 - k), seed=8, cx=lx, cy=ly - 200)
        img = over(img, c, m)
        if tt < 0.1: img = flash(img, 0.45, (1, 0.9, 0.6))
        img = sparkles(img, t, 18, 13, (lx - 400, ly - 600, lx + 400, ly), 10, 34, (1, 0.9, 0.55))
    return np.clip(img, 0, 1)
def S_pull(t, t0):
    u = U('pull', t)
    src = talk(t, 'pull', '021a' if t >= L['021a'] - 0.05 else None)
    img, M = view(src, lerp(640, 620, u), lerp(470, 460, u), lerp(1.08, 1.14, u))
    tt = t - t0
    scan = clamp01(tt / 0.8)
    # gold wireframe sweeps down over him
    e = cv2.warpAffine(PULL_E, M, (W, H))
    yy = np.arange(H, dtype=np.float32)[:, None]
    sweep = np.clip((scan * (H + 200) - yy) / 120, 0, 1)
    img = img * (1 - 0.18 * sweep[..., None] * (scan < 1)) + (e * sweep)[..., None] * GOLDC * 0.95
    if scan < 1:
        ly = scan * (H + 200) - 60; m = np.zeros((H, W), np.float32); cv2.line(m, (0, int(ly)), (W, int(ly)), 1.0, 4, cv2.LINE_AA)
        img = img + cv2.GaussianBlur(m, (0, 0), 6)[..., None] * GOLDC * 0.8
    if tt > 0.6:   # ghost arms: the predicted next stretch-and-slap keeps playing while he freezes
        cyc = ((tt - 0.6) / 1.1) % 1.0
        g = ghost_arms(src.shape, math.sin(math.pi * cyc))
        g = cv2.warpAffine(g, M, (W, H))
        img = img + (cv2.GaussianBlur(g, (0, 0), 3) * 1.4 + g)[..., None] * GOLDC * 0.75
    a = smooth((tt - 0.5) / 0.3) * (1 - smooth((t - (L['021a'] - 0.2)) / 0.3))
    if a > 0: img = comp(img, CARD_LANT, a, dx=-30 * (1 - a))
    if t >= L['021a']:
        img = emph_marks(img, *pt(M, 610, 160), 90, t, clamp01((t - L['021a']) / 0.1), col=(0.25, 0.12, 0.08))
    return np.clip(img, 0, 1)
def S_nerd2(t, t0):
    u = U('nerd2', t)
    src = IM['nerd' + ('_o' if flap('022', t) else '')]       # held key + push-in (pose swap dropped)
    img, M = view(src, lerp(760, 790, u), lerp(450, 430, u), lerp(1.1, 1.2, u), sh=(3 * math.sin(twos(t) * 13), 0))
    img = sparkles(img, t, 6, 17, (*pt(M, 640, 240), *pt(M, 920, 330)), 8, 22)
    m, c = speed_lines_h(t, 20, 0.12, seed=2)
    return over(img, c, m)
def S_pluck(t, t0):
    # v2 continuity: the pluck is SHOWN (insert: her hand pinches the chopsticks out of his fingers); camera whips with the pull
    tt = t - t0; u = clamp01(tt / (shot_end('pluck') - t0))
    img, M = view(IM['pluck'], lerp(760, 860, ease_out(u)), 500, 1.12, sh=shake(t, t0 + 0.08, 8, 0.2, 4))
    m, c = speed_lines_h(t, 30, 0.45, seed=4)
    return over(img, c, m)
def S_siyu3(t, t0):
    img = S_siyu(t, t0, '023', 'siyu2', (1.1, 1.14))
    k = back_out(clamp01((t - L['023'] - 0.05) / 0.2))
    return comp(img, CARD_SRH, min(1, k * 1.5), scale=0.9 + 0.1 * k, cx=330, cy=170)
def S_empty(t, t0):
    u = U('empty', t)
    src = talk(t, 'empty', '024')
    img, M = view(src, 880, lerp(455, 445, u), lerp(1.45, 1.5, u))   # (same: keeps the old stub paint-out out of frame)
    tt = t - t0
    img = qmark(img, *pt(M, 1060, 180), 100 * back_out(clamp01(tt / 0.2)), 1.0)   # his hand is empty: "?"
    return vig(img, 0.55)
CARD_RS = card_layer([('上热搜', 'hira', 64, (200, 70, 110, 255), 16), ('shàng rèsōu', 'song', 32, MID, 98),
                      ('= "to trend"', 'song', 32, DARK, 140)], 70, 70, 470, 200)
def S_play(t, t0):
    # v3 24a: play-button pupils + her line gives them context ("the fam will love this! this is going to trend!")
    u = U('play', t)
    src = talk(t, 'siyu2', '024a')
    img, M = view(src, 860, lerp(380, 370, u), lerp(1.45, 1.55, u))
    img = play_pupils(img, M, [(812, 327), (922, 327)], clamp01((t - t0) / 0.18))
    img = sparkles(img, t, 12, 23, (*pt(M, 700, 200), *pt(M, 1050, 460)), 10, 30, (1, 0.9, 0.95))
    tc = L['024a'] + wt('024a', '热搜') - 0.1
    if t >= tc:
        k = back_out(clamp01((t - tc) / 0.2))
        img = comp(img, CARD_RS, min(1, k * 1.5), scale=0.9 + 0.1 * k, cx=300, cy=170)
    return img
def S_egg(t, t0):
    u = U('egg', t)
    img, M = view(IM['egg'], lerp(860, 820, u), 580, 1.1 + 0.05 * u)   # held key, camera move only
    if t - t0 > 0.45: img = glint(img, *pt(M, 760, 690), t, t0 + 0.5, 70)
    return img
def glint(img, x, y, t, t0, s=70):
    u = (t - t0) / 0.45
    if u < 0 or u > 1: return img
    m = np.zeros((H, W), np.float32); star(m, x, y, s * math.sin(math.pi * u), 0.3)
    img = over(img, np.array([1, 0.95, 0.8], np.float32), cv2.GaussianBlur(m, (0, 0), 6) * 0.8)
    return over(img, np.ones(3, np.float32), m)
def S_siyu4(t, t0):
    img = S_siyu(t, t0, '025', 'siyu2', (1.0, 1.06), blinks=[L['025'] + 1.6])
    ts = L['025'] + wt('025', '用') - 0.2
    if t > ts:
        n = min(len(TITLE_S), int((t - ts) / 0.11) + 1)
        k = back_out(clamp01((t - ts) / 0.2))
        img = paste_rgba(img, NOTES[n], 1300, 330 + 60 * (1 - k), min(1, k * 1.4))
    return img
def S_grin(t, t0):
    u = U('grin', t)
    src = talk(t, 'empty', '026')
    img, M = view(src, 880, 450, lerp(1.45, 1.5, u))   # framed right of the old stub paint-out above the left lantern
    return sparkles(img, t, 16, 5, (0, 0, W, H), 12, 34, (1, 0.97, 0.85))
def S_drain(t, t0):
    u = U('drain', t)
    src = talk(t, 'tired', '026')
    img, M = view(src, 860, 420, lerp(1.4, 1.5, u))
    k = smooth((t - t0) / 0.5)
    g = img.mean(2, keepdims=True); img = img * (1 - 0.55 * k) + g * 0.55 * k
    img = gloom_lines(img, t, t0, a=0.5 * k, avoid=(700, 1220))
    kc = back_out(clamp01((t - t0 - 0.35) / 0.2))
    return comp(img, COUNTER, min(1, kc * 1.5), scale=0.85 + 0.15 * kc, cx=1590, cy=130)
def S_panic(t, t0):
    u = U('panic', t)
    src = talk(t, 'panic2', '026a')   # v3: phone held OUT in front of him, thumb over the dial pad
    img, M = view(src, 760, 420, lerp(1.1, 1.18, u), sh=(5 * math.sin(twos(t) * 37), 3 * math.cos(twos(t) * 29)))
    for i, (x, y) in enumerate([(840, 170), (600, 200)]):
        k = t - t0 - 0.1 - 0.35 * i
        if k > 0: px, py = pt(M, x, y); img = sweat_drop(img, px, py + 30 * smooth((k - 0.2) / 0.8), 46 * back_out(k / 0.18))
    return img
def S_siyu5(t, t0):
    return S_siyu(t, t0, '026b', 'siyu2', (1.12, 1.16))
def S_plant(t, t0):
    u = U('plant', t)
    img, M = view(IM['faceplant'], 760, 500, lerp(1.12, 1.2, u), sh=shake(t, SPLASH, 16, 0.35, 11))
    img = splash(img, t, SPLASH, *pt(M, 830, 560), 40, 12, (0.85, 0.6, 0.3), 1.0, 0.6)
    sx, sy = pt(M, 890, 520); img = steam(img, t, sx, sy, 90, 260, 0.25, seed=5)
    k = back_out(clamp01((t - SPLASH - 0.25) / 0.2))
    return comp(img, CARD_LEI, min(1, k * 1.5), scale=0.9 + 0.1 * k, cx=390, cy=210)
def S_asleep(t, t0):
    u = U('asleep', t)
    img, M = view(IM['asleep'], lerp(760, 780, u), lerp(560, 580, u), lerp(1.0, 1.05, u))
    img = zzz(img, t, t0, *pt(M, 640, 430))
    sx, sy = pt(M, 850, 520); img = steam(img, t, sx, sy, 60, 160, 0.2, seed=9)
    return img
ROBO_EYE = (735, 615)
def S_robot(t, t0):
    tt = t - t0
    u = ease_io(clamp01(tt / (T_END - t0)))
    sw = ease_io(clamp01((tt - 0.3) / 0.6))   # camera "swivel": the robot turns toward the table (pan + slight rotation)
    img, M = view(IM['robot'], lerp(820, 760, sw), lerp(560, 600, u), lerp(1.0, 1.45, u), rot=lerp(1.5, 0, sw))
    on = (BEEP <= t < BEEP + 0.45) or (BEEP + 0.8 <= t < BEEP + 1.25) or t >= BEEP + 1.6
    if on:
        x, y = pt(M, *ROBO_EYE); m = np.zeros((H, W), np.float32)
        cv2.circle(m, (int(x), int(y)), int(18 * M[0, 0]), 1.0, -1, cv2.LINE_AA)
        img = over(img, np.array([1, 0.15, 0.12], np.float32), cv2.GaussianBlur(m, (0, 0), 2))
        img = img + cv2.GaussianBlur(m, (0, 0), 40)[..., None] * np.array([0.9, 0.08, 0.05], np.float32) * 1.4
    img = vig(img, 0.5)
    return np.clip(img, 0, 1)

FN = {'yawn': S_yawn, 'siya': S_siya, 'jet': S_jet, 'jet2': lambda t, t0: S_jet(t, t0, True), 'wide': S_wide, 'owner': S_owner, 'siyu': lambda t, t0: S_siyu(t, t0, '017b', chat=True, blinks=[L['017b'] + 2.2]),
      'tired': S_tired, 'fork': S_fork, 'offend': S_offend, 'react': S_react, 'fist': S_fist, 'scis': S_scis, 'score': S_score, 'spoon': S_spoon,
      'thank': S_thank, 'sink': S_sink, 'plant17': S_plant17, 'flick2': S_flick2,
      'siyu6': lambda t, t0: S_siyu(t, t0, '017d1', z=(1.12, 1.16)), 'wipe': S_wipe, 'nap': S_nap,
      'siyu2': lambda t, t0: S_siyu(t, t0, '019', z=(1.05, 1.1), blinks=[L['019'] + 0.9]), 'phone': S_phone, 'mag': S_mag,
      'nerd': lambda t, t0: (lambda r: r[0])(view(talk(t, 'nerd', '021'), 780, 440, 1.12 + 0.05 * U('nerd', t))),
      'dev': S_dev, 'pull': S_pull, 'nerd2': S_nerd2, 'pluck': S_pluck, 'siyu3': S_siyu3, 'empty': S_empty,
      'flare': lambda t, t0: S_dev(t, t0, flare=1.0 - 0.6 * clamp01((t - t0) / 0.85)), 'play': S_play,
      'siyu4': S_siyu4, 'grin': S_grin, 'drain': S_drain, 'panic': S_panic, 'siyu5': S_siyu5, 'plant': S_plant,
      'asleep': S_asleep, 'robot': S_robot}
NO_REC = {'yawn', 'wide', 'score', 'mag', 'robot'}   # REC dot = Siyu's livestream framing (off on inserts / the final robot POV)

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
