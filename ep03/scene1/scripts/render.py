# Ep03 scene 1 renderer ("Friday": script rows 1-18).  Pipeline copied from ep02/scene3/scripts/render.py:
# held key drawings + camera moves, mouth flaps on twos from aligned masked-edit patches, code-drawn FX / cards / cheque / phone screen / title.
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

KEYS = ['ramp', 'siyu_call', 'phone_pov', 'logan_proud', 'headlights', 'rex_window', 'logan_stand', 'cap_out', 'cap_lap', 'rex_close', 'four',
        'fat_scale', 'scale_down', 'glasses_hold', 'thin_take', 'logan_look', 'thin_hold']
IM = {k: (rd(G + k + '.png') if os.path.exists(G + k + '.png') else np.full((1024, 1536, 3), 0.2, np.float32)) for k in KEYS}   # grey = a key not drawn yet (previews only)
OPEN = {'siyu_call': 'siyu_open', 'logan_proud': 'proud_open', 'rex_window': 'win_open', 'logan_stand': 'stand_open', 'rex_close': 'close_open', 'fat_scale': 'fat_open'}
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

for k, pk in OPEN.items():
    IM[k + '_o'] = patch_on(IM[k], pk) if os.path.exists(G + f'layers/{pk}.png') else IM[k]
_fx = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fixes.py')       # optional per-key code fixes (blank a plate, etc.), applied before anything else
if os.path.exists(_fx): exec(open(_fx).read())


# ------------------------------------------------------------------ the cheque (drawn in code, same design as ep02 scene 3's, new amount)
def cheque_img(w=1500, h=830):
    """a generic invented cheque (no bank, no real currency art): GFC, payee, Y9,999 in figures and in words (same design as the Y8,888 cheque in ep02 scene 3), a scribble signature."""
    im = Image.new('RGB', (w, h), (244, 238, 220)); d = ImageDraw.Draw(im); k = h / 640
    def Y(y): return int(y * k)
    for y in range(0, h, 14): d.line([(0, y), (w, y)], fill=(236, 229, 208), width=2)
    for i in range(0, w, 46): d.arc([i - 60, h - 150, i + 60, h - 30], 200, 340, fill=(226, 216, 190), width=2)
    d.rectangle([14, 14, w - 14, h - 14], outline=(150, 120, 60), width=6); d.rectangle([28, 28, w - 28, h - 28], outline=(190, 165, 100), width=2)
    d.text((70, Y(56)), '支票', font=font('heavy', 92), fill=(60, 45, 30)); d.text((290, Y(56) + 44), 'CHEQUE', font=font('song', 46), fill=(120, 100, 70))
    cx_, cy_ = w - 470, Y(100)
    d.ellipse([cx_ - 52, cy_ - 52, cx_ + 52, cy_ + 52], outline=(170, 130, 50), width=6); d.polygon([(cx_, cy_ - 30), (cx_ + 27, cy_ + 20), (cx_ - 27, cy_ + 20)], fill=(170, 130, 50))
    d.text((cx_ + 74, cy_ - 38), 'GFC', font=font('heavy', 70), fill=(150, 112, 40), anchor='lm'); d.text((cx_ + 74, cy_ + 34), '全球格斗冠军赛', font=font('hei', 34), fill=(120, 100, 70), anchor='lm')
    f = font('hei', 44); g = (110, 95, 75); ink = (30, 30, 60)
    d.text((70, Y(236)), '收款人', font=f, fill=g, anchor='lm'); d.text((70, Y(236) + 46), 'Pay to', font=font('song', 30), fill=g, anchor='lm')
    d.text((240, Y(246)), '安守仁', font=font('kai', 92), fill=ink, anchor='lm'); d.line([(230, Y(246) + 62), (800, Y(246) + 62)], fill=g, width=2)
    d.rounded_rectangle([w - 620, Y(246) - 86, w - 70, Y(246) + 86], 12, fill=(255, 252, 240), outline=(150, 120, 60), width=4)
    fy, fn = font('hira', 112), font('heavy', 124); wy = d.textlength('¥', font=fy); wn = d.textlength('9,999', font=fn); x0 = w - 345 - (wy + 16 + wn) / 2
    d.text((x0, Y(246) + 4), '¥', font=fy, fill=ink, anchor='lm'); d.text((x0 + wy + 16, Y(246) - 4), '9,999', font=fn, fill=ink, anchor='lm')
    d.text((70, Y(386)), '人民币', font=f, fill=g, anchor='lm'); d.text((70, Y(386) + 46), 'Amount', font=font('song', 30), fill=g, anchor='lm')
    d.text((240, Y(392)), '玖仟玖佰玖拾玖元整', font=font('kai', 84), fill=ink, anchor='lm'); d.line([(230, Y(392) + 58), (w - 70, Y(392) + 58)], fill=g, width=2)
    d.text((70, Y(520)), '用途', font=f, fill=g, anchor='lm'); d.text((70, Y(520) + 46), 'For', font=font('song', 30), fill=g, anchor='lm')
    d.text((240, Y(526)), '灯笼 AI（全部）', font=font('kai', 68), fill=ink, anchor='lm'); d.line([(230, Y(526) + 52), (790, Y(526) + 52)], fill=g, width=2)
    # signature: a confident scribble (drawn, not a font) + printed name
    sx, sy = w - 570, Y(530); pts = []
    for i in range(160):
        u = i / 159; pts.append((sx + u * 420 + 26 * math.sin(u * 30), sy - 34 * math.sin(u * 9.5) * (1 - 0.5 * u) - 40 * math.exp(-((u - 0.08) / 0.05) ** 2) - 32 * math.exp(-((u - 0.5) / 0.04) ** 2)))
    d.line(pts, fill=(25, 25, 70), width=5, joint='curve'); d.line([(sx - 10, sy + 40), (sx + 450, sy + 40)], fill=g, width=2)
    d.text((sx + 220, sy + 66), 'Rex Calloway', font=font('song', 32), fill=g, anchor='mm')
    return im
CHEQUE = cheque_img()
_CHQ_F = np.array(CHEQUE).astype(np.float32) / 255
def quad_paste(img, tex, quad, shade=True, erode=2):
    """print a flat texture into a quad of the drawing (perspective), shaded by the surface's own lighting; opaque, 1 px edge."""
    h, w = tex.shape[:2]
    Mp = cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, h), (0, h)]), np.float32(quad))
    t_ = cv2.warpPerspective(tex, Mp, (img.shape[1], img.shape[0]), flags=cv2.INTER_AREA)
    m = np.zeros(img.shape[:2], np.uint8); cv2.fillConvexPoly(m, np.int32(quad), 255)
    if erode: m = cv2.erode(m, np.ones((erode * 2 + 1, erode * 2 + 1), np.uint8))
    a = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 0.8)[..., None]
    if shade:
        lum = cv2.GaussianBlur(img.max(2), (0, 0), 10)[..., None]; ref = float(np.percentile(lum[m > 0], 90)) if (m > 0).any() else 1.0
        t_ = t_ * np.clip(lum / max(ref, 1e-3), 0.45, 1.1) * np.array([1.0, 0.95, 0.84], np.float32)
    return img * (1 - a) + t_ * a

# ------------------------------------------------------------------ Logan's phone (phone_pov): the video call drawn in code inside the blank screen
UW, UH = 704, 1446
PHQ = [(1250, 100), (1640, 100), (1640, 880), (1250, 880)]      # screen quad in phone_pov (source px); measured values come from cams.py
SIYU_BOX = (275, 40, 801, 1120)                                 # the part of siyu_call that the call shows (her head and shoulders, above her own phone stand)
SIYU_BOX13 = (330, 150, 750, 1012)                              # row 13: she has leaned in to the camera
def _handset(s, col, rot):
    im = Image.new('RGBA', (s * 2, s * 2), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.arc([s * 0.45, s * 0.7, s * 1.55, s * 1.9], 200, 340, fill=col, width=int(s * 0.2))
    dd.rounded_rectangle([s * 0.36, s * 0.86, s * 0.74, s * 1.2], 8, fill=col); dd.rounded_rectangle([s * 1.26, s * 0.86, s * 1.64, s * 1.2], 8, fill=col)
    return im.rotate(rot, resample=Image.BICUBIC)
BUTTONS = False
def ui_video(t, lid, box=SIYU_BOX):
    """the video call: her picture (mouth flaps included) filling the screen, a name bar, a call timer, three round buttons."""
    src = talk('siyu_call', lid, t) if lid else IM['siyu_call']
    x0, y0, x1, y1 = box
    im = Image.fromarray((np.clip(src[y0:y1, x0:x1], 0, 1) * 255).astype(np.uint8)).resize((UW, UH), Image.LANCZOS).convert('RGBA')
    lay = Image.new('RGBA', (UW, UH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for y in range(0, 230, 2): d.rectangle([0, y, UW, y + 2], fill=(8, 10, 16, int(200 * (1 - y / 230) ** 1.3)))
    for y in range(0, 330, 2): d.rectangle([0, UH - y - 2, UW, UH - y], fill=(8, 10, 16, int(215 * (1 - y / 330) ** 1.2)))
    d.text((UW / 2, 78), '刘丝雨', font=font('heavy', 66), fill=(255, 255, 255, 255), anchor='mm')
    f = font('hei', 36); a_ = '视频通话'; wa = d.textlength(a_, font=f); sec = 252 + max(0, int(t)); tm = f'{sec // 60:02d}:{sec % 60:02d}'
    wb = d.textlength(tm, font=font('hira', 36)); xa = UW / 2 - (wa + 44 + wb) / 2
    d.text((xa, 150), a_, font=f, fill=(215, 220, 232, 255), anchor='lm'); d.ellipse([xa + wa + 16, 145, xa + wa + 28, 157], fill=(110, 220, 140, 255))
    d.text((xa + wa + 44, 150), tm, font=font('hira', 36), fill=(215, 220, 232, 255), anchor='lm')
    if BUTTONS:        # off: the call buttons sat under the caption band and made the caption hard to read (real call screens hide them too)
        cy_ = UH - 150
        for cx_, col in ((UW / 2 - 200, (70, 74, 90, 235)), (UW / 2, (225, 70, 70, 255)), (UW / 2 + 200, (70, 74, 90, 235))): d.ellipse([cx_ - 76, cy_ - 76, cx_ + 76, cy_ + 76], fill=col)
        hs = _handset(58, (255, 255, 255, 255), 135); lay.paste(hs, (int(UW / 2 - 58), int(cy_ - 64)), hs)
        cx_ = UW / 2 - 200                                              # microphone
        d.rounded_rectangle([cx_ - 14, cy_ - 40, cx_ + 14, cy_ + 8], 14, fill=(255, 255, 255, 255)); d.arc([cx_ - 28, cy_ - 30, cx_ + 28, cy_ + 26], 0, 180, fill=(255, 255, 255, 255), width=6)
        d.line([(cx_, cy_ + 26), (cx_, cy_ + 42)], fill=(255, 255, 255, 255), width=6)
        cx_ = UW / 2 + 200                                              # camera
        d.rounded_rectangle([cx_ - 36, cy_ - 22, cx_ + 14, cy_ + 22], 8, fill=(255, 255, 255, 255)); d.polygon([(cx_ + 18, cy_ - 6), (cx_ + 40, cy_ - 22), (cx_ + 40, cy_ + 22), (cx_ + 18, cy_ + 6)], fill=(255, 255, 255, 255))
    out = Image.new('RGB', (UW, UH), (6, 6, 8)); rm = Image.new('L', (UW, UH), 0); ImageDraw.Draw(rm).rounded_rectangle([0, 0, UW - 1, UH - 1], 40, fill=255)
    out.paste(Image.alpha_composite(im, lay).convert('RGB'), (0, 0), rm)            # the screen's rounded corners
    return np.array(out).astype(np.float32) / 255
def phone_src(ui): return quad_paste(IM['phone_pov'], ui, PHQ, shade=False, erode=1)

# ------------------------------------------------------------------ the car's rear window glass: a rigid opaque code-drawn pane sliding in the window opening
def glass(src, poly, u, sl=0.0):
    """u = 0: window fully open (nothing drawn).  u = 1: fully closed.  The pane's top edge (parallel to the sill, slope `sl`) rises from the sill; the pane
    itself is opaque tinted glass with reflections fixed to the pane, clipped to the window opening `poly` (source px)."""
    if u <= 0.001: return src
    p = np.int32(poly); h, w = src.shape[:2]
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [p], 255)
    yt, yb = p[:, 1].min(), p[:, 1].max(); xc = (p[:, 0].min() + p[:, 0].max()) / 2; ext = abs(sl) * np.ptp(p[:, 0]) / 2
    ye = lerp(yb + ext, yt - ext - 2, u)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    top = ye + sl * (xx - xc)
    m[yy < top] = 0
    a = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 0.8)[..., None]
    v = (yy - top) / max(1, yb - yt)                                # pane coordinates: reflections ride up and down with the glass
    pane = np.zeros((h, w, 3), np.float32) + np.array([0.03, 0.045, 0.06], np.float32) * (1.25 - 0.5 * np.clip(v, 0, 1))[..., None]
    for off, wd, g in ((0.18, 0.05, 0.10), (0.3, 0.02, 0.07), (0.62, 0.09, 0.05)):   # diagonal streaks of tube light
        s_ = np.exp(-(((xx - p[:, 0].min()) / max(1, np.ptp(p[:, 0])) - off - v * 0.35) / wd) ** 2)
        pane += s_[..., None] * np.array([0.55, 0.8, 0.85], np.float32) * g
    edge = np.clip(1 - np.abs(yy - top - 2) / 2.5, 0, 1)[..., None] * 0.5     # the bright top edge of the pane
    pane = pane + edge * np.array([0.6, 0.8, 0.85], np.float32)
    return src * (1 - a) + np.clip(pane, 0, 1) * a
WINQ = [(300, 200), (1250, 200), (1250, 700), (300, 700)]         # rex_window: the window opening (source px)
CLQ = [(60, 120), (1480, 120), (1480, 860), (60, 860)]            # rex_close: the window opening
WIN_SL = CL_SL = 0.0

# ------------------------------------------------------------------ cards
def mk_time_card():
    def dr(im, d):
        x, y, w, h = 70, 56, 560, 176
        d.rounded_rectangle([x, y, x + w, y + h], 22, fill=(18, 16, 22, 220), outline=(235, 235, 240, 255), width=3)
        f = font('heavy', 76); wa = d.textlength('星期五', font=f); wb = d.textlength('晚上', font=f); x0 = x + (w - (wa + 56 + wb)) / 2
        d.text((x0, y + 60), '星期五', font=f, fill=(255, 206, 84, 255), anchor='lm'); dot(d, x0 + wa + 28, y + 62, 7, (255, 250, 240, 255))
        d.text((x0 + wa + 56, y + 60), '晚上', font=f, fill=(255, 250, 240, 255), anchor='lm')
        f2 = font('song', 36); a_, b_ = 'Friday', 'night'; wa = d.textlength(a_, font=f2); wb = d.textlength(b_, font=f2); x0 = x + (w - (wa + 40 + wb)) / 2
        d.text((x0, y + 132), a_, font=f2, fill=(225, 225, 232, 255), anchor='lm'); dot(d, x0 + wa + 20, y + 134, 4, (225, 225, 232, 255))
        d.text((x0 + wa + 40, y + 132), b_, font=f2, fill=(225, 225, 232, 255), anchor='lm')
    return rgba_layer(dr)
CARD_FRI = mk_time_card()
def mk_dashan_card():
    def dr(im, d):
        x, y, w, h = 70, 60, 760, 220
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 20, fill=(0, 0, 0, 140))
        d.rounded_rectangle([x, y, x + w, y + h], 20, fill=(14, 14, 20, 235), outline=(200, 60, 50, 255), width=4)
        d.rounded_rectangle([x, y, x + 16, y + h], 8, fill=(200, 60, 50, 255))
        d.text((x + 50, y + 16), '大山', font=font('heavy', 84), fill=(255, 235, 220, 255))
        d.text((x + 50 + d.textlength('大山', font=font('heavy', 84)) + 26, y + 52), 'Dà Shān', font=font('song', 46), fill=(210, 200, 195, 255))
        f = font('hira', 44); a_, b_ = 'GFC 掌掴联赛', '冠军'; wa = d.textlength(a_, font=f)
        d.text((x + 52, y + 118), a_, font=f, fill=(235, 235, 240, 255)); dot(d, x + 52 + wa + 26, y + 144, 6, (200, 60, 50, 255)); d.text((x + 52 + wa + 52, y + 118), b_, font=f, fill=(255, 206, 84, 255))
        f2 = font('song', 28); a_, b_ = 'GFC Slap League', 'champion'; wa = d.textlength(a_, font=f2)
        d.text((x + 52, y + 174), a_, font=f2, fill=(170, 170, 185, 255)); dot(d, x + 52 + wa + 18, y + 192, 4, (170, 170, 185, 255)); d.text((x + 52 + wa + 36, y + 174), b_, font=f2, fill=(170, 170, 185, 255))
    return rgba_layer(dr)
CARD_DS = mk_dashan_card()
def pair_card(x, y, w, good, good_py, good_en, bad, bad_py, bad_en, gsz=120, bsz=84):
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
CARD_CHENG = word_card(1290, 215, 540, '秤', 'chèng', 'a scale', hsz=120, h=190)
def fx_text(img, s, x, y, sz, a=1.0, col=(255, 255, 255, 255), edge=(40, 25, 20, 255), rot=0.0, fk='heavy'):
    def dr(im, d): d.text((x, y), s, font=font(fk, sz), fill=col, anchor='mm', stroke_width=max(4, sz // 14), stroke_fill=edge)
    lay = rgba_layer(dr)
    if rot:
        M = cv2.getRotationMatrix2D((x, y), rot, 1.0); lay = cv2.warpAffine(lay, M, (W, H), flags=cv2.INTER_LINEAR)
    return comp(img, lay, a)
FLICK = [0.8, 0.87, 2.9, 5.2, 7.4, 7.5, 9.9, 13.1, 13.2, 27.0, 41.3, 41.4, 43.7, 47.9, 51.6, 54.2, 58.0]     # same list as audio.py
def flick(img, t):
    """the dying fluorescent tubes: brief brightness dips of the whole frame (2 frames each, never a strobe run)."""
    g = 1.0
    for f in FLICK:
        if 0 <= t - f < 0.085: g = 0.78
    return img * g if g < 1 else img
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
_BEAM_L = (np.clip(1.15 - _xx / W * 1.5, 0, 1) ** 1.4)[..., None] * np.array([1.0, 0.95, 0.8], np.float32)      # hard light from camera-left
_RED_R = (np.clip((_xx / W - 0.45) / 0.55, 0, 1) ** 1.6)[..., None] * np.array([1.0, 0.12, 0.08], np.float32)   # tail-lights leaving toward the ramp (right)
def mk_title():
    def dr(im, d):
        f = font('heavy', 176); s = '玉米地来的老外'
        tw = d.textlength(s, font=f); x = (W - tw) / 2; y = 300
        d.text((x + 10, y + 14), s, font=f, fill=(20, 8, 0, 200))
        d.text((x, y), s, font=f, fill=(255, 214, 90, 255), stroke_width=10, stroke_fill=(70, 30, 10, 255))
        text_c(d, (W / 2, 610), '第3集：《星期五》', font('heavy', 92), (255, 250, 240, 255), stroke=7, sfill=(70, 30, 10, 255))
        f2 = font('song', 36); a_, b_ = 'THE FOREIGNER FROM THE CORNFIELD', 'Ep. 3  "Friday"'; wa = d.textlength(a_, font=f2); wb = d.textlength(b_, font=f2); x0 = (W - (wa + 70 + wb)) / 2
        for s_, xx_ in ((a_, x0), (b_, x0 + wa + 70)): d.text((xx_, 722), s_, font=f2, fill=(255, 240, 215, 245), anchor='lm', stroke_width=3, stroke_fill=(40, 20, 5, 220))
        d.ellipse([x0 + wa + 29, 716, x0 + wa + 41, 728], fill=(255, 240, 215, 245), outline=(40, 20, 5, 220))
    return rgba_layer(dr)
TITLE_L = mk_title()

def gold_glint(img, x, y, t, t0, s=60):
    u = (t - t0) / 0.5
    if u < 0 or u > 1: return img
    m = np.zeros((H, W), np.float32); star(m, x, y, s * math.sin(math.pi * u), 0.3)
    img = over(img, np.array([1.0, 0.78, 0.3], np.float32), cv2.GaussianBlur(m, (0, 0), 7) * 0.9)
    return over(img, np.array([1.0, 0.9, 0.55], np.float32), m)
# ------------------------------------------------------------------ shots
def cam(name, t, key, a, b, sh=(0, 0), lid=None, ease=True, img=None):
    u = U(name, t) if ease else (t - shot_start(name)) / (shot_end(name) - shot_start(name))
    src = img if img is not None else (talk(key, lid, t) if lid else IM[key])
    return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), sh=sh)
def S_ramp(t, t0):
    bob = (0, abs(math.sin(twos(t - 0.02) * math.pi / 0.56)) * 5)                     # walking: a small step bob of the whole frame
    img, M = cam('ramp', t, 'ramp', RAMP_A, RAMP_B, sh=bob)
    img = flick(img, t)
    return card_in(img, CARD_FRI, t, CARDF, (350, 144))
def S_ph(name, lid, box=None, z=0.0):
    def f(t, t0):
        u = U(name, t)
        img, M = view(phone_src(ui_video(t, lid, box or SIYU_BOX)), PH_C[0], PH_C[1], PH_C[2] + z + 0.03 * u, sh=shake(t, L[lid], 6, 0.25, 3) if name == 'ph13' else (0, 0))
        return flick(img, t)
    return f
def S_proud(t, t0):
    img, M = cam('proud', t, 'logan_proud', PR_A, PR_B, lid='03')
    te = L['03'] + speech_end('03') + 0.05
    if t >= te: img = sparkle_glint(img, *pt(M, *PR_SP), t, te, 54)
    return flick(img, t)
def S_love(t, t0):
    tt = t - t0
    img, M = cam('love', t, 'logan_proud', LV_A, LV_B)
    if tt > 0.75: img = sweat_drop(img, *pt(M, *LV_SW), 30 * M[0, 0] / 1.3, 1.0)
    img = flick(img, t)
    if t >= LIGHTS:                                                                   # the headlights hit him from camera-left
        k = 1.0 if t - LIGHTS > 0.09 else 1.5
        img = np.clip(img * (1 + 0.25 * k) + _BEAM_L * 0.42 * k, 0, 1)
    return img
def S_head(t, t0):
    img, M = cam('head', t, 'headlights', HD_A, HD_B, sh=shake(t, t0, 8, 0.3, 2))
    return img
def S_win(t, t0):
    u = 1 - ease_io((t - GLASS_DN) / 0.85)
    src = glass(talk('rex_window', '06', t), WINQ, u, WIN_SL)
    img, M = cam('win', t, None, WN_A, WN_B, img=src)
    return img
def S_lreact(t, t0):
    img, M = cam('lreact', t, 'logan_stand', LR_A, LR_B)
    return img
_CH_BG = cv2.GaussianBlur(IM['rex_window'], (0, 0), 14) * 0.45
def S_chq(t, t0):
    """the cheque, full frame (drawn in code): comes up into view over the blurred car door, then holds."""
    tt = t - t0
    img, M = view(_CH_BG, 768, 512, 1.15)
    k = back_out(clamp01(tt / 0.3), 1.4)
    ch = _CHQ_F; h, w = ch.shape[:2]; sc = 0.92 + 0.03 * clamp01(tt / 3.0)
    Mx = cv2.getRotationMatrix2D((w / 2, h / 2), 3.0, sc); Mx[0, 2] += W / 2 - w / 2; Mx[1, 2] += 470 - h / 2 + (1 - k) * 700
    lay = cv2.warpAffine(ch, Mx, (W, H), flags=cv2.INTER_LINEAR); a = cv2.warpAffine(np.ones((h, w), np.float32), Mx, (W, H), flags=cv2.INTER_LINEAR)
    shd = cv2.GaussianBlur(np.roll(np.roll(a, 14, 0), 10, 1), (0, 0), 12)[..., None] * 0.6
    img = img * (1 - shd)
    a = a[..., None]; img = img * (1 - a) + lay * np.array([0.93, 0.97, 1.0], np.float32) * a
    img = sparkle_glint(img, 1400, 280, t, t0 + 0.55, 80)
    return img
def S_up(t, t0):
    img, M = cam('up', t, 'rex_window', UP_A, UP_B, lid='06')
    return img
def S_no(t, t0):
    img, M = cam('no', t, 'logan_stand', NO_A, NO_B, lid='07', sh=shake(t, L['07'], 6, 0.2, 9))
    if t >= SPARK:                                                                    # a tiny gold sparkle
        img = gold_glint(img, *pt(M, *NO_SP), t, SPARK, 60); img = gold_glint(img, *pt(M, NO_SP[0] + 60, NO_SP[1] + 50), t, SPARK + 0.12, 34)
    return img
def S_capout(t, t0):
    img, M = cam('capout', t, 'cap_out', CO_A, CO_B)
    return img
def S_lap(t, t0):
    img, M = cam('lap', t, 'cap_lap', LP_A, LP_B, sh=shake(t, THUMP, 9, 0.25, 4))
    if 0 <= t - THUMP < 0.4: img = emph_marks(img, *pt(M, *LP_PT), 80, t, 1 - (t - THUMP) / 0.4, col=(1, 1, 1))
    return img
def S_rclose(t, t0):
    lid = '10' if t < L['11'] - 0.1 else '11'
    img, M = cam('rclose', t, 'rex_close', RC_A, RC_B, lid=lid)
    return vig(img, 0.3)
def S_lamp(t, t0):
    img, M = cam('lamp', t, 'logan_stand', LM_A, LM_B)
    return vig(img, 0.35)
def S_brk(t, t0):
    u = ease_io((t - GLASS_UP) / 0.9)
    src = glass(talk('rex_close', '11', t), CLQ, u, CL_SL)
    img, M = cam('brk', t, None, BK_A, BK_B, img=src)
    return vig(img, 0.35)
def S_four(t, t0):
    tt = t - t0
    img, M = cam('four', t, 'four', F4_A, F4_B)
    if tt < 0.9: img = np.clip(img + _RED_R * 0.5 * (1 - tt / 0.9) ** 1.5, 0, 1)      # the car's tail-lights sliding away up the ramp
    img = flick(img, t)
    return card_in(img, CARD_DS, t, CARDD, F4_CARD)
def S_four2(t, t0):
    img, M = cam('four2', t, 'four', F2_A, F2_B)
    tt = t - CARDC
    if 0 <= tt < 0.5: img = emph_marks(img, *pt(M, *F2_PT), 60, t, 1 - tt / 0.5, col=(1, 1, 1))
    img = flick(img, t)
    return card_in(img, CARD_CHENG, t, CARDC, F2_CARD)
def S_fat(t, t0):
    img, M = cam('fat', t, 'fat_scale', FT_A, FT_B, lid='14')
    return flick(img, t)
def S_scale(t, t0):
    tt = t - t0
    img, M = cam('scale', t, 'scale_down', SC_A, SC_B, sh=shake(t, CLACK, 12, 0.3, 5))
    if 0 <= t - CLACK < 0.35: img = emph_marks(img, *pt(M, *SC_PT), 80, t, 1 - (t - CLACK) / 0.35, col=(1, 1, 1))
    return flick(img, t)
def S_gl(t, t0):
    # one slow pan along his arm, from his bare face to the folded glasses held out over nothing; then it holds
    u = ease_io((t - t0 - 0.5) / (GL_HOLD - t0 - 0.5 + 0.4))
    img, M = view(IM['glasses_hold'], lerp(GL_A[0], GL_B[0], u), lerp(GL_A[1], GL_B[1], u), lerp(GL_A[2], GL_B[2], u))
    return flick(img, t)
def S_take(t, t0):
    img, M = cam('take', t, 'thin_take', TK_A, TK_B)
    return flick(img, t)
def S_look(t, t0):
    tt = t - t0
    img, M = cam('look', t, 'logan_look', LK_A, LK_B)
    if 0.25 < tt < 1.4: img = qmark(img, *pt(M, *LK_Q), 70, min(1, (tt - 0.25) / 0.15))
    return img
def S_nod(t, t0):
    k = math.sin(math.pi * clamp01((t - NOD) / 0.42))                                 # the nod: the whole frame dips and comes back (camera move, nothing warped)
    img, M = view(IM['thin_hold'], ND_A[0], ND_A[1] - 16 * k, ND_A[2] + 0.03 * U('nod', t))
    return flick(img, t)
_TBG = None
def S_title(t, t0):
    global _TBG
    f = fr(t) - fr(t0)
    bg, M = view(IM['four'], TI_C[0], TI_C[1], TI_C[2] + 0.03 * (t - t0))
    bg = cv2.GaussianBlur(bg, (0, 0), 6) * 0.5
    m, c = focus_lines(t, 120, (0.55, 0.45), (1, 0.85, 0.4), 0.55, seed=21, width=(3, 12))
    bg = over(bg, c, m)
    k = back_out(min(1, (t - t0) / 0.18), 1.4)
    img = comp(bg, TITLE_L, 1.0, scale=1.6 - 0.6 * k)
    sh = shake(t, t0, 26, 0.45, 8)
    Ms = np.float32([[1, 0, sh[0]], [0, 1, sh[1]]]); img = cv2.warpAffine(img, Ms, (W, H), borderMode=cv2.BORDER_REFLECT)
    if f == 0: return invert_impact(img)
    if f == 1: return flash(img, 0.6)
    return img

# camera table (source px: centre x, centre y, zoom); measured values are overridden in cams.py
RAMP_A, RAMP_B = (768, 512, 1.0), (720, 470, 1.12)
PH_C = (1100, 500, 1.0)
PR_A, PR_B = (768, 440, 1.0), (768, 420, 1.06); PR_SP = (1000, 200)
LV_A, LV_B = (768, 380, 1.25), (768, 370, 1.31); LV_SW = (980, 200)
HD_A, HD_B = (768, 512, 1.0), (740, 520, 1.08)
WN_A, WN_B = (768, 480, 1.0), (768, 460, 1.08); UP_A, UP_B = (768, 420, 1.3), (768, 410, 1.36)
LR_A, LR_B = (768, 420, 1.05), (760, 410, 1.1); NO_A, NO_B = (768, 360, 1.3), (768, 350, 1.36); NO_SP = (1000, 200); LM_A, LM_B = (768, 320, 1.5), (768, 315, 1.56)
CO_A, CO_B = (768, 512, 1.0), (740, 500, 1.07)
LP_A, LP_B = (768, 512, 1.0), (768, 560, 1.1); LP_PT = (768, 700)
RC_A, RC_B = (768, 500, 1.0), (768, 480, 1.1); BK_A, BK_B = (768, 480, 1.1), (768, 480, 1.14)
F4_A, F4_B = (768, 512, 1.0), (800, 470, 1.14); F4_CARD = (470, 170)
F2_A, F2_B = (700, 560, 1.3), (680, 580, 1.5); F2_PT = (640, 560); F2_CARD = (350, 155)
FT_A, FT_B = (768, 460, 1.0), (768, 440, 1.06)
SC_A, SC_B = (768, 560, 1.05), (768, 580, 1.12); SC_PT = (768, 640)
GL_A, GL_B = (1150, 400, 1.35), (560, 420, 1.35)
TK_A, TK_B = (768, 512, 1.0), (790, 520, 1.07)
LK_A, LK_B = (768, 440, 1.0), (760, 430, 1.06); LK_Q = (1100, 200)
ND_A = (768, 440, 1.02)
TI_C = (768, 500, 1.2)
_cp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cams.py')
if os.path.exists(_cp): exec(open(_cp).read())

FN = {'ramp': S_ramp, 'ph02': S_ph('ph02', '02'), 'proud': S_proud, 'ph04': S_ph('ph04', '04'), 'love': S_love, 'head': S_head, 'win': S_win, 'lreact': S_lreact,
      'chq': S_chq, 'up': S_up, 'no': S_no, 'capout': S_capout, 'lap': S_lap, 'rclose': S_rclose, 'lamp': S_lamp, 'brk': S_brk, 'four': S_four,
      'ph13': S_ph('ph13', '13', SIYU_BOX13, 0.04), 'four2': S_four2, 'fat': S_fat, 'scale': S_scale, 'gl': S_gl, 'take': S_take, 'look': S_look, 'nod': S_nod, 'title': S_title}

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
