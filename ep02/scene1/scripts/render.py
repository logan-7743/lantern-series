# Ep02 scene 1 renderer (The morning run: script lines 1-20; v3 pass Dec 27 adds lines 2a, 5a, 11a, 16a and three cards).  Same pipeline as ep01/scene6/scripts/render.py:
# held key drawings + camera moves, mouth flaps on twos from aligned masked-edit patches, code-drawn FX / cards / HUD / screen text.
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

KEYS = ['wide_sleep', 'logan_lift', 'env_cu', 'logan_cap', 'cap_on', 'street_wide', 'auntie', 'run_side', 'kid_point', 'logan_grin', 'kid_sparkle',
        'logan_touch', 'mum_drag', 'phone_hand', 'siyu_desk', 'siyu_dead', 'logan_phone', 'logan_ok', 'baozi_run']
IM = {k: rd(G + k + '.png') for k in KEYS}
IM['phone_hand'] = np.ascontiguousarray(IM['phone_hand'][:, ::-1])     # mirrored: the drawing came out as a left hand; the phone stays in his RIGHT hand
OPEN = {'logan_cap': 'cap_open', 'kid_point': 'kidp_open', 'kid_sparkle': 'kids_open', 'logan_grin': 'grin_open', 'logan_touch': 'ltouch_open',
        'siyu_desk': 'desk_open', 'siyu_dead': 'dead2_open', 'logan_phone': 'lphone_open', 'logan_ok': 'lok_open', 'logan_lift': 'lift_open'}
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
    """GFC + ring embossed in gold on the blank black wax seal (same treatment as ep01 scene 6's doormat insert)."""
    lay = Image.new('L', (220, 220), 0); d = ImageDraw.Draw(lay)
    d.text((110, 108), 'GFC', font=font('heavy', size), fill=255, anchor='mm')
    d.ellipse([110 - r, 110 - r, 110 + r, 110 + r], outline=255, width=3)
    lay = lay.rotate(rot, resample=Image.BICUBIC)
    m = np.zeros(img.shape[:2], np.float32); x0, y0 = int(cx - 110), int(cy - 110)
    m[y0:y0 + 220, x0:x0 + 220] = np.array(lay).astype(np.float32) / 255
    m = cv2.GaussianBlur(m, (0, 0), 0.6)[..., None]
    return img * (1 - m) + np.array([0.80, 0.64, 0.28], np.float32) * m
IM['env_cu'] = _seal(IM['env_cu'], 492, 541, 30, 0, 26)
def qr_img(n=25, cell=16, seed=7):
    """a QR-looking matrix (three finder squares + noise); decorative, not a real code."""
    r = np.random.default_rng(seed); g = (r.uniform(size=(n, n)) < 0.48).astype(np.uint8)
    def finder(y, x):
        g[y:y + 8, x:x + 8] = 0; g[y:y + 7, x:x + 7] = 1; g[y + 1:y + 6, x + 1:x + 6] = 0; g[y + 2:y + 5, x + 2:x + 5] = 1
    g[:8, :8] = 0; g[:8, n - 8:] = 0; g[n - 8:, :8] = 0
    finder(0, 0); finder(0, n - 7); finder(n - 7, 0)
    q = np.kron(1 - g, np.ones((cell, cell), np.uint8)) * 255
    return np.pad(q, cell, constant_values=255)
QR = qr_img()
def _placard(img, quad):
    """the stall's payment placard: QR + 扫码支付, printed on the blank white board in its own perspective."""
    lay = Image.new('L', (400, 560), 255); d = ImageDraw.Draw(lay)
    d.rectangle([0, 0, 400, 96], fill=70); d.text((200, 48), '扫码支付', font=font('heavy', 62), fill=255, anchor='mm')
    q = Image.fromarray(QR).resize((330, 330), Image.NEAREST); lay.paste(q, (35, 120))
    d.text((200, 505), '包子铺', font=font('heavy', 58), fill=40, anchor='mm')
    Mp = cv2.getPerspectiveTransform(np.float32([(0, 0), (400, 0), (400, 560), (0, 560)]), np.float32(quad))
    ink = cv2.warpPerspective(np.array(lay).astype(np.float32) / 255, Mp, (img.shape[1], img.shape[0]), flags=cv2.INTER_AREA, borderValue=1.0)
    return img * ink[..., None] + (1 - ink[..., None]) * img * 0.12
IM['auntie'] = _placard(IM['auntie'], [(278, 684), (455, 676), (461, 925), (284, 936)])
for k, pk in OPEN.items():
    IM[k + '_o'] = patch_on(IM[k], pk) if os.path.exists(G + f'layers/{pk}.png') else IM[k]

# ------------------------------------------------------------------ the phone screen (phone_hand, mirrored): UI drawn in code inside the dark screen only
_p = IM['phone_hand']; _hsv = cv2.cvtColor((_p * 255).astype(np.uint8), cv2.COLOR_RGB2HSV)
_m = ((_hsv[..., 2] > 30) & (_hsv[..., 2] < 75) & (_hsv[..., 1] < 60)).astype(np.uint8)
_n, _lab, _st, _ = cv2.connectedComponentsWithStats(_m); _i = 1 + int(np.argmax(_st[1:, 4]))
PH_X, PH_Y, PH_W, PH_H = [int(v) for v in _st[_i][:4]]
PH_MASK = cv2.GaussianBlur(cv2.erode(cv2.morphologyEx((_lab == _i).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 0.8)[..., None]
UW, UH = 704, 1446          # UI canvas (2x the screen's source size)
def _ui(draw_fn, bg):
    im = Image.new('RGB', (UW, UH), bg); draw_fn(im, ImageDraw.Draw(im)); return im
def _handset(d, cx, cy, s, col, rot):
    im = Image.new('RGBA', (s * 2, s * 2), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.arc([s * 0.45, s * 0.7, s * 1.55, s * 1.9], 200, 340, fill=col, width=int(s * 0.2))
    dd.rounded_rectangle([s * 0.36, s * 0.86, s * 0.74, s * 1.2], 8, fill=col); dd.rounded_rectangle([s * 1.26, s * 0.86, s * 1.64, s * 1.2], 8, fill=col)
    return im.rotate(rot, resample=Image.BICUBIC)
def ui_call(t):
    def dr(im, d):
        for y in range(0, UH, 4): d.rectangle([0, y, UW, y + 4], fill=(28 + y // 60, 30 + y // 48, 44 + y // 36))
        pul = 0.5 + 0.5 * math.sin(twos(t) * 9)
        d.ellipse([UW / 2 - 150 - 26 * pul, 250 - 26 * pul, UW / 2 + 150 + 26 * pul, 550 + 26 * pul], outline=(255, 205, 90), width=5)
        d.ellipse([UW / 2 - 150, 250, UW / 2 + 150, 550], fill=(236, 214, 190))
        d.text((UW / 2, 396), '丝', font=font('kai', 190), fill=(120, 70, 50), anchor='mm')
        d.text((UW / 2, 680), '刘丝雨', font=font('heavy', 120), fill=(255, 255, 255), anchor='mm')
        f = font('hei', 56); w_ = d.textlength('来电', font=f); x0 = UW / 2 - (w_ + 90) / 2
        d.text((x0, 800), '来电', font=f, fill=(200, 205, 220), anchor='lm')
        for i in range(3):
            if i <= int(twos(t) * 3) % 3: d.ellipse([x0 + w_ + 22 + i * 26 - 6, 812, x0 + w_ + 22 + i * 26 + 6, 824], fill=(200, 205, 220))
        for cx_, col, rot in ((190, (225, 70, 70), 135), (UW - 190, (70, 185, 120), 0)):
            d.ellipse([cx_ - 92, 1130, cx_ + 92, 1314], fill=col)
            hs = _handset(d, cx_, 1222, 70, (255, 255, 255, 255), rot); im.paste(hs, (int(cx_ - 70), 1222 - 78), hs)
    return _ui(dr, (30, 32, 46))
def ui_scan(t, t0):
    def dr(im, d):
        d.rectangle([0, 0, UW, UH], fill=(64, 60, 56))
        d.rectangle([0, 0, UW, 150], fill=(24, 22, 22)); d.text((UW / 2, 82), '扫一扫', font=font('heavy', 64), fill=(255, 255, 255), anchor='mm')
        q = Image.fromarray(QR).convert('RGB').resize((440, 440), Image.NEAREST); im.paste(q, (132, 420))
        c = (255, 205, 90); x0, y0, x1, y1 = 92, 380, 612, 900; Lc = 70
        for (x, y, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
            d.line([(x, y), (x + sx * Lc, y)], fill=c, width=10); d.line([(x, y), (x, y + sy * Lc)], fill=c, width=10)
        u = ((t - t0) * 1.6) % 1.0; ys = y0 + 20 + (y1 - y0 - 40) * u
        d.rectangle([x0 + 16, ys - 4, x1 - 16, ys + 4], fill=(255, 225, 130))
        d.text((UW / 2, 1010), '包子铺', font=font('hei', 54), fill=(235, 230, 220), anchor='mm')
    return _ui(dr, (64, 60, 56))
def ui_paid(t, t0):
    k = back_out(clamp01((t - t0) / 0.25), 2.4)
    def dr(im, d):
        r = int(150 * k); cx_, cy_ = UW // 2, 430
        d.ellipse([cx_ - r, cy_ - r, cx_ + r, cy_ + r], fill=(240, 160, 40))
        if k > 0.6: d.line([(cx_ - 74, cy_ + 4), (cx_ - 20, cy_ + 58), (cx_ + 82, cy_ - 52)], fill=(255, 255, 255), width=30, joint='curve')
        d.text((UW / 2, 720), '支付成功', font=font('heavy', 124), fill=(40, 34, 30), anchor='mm')
        fy, f3 = font('hira', 170), font('heavy', 220); wy, w3 = d.textlength('¥', font=fy), d.textlength('3', font=f3); x0 = UW / 2 - (wy + 14 + w3) / 2
        d.text((x0, 940), '¥', font=fy, fill=(40, 34, 30), anchor='lm'); d.text((x0 + wy + 14, 930), '3', font=f3, fill=(40, 34, 30), anchor='lm')
        d.line([(120, 1090), (UW - 120, 1090)], fill=(225, 220, 212), width=4)
        d.text((UW / 2, 1170), '包子铺', font=font('hei', 60), fill=(130, 124, 118), anchor='mm')
    return _ui(dr, (252, 250, 246))
def phone_src(ui):
    lay = IM['phone_hand'].copy()
    u = cv2.resize(np.array(ui).astype(np.float32) / 255, (PH_W, PH_H), interpolation=cv2.INTER_AREA)
    reg = lay[PH_Y:PH_Y + PH_H, PH_X:PH_X + PH_W]; m = PH_MASK[PH_Y:PH_Y + PH_H, PH_X:PH_X + PH_W]
    lay[PH_Y:PH_Y + PH_H, PH_X:PH_X + PH_W] = reg * (1 - m) + u * m
    return lay

# ------------------------------------------------------------------ cards / HUD / stickers
def pair_card(x, y, w, good, good_py, good_en, bad, bad_py, bad_en, gsz=120, bsz=84):
    """learner card: the right word (gold, check) above the wrong one (grey, struck, cross)."""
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
CARD_QING = pair_card(1150, 80, 700, '青', 'qīng', 'bruised (black and blue)', '黑色', 'hēisè', 'the colour black')
def word_card(x, y, w, han, py, en, hsz=112, h=190):
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 34, y + h / 2 - 4), han, font=font('heavy', hsz), fill=(220, 160, 30, 255), anchor='lm')
        tx = x + 34 + d.textlength(han, font=font('heavy', hsz)) + 28
        d.text((tx, y + h / 2 - 34), py, font=font('song', 50), fill=DARK, anchor='lm')
        d.text((tx, y + h / 2 + 34), en, font=font('song', 34), fill=MID, anchor='lm')
    return rgba_layer(dr)
CARD_PANDA = word_card(1150, 446, 700, '熊猫眼', 'xióngmāo yǎn', '"panda eye": a black eye', hsz=84, h=170)
CARD_ZHUANG = word_card(715, 36, 490, '装', 'zhuāng', 'to install', hsz=104, h=170)
CARD_YUE = word_card(1010, 70, 850, '越快越好', 'yuè kuài yuè hǎo', 'the sooner the better', hsz=92)
# v3 cards
CARD_XM = pair_card(1150, 80, 700, '熊猫', 'xióngmāo', 'panda', '胸毛', 'xiōngmáo', 'chest hair')
CARD_BT = word_card(1300, 80, 550, '变态', 'biàntài', 'pervert', hsz=104, h=180)
def note_card(x, y, w, han, py, en, note, hsz=100, h=262):
    """word card with a usage warning under a rule (red dot drawn as a shape)."""
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 34, y + 92), han, font=font('heavy', hsz), fill=(220, 160, 30, 255), anchor='lm')
        tx = x + 34 + d.textlength(han, font=font('heavy', hsz)) + 28
        d.text((tx, y + 60), py, font=font('song', 50), fill=DARK, anchor='lm')
        d.text((tx, y + 126), en, font=font('song', 36), fill=MID, anchor='lm')
        d.line([(x + 30, y + 180), (x + w - 30, y + 180)], fill=(225, 215, 200, 255), width=3)
        dot(d, x + 48, y + 220, 9, (215, 60, 50, 255))
        d.text((x + 72, y + 219), note, font=font('song', 32), fill=(170, 60, 50, 255), anchor='lm')
    return rgba_layer(dr)
CARD_TMD = note_card(1090, 50, 780, '他妈的', 'tā mā de', '"damn it"', "rude: know it, don't say it to your boss")
def mk_place():
    def dr(im, d):
        d.rounded_rectangle([80, 60, 560, 210], 22, fill=(30, 22, 14, 170))
        f = font('heavy', 64); wa, wb = d.textlength('新海', font=f), d.textlength('老街', font=f); x0 = 320 - (wa + wb + 60) / 2
        d.text((x0, 116), '新海', font=f, fill=(255, 244, 220, 255), anchor='lm'); d.text((x0 + wa + 60, 116), '老街', font=f, fill=(255, 244, 220, 255), anchor='lm')
        dot(d, x0 + wa + 30, 116, 7, (255, 205, 90, 255))
        d.text((320, 174), 'Xinhai, Old Street', font=font('song', 34), fill=(240, 220, 180, 255), anchor='mm')
    return rgba_layer(dr)
CARD_PLACE = mk_place()
def mk_unread():
    x, y, w, h = 1250, 110, 590, 210; col = (255, 205, 90)
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 14, fill=(20, 14, 8, 215), outline=col + (255,), width=3)
        for (sx, sy) in ((x - 8, y - 8), (x + w + 8, y - 8), (x - 8, y + h + 8), (x + w + 8, y + h + 8)):
            dx = 30 if sx < x else -30; dy = 30 if sy < y else -30
            d.line([(sx, sy), (sx + dx, sy)], fill=col + (255,), width=4); d.line([(sx, sy), (sx, sy + dy)], fill=col + (255,), width=4)
        draw_lantern(d, x + 66, y + 78, 68, col + (255,), 4)
        f = font('heavy', 76)
        d.text((x + 130, y + 76), '未读', font=f, fill=(255, 240, 200, 255), anchor='lm')
        cx_ = x + 130 + d.textlength('未读', font=f) + 22
        dot(d, cx_, y + 60, 7, (255, 240, 200, 255)); dot(d, cx_, y + 96, 7, (255, 240, 200, 255))        # the colon, drawn as two dots
        d.ellipse([cx_ + 40, y + 28, cx_ + 136, y + 124], fill=(225, 60, 50, 255))
        d.text((cx_ + 88, y + 74), '1', font=font('heavy', 70), fill=(255, 255, 255, 255), anchor='mm')
        d.text((x + 34, y + 162), 'unread: 1', font=font('song', 38), fill=(215, 200, 170, 255), anchor='lm')
    return rgba_layer(dr)
HUD_UNREAD = mk_unread()
def mk_morning():
    def dr(im, d):
        d.rounded_rectangle([80, 60, 560, 210], 22, fill=(30, 22, 14, 170))
        d.text((320, 116), '第二天早上', font=font('heavy', 64), fill=(255, 244, 220, 255), anchor='mm')
        d.text((320, 174), 'The next morning', font=font('song', 34), fill=(240, 220, 180, 255), anchor='mm')
    return rgba_layer(dr)
CARD_MORNING = mk_morning()
def fx_text(img, s, x, y, sz, a=1.0, col=(255, 255, 255, 255), edge=(40, 25, 20, 255), rot=0.0, fk='heavy'):
    def dr(im, d): d.text((x, y), s, font=font(fk, sz), fill=col, anchor='mm', stroke_width=max(4, sz // 14), stroke_fill=edge)
    lay = rgba_layer(dr)
    if rot:
        M = cv2.getRotationMatrix2D((x, y), rot, 1.0); lay = cv2.warpAffine(lay, M, (W, H), flags=cv2.INTER_LINEAR)
    return comp(img, lay, a)
def motes(img, t, seed=3, n=22, a=0.5):
    """slow warm dust motes in the morning light (tiny soft discs, drawn on twos)."""
    r = np.random.default_rng(seed); m = np.zeros((H, W), np.float32); tb = twos(t)
    for i in range(n):
        x0, y0 = r.uniform(0, W), r.uniform(0, H * 0.8); sp = r.uniform(6, 18); ph = r.uniform(0, 6.28)
        x = (x0 + 14 * math.sin(tb * 0.5 + ph)) % W; y = (y0 - sp * tb) % (H * 0.8)
        cv2.circle(m, (int(x), int(y)), int(r.uniform(2, 4)), float(0.5 + 0.5 * math.sin(tb * 1.3 + ph) ** 2), -1, cv2.LINE_AA)
    return over(img, np.array([1, 0.95, 0.8], np.float32), cv2.GaussianBlur(m, (0, 0), 1.2) * a)

# ------------------------------------------------------------------ shots
def S_wide(t, t0):
    u = U('wide', t); tt = t - t0
    sh = (math.sin(twos(t) * 50) * 2.5, 0) if ALARM <= t < LIFT0 and int((t - ALARM) / 0.26) % 2 == 0 else (0, 0)       # the alarm buzzes
    img, M = view(IM['wide_sleep'], lerp(750, 790, u), lerp(520, 500, u), lerp(1.0, 1.08, u), sh=sh)
    img = motes(img, t)
    for i in range(3):
        ph = (tt * 0.55 + i / 3) % 1.0
        X, Y = pt(M, 560 + 60 * ph + 16 * i, 250 - 150 * ph)
        if tt > 0.2: img = fx_text(img, 'Z', X, Y, int(34 + 44 * ph), a=min(1.0, 3 * (1 - ph)) * min(1, ph * 6), col=(235, 240, 255, 255), edge=(60, 70, 110, 255), rot=-12, fk='hira')
    if t >= ALARM and int((t - ALARM) / 0.26) % 2 == 0: img = emph_marks(img, *pt(M, 900, 430), 70, t, 0.9, col=(1, 1, 1))
    return comp(img, CARD_MORNING, smooth((tt - 0.35) / 0.3) * (1 - smooth((tt - 3.0) / 0.3)))
def S_lift(t, t0):
    tt = t - t0; u = U('lift', t)
    k = ease_out(tt / 0.3)
    img, M = view(talk('logan_lift', '02a', t), 720, lerp(470, 430, k) - 10 * u, lerp(1.14, 1.2, u))   # v3: line 2a muttered on this drawing
    if tt < 0.45: img = emph_marks(img, *pt(M, 470, 180), 80, t, 1 - tt / 0.45, col=(1, 1, 1))
    return img
def S_env(t, t0):
    u = U('env', t)
    img, M = view(IM['env_cu'], lerp(660, 640, u), lerp(530, 540, u), lerp(1.08, 1.18, u))
    img = sparkle_glint(img, *pt(M, 492, 541), t, t0 + 0.25, 70)
    img = card_in(img, HUD_UNREAD, t, HUD0, (1545, 215))
    if 0 <= t - HUD0 - 0.2 < 0.35: img = emph_marks(img, 1800, 150, 60, t, 1.0, col=(1, 0.85, 0.4))
    return img
def S_caps(t, t0):
    u = U('caps', t)
    img, M = view(talk('logan_cap', '03', t), lerp(850, 835, u), lerp(400, 390, u), lerp(1.16, 1.2, u))
    return sweat_drop(img, *pt(M, 395, 150), 40 * M[0, 0] / 1.45, 1.0)
def S_cover(t, t0):
    tt = t - t0; u = U('cover', t)
    # cap on, shoes in hand, heading out; the sealed envelope stays on the desk in the foreground (camera drifts from the envelope toward him)
    img, M = view(IM['cap_on'], lerp(740, 800, u), lerp(540, 500, u), lerp(1.0, 1.07, u))
    return sparkle_glint(img, *pt(M, 474, 792), t, t0 + 0.2, 60)
def S_street(t, t0):
    tt = t - t0; u = U('street', t)
    img, M = view(IM['street_wide'], 768, lerp(500, 590, u), lerp(1.0, 1.3, u))
    img = steam(img, t, *pt(M, 1340, 520), 90, 240, 0.3, 2)
    return comp(img, CARD_PLACE, smooth((tt - 0.3) / 0.3) * (1 - smooth((tt - 3.0) / 0.3)))
def S_auntie(t, t0):
    tt = t - t0; u = U('auntie', t)
    img, M = view(IM['auntie'], lerp(740, 768, u), lerp(500, 512, u), lerp(1.08, 1.02, u), sh=shake(t, L['05'], 8, 0.3, 3))
    img = steam(img, t, *pt(M, 1200, 560), 110, 300, 0.3, 4)
    if int(twos(t) * 6) % 2 == 0 and t < end('05'): img = emph_marks(img, *pt(M, 430, 70), 90, t, 1.0, col=(1, 1, 1))
    return img
# Speed lines that trail off the runner's body: each line ends just behind his silhouette (traced trailing edge, drawing coords) and tapers to a
# point away from him, so there is no straight cut-off column and no empty block beside his head.  Redrawn on twos.
EDGE_SIDE = [(0, 870), (15, 860), (60, 835), (110, 822), (135, 825), (160, 850), (200, 862), (240, 800), (280, 775), (320, 760), (360, 715), (400, 690),
             (450, 640), (500, 590), (540, 555), (580, 548), (620, 560), (680, 580), (740, 610), (780, 690), (860, 698), (900, 690), (960, 660), (1024, 620)]
EDGE_BAO = [(0, 760), (40, 740), (100, 682), (150, 700), (200, 698), (235, 725), (260, 640), (300, 600), (350, 570), (400, 540), (450, 522), (500, 540),
            (525, 580), (560, 765), (600, 770), (700, 778), (800, 778), (900, 768), (1000, 740), (1024, 735)]
def trail_lines(t, M, edge, n=26, alpha=0.45, seed=5):
    # Each line is born at the runner's trailing edge and flows AWAY from him (screen-left, opposite to the way he runs), fading as it goes,
    # so the air reads as rushing past him backwards.  (Before: lines were re-rolled at random every two frames, which had no direction.)
    r = np.random.default_rng(seed * 31)
    ys = np.array([e[0] for e in edge], np.float32); xs = np.array([e[1] for e in edge], np.float32)
    k = M[0, 0]; y_lo = (0 - M[1, 2]) / k; y_hi = (H - M[1, 2]) / k                    # drawing rows visible on screen
    m = np.zeros((H, W), np.float32); tq = twos(t)
    for _ in range(n):
        ysrc = r.uniform(max(0, y_lo), min(1024, y_hi))
        gap = r.uniform(8, 40) if r.uniform() < 0.75 else r.uniform(40, 150)
        ln = r.uniform(180, 620); th = r.uniform(1.5, 4.5); per = r.uniform(0.32, 0.6); ph = r.uniform(); travel = r.uniform(520, 980)
        age = (tq / per + ph) % 1.0
        x1, y1 = pt(M, float(np.interp(ysrc, ys, xs)) - gap, ysrc)
        x1 -= age * travel                                                               # flows backwards
        L = ln * min(1.0, 0.25 + age * 3)                                                # stretches out as it leaves the body
        a = min(1.0, age * 8) * (1 - age) ** 0.8
        cv2.fillConvexPoly(m, np.array([[x1, y1 - th], [x1, y1 + th], [x1 - L, y1]], np.int32), float(a), cv2.LINE_AA)
    return cv2.GaussianBlur(m, (0, 0), 0.8) * alpha * 1.6, np.array((1, 1, 1), np.float32)
def S_side(t, t0):
    # camera runs alongside (pan + step bob).  v3: the shot is used twice (before and during line 5a); the second continues the first pan.
    a, b = (700, 772) if t < AUNT2_0 else (772, 860)
    u = (t - t0) / (shot_end('side' if t < AUNT2_0 else 'side2') - t0)
    img, M = view(IM['run_side'], lerp(a, b, u), 395, 1.12, sh=(0, math.sin(twos(t) * 16) * 7))
    m_, c_ = trail_lines(t, M, EDGE_SIDE, n=26, alpha=0.45, seed=5)
    img = over(img, c_, m_)
    if t >= SIDE2_0: img = sweat_drop(img, *pt(M, 1085, 95), 44, 1.0)                                      # "wife hit you, huh?"
    return img
def S_auntie2(t, t0):
    u = U('auntie2', t)
    img, M = view(IM['auntie'], lerp(770, 762, u), lerp(335, 328, u), lerp(1.42, 1.5, u), sh=shake(t, L['05a'], 8, 0.3, 5))
    img = steam(img, t, *pt(M, 1200, 560), 110, 300, 0.3, 4)
    if 0 <= t - L['05a'] < 0.6: img = emph_marks(img, *pt(M, 905, 150), 80, t, 1.0, col=(1, 1, 1))
    return img
def S_kid(t, t0):
    tt = t - t0; u = U('kid', t)
    img, M = view(talk('kid_point', '06', t), lerp(720, 735, u), lerp(545, 540, u), lerp(1.22, 1.3, u), sh=shake(t, L['06'], 8, 0.25, 6))
    tw = L['06'] + wt('06', '外国人')
    if 0 <= t - tw < 0.5: img = emph_marks(img, *pt(M, 860, 430), 80, t, 1.0, col=(1, 1, 1))
    return img
def S_grin(t, t0):
    u = U('grin', t)
    bob = math.sin(twos(t) * 13) * 9                                                                     # jogging on the spot: whole-frame bob on twos
    img, M = view(talk('logan_grin', '07', t), lerp(765, 760, u), lerp(375, 368, u), lerp(1.16, 1.21, u), sh=(0, bob))
    return img
def S_spark(t, t0):
    tt = t - t0; u = U('spark', t)
    img, M = view(talk('kid_sparkle', '08', t), lerp(860, 870, u), lerp(470, 455, u), lerp(1.05, 1.16, ease_out(tt / 1.6)))
    img = sparkles(img, t, 16, 21, (40, 40, W - 40, 760), 10, 34, (1, 0.95, 0.75))
    if 0 <= t - L['08'] < 0.5: m_, c_ = focus_lines(t, alpha=0.5 * (1 - (t - L['08']) / 0.5), seed=6, inner=(0.8, 0.7)); img = over(img, c_, m_)
    return img
def S_kid9(t, t0):
    u = U('kid9', t)
    img, M = view(talk('kid_point', '09', t), lerp(740, 750, u), lerp(500, 490, u), lerp(1.75, 1.85, u))
    return img
def S_touch(t, t0):
    u = U('touch', t); tt = t - t0
    tw = L['10'] + wt('10', '我') - 0.1
    img, M = view(talk('logan_touch', '10', t), lerp(790, 800, u), lerp(425, 415, u), lerp(1.06, 1.14, u), sh=shake(t, tw, 9, 0.3, 4))
    if 0 <= t - tw < 0.4: img = emph_marks(img, *pt(M, 1030, 250), 70, t, 1 - (t - tw) / 0.4, col=(1, 1, 1))
    return img
def S_spark2(t, t0):
    tt = t - t0; u = U('spark2', t)
    img, M = view(talk('kid_sparkle', '11', t), lerp(1010, 1030, u), lerp(480, 470, u), lerp(1.0, 1.05, u), sh=shake(t, L['11'], 10, 0.3, 8))
    img = card_in(img, CARD_QING, t, CARDQ, (1500, 250))
    img = card_in(img, CARD_PANDA, t, CARDP, (1500, 530))
    return img
def S_grin2(t, t0):
    # v3 line 11a on the grin drawing from line 7.  The 青 card gives way to 熊猫 / 胸毛 when he says it; 熊猫眼 stays underneath.
    u = U('grin2', t)
    bob = math.sin(twos(t) * 13) * 6
    w2 = L['11a'] + wt('11a', '胸', 1)
    img, M = view(talk('logan_grin', '11a', t), lerp(762, 757, u), lerp(372, 365, u), lerp(1.17, 1.22, u), sh=(0, bob))
    if 0 <= t - w2 < 0.5: m_, c_ = focus_lines(t, alpha=0.45 * (1 - (t - w2) / 0.5), seed=9, inner=(0.82, 0.72)); img = over(img, c_, m_)
    img = comp(img, CARD_PANDA, 1.0)
    if t < CARDX: return comp(img, CARD_QING, 1.0)
    return card_in(img, CARD_XM, t, CARDX, (1500, 250))
def S_mum(t, t0):
    u = U('mum', t)
    img, M = view(IM['mum_drag'], lerp(700, 640, u), lerp(520, 500, u), lerp(1.12, 1.2, u))
    if 0 <= t - KIDBYE0 < 0.6: img = emph_marks(img, *pt(M, 905, 395), 70, t, 1.0, col=(1, 1, 1))        # the kid calls his goodbye (caption only)
    return card_in(img, CARD_BT, t, CARDB, (1575, 170))
def S_react(t, t0):
    u = U('react', t)
    img, M = view(IM['logan_touch'], lerp(940, 950, u), lerp(400, 410, u), lerp(1.26, 1.22, u))
    return gloom_lines(img, t, t0, a=0.35, avoid=(430, 1130))
def S_ring(t, t0):
    tt = t - t0
    buzz = (math.sin(twos(t) * 60) * 5, 0) if (tt % 1.0) < 0.55 else (0, 0)
    k = ease_out(tt / 0.3)
    img, M = view(phone_src(ui_call(t)), 768, lerp(520, 425, k), lerp(1.25, 1.18, k), sh=buzz)
    if (tt % 1.0) < 0.55: img = emph_marks(img, 1290, 250, 90, t, 1.0, col=(1, 1, 1))
    return img
def lp_cam(t, face_x, z, lid=None, dy=0.0):
    k = W / 1536 * z
    return view(talk('logan_phone', lid, t), 745 - (face_x - W / 2) / k, 305 + dy, z)
def sd_cam(t, face_x, z, lid=None):
    k = W / 1536 * z
    return view(talk('siyu_desk', lid, t), 815 - (face_x - W / 2) / k, 400, z)
def S_call(t, t0):
    """14-16 as one continuous move: Siyu full frame -> his panel slides in from the left (split screen) -> his panel takes the frame."""
    s = 0.5 * smooth((t - SPLIT0) / 0.28) + 0.5 * smooth((t - LP0) / 0.24)          # 0 = Siyu only, 0.5 = split, 1 = Logan only
    xd = W * s; drift = (t - SIYU0) / (shot_end('lp') - SIYU0)
    lid = '14' if t < SPLIT0 else '15'
    out = None
    zs = lerp(1.16, 1.46, smooth(s * 2)); zl = 1.46 if s <= 0.5 else lerp(1.46, 1.3, smooth((s - 0.5) * 2))
    if s < 0.999:
        out, M = sd_cam(t, (xd + W) / 2, zs, lid)
    if s > 0.001:
        lg, M2 = lp_cam(t, xd / 2 if s <= 0.5 else lerp(W / 4, W / 2 - 60, smooth((s - 0.5) * 2)), zl, '16', dy=shake(t, L['16'], 10, 0.3, 3)[1] + shake(t, TMD16, 12, 0.35, 7)[1])
        if out is None: out = lg
        else:
            yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
            edge = xd + (H / 2 - yy) * 0.1
            m = np.clip(edge - xx, 0, 1)[..., None]
            out = out * (1 - m) + lg * m
            bar = np.clip(1 - np.abs(xx - edge) / 6, 0, 1)[..., None]
            out = out * (1 - bar) + bar
    if t >= LP0 + 0.1 and 0 <= t - L['16'] < 0.45: m_, c_ = focus_lines(t, alpha=0.5 * (1 - (t - L['16']) / 0.45), seed=12, inner=(0.8, 0.7)); out = over(out, c_, m_)
    if 0 <= t - TMD16 < 0.5: out = emph_marks(out, 1330, 210, 80, t, 1.0, col=(1, 1, 1))
    za = 1 - smooth((t - (CARDZ + 3.3)) / 0.2)                                         # v3: the shot runs longer now; 装 leaves before the swear
    return card_in(comp(out, np.zeros((H, W, 4), np.float32), 0), CARD_ZHUANG if s <= 0.5 else np.roll(CARD_ZHUANG, int(600 * smooth((s - 0.5) * 2)), 1), t, CARDZ, (960, 130), a=za)
def S_siyu16a(t, t0):
    u = U('siyu16a', t)
    img, M = view(talk('siyu_desk', '16a', t), lerp(910, 906, u), lerp(388, 385, u), lerp(1.27, 1.34, u))
    return card_in(img, CARD_TMD, t, CARDT, (1480, 181))
def S_lpr(t, t0):
    u = U('lpr', t)
    img, M = lp_cam(t, W / 2 - 60, lerp(1.3, 1.34, u))
    return sweat_drop(img, *pt(M, 905, 150), 40, 1.0)
def S_siyu17(t, t0):
    u = U('siyu17', t)
    img, M = view(talk('siyu_desk', '17', t), lerp(905, 895, u), lerp(385, 380, u), lerp(1.34, 1.42, u))
    return card_in(img, CARD_YUE, t, CARDY, (1435, 165))
def S_lp18(t, t0):
    tt = t - t0; u = U('lp18', t)
    img, M = view(talk('logan_ok', '18', t), lerp(765, 758, u), lerp(395, 388, u), lerp(1.13, 1.19, u))   # confident key carries line 18
    m_, c_ = focus_lines(t, alpha=0.45, seed=17, inner=(0.82, 0.74), col=(1.0, 0.95, 0.8)); img = over(img, c_, m_)
    return img
def S_siyu19(t, t0):
    u = U('siyu19', t)
    img, M = view(talk('siyu_dead', '19', t), lerp(790, 785, u), lerp(400, 385, u), lerp(1.1, 1.22, u))
    return img
def S_pay(t, t0):
    tt = t - t0
    ui = ui_scan(t, t0) if t < DING else ui_paid(t, DING)
    img, M = view(phone_src(ui), 768, lerp(430, 420, clamp01(tt / 3)), lerp(1.18, 1.22, clamp01(tt / 3)), sh=shake(t, DING, 8, 0.25, 2))
    if 0 <= t - DING < 0.085: img = flash(img, 0.35)
    img = sparkle_glint(img, 1330, 230, t, DING + 0.05, 90)
    img = sparkle_glint(img, *pt(M, 540, 300), t, DING + 0.18, 60)
    return img
def S_bao(t, t0):
    tt = t - t0; u = (t - t0) / (T_END - t0)
    img, M = view(IM['baozi_run'], 768, lerp(436, 548, smooth((tt - 0.4) / 1.2)) + math.sin(twos(t) * 18) * 4, 1.0)   # full-body key: tilt from the bun down to the tucked socks
    m_, c_ = trail_lines(t, M, EDGE_BAO, n=26, alpha=0.5, seed=9)
    img = over(img, c_, m_)
    img = sparkle_glint(img, *pt(M, 900, 130), t, t0 + 0.25, 70)
    return img

FN = {'wide': S_wide, 'lift': S_lift, 'env': S_env, 'caps': S_caps, 'cover': S_cover, 'street': S_street, 'auntie': S_auntie, 'side': S_side,
      'auntie2': S_auntie2, 'side2': S_side, 'grin2': S_grin2, 'siyu16a': S_siyu16a, 'lpr': S_lpr,
      'kid': S_kid, 'grin': S_grin, 'spark': S_spark, 'kid9': S_kid9, 'touch': S_touch, 'spark2': S_spark2, 'react': S_react, 'mum': S_mum, 'ring': S_ring,
      'siyu': S_call, 'split': S_call, 'lp': S_call, 'siyu17': S_siyu17, 'lp18': S_lp18, 'siyu19': S_siyu19, 'pay': S_pay, 'bao': S_bao}

def frame(t):
    name, t0 = shot_at(t)
    out = finish(FN[name](t, t0))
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
