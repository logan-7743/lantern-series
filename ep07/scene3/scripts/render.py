# Ep07 scene 3 renderer (打断, the bet: script rows 1-18).  Pipeline copied from ep06/scene7/scripts/render.py.
# Held key drawings + camera moves, mouth flaps on twos from aligned masked-edit patches, code-drawn cards / HUD / noticeboard / phone screens / title.
# Rules from ep01/qc-lessons.md: no warps of drawings, gestures are separate keys joined by hard cuts, overlays are opaque, small punctuation drawn as
# shapes, on-screen text drawn in code, the three sticks, the phone screens and the crack are code.   usage: render.py OUT_clean.mp4 [--preview t1,t2,...]
import sys, os, math, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from fx import *     # noqa
from lib3 import *   # noqa
from lib3 import _bin_alpha

def rd(p):
    if os.environ.get('STUB') and not os.path.exists(p): return np.full((1024, 1536, 3), 0.5, np.float32)          # drafts only: a grey card for a drawing that has not arrived
    return np.array(Image.open(p).convert('RGB')).astype(np.float32) / 255
def patch_on(img, k):
    if not os.path.exists(G + f'layers/{k}.png'): return img
    p = np.array(Image.open(G + f'layers/{k}.png')).astype(np.float32) / 255
    x, y = map(int, open(G + f'layers/{k}.txt').read().split())
    out = img.copy(); reg = out[y:y + p.shape[0], x:x + p.shape[1]]; a = p[..., 3:4]
    out[y:y + p.shape[0], x:x + p.shape[1]] = reg * (1 - a) + p[..., :3] * a
    return out

sys.path.insert(0, E + 'ref/scripts')
import ui7
BILI = False      # Bilibili cut: nothing in this scene changes (no blood, no changed row); the switch is kept so that every scene has the same one
KEYS = ['fam', 'si_deal', 'si_palm', 'deal_two', 'ly_terms', 'ly_quiet', 'asst', 'ins_shake', 'ins_take', 'lg_corner', 'lg_kind', 'ins_phone', 'lg_think', 'hand_sh', 'ly_pale', 'lg_thumb', 'ins_arm', 'lg_ready', 'ly_bounce', 'lg_salute',
        'bai_corner', 'bai_brow', 'lyk_fist', 'lyk_bow', 'ho_out', 'si_on', 'si_shock', 'siyu_pov', 'lg_monkey', 'lg_bare']
IM = {k: rd(G + k + '.png') for k in KEYS}
IM['ring'] = rd(E + 'ref/set_ring.png')
from prep_crops import CROPS
for pk in CROPS:                                                              # open mouths
    if pk.endswith('_open'): IM[CROPS[pk][0] + '_o'] = patch_on(IM[CROPS[pk][0]], pk)
for k in KEYS: IM.setdefault(k + '_o', IM[k])
MASK = {k: (rd(G + f'layers/{k}_mask.png')[..., 0] > 0.5) for k in ('fam', 'lg_salute', 'ly_bounce', 'ly_pale')}
PERS = cv2.GaussianBlur(MASK['ly_pale'].astype(np.float32), (0, 0), 1.2)[..., None]
def _skin(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV); m = ((hsv[..., 0] < 42) | (hsv[..., 0] > 340)) & (hsv[..., 1] > 0.10) & (hsv[..., 2] > 0.35) & MASK['ly_pale']; return cv2.GaussianBlur(cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), 2.0)[..., None]
SKIN = _skin(IM['ly_pale'])

def lids(key, t, *ids, sfx='_o'):
    for lid in ids:
        if flap(lid, t): return IM[key + sfx]
    return IM[key]
def U(name, t): return ease_io((t - shot_start(name)) / max(0.05, shot_end(name) - shot_start(name)))
def mv(src, a, b, u, sh=(0, 0)): return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), sh=sh)
def card_in(img, card, t, t0, xy, a=1.0):
    if t < t0: return img
    k = back_out(clamp01((t - t0) / 0.22))
    return comp(img, card, min(1, k * 1.5) * a, scale=0.9 + 0.1 * k, cx=xy[0], cy=xy[1])
def dot(d, x, y, r, col): d.ellipse([x - r, y - r, x + r, y + r], fill=col)
def _check(d, x, y, s, col=(60, 170, 90, 255), w=10):
    d.line([(x, y + s * 0.5), (x + s * 0.38, y + s * 0.88), (x + s, y)], fill=col, width=w, joint='curve')
def _cross(d, x, y, s, col=(215, 60, 50, 255), w=10):
    d.line([(x, y), (x + s, y + s)], fill=col, width=w); d.line([(x + s, y), (x, y + s)], fill=col, width=w)
def fx_text(img, s, x, y, sz, a=1.0, col=(255, 255, 255, 255), edge=(40, 25, 20, 255), rot=0.0, fk='heavy'):
    def dr(im, d): d.text((x, y), s, font=font(fk, sz), fill=col, anchor='mm', stroke_width=max(4, sz // 14), stroke_fill=edge)
    lay = rgba_layer(dr)
    if rot:
        M = cv2.getRotationMatrix2D((x, y), rot, 1.0); lay = cv2.warpAffine(lay, M, (W, H), flags=cv2.INTER_LINEAR)
    return comp(img, lay, a)

# ------------------------------------------------------------------ cards (cream, gold edge: same look as ep03 / ep04)
GOLDT = (220, 160, 30, 255); GREY = (150, 140, 135, 255)
def pair_card(x, y, w, good, good_py, good_en, bad, bad_py, bad_en, gsz=120, bsz=84, foot=None, bad_strike=True):
    h = 340 + (64 if foot else 0)
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 36, y + 22), good, font=font('heavy', gsz), fill=GOLDT)
        tx = x + 36 + d.textlength(good, font=font('heavy', gsz)) + 26
        d.text((tx, y + 36), good_py, font=font('song', 46), fill=DARK)
        d.text((tx, y + 104), good_en, font=font('song', 28), fill=MID)
        _check(d, x + w - 92, y + 38, 58)
        d.line([(x + 30, y + 186), (x + w - 30, y + 186)], fill=(225, 215, 200, 255), width=3)
        d.text((x + 36, y + 206), bad, font=font('heavy', bsz), fill=GREY)
        bw = d.textlength(bad, font=font('heavy', bsz)); tx = x + 36 + bw + 26
        if bad_strike: d.line([(x + 30, y + 206 + bsz * 0.62), (x + 42 + bw, y + 206 + bsz * 0.62)], fill=(215, 60, 50, 255), width=7)
        d.text((tx, y + 212), bad_py, font=font('song', 40), fill=GREY)
        d.text((tx, y + 266), bad_en, font=font('song', 28), fill=GREY)
        _cross(d, x + w - 86, y + 226, 48)
        if foot:
            d.line([(x + 30, y + 336), (x + w - 30, y + 336)], fill=(225, 215, 200, 255), width=3)
            cx = x + 36; cy = y + 370
            for it in foot:
                if it == '/': d.line([(cx + 14, cy + 16), (cx + 26, cy - 16)], fill=MID, width=3); cx += 44
                elif it[0] == 'h': d.text((cx, cy), it[1], font=font('heavy', 42), fill=GOLDT, anchor='lm'); cx += d.textlength(it[1], font=font('heavy', 42)) + 10
                else: d.text((cx, cy + 2), it[1], font=font('song', 30), fill=MID, anchor='lm'); cx += d.textlength(it[1], font=font('song', 30)) + 8
    return rgba_layer(dr)
def word_card(x, y, w, han, py, en, hsz=112, h=190):
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110))
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 34, y + h / 2 - 4), han, font=font('heavy', hsz), fill=GOLDT, anchor='lm')
        tx = x + 34 + d.textlength(han, font=font('heavy', hsz)) + 28
        d.text((tx, y + h / 2 - 34), py, font=font('song', 50), fill=DARK, anchor='lm')
        d.text((tx, y + h / 2 + 34), en, font=font('song', 34), fill=MID, anchor='lm')
    return rgba_layer(dr)
# ------------------------------------------------------------------ Lantern HUD (dark panel, gold outline, corner ticks; text in code)
TXT = (255, 240, 200, 255); RED = (255, 110, 85); HTXT = (255, 240, 200, 255)
def panel(x, y, w, rows, en=None, col=(255, 205, 90), sz=56, rh=80, icon=False):
    """rows: list of rows; a row is a list of items: str, ('dot',), ('colon',), ('c', str, rgb), ('pct', str), ('check',), ('cross',), ('q', str)."""
    h = 24 + len(rows) * rh + (46 if en else 6)
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 14, fill=(20, 14, 8, 224), outline=col + (255,), width=3)
        for (sx, sy) in ((x - 8, y - 8), (x + w + 8, y - 8), (x - 8, y + h + 8), (x + w + 8, y + h + 8)):
            dx = 30 if sx < x else -30; dy = 30 if sy < y else -30
            d.line([(sx, sy), (sx + dx, sy)], fill=col + (255,), width=4); d.line([(sx, sy), (sx, sy + dy)], fill=col + (255,), width=4)
        f = font('heavy', sz); cy = y + 22 + rh / 2
        for r_i, row in enumerate(rows):
            cx = x + 30
            if icon and r_i == 0: draw_lantern(d, x + 56, cy, 56, col + (255,), 4); cx = x + 108
            for it in row:
                if isinstance(it, str): d.text((cx, cy), it, font=f, fill=TXT, anchor='lm'); cx += d.textlength(it, font=f)
                elif it[0] == 'dot': dot(d, cx + 26, cy + 2, 7, col + (255,)); cx += 52
                elif it[0] == 'colon': dot(d, cx + 16, cy - 13, 6, TXT); dot(d, cx + 16, cy + 15, 6, TXT); cx += 36
                elif it[0] == 'c': d.text((cx, cy), it[1], font=f, fill=tuple(it[2]) + (255,), anchor='lm'); cx += d.textlength(it[1], font=f)
                elif it[0] == 'h': d.text((cx, cy), it[1], font=font('hira', sz), fill=tuple(it[2]) + (255,), anchor='lm'); cx += d.textlength(it[1], font=font('hira', sz))
                elif it[0] == 'pct': d.text((cx, cy), it[1], font=f, fill=col + (255,), anchor='lm'); cx += d.textlength(it[1], font=f)
                elif it[0] == 'check': _check(d, cx + 22, cy - 26, 50, (110, 220, 130, 255), 9); cx += 86
                elif it[0] == 'cross': _cross(d, cx + 22, cy - 22, 44, (255, 110, 85, 255), 9); cx += 80
                elif it[0] == 'ell':
                    for k_ in range(6): dot(d, cx + 12 + k_ * 17, cy + 2, 5, TXT)
                    cx += 116
                elif it[0] == 'q':                                             # a quoted word: the quote marks are drawn as shapes
                    for k_ in (0, 1): d.line([(cx + 8 + k_ * 12, cy - sz * 0.42), (cx + 4 + k_ * 12, cy - sz * 0.18)], fill=TXT, width=5)
                    cx += 30; d.text((cx, cy), it[1], font=f, fill=col + (255,), anchor='lm'); cx += d.textlength(it[1], font=f) + 6
                    for k_ in (0, 1): d.line([(cx + 8 + k_ * 12, cy - sz * 0.42), (cx + 4 + k_ * 12, cy - sz * 0.18)], fill=TXT, width=5)
                    cx += 34
            cy += rh
        if en: d.text((x + 30, y + h - 30), en, font=font('song', 30), fill=(215, 200, 170, 255), anchor='lm')
    return rgba_layer(dr), h
def P(*a, **k): return panel(*a, **k)[0]
def glow_layer(img, lay, a=1.0, g=0.5):
    al = lay[..., 3] * a
    img = np.clip(img + cv2.GaussianBlur(al, (0, 0), 9)[..., None] * GOLDC * g * 0.5, 0, 1)
    return comp(img, lay, a)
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
def brackets(img, x0, y0, x1, y1, a=1.0, ln=46, col=GOLDC, th=5):
    m = np.zeros((H, W), np.float32)
    for (x, y, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        cv2.line(m, (int(x), int(y)), (int(x + sx * ln), int(y)), 1.0, th, cv2.LINE_AA); cv2.line(m, (int(x), int(y)), (int(x), int(y + sy * ln)), 1.0, th, cv2.LINE_AA)
    return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 5) * 0.8)[..., None] * col * a, 0, 1)
def leader(img, p0, p1, a=1.0):
    m = np.zeros((H, W), np.float32); cv2.line(m, (int(p0[0]), int(p0[1])), (int(p1[0]), int(p1[1])), 1.0, 4, cv2.LINE_AA); cv2.circle(m, (int(p0[0]), int(p0[1])), 9, 1.0, -1, cv2.LINE_AA)
    return np.clip(img + (m + cv2.GaussianBlur(m, (0, 0), 4) * 0.7)[..., None] * GOLDC * a, 0, 1)
UW, UH = 900, 1500
def phone_over(bg, ui, cx, top, wpx, rot=0.0):
    bw, bh = UW + 44, UH + 44
    body = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(body); d.rounded_rectangle([0, 0, bw - 1, bh - 1], 84, fill=(12, 12, 14, 255), outline=(70, 72, 80, 255), width=5)
    m = Image.new('L', (UW, UH), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, UW - 1, UH - 1], 64, fill=255); body.paste(ui, (22, 22), m)
    b = np.array(body).astype(np.float32) / 255; k = wpx / bw
    Mx = cv2.getRotationMatrix2D((bw / 2, 0), rot, k); Mx[0, 2] += cx - bw / 2; Mx[1, 2] += top
    lay = cv2.warpAffine(cv2.GaussianBlur(b, (0, 0), 0.5 / k), Mx, (W, H), flags=cv2.INTER_LINEAR); a = lay[..., 3]
    shd = cv2.GaussianBlur(np.roll(np.roll(a, 18, 0), 14, 1), (0, 0), 16)[..., None] * 0.6
    return bg * (1 - shd) * (1 - a[..., None]) + lay[..., :3] * a[..., None]
_BL = {}
def blurred(k, cam, s, dim):
    if k not in _BL: _BL[k] = cv2.GaussianBlur(view(IM[k], *cam)[0], (0, 0), s) * (1 - dim)
    return _BL[k]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "shots.py")).read())
FN = {n: globals()['S_' + n] for n, _ in SHOTS}

def frame(t):
    name, t0 = shot_at(t)
    img = FN[name](t, t0)
    return finish(img)                                                 # starts on a cut and ends on a hard cut: no fades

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
