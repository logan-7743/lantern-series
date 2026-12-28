# Ep02 scene 2 renderer ("Ten gyms, one day + the noodle shop again": script lines 1-21).  Same pipeline as ep02/scene1/scripts/render.py:
# held key drawings + camera moves, mouth flaps on twos from aligned masked-edit patches, code-drawn FX / cards / stamps / counter / napkin text.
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

KEYS = ['m_first', 'm_fifth', 'm_tenth', 'arrive', 'o_fork', 'l_trophy', 'o_flat', 's_clink', 'l_slump', 's_talk', 'l_rich', 's_eat', 'l_rect', 'l_yes',
        's_choke', 's_grab', 'l_small', 's_point', 'l_nod', 'l_plant', 's_yell', 's_film', 'o_towel',
        'l_xia', 'p_live',                                               # v3 pass (Dec 27): script rows 5a and 21a
        'e1_napkin', 'e1_panic2', 'e1_fly_freeze', 'env_flash_src']       # the last four are existing drawings (Ep 1 scenes 2 and 5, Ep 2 scene 1)
IM = {k: rd(G + k + '.png') if os.path.exists(G + k + '.png') else np.zeros((1024, 1536, 3), np.float32) for k in KEYS}
OPEN = {'l_trophy': 'trophy_open', 'o_flat': 'oflat_open', 's_clink': 'clink_open', 'l_slump': 'slump_open', 's_talk': 'talk_open',
        's_eat': 'eat_open', 'l_rect': 'rect_open', 'l_yes': 'yes_open', 's_grab': 'grab_open', 'l_small': 'small_open', 's_point': 'point_open',
        'l_nod': 'nod_open', 'l_xia': 'xia_open', 's_yell': 'yell_open', 's_film': 'film_open', 'e1_panic2': 'panic2_open'}
def talk(key, lid, t):
    return IM[key + '_o'] if flap(lid, t) else IM[key]
def U(name, t): return ease_io((t - shot_start(name)) / max(0.05, shot_end(name) - shot_start(name)))
def UL(a, b, t): return ease_io(clamp01((t - a) / max(0.05, b - a)))
def card_in(img, card, t, t0, xy, a=1.0):
    if t < t0: return img
    k = back_out(clamp01((t - t0) / 0.22))
    return comp(img, card, min(1, k * 1.5) * a, scale=0.9 + 0.1 * k, cx=xy[0], cy=xy[1])
def dot(d, x, y, r, col): d.ellipse([x - r, y - r, x + r, y + r], fill=col)
def _check(d, x, y, s, col=(60, 170, 90, 255), w=10):
    d.line([(x, y + s * 0.5), (x + s * 0.38, y + s * 0.88), (x + s, y)], fill=col, width=w, joint='curve')
    for px, py in ((x, y + s * 0.5), (x + s * 0.38, y + s * 0.88), (x + s, y)): d.ellipse([px - w / 2, py - w / 2, px + w / 2, py + w / 2], fill=col)
def _cross(d, x, y, s, col=(215, 60, 50, 255), w=10):
    d.line([(x, y), (x + s, y + s)], fill=col, width=w); d.line([(x + s, y), (x, y + s)], fill=col, width=w)

# ------------------------------------------------------------------ baked additions (text drawn in code, in the prop's own space)
def _seal(img, cx, cy, r, rot=0.0, size=30):
    """GFC + ring embossed in gold on the blank black wax seal (same treatment as ep02 scene 1)."""
    lay = Image.new('L', (220, 220), 0); d = ImageDraw.Draw(lay)
    d.text((110, 108), 'GFC', font=font('heavy', size), fill=255, anchor='mm')
    d.ellipse([110 - r, 110 - r, 110 + r, 110 + r], outline=255, width=3)
    lay = lay.rotate(rot, resample=Image.BICUBIC)
    m = np.zeros(img.shape[:2], np.float32); x0, y0 = int(cx - 110), int(cy - 110)
    m[y0:y0 + 220, x0:x0 + 220] = np.array(lay).astype(np.float32) / 255
    m = cv2.GaussianBlur(m, (0, 0), 0.6)[..., None]
    return img * (1 - m) + np.array([0.80, 0.64, 0.28], np.float32) * m
IM['env_flash_src'] = _seal(IM['env_flash_src'], 492, 541, 30, 0, 26)
for k, pk in OPEN.items():
    IM[k + '_o'] = patch_on(IM[k], pk) if os.path.exists(G + f'layers/{pk}.png') else IM[k]

# ---- the napkin from Ep 1 (chili-oil burn-rate chart, 钱, skull, 30天), then tonight's pen: 30天 struck out, 60天 written in.  All in the napkin's own space.
_e1 = open(E1 + 'scene2/scripts/render.py').read()
exec(_e1[_e1.index('NAP = (300, 330, 1355, 885)'):_e1.index('def napkin_labels')])
_x0, _y0, _x1, _y1 = NAP
OIL = (170, 30, 15, 235); PEN = (28, 40, 120, 255)
def _nap_base():
    src = napkin_chart(IM['e1_napkin'], 1.0, 1.0)
    def dr(d):
        d.text((_x0 + 40, _y0 + 60), '钱', font=font('kai', 70), fill=OIL)
        d.text((_x1 - 190, _y1 - 290), '30天', font=font('kai', 64), fill=OIL)
    return draw_src(src, dr)
NAP_A = _nap_base()
T30 = (_x1 - 190, _y1 - 290)      # top-left of the old 30天
def _nap_strike(src):
    def dr(d):
        d.line([(T30[0] - 16, T30[1] + 46), (T30[0] + 152, T30[1] + 30)], fill=PEN, width=7)
    return draw_src(src, dr)
NAP_B = _nap_strike(NAP_A)
def _nap_sixty(src):
    def dr(d):
        d.text((T30[0] - 60, T30[1] - 128), '60天', font=font('kai', 104), fill=PEN)
        d.line([(T30[0] - 62, T30[1] - 8), (T30[0] + 170, T30[1] - 16)], fill=PEN, width=7)
    return draw_src(src, dr)
NAP_C = _nap_sixty(NAP_B)

# ------------------------------------------------------------------ cards / stamps / counter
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
def word_card(x, y, w, han, py, en, hsz=112, h=190):
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 34, y + h / 2 - 4), han, font=font('heavy', hsz), fill=(220, 160, 30, 255), anchor='lm')
        tx = x + 34 + d.textlength(han, font=font('heavy', hsz)) + 28
        d.text((tx, y + h / 2 - 34), py, font=font('song', 50), fill=DARK, anchor='lm')
        d.text((tx, y + h / 2 + 34), en, font=font('song', 34), fill=MID, anchor='lm')
    return rgba_layer(dr)
def two_card(x, y, w, rows):
    """two words side by side in meaning: each row = (han, pinyin, gloss, example, colour)."""
    h = 356
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        for i, (han, py, en, ex, col) in enumerate(rows):
            yy = y + 16 + i * 170
            d.text((x + 34, yy + 78), han, font=font('heavy', 124), fill=col, anchor='lm')
            tx = x + 34 + d.textlength(han, font=font('heavy', 124)) + 26
            d.text((tx, yy + 34), py, font=font('song', 48), fill=DARK, anchor='lm')
            d.text((tx + d.textlength(py, font=font('song', 48)) + 22, yy + 36), en, font=font('song', 33), fill=MID, anchor='lm')
            d.text((tx, yy + 104), ex, font=font('hei', 40), fill=(90, 70, 60, 255), anchor='lm')
            if i == 0: d.line([(x + 30, yy + 164), (x + w - 30, yy + 164)], fill=(225, 215, 200, 255), width=3)
    return rgba_layer(dr)
CARD_WANG = word_card(1090, 70, 770, '忘不了', 'wàng bu liǎo', "can't forget", hsz=96)
CARD_GOU = word_card(1330, 50, 530, '够', 'gòu', 'enough', hsz=112, h=180)
CARD_XIN = pair_card(1130, 70, 730, '信封', 'xìnfēng', 'envelope', '信袋子', 'xìn dàizi', '"letter bag"', gsz=112, bsz=78)
CARD_HAI = word_card(70, 70, 590, '害怕', 'hàipà', 'scared', hsz=104)
CARD_YOU = two_card(60, 50, 800, [('又', 'yòu', 'again (it already happened)', '你又睡觉了', (220, 160, 30, 255)),
                                  ('再', 'zài', 'again (not yet)', '再抱一次', (70, 120, 190, 255))])
# ---- v3 pass cards
def stack_card(x, y, w, good, good_py, good_en, bad, bad_py, bad_en, gsz=96, bsz=80):
    """learner card for a phrase too long for pair_card: the right phrase (gold, tick) with pinyin + meaning on the line under it,
    then the wrong one (grey, struck, cross) the same way.  Ticks, crosses and the separator dot are drawn shapes."""
    h = 384
    def sub(d, xx, yy, py, en, c1, c2):
        d.text((xx, yy), py, font=font('song', 40), fill=c1, anchor='lm')
        x2 = xx + d.textlength(py, font=font('song', 40)) + 20
        dot(d, x2, yy + 2, 5, c2); d.text((x2 + 20, yy + 2), en, font=font('song', 32), fill=c2, anchor='lm')
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 36, y + 74), good, font=font('heavy', gsz), fill=(220, 160, 30, 255), anchor='lm')
        _check(d, x + w - 92, y + 44, 58)
        sub(d, x + 38, y + 158, good_py, good_en, DARK, MID)
        d.line([(x + 30, y + 196), (x + w - 30, y + 196)], fill=(225, 215, 200, 255), width=3)
        grey = (150, 140, 135, 255)
        d.text((x + 36, y + 262), bad, font=font('heavy', bsz), fill=grey, anchor='lm')
        bw = d.textlength(bad, font=font('heavy', bsz))
        d.line([(x + 30, y + 264), (x + 42 + bw, y + 264)], fill=(215, 60, 50, 255), width=7)
        _cross(d, x + w - 86, y + 238, 48)
        sub(d, x + 38, y + 338, bad_py, bad_en, grey, grey)
    return rgba_layer(dr)
CARD_XIA = stack_card(1130, 60, 730, '你下的面', 'nǐ xià de miàn', 'the noodles you cooked', '你下面', 'nǐ xiàmiàn', 'your "down there"')
def _card_wc():
    x, y, w, h = 70, 70, 620, 190
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 34, y + h / 2 - 4), '卧槽', font=font('heavy', 104), fill=(220, 160, 30, 255), anchor='lm')
        tx = x + 34 + d.textlength('卧槽', font=font('heavy', 104)) + 28
        d.text((tx, y + h / 2 - 34), 'wòcào', font=font('song', 50), fill=DARK, anchor='lm')
        f = font('song', 34); yy = y + h / 2 + 34
        d.text((tx, yy), '"holy sh', font=f, fill=MID, anchor='lm'); x2 = tx + d.textlength('"holy sh', font=f)
        d.line([(x2 + 3, yy + 3), (x2 + 31, yy + 3)], fill=MID, width=3)                       # the cut-off dash, drawn as a shape
        d.text((x2 + 35, yy), '"', font=f, fill=MID, anchor='lm'); x3 = x2 + 35 + d.textlength('"', font=f) + 14
        d.rounded_rectangle([x3, yy - 20, x3 + 92, yy + 22], 12, fill=(215, 60, 50, 255))      # red tag: rude
        d.text((x3 + 46, yy), 'rude', font=font('song', 30), fill=(255, 250, 242, 255), anchor='mm')
    return rgba_layer(dr)
CARD_WC = _card_wc()

# ---- v3 pass, row 21a: the livestream on her phone.  The drawing has a blank black screen; the feed, badge, comments and like button are drawn here and
# mapped into the screen's four measured corners (source px of p_live), opaque, with a hard edge.  Hearts are shapes that rise out of the like button.
LIVE_Q = [(968, 407), (1157, 410), (1097, 886), (905, 846)]         # screen glass TL, TR, BR, BL, measured on the key at 2x and inset 2-3 px
LCW, LCH = 440, 1060
LIKE_C = (366, 930)                                                  # like button centre on the UI canvas
def _live_ui(raw):
    feed = Image.fromarray((np.clip(raw[120:987, 380:740] * 1.12, 0, 1) * 255).astype(np.uint8)).resize((LCW, LCH), Image.LANCZOS).convert('RGBA')
    lay = Image.new('RGBA', (LCW, LCH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(150): d.line([(0, i), (LCW, i)], fill=(0, 0, 0, int(120 * (1 - i / 150))))
    for i in range(260): d.line([(0, LCH - 1 - i), (LCW, LCH - 1 - i)], fill=(0, 0, 0, int(140 * (1 - i / 260))))
    d.rounded_rectangle([20, 36, 236, 108], 36, fill=(226, 44, 60, 255))
    dot(d, 56, 72, 11, (255, 255, 255, 255)); d.text((80, 72), '直播中', font=font('hei', 44), fill=(255, 255, 255, 255), anchor='lm')
    for i, (txt, col) in enumerate((('他还活着吗？', (120, 200, 255, 255)), ('面都凉了！', (255, 200, 110, 255)))):
        yy = 668 + i * 92; f = font('hei', 44); tw = d.textlength(txt, font=f)
        d.rounded_rectangle([16, yy, 16 + 70 + tw + 24, yy + 76], 38, fill=(24, 20, 28, 240))
        dot(d, 54, yy + 38, 23, col); d.text((90, yy + 38), txt, font=f, fill=(255, 255, 255, 255), anchor='lm')
    cx, cy = LIKE_C
    d.ellipse([cx - 46, cy - 46, cx + 46, cy + 46], fill=(255, 92, 128, 255), outline=(255, 255, 255, 255), width=4)
    d.polygon([tuple(p) for p in heart_poly(cx, cy + 2, 25)], fill=(255, 255, 255, 255))
    ui = np.array(Image.alpha_composite(feed, lay).convert('RGB')).astype(np.float32) / 255
    m = Image.new('L', (LCW, LCH), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, LCW - 1, LCH - 1], 34, fill=255)
    return ui, np.array(m).astype(np.float32) / 255
def _bake_live(raw):
    ui, m = _live_ui(raw)
    Hm = cv2.getPerspectiveTransform(np.float32([[0, 0], [LCW, 0], [LCW, LCH], [0, LCH]]), np.float32(LIVE_Q))
    h, w = raw.shape[:2]
    wu = cv2.warpPerspective(ui, Hm, (w, h), flags=cv2.INTER_AREA); wm = cv2.warpPerspective(m, Hm, (w, h), flags=cv2.INTER_AREA)
    a = _bin_alpha(wm > 0.5, 0.7)
    p = Hm @ np.array([LIKE_C[0], LIKE_C[1], 1.0]); return raw * (1 - a) + wu * a, (p[0] / p[2], p[1] / p[2])
IM['p_live'], LIKE_S = _bake_live(IM['p_live'])
HCOL = ((1.0, 0.36, 0.52), (1.0, 0.56, 0.68), (0.93, 0.22, 0.36))
def live_hearts(img, M, t):
    """opaque hearts rising from the like button, on twos: fill + dark outline + a small white glint; each pops off at the end of its rise."""
    tb = twos(t); k = M[0, 0] / 1.25; r = np.random.default_rng(77)
    ms = [np.zeros((H, W), np.float32) for _ in HCOL]; hi = np.zeros((H, W), np.float32)
    for i, t0 in enumerate(HEART_T):
        life, rise, sway, s0, ph, dx = r.uniform(1.3, 1.9), r.uniform(400, 680), r.uniform(14, 40), r.uniform(20, 38), r.uniform(0, 6.28), r.uniform(-60, 110)
        u = (tb - t0) / life
        if u < 0 or u > 1: continue
        xs = LIKE_S[0] + dx * u + sway * math.sin(ph + u * 5.0); ys = LIKE_S[1] - rise * ease_out(u * 0.9)
        x, y = pt(M, xs, ys); s = s0 * k * (0.45 + 0.75 * min(1.0, u * 3.5))
        cv2.fillPoly(ms[i % 3], [heart_poly(x, y, s, 0.25 * math.sin(ph + u * 4))], 1.0, cv2.LINE_AA)
        cv2.circle(hi, (int(x - s * 0.36), int(y - s * 0.3)), max(2, int(s * 0.15)), 1.0, -1, cv2.LINE_AA)
    allm = np.maximum.reduce(ms)
    img = over(img, np.array([0.35, 0.05, 0.12], np.float32), cv2.GaussianBlur(cv2.dilate(allm, np.ones((7, 7), np.uint8)), (0, 0), 0.8))
    for m, c in zip(ms, HCOL): img = over(img, np.array(c, np.float32), cv2.GaussianBlur(m, (0, 0), 0.7))
    return over(img, np.ones(3, np.float32), hi * (allm > 0.5))
def dots3(img, t, t0, x, y, r=13, gap=56, step=0.4):
    """a drawn '...' (three circles with a dark edge), one dot at a time."""
    for i in range(3):
        if t < t0 + i * step: break
        cx_ = int(x + i * gap); m = np.zeros((H, W), np.float32); e = np.zeros((H, W), np.float32)
        cv2.circle(e, (cx_, int(y)), r + 5, 1.0, -1, cv2.LINE_AA); cv2.circle(m, (cx_, int(y)), r, 1.0, -1, cv2.LINE_AA)
        img = over(over(img, np.array([0.16, 0.1, 0.08], np.float32), e), np.array([1.0, 0.98, 0.94], np.float32), m)
    return img

def mk_counter(n):
    def dr(im, d):
        x, y, w, h = 1330, 70, 520, 120
        d.rounded_rectangle([x + 5, y + 7, x + w + 5, y + h + 7], 22, fill=(10, 5, 5, 120))
        d.rounded_rectangle([x, y, x + w, y + h], 22, fill=(40, 30, 60, 235), outline=(255, 205, 90, 255), width=4)
        f = font('hira', 52); d.text((x + 30, y + 18), '假装听懂', font=f, fill=(255, 245, 230, 255))
        cx_ = x + 30 + d.textlength('假装听懂', font=f) + 22
        dot(d, cx_, y + 36, 6, (255, 245, 230, 255)); dot(d, cx_, y + 62, 6, (255, 245, 230, 255))          # the colon, drawn as two dots
        d.text((x + 400, y + 6), str(n), font=font('heavy', 88), fill=(255, 205, 90, 255))
        d.text((x + 30, y + 80), 'pretended to understand', font=font('song', 26), fill=(220, 210, 235, 255))
    return rgba_layer(dr)
COUNTER2, COUNTER3 = mk_counter(2), mk_counter(3)
def mk_stamp(n):
    """a red rubber stamp on an opaque cream label: 第N家 + a tick (the tick is a drawn shape)."""
    w, h = 470, 190; red = (196, 38, 32, 255)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([3, 3, w - 3, h - 3], 26, fill=(255, 247, 232, 255), outline=red, width=10)
    d.rounded_rectangle([20, 20, w - 20, h - 20], 15, outline=red, width=3)
    f = font('heavy', 100); s = f'第{n}家'; tw = d.textlength(s, font=f); x0 = (w - (tw + 24 + 80)) / 2
    d.text((x0, h / 2 - 4), s, font=f, fill=red, anchor='lm')
    _check(d, x0 + tw + 24, 48, 80, col=(46, 150, 80, 255), w=17)
    a = np.array(im).astype(np.float32) / 255
    return a[..., :3], _bin_alpha(a[..., 3] > 0.5, 0.8)
STAMPS = {n: mk_stamp(n) for n in (1, 5, 10)}
def stamp_on(img, M, sx, sy, n, t, t0, rot=-7.0, sc=1.0):
    """the stamp lives in the still's own space: it is positioned and scaled by the camera matrix, so it moves with the drawing."""
    if t < t0: return img
    k = clamp01((t - t0) / 0.085); z = M[0, 0] / 1.25 * sc
    x, y = pt(M, sx, sy); rgb, a = STAMPS[n]
    return paste(img, rgb, a, x, y, scale=z * lerp(1.9, 1.0, ease_out(k)), rot=rot)
def mk_ten():
    def dr(im, d):
        d.rounded_rectangle([548, 806, 1372, 1018], 28, fill=(30, 22, 14, 240), outline=(255, 205, 90, 255), width=4)
        f = font('heavy', 104); wa, wb = d.textlength('十家店', font=f), d.textlength('一天', font=f); x0 = 960 - (wa + wb + 84) / 2
        d.text((x0, 886), '十家店', font=f, fill=(255, 244, 220, 255), anchor='lm'); d.text((x0 + wa + 84, 886), '一天', font=f, fill=(255, 205, 90, 255), anchor='lm')
        dot(d, x0 + wa + 42, 890, 10, (255, 205, 90, 255))
        d.text((960, 976), 'Ten gyms, one day', font=font('song', 40), fill=(240, 220, 180, 255), anchor='mm')
    return rgba_layer(dr)
CARD_TEN = mk_ten()
def fx_text(img, s, x, y, sz, a=1.0, col=(255, 255, 255, 255), edge=(40, 25, 20, 255), rot=0.0, fk='heavy'):
    def dr(im, d): d.text((x, y), s, font=font(fk, sz), fill=col, anchor='mm', stroke_width=max(4, sz // 14), stroke_fill=edge)
    lay = rgba_layer(dr)
    if rot:
        M = cv2.getRotationMatrix2D((x, y), rot, 1.0); lay = cv2.warpAffine(lay, M, (W, H), flags=cv2.INTER_LINEAR)
    return comp(img, lay, a)
def zzz(img, t, t0, x, y, s=1.0):
    for i in range(3):
        ph = ((t - t0) * 0.55 + i / 3) % 1.0
        if t - t0 > 0.15: img = fx_text(img, 'Z', x + (60 * ph + 16 * i) * s, y - 170 * ph * s, int((34 + 46 * ph) * s), a=min(1.0, 3 * (1 - ph)) * min(1, ph * 6),
                                         col=(235, 240, 255, 255), edge=(60, 70, 110, 255), rot=-12, fk='hira')
    return img
def splash(img, t, t0, ox, oy, n=40, seed=4, col=(0.9, 0.7, 0.4), up=1.0, dur=0.6, sz=1.0):
    u = t - t0
    if u < 0 or u > dur: return img
    r = np.random.default_rng(seed); m = np.zeros((H, W), np.float32)
    for i in range(n):
        ang = math.radians(-90 + r.normal(0, 38)); sp = r.uniform(500, 1300) * up
        x = ox + math.cos(ang) * sp * u; y = oy + math.sin(ang) * sp * u + 1700 * u * u
        cv2.circle(m, (int(x), int(y)), int(r.uniform(3, 9) * sz), 1.0, -1, cv2.LINE_AA)
    edge = cv2.dilate(m, np.ones((5, 5), np.uint8))
    img = over(img, np.array([0.3, 0.15, 0.06], np.float32), cv2.GaussianBlur(edge, (0, 0), 0.8))
    return over(img, np.array(col, np.float32), cv2.GaussianBlur(m, (0, 0), 0.8))   # opaque droplets, pop off at dur
def puff(img, x, y, t, t0, s=120, dur=0.6, a=0.5):
    u = (t - t0) / dur
    if u < 0 or u > 1: return img
    m = np.zeros((H, W), np.float32); r = np.random.default_rng(7)
    for i in range(7):
        ang = r.uniform(0, 2 * math.pi); d = s * ease_out(u) * r.uniform(0.4, 1.0)
        cv2.circle(m, (int(x + math.cos(ang) * d), int(y + math.sin(ang) * d * 0.5 - 60 * u)), int(s * 0.35 * (0.6 + u)), 1.0, -1, cv2.LINE_AA)
    return over(img, np.ones(3, np.float32), cv2.GaussianBlur(m, (0, 0), 14) * a * (1 - u))
def air_rect(img, M, quad, u, t):
    """the rectangle he draws in the air with the fork: a gold line traced corner to corner (shapes only), with a spark at the tip."""
    if u <= 0: return img
    P = [pt(M, *q) for q in quad] + [pt(M, *quad[0])]
    seg = u * 4; m = np.zeros((H, W), np.float32); tip = P[0]
    for i in range(4):
        f = clamp01(seg - i)
        if f <= 0: break
        a, b = P[i], P[i + 1]; e = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        cv2.line(m, (int(a[0]), int(a[1])), (int(e[0]), int(e[1])), 1.0, 9, cv2.LINE_AA); tip = e
    ol = cv2.dilate(m, np.ones((9, 9), np.uint8))
    img = over(img, np.array([0.16, 0.09, 0.03], np.float32), cv2.GaussianBlur(ol, (0, 0), 1.0))
    img = over(img, np.array([1.0, 0.82, 0.36], np.float32), cv2.GaussianBlur(m, (0, 0), 0.8))
    if u < 1:
        s = np.zeros((H, W), np.float32); star(s, tip[0], tip[1], 26 + 8 * math.sin(twos(t) * 40), 0.3)
        img = over(img, np.ones(3, np.float32), s)
    return img
def memory(img, a=1.0):
    """flash-insert look: a little desaturated and warm, with a soft dark vignette."""
    g = img.mean(2, keepdims=True); img = img * (1 - 0.3 * a) + g * np.array([1.06, 1.0, 0.9], np.float32) * 0.3 * a
    return vig(img, 0.55 * a)

# ------------------------------------------------------------------ shots
def S_m1(t, t0):
    tt = t - t0; u = U('m1', t)
    img, M = view(IM['m_first'], lerp(740, 700, u), lerp(470, 455, u), lerp(1.0, 1.07, u), sh=shake(t, STAMP1, 12, 0.22, 3))
    img = sparkle_glint(img, *pt(M, 255, 205), t, t0 + 0.35, 80)
    return stamp_on(img, M, 1180, 250, 1, t, STAMP1)
def S_m5(t, t0):
    u = U('m5', t)
    img, M = view(IM['m_fifth'], lerp(730, 800, u), lerp(500, 490, u), lerp(1.0, 1.06, u), sh=shake(t, STAMP5, 12, 0.22, 5))
    return stamp_on(img, M, 385, 166, 5, t, STAMP5, rot=-6, sc=0.8)
def S_m10(t, t0):
    tt = t - t0; u = U('m10', t)
    img, M = view(IM['m_tenth'], lerp(800, 760, u), lerp(455, 470, u), lerp(1.0, 1.06, u), sh=shake(t, STAMP10, 12, 0.22, 7))
    img = zzz(img, t, t0, *pt(M, 420, 250), 1.0)
    img = stamp_on(img, M, 1150, 108, 10, t, STAMP10, rot=5, sc=0.85)
    return card_in(img, CARD_TEN, t, CARD10, (960, 912))
def S_arrive(t, t0):
    tt = t - t0; u = U('arrive', t)
    drop = 26 * (1 - ease_out(clamp01((t - t0) / (SIT - t0)))) if t < SIT else 0.0
    img, M = view(IM['arrive'], lerp(800, 850, u), lerp(560, 640, u), lerp(1.0, 1.22, u), sh=(shake(t, SIT, 14, 0.3, 2)[0], shake(t, SIT, 14, 0.3, 2)[1] - drop))
    img = steam(img, t, *pt(M, 318, 480), 60, 150, 0.2, 2)
    if 0 <= t - SIT < 0.3: img = emph_marks(img, *pt(M, 560, 640), 60 * M[0, 0] / 1.25, t, 1.0, col=(1, 1, 1))
    return img
def S_ofork(t, t0):
    tt = t - t0
    u = UL(FORKDOWN + 0.15, shot_end('ofork'), t)
    s1 = shake(t, BOWLS, 12, 0.2, 3); s2 = shake(t, BOWLS + 0.3, 12, 0.2, 4); s3 = shake(t, FORKDOWN, 6, 0.15, 5)
    img, M = view(IM['o_fork'], lerp(760, 735, u), lerp(520, 400, u), lerp(1.0, 1.3, u), sh=(s1[0] + s2[0] + s3[0], s1[1] + s2[1] + s3[1]))
    img = steam(img, t, *pt(M, 765, 690), 90, 200, 0.22, 3); img = steam(img, t, *pt(M, 1100, 680), 90, 200, 0.2, 6)
    img = sparkle_glint(img, *pt(M, 690, 915), t, FORKDOWN + 0.02, 70)
    return img
def S_trophy(t, t0):
    u = U('trophy', t)
    img, M = view(talk('l_trophy', '04', t), lerp(770, 790, u), lerp(400, 385, u), lerp(1.12, 1.2, u))
    img = sparkles(img, t, 7, 31, tuple(int(v) for v in (*pt(M, 330, 120), *pt(M, 560, 330))), 10, 30, (1, 0.95, 0.75))
    img = sparkle_glint(img, *pt(M, 436, 200), t, t0 + 0.1, 90)
    return img
def S_oflat(t, t0):
    u = U('oflat', t)
    img, M = view(talk('o_flat', '05', t), lerp(735, 690, u), lerp(335, 330, u), lerp(1.3, 1.36, u))
    return card_in(img, CARD_WANG, t, CARDW, (1475, 165))
# ---- v3 pass: rows 5a / 5b / 5c
def S_xia(t, t0):
    u = U('xia', t)
    img, M = view(talk('l_xia', '05a', t), lerp(700, 715, u), lerp(345, 335, u), lerp(1.16, 1.23, u), sh=shake(t, L['05a'], 7, 0.25, 3))
    img = steam(img, t, *pt(M, 800, 760), 80, 170, 0.2, 5)
    if 0 <= t - L['05a'] < 0.35: img = emph_marks(img, *pt(M, 985, 150), 70, t, 1.0, col=(1, 1, 1))
    return img
def S_hush(t, t0):
    u = U('hush', t)      # row 3's drawing, framed on his face only (the fork and bowls of that drawing stay out of frame); dead silence, a slow push-in
    img, M = view(IM['o_fork'], lerp(722, 720, u), 240, lerp(1.82, 1.96, u))
    img = vig(img, 0.5)
    return dots3(img, t, t0 + 0.45, 1290, 250)
def S_fix(t, t0):
    u = UL(FIX0, FROZE0, t)
    img, M = view(talk('s_eat', '05c', t), lerp(905, 900, u), lerp(455, 450, u), lerp(1.22, 1.26, u))
    img = steam(img, t, *pt(M, 690, 720), 70, 150, 0.2, 8)
    return card_in(img, CARD_XIA, t, CARDF, (1495, 252))
def S_froze(t, t0):
    u = U('froze', t)     # he is still mid-cheer, frozen: the same drawing as 5a, mouth shut, a sweat drop, while her card stays up
    img, M = view(IM['l_xia'], lerp(905, 900, u), lerp(335, 330, u), lerp(1.3, 1.36, u))
    img = gloom_lines(img, t, t0, a=0.25, avoid=(150, 1100))
    img = sweat_drop(img, *pt(M, 668, 215), 46, 1.0)
    return comp(img, CARD_XIA, 1.0)
def S_clink(t, t0):
    u = U('clink', t)
    img, M = view(talk('s_clink', '06', t), lerp(740, 720, u), lerp(480, 470, u), lerp(1.08, 1.14, u), sh=shake(t, CLINK, 7, 0.2, 4))
    x, y = pt(M, 372, 660)
    img = sparkle_glint(img, x, y, t, CLINK, 80)
    if 0 <= t - CLINK < 0.3: img = emph_marks(img, x - 20, y - 50, 70, t, 1.0, col=(1, 1, 1))
    return img
def S_slump(t, t0):
    u = UL(SLUMP0, SLUMPB0, t)
    img, M = view(talk('l_slump', '07', t), lerp(780, 800, u), lerp(500, 480, u), lerp(1.0, 1.08, u))
    img = gloom_lines(img, t, t0, a=0.3, avoid=(500, 1300))
    return steam(img, t, *pt(M, 760, 700), 80, 170, 0.2, 5)
def S_slumpb(t, t0):
    u = U('slumpb', t)
    img, M = view(talk('l_slump', '07', t), 800, lerp(380, 385, u), lerp(1.62, 1.68, u), sh=shake(t, t0, 10, 0.3, 6))        # punch-in on 都疼
    return gloom_lines(img, t, SLUMP0, a=0.4, avoid=(520, 1400))
def S_talk(t, t0):
    u = U('talk', t)
    img, M = view(talk('s_talk', '08', t), lerp(690, 700, u), lerp(480, 470, u), lerp(1.1, 1.15, u))
    return img
def S_nap(t, t0):
    tt = t - t0; u = U('nap', t)
    src = NAP_A if t < STRIKE else NAP_B
    if t >= SIXTY:      # 60天 is written in left to right (a hard-edged reveal of the finished pen strokes)
        k = clamp01((t - SIXTY) / 0.5); x_ = int(T30[0] - 70 + 270 * k)
        src = NAP_B.copy(); src[:, :x_] = NAP_C[:, :x_]
        if k >= 1: src = NAP_C
    img, M = view(src, lerp(880, 900, u), lerp(575, 585, u), lerp(1.13, 1.2, u), sh=shake(t, STRIKE, 5, 0.2, 3))
    if 0 <= t - SIXTY - 0.5 < 0.4: img = emph_marks(img, *pt(M, T30[0] + 190, T30[1] - 110), 70, t, 1.0, col=(1, 0.9, 0.5))
    return card_in(img, CARD_GOU, t, CARDG, (1595, 140))
def S_rich(t, t0):
    u = U('rich', t)
    bob = 4 * math.sin(twos(t) * 14) if t < L['09'] else 0.0           # chewing
    # no mouth patch here: both attempts moved or removed the noodle hanging from his lips (it would pop with every flap).  He talks through a full mouth:
    # the drawing is held and the whole frame chews (a 2-3 px bob on twos while he speaks).
    if flap('09', t): bob = 3.0
    img, M = view(IM['l_rich'], lerp(790, 780, u), lerp(400, 390, u), lerp(1.18, 1.25, u), sh=(0, bob))
    return img
def S_sl2(t, t0):
    u = U('sl2', t)
    img, M = view(talk('l_slump', '10', t), lerp(800, 810, u), lerp(420, 410, u), lerp(1.32, 1.38, u))
    return img
def S_eat(t, t0):
    u = U('eat', t)
    img, M = view(IM['s_eat'], lerp(800, 810, u), lerp(470, 480, u), lerp(1.1, 1.15, u), sh=(0, 3 * math.sin(twos(t) * 9)))
    return steam(img, t, *pt(M, 690, 720), 70, 150, 0.2, 8)
def S_rect(t, t0):
    u = U('rect', t)
    img, M = view(talk('l_rect', '10', t), lerp(700, 690, u), lerp(400, 395, u), lerp(1.12, 1.18, u))
    k = clamp01((t - RECT_A) / (RECT_B - RECT_A))
    img = air_rect(img, M, RECT_Q, k, t)
    te = end('10') - 0.25
    if t >= te: x, y = pt(M, RECT_Q[1][0] + 40, RECT_Q[1][1] - 30); img = qmark(img, x, y, 120 * back_out(clamp01((t - te) / 0.18)), 1.0)
    return img
RECT_Q = [(435, 120), (150, 120), (150, 305), (435, 305)]          # the air rectangle (source px of l_rect), set after looking at the key
def S_eat2(t, t0):
    u = U('eat2', t)
    img, M = view(talk('s_eat', '11', t), lerp(905, 900, u), lerp(455, 450, u), lerp(1.22, 1.26, u))
    return card_in(img, CARD_XIN, t, CARDX, (1495, 240))
def S_yes(t, t0):
    u = U('yes', t)
    img, M = view(talk('l_yes', '12', t), lerp(930, 925, u), lerp(400, 390, u), lerp(1.12, 1.18, u), sh=shake(t, L['12'], 8, 0.25, 4))
    if 0 <= t - L['12'] < 0.4: img = emph_marks(img, *pt(M, 900, 120), 80, t, 1.0, col=(1, 1, 1))
    return comp(img, CARD_XIN, 1.0 if t < CARDX + 2.8 else 0.0)
def S_envf(t, t0):
    tt = t - t0; u = U('envf', t)
    img, M = view(IM['env_flash_src'], lerp(455, 470, u), lerp(548, 541, u), lerp(1.98, 2.14, u))
    img = memory(img)
    img = sparkle_glint(img, *pt(M, 492, 541), t, t0 + 0.2, 90); img = sparkle_glint(img, *pt(M, 250, 420), t, t0 + 1.1, 60)
    if tt < 0.085: img = flash(img, 0.4)
    return img
def S_choke(t, t0):
    tt = t - t0; u = U('choke', t)
    img, M = view(IM['s_choke'], lerp(780, 785, u), lerp(420, 410, u), lerp(1.2, 1.28, ease_out(tt / 0.3)), sh=shake(t, t0 + 0.05, 16, 0.5, 9))
    if tt < 0.5: m_, c_ = focus_lines(t, alpha=0.5 * (1 - tt / 0.5), seed=4, inner=(0.8, 0.72)); img = over(img, c_, m_)
    img = sweat_drop(img, *pt(M, 925, 230), 44, 1.0)
    return card_in(img, CARD_WC, t, CARDWC, (380, 165))
def S_grab(t, t0):
    tt = t - t0; u = U('grab', t)
    img, M = view(talk('s_grab', '13', t), lerp(770, 765, u), lerp(455, 430, u), lerp(1.05, 1.2, ease_out(tt / 0.35)) + 0.05 * u, sh=shake(t, t0, 14, 0.3, 5))
    if tt < 0.4: m_, c_ = focus_lines(t, alpha=0.45 * (1 - tt / 0.4), seed=14, inner=(0.82, 0.74)); img = over(img, c_, m_)
    return comp(img, CARD_WC, 1.0 if t < CARDWC + 3.0 else 0.0)          # v3: the 卧槽 card carries over from the choke (3.0 s in all)
def S_small(t, t0):
    u = UL(SMALL0, SMALLB0, t)
    img, M = view(talk('l_small', '14', t), lerp(650, 640, u), lerp(455, 450, u), lerp(1.06, 1.0, u))                 # he shrinks: a slow pull-back
    img = gloom_lines(img, t, t0, a=0.3, avoid=(560, 1500))
    return card_in(img, CARD_HAI, t, CARDH, (365, 165))
def S_smallb(t, t0):
    u = U('smallb', t)
    img, M = view(talk('l_small', '14', t), lerp(560, 565, u), lerp(420, 425, u), lerp(1.5, 1.55, u), sh=shake(t, t0, 8, 0.25, 4))     # punch-in on 害怕
    img = sweat_drop(img, *pt(M, 830, 330), 46, 1.0)
    return comp(img, CARD_HAI, 1.0)
def S_fly(t, t0):
    tt = t - t0; u = U('fly', t)
    img, M = view(IM['e1_fly_freeze'], lerp(780, 770, u), lerp(440, 430, u), lerp(1.1, 1.2, u))
    img = memory(img, 0.7)
    m_, c_ = focus_lines(t, alpha=0.4, seed=22, inner=(0.86, 0.8)); img = over(img, c_, m_)
    if tt < 0.085: img = flash(img, 0.4)
    return img
def S_grab2(t, t0):
    u = U('grab2', t)
    img, M = view(talk('s_grab', '15', t), lerp(765, 765, u), lerp(400, 395, u), lerp(1.36, 1.42, u), sh=shake(t, t0, 10, 0.25, 6))
    return img
def S_small2(t, t0):
    u = U('small2', t)
    img, M = view(talk('l_small', '16', t), lerp(700, 705, u), lerp(440, 445, u), lerp(1.36, 1.3, u))
    img = gloom_lines(img, t, t0, a=0.3, avoid=(450, 1450))
    return sweat_drop(img, *pt(M, 820, 330), 40, 1.0)
def pcam(t):
    u = UL(POINT0, shot_end('point2'), t)
    return lerp(700, 730, u), lerp(455, 430, u), lerp(1.02, 1.2, u)
def S_point(t, t0):
    cx, cy, z = pcam(t)
    img, M = view(talk('s_point', '17', t), cx, cy, z, sh=shake(t, POINT0, 12, 0.3, 7))
    if t - POINT0 < 0.4 and t0 == POINT0: m_, c_ = focus_lines(t, alpha=0.45 * (1 - (t - POINT0) / 0.4), seed=31, inner=(0.82, 0.74)); img = over(img, c_, m_)
    return img
def S_nodc(t, t0):
    u = U('nodc', t)
    img, M = view(IM['l_nod'], lerp(700, 705, u), lerp(400, 415, u), lerp(1.2, 1.25, u), rot=lerp(0, -1.2, u))
    return steam(img, t, *pt(M, 720, 700), 80, 180, 0.22, 4)
def S_nod(t, t0):
    u = U('nod', t)
    img, M = view(talk('l_nod', '18', t), lerp(705, 715, u), lerp(415, 450, u), lerp(1.25, 1.4, u), rot=lerp(-1.2, -3.0, u))
    return steam(img, t, *pt(M, 720, 700), 80, 180, 0.22, 4)
def S_plant(t, t0):
    tt = t - t0; u = U('plant', t)
    pre = clamp01((SPLASH - t) / (SPLASH - t0))
    img, M = view(IM['l_plant'], lerp(790, 800, u), lerp(590, 600, u) - 70 * pre, lerp(1.22, 1.3, u), sh=shake(t, SPLASH, 20, 0.4, 11))
    img = splash(img, t, SPLASH, *pt(M, 650, 690), 46, 14, (0.85, 0.6, 0.3), 1.5, 0.6, 1.8)       # broth jumps up either side of the cap (opaque droplets)
    img = splash(img, t, SPLASH, *pt(M, 930, 690), 46, 15, (0.85, 0.6, 0.3), 1.5, 0.6, 1.8)
    sx, sy = pt(M, 790, 640)
    img = steam(img, t, sx, sy - 40, 90, 240, 0.25, 17)
    if 0 <= t - SPLASH < 0.3: img = emph_marks(img, *pt(M, 960, 520), 150, t, 1.0, col=(1, 0.95, 0.85))
    if t > SPLASH + 0.9: img = zzz(img, t, SPLASH + 0.9, *pt(M, 930, 500), 1.2)
    k = back_out(clamp01((t - COUNT0) / 0.2))
    if t >= COUNT0:
        img = comp(img, COUNTER2 if t < COUNT0 + 0.35 else COUNTER3, min(1, k * 1.5), scale=0.85 + 0.15 * k, cx=1590, cy=130)
        tk = t - COUNT0 - 0.35
        if 0 <= tk < 0.25: img = emph_marks(img, 1840, 80, 60, t, 1.0, col=(1, 0.85, 0.4))
    return img
def S_yell(t, t0):
    tt = t - t0; u = U('yell', t)
    img, M = view(talk('s_yell', '19', t), YCAM[0] + 10 * u, YCAM[1] - 8 * u, lerp(YCAM[2], YCAM[2] + 0.06, u), sh=shake(t, L['19'], 12, 0.3, 8))
    if 0 <= t - L['19'] < 0.45: m_, c_ = focus_lines(t, alpha=0.4 * (1 - (t - L['19']) / 0.45), seed=41, inner=(0.86, 0.8)); img = over(img, c_, m_)
    return card_in(img, CARD_YOU, t, CARDY, (460, 228))
YCAM = (790, 500, 1.0)
def S_panic(t, t0):
    u = U('panic', t)
    img, M = view(talk('e1_panic2', '20', t), lerp(770, 780, u), lerp(330, 335, u), lerp(1.42, 1.48, u), sh=(4 * math.sin(twos(t) * 37), 3 * math.cos(twos(t) * 29)))
    return sweat_drop(img, *pt(M, 905, 150), 44, 1.0)
def S_film(t, t0):
    u = U('film', t)
    img, M = view(talk('s_film', '21', t), lerp(800, 790, u), lerp(440, 430, u), lerp(1.1, 1.16, u))
    return steam(img, t, *pt(M, 1090, 800), 70, 150, 0.2, 8)
def S_towel(t, t0):
    tt = t - t0; u = U('towel', t)
    img, M = view(IM['o_towel'], lerp(800, 850, u), lerp(500, 528, u), lerp(1.0, 1.16, u))
    img = steam(img, t, *pt(M, 1130, 730), 80, 170, 0.3, 8)
    img = zzz(img, t, t0 + 0.9, *pt(M, 1030, 470), 1.1)
    return img
def S_live(t, t0):
    tt = t - t0; u = U('live', t)
    img, M = view(IM['p_live'], lerp(790, 815, u), lerp(592, 606, u), lerp(1.0, 1.05, u))
    img = steam(img, t, *pt(M, 800, 440), 70, 150, 0.22, 8)
    img = zzz(img, t, t0 - 0.6, *pt(M, 735, 345), 1.0)
    return live_hearts(img, M, t)

FN = {'m1': S_m1, 'm5': S_m5, 'm10': S_m10, 'arrive': S_arrive, 'ofork': S_ofork, 'trophy': S_trophy, 'oflat': S_oflat, 'clink': S_clink, 'slump': S_slump,
      'slumpb': S_slumpb, 'talk': S_talk, 'nap': S_nap, 'rich': S_rich, 'sl2': S_sl2, 'eat': S_eat, 'rect': S_rect, 'eat2': S_eat2, 'yes': S_yes, 'envf': S_envf,
      'choke': S_choke, 'grab': S_grab, 'small': S_small, 'smallb': S_smallb, 'fly': S_fly, 'grab2': S_grab2, 'small2': S_small2, 'point': S_point,
      'nodc': S_nodc, 'point2': S_point, 'nod': S_nod, 'plant': S_plant, 'yell': S_yell, 'panic': S_panic, 'film': S_film, 'towel': S_towel,
      'xia': S_xia, 'hush': S_hush, 'fix': S_fix, 'froze': S_froze, 'live': S_live}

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
