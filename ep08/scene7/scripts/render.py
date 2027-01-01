# Ep08 scene 7 renderer (假戏真做, script rows 1-17).  Helpers copied from ep07/scene6; cards, live badge, comment wall and the paper 088 from ep08/ref/scripts/ui8.py.
# Held drawings + camera moves, hard cuts, mouth flaps on twos.  Nobody wears the glasses in this scene: no HUD, no status corner.   usage: render.py OUT_clean.mp4 [--preview t1,t2,...] [--bili]
import sys, os, math, subprocess, json
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from fx import *     # noqa
from lib3 import *   # noqa
sys.path.insert(0, E + 'ref/scripts')
import ui8
BILI = False                     # the milder version.  In this scene only the words of row 7 change (subs.py --bili, audio/bili/): no picture depends on it
BILI = BILI or '--bili' in sys.argv

def rd(p): return np.array(Image.open(p).convert('RGB')).astype(np.float32) / 255
def patch_on(img, k):
    if not os.path.exists(G + f'layers/{k}.png'): return img
    p = np.array(Image.open(G + f'layers/{k}.png')).astype(np.float32) / 255
    x, y = map(int, open(G + f'layers/{k}.txt').read().split())
    out = img.copy(); reg = out[y:y + p.shape[0], x:x + p.shape[1]]; a = p[..., 3:4]
    out[y:y + p.shape[0], x:x + p.shape[1]] = reg * (1 - a) + p[..., :3] * a
    return out
def lids(key, t, *ids, sfx='_o'):
    for lid in ids:
        if flap(lid, t) and key + sfx in IM: return IM[key + sfx]
    return IM[key]
def U(name, t, a=None, b=None):
    """progress through a shot (or through a..b inside it).  Linear: an eased move stands still at both ends, and nothing in the chase may stand still."""
    a = shot_start(name) if a is None else a; b = shot_end(name) if b is None else b; return clamp01((t - a) / max(0.05, b - a))
def mv(src, a, b, u, sh=(0, 0)): return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), sh=sh)
def card_in(img, card, t, t0, xy, a=1.0):
    if t < t0: return img
    k = back_out(clamp01((t - t0) / 0.22))
    return comp(img, card, min(1, k * 1.5) * a, scale=0.9 + 0.1 * k, cx=xy[0], cy=xy[1])
def jolt(t, t0, amp, dur=0.35, seed=1): return shake(t, t0, amp, dur, seed)
def plus(*s): return (sum(x[0] for x in s), sum(x[1] for x in s))
def hand(t, a=9.0): return (a * (math.sin(t * 5.1) + 0.6 * math.sin(t * 11.3 + 1)), a * (0.8 * math.sin(t * 6.7 + 2) + 0.5 * math.sin(t * 13.9)))
def ease_in(u): u = clamp01(u); return 0.35 * u + 0.65 * u * u
def fl(img, t, a, seed, cx=960, cy=460, inner=(0.92, 0.86), col=(1, 1, 1)):
    m_, c_ = focus_lines(t, alpha=a, seed=seed, inner=inner, cx=cx, cy=cy, col=col); return over(img, c_, m_)
def burst(img, x, y, t, t0, s=260, seed=1, d=0.3, col=(1.0, 0.96, 0.82)):
    """the contact mark: a jagged star at the measured contact point, gone in a third of a second."""
    u = (t - t0) / d
    if not 0 <= u <= 1: return img
    r = np.random.default_rng(seed * 31 + fr(twos(t))); n = 11; pts = []; k = s * (0.75 + 0.5 * u)
    for i in range(2 * n):
        a = math.pi * i / n + r.uniform(-.1, .1); rr = k * (r.uniform(0.75, 1.25) if i % 2 == 0 else 0.34); pts.append([x + math.cos(a) * rr, y + math.sin(a) * rr * 0.86])
    m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [np.array(pts, np.int32)], 1.0, cv2.LINE_AA)
    h_ = np.zeros((H, W), np.float32); cv2.fillPoly(h_, [np.array([[x + (p[0] - x) * (0.5 + 0.5 * u), y + (p[1] - y) * (0.5 + 0.5 * u)] for p in pts], np.int32)], 1.0, cv2.LINE_AA)
    ring = np.clip(m - h_, 0, 1); return over(img, np.array(col, np.float32), ring * (1 - u) ** 0.5)
def spray(img, x, y, t, t0, ang, n=46, seed=2, d=0.6, sp=1500, col=(0.93, 0.97, 1.0)):
    """sweat knocked off by a hit, thrown along ang (degrees)."""
    u = t - t0
    if not 0 <= u <= d: return img
    r = np.random.default_rng(seed); m = np.zeros((H, W), np.float32)
    for _ in range(n):
        a = math.radians(ang + r.normal(0, 24)); v = r.uniform(0.25, 1.0) * sp; k = (1 - math.exp(-u * 4)) / 4; px, py = x + math.cos(a) * v * k * 1.6, y + math.sin(a) * v * k * 1.6 + 900 * u * u
        L_ = v * math.exp(-u * 4) * 0.03; cv2.line(m, (int(px), int(py)), (int(px - math.cos(a) * L_), int(py - math.sin(a) * L_)), 1.0, int(r.integers(2, 6)), cv2.LINE_AA)
    return over(img, np.array(col, np.float32), m * (1 - u / d) ** 0.6)

KEYS = ['hit1', 'hit2', 'hit3', 'sheet_air', 'sheet_arm', 'hand_limp', 'phone', 'dama', 'stone_look', 'stone_horror', 'shou', 'doorway', 'si_knee', 'crawl', 'bai_eye', 'scream', 'lei_up', 'lei_out', 'bai_two', 'logan_get',
        'si_hit', 'bai_hit', 'si_sit', 'bai_quiet', 'bai_hands', 'pull']
IM = {}
for k in KEYS:
    p = next((G + n + '.png' for n in (f'layers/key_{k}', k) if os.path.exists(G + n + '.png')), None)
    if p is None: print('MISSING', k); IM[k] = np.full((1024, 1536, 3), .35, np.float32); continue
    IM[k] = rd(p)
for k in [f[:-9] for f in os.listdir(G + 'layers') if f.endswith('_open.png')]: IM[k + '_o'] = patch_on(IM[k], k + '_open')
CARD_CHA = ui8.card_layer(**ui8.CARDS['7.12'], x=70, y=70); CARD_FU = ui8.card_layer(**ui8.CARDS['7.17'], x=60, y=632)
CFG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cams.py'); exec(open(CFG).read())          # cameras and measured points, one place
def ff(t, t0): return int(round((t - t0) * FPS))
def slow(t, a=1.0): return (a * 2.6 * math.sin(t * 1.9), a * 2.0 * math.sin(t * 1.5 + 1))
def cam(k, name, t, sh=(0, 0), key=None, ease=lambda u: u, rot=0.0):
    a, b = CAM[name]; u = ease(U(name, t)); return view(IM[key or k], lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), rot=rot, sh=sh)
def say(k, t, lid): return k + '_o' if flap(lid, t) and k + '_o' in IM else k
def shards(img, t, t0, x, y, n=70, seed=5, d=1.25, sp=1500, s=1.0, grav=500):
    """balsa splinters thrown out from a point: opaque pale slivers with a dark edge, tumbling, on twos."""
    q = twos(t) - t0
    if not 0 <= q <= d: return img
    r = np.random.default_rng(seed); im = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)); dr = ImageDraw.Draw(im)
    for _ in range(n):
        a = r.uniform(0, 2 * math.pi); v = r.uniform(.35, 1.0) * sp; k = (1 - math.exp(-q * 2.4)) / 2.4; px, py = x + math.cos(a) * v * k * 1.9, y + math.sin(a) * v * k * 1.5 + grav * q * q
        ln, wd = r.uniform(18, 95) * s, r.uniform(5, 15) * s; th = r.uniform(0, 6.3) + r.uniform(-7, 7) * q; c, sn = math.cos(th), math.sin(th); tip = r.uniform(.25, .5) * ln; br = r.uniform(.78, 1.04); col = tuple(int(z * br) for z in (222, 186, 132))
        p = [(px + a_ * c - b_ * sn, py + a_ * sn + b_ * c) for a_, b_ in ((-ln / 2, -wd / 2), (ln / 2 - tip, -wd / 2), (ln / 2, 0), (ln / 2 - tip, wd / 2), (-ln / 2 + tip * .4, wd / 2))]
        dr.polygon(p, fill=col); dr.line(p + [p[0]], fill=(74, 48, 26), width=2)
    return np.array(im).astype(np.float32) / 255

# ------------------------------------------------------------------ rows 1 to 3: the fall, three times
def impact(k, name, t, t0, amp, seed, inner, key=None):
    """frame 0 = the drawing at contact, then white, then black and white, then the drawing thrown back; the last frames are clean, so whoever pauses sees everything."""
    f = ff(t, t0); u = U(name, t); w_ = 1 - ease_out((t - t0) / .26); a, b = CAM[name]
    img, M = view(IM[k], lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) + .07 * w_, rot=1.8 * w_ * (1 if seed % 2 else -1), sh=plus(jolt(t, t0, amp, .45, seed), hand(t, 5))); x, y = pt(M, *PT[name])
    if f == 1: return np.ones((H, W, 3), np.float32), M
    if f == 2: return invert_impact(img), M
    last = shot_end(name) - t
    if last > 3.5 / FPS: img = fl(img, t, .62 * (1 - u) + .10, seed, x, y, inner); img = burst(img, x, y, t, t0 + 3 / FPS, 200, seed, .17) if name == 'hit1' else img
    return img, M
def S_hit1(t, t0):
    """he goes off to the viewer's right; the last three frames whip after him."""
    img, M = impact('hit1', 'hit1', t, t0, 52, 3, (.55, .55)); n = int(round((shot_end('hit1') - t) * FPS))      # 3, 2, 1 = the last frames
    if n > 3: return img
    k = {3: 90, 2: 260, 1: 420}[n]; img = cv2.warpAffine(img, np.float32([[1, 0, -{3: 60, 2: 260, 1: 620}[n]], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REFLECT); return cv2.blur(img, (k, 1), borderType=cv2.BORDER_REFLECT)
def S_hit2(t, t0):
    """the camera is now BEHIND 石脸: black-and-white frame, white frame, then close on his back and fist, and a fast pull back that finds the old man in the air."""
    f = ff(t, t0); a, b = CAM['hit2']; u = ease_out((t - t0 - 2 / FPS) / .34) if f >= 2 else 0.0; u = .96 * u + .04 * U('hit2', t); w_ = 1 - ease_out((t - t0) / .30)
    img, M = view(IM['hit2'], lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), rot=-1.4 * w_, sh=plus(jolt(t, t0, 46, .34, 4), hand(t, 3)))
    if f == 0: return invert_impact(img)
    if f == 1: return np.ones((H, W, 3), np.float32)
    return fl(img, t, .55 * (1 - U('hit2', t)) + .05, 4, *pt(M, *PT['hit2']), (.6, .62)) if shot_end('hit2') - t > 3.5 / FPS else img
def S_hit3(t, t0):
    img, M = impact('hit3', 'hit3', t, t0, 78, 5, (.75, .75)); f = ff(t, t0)
    if f in (1, 2): return img
    x, y = pt(M, *PT['hit3']); img = shards(img, t, t0 + 2 / FPS, x, y, 90, 5, 1.35, 1700, 1.15, 0); return shards(img, t, t0 + 5 / FPS, x, y, 40, 9, 1.2, 1000, 1.7, 0)
# ------------------------------------------------------------------ rows 4 to 9: silence.  Only the camera, the sheet and the paper move
def S_air(t, t0): return cam('sheet_air', 'air', t, sh=(26 * math.sin((t - t0) * 2.3), 0), rot=2.2 * math.sin((t - t0) * 2.0))[0]
def S_cover(t, t0): return cam('sheet_arm', 'cover', t, slow(t))[0]
def S_limp(t, t0): d_ = t - t0; return cam('hand_limp', 'limp', t, plus(slow(t), (0, 7 * math.exp(-d_ * 9) * math.cos(d_ * 34))))[0]
def _live(on):
    """what the stream shows: the covered man, the live badge, the empty comment box with its cursor.  Nobody is typing."""
    v = view(rd(G + 'layers/sheet_noarm.png'), 830, 560, 1.12)[0]; v = comp(v, ui8.live_layer('520万', at=(1330, 128)))
    def dr(im, d): d.rounded_rectangle([60, 858, 1180, 950], 48, fill=(16, 18, 24, 215), outline=(150, 152, 160, 255), width=3); (d.rectangle([112, 878, 118, 930], fill=(245, 245, 245, 255)) if on else None)
    return comp(v, rgba_layer(dr))
LIVE_ON, LIVE_OFF = _live(True), _live(False)
def phone_on(pic):
    s = IM['phone']; h, w = s.shape[:2]; q = np.float32(QUAD_PHONE); ch = W * math.dist(q[1], q[2]) / math.dist(q[0], q[1]); o = (H - ch) / 2; M = cv2.getPerspectiveTransform(np.float32([[0, o], [W, o], [W, H - o], [0, H - o]]), q); k = W / math.dist(q[0], q[1])
    p = cv2.warpPerspective(cv2.GaussianBlur(pic, (0, 0), max(.01, k * .33)), M, (w, h)); m = np.zeros((h, w), np.float32); r_ = RPHONE; x0, y0 = q.min(0); x1, y1 = q.max(0)
    im = Image.new('L', (w * 4, h * 4), 0); ImageDraw.Draw(im).rounded_rectangle([x0 * 4, y0 * 4, x1 * 4, y1 * 4], r_ * 4, fill=255); m = np.array(im.resize((w, h), Image.LANCZOS)).astype(np.float32)[..., None] / 255; return s * (1 - m) + p * m
PH_ON, PH_OFF = phone_on(LIVE_ON), phone_on(LIVE_OFF); PH_BLACK = phone_on(np.full((H, W, 3), (.018, .02, .028), np.float32))
def S_live(t, t0): u = U('live', t); a, b = CAM['live']; return mv(PH_ON if (t - t0) % 1.0 < .5 else PH_OFF, a, b, u, sh=slow(t))[0]
def S_dama(t, t0): return cam('dama', 'dama', t, plus(jolt(t, t0, 26, .5, 11), hand(t, 5)))[0]                                                          # 5
def S_look(t, t0): return cam('stone_look', 'look', t, slow(t))[0]                                                                                        # 6: no expression yet
def S_horror(t, t0): return cam('stone_horror', 'horror', t, (5 * math.sin(t * 47) * math.exp(-(t - t0) * .5), 0))[0]                                     #    and now the only one he has
def S_shou(t, t0):                                                                                                                                        # 7: the cap first (the captions cover it later), then up to his face
    a, b = CAM['shou']; u = U('shou', t); q = ease_io((t - t0 - .30) / .62); return view(IM[say('shou', t, '07')], lerp(a[0], b[0], u), lerp(672, lerp(a[1], b[1], u), q), lerp(a[2], b[2], u), sh=slow(t))[0]
def S_horror2(t, t0): return cam('stone_horror', 'horror2', t, (3.5 * math.sin(t * 47), 0))[0]
IM['doorway'] = ui8.on_paper(IM['doorway'], ui8.poster_paper(), POSTER_Q)      # the film poster hangs left of the doorway
PAPER = ui8.number_paper(); PAPER_A = np.ones(PAPER.shape[:2], np.float32)
def paper(img, x, y, s, rot, tilt):
    """088: a rigid card swinging down, foreshortened by its tilt; a soft shadow on the wall behind it is left out because the doorway is dark."""
    h, w = PAPER.shape[:2]; c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot)); pts = []
    for a, b in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)):
        z = 1 + .22 * math.sin(tilt) * (b / h) * 2; a_, b_ = a * s / z, b * s * abs(math.cos(tilt)) / z; pts.append((x + a_ * c - b_ * sn, y + a_ * sn + b_ * c))
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(pts)); k = 1 / s
    q = cv2.warpPerspective(cv2.GaussianBlur(PAPER, (0, 0), max(.01, k * .3)), M, (W, H)); al = cv2.warpPerspective(PAPER_A, M, (W, H)); al = cv2.GaussianBlur((al > .5).astype(np.float32), (0, 0), .9)[..., None]
    return img * (1 - al) + q * np.array([.93, .84, .68], np.float32) * (.80 + .20 * math.cos(tilt)) * al
def S_door(t, t0):                                                                                                                                        # 8
    img, M = cam('doorway', 'door', t, slow(t)); q = twos(t) - t0; T = shot_end('door') - t0; u = q / T
    x, y = pt(M, PAPER_X + PAPER_SW * math.sin(q * 3.1 + .4), lerp(PAPER_Y[0], PAPER_Y[1], u) - 14 * abs(math.sin(q * 3.1 + .4))); return paper(img, x, y, .40, 15 * math.cos(q * 3.1 + .4), .55 * math.sin(q * 3.1 + 1.2) - .25)
def S_off(t, t0):                                                                                                                                         # 9: she turns the stream off
    u = U('off', t); a, b = CAM['off']; return mv(PH_BLACK if t >= BLACK else (PH_ON if (t - t0) % 1.0 < .5 else PH_OFF), a, b, u, sh=plus(slow(t), jolt(t, BLACK, 7, .18, 13)))[0]
def S_knee(t, t0): return cam('si_knee', 'knee', t, plus(slow(t, 1.4), jolt(t, L['09'] + wi('09', 1), 10, .3, 14)), key=say('si_knee', t, '09'))[0]
def S_crawl(t, t0): q = t - t0; return cam('crawl', 'crawl', t, (9 * math.sin(q * 4.2), 11 * abs(math.sin(q * 4.2))))[0]
# ------------------------------------------------------------------ rows 10 to 17
def S_eye(t, t0): return cam('bai_eye', 'eye', t, slow(t, .7), ease=ease_io)[0]                                                                             # 10: his mouth is under the sheet
def S_scream(t, t0): return fl(cam('scream', 'scream', t, plus(jolt(t, t0, 56, .7, 15), hand(t, 14)), ease=ease_out)[0], t, .55 * (1 - U('scream', t)) + .12, 16, 960, 540, (.86, .84))      # 11
def S_leiup(t, t0): u = clamp01((t - t0) / .22); return fl(cam('lei_up', 'leiup', t, plus((0, 150 * (1 - back_out(u))), hand(t, 7)))[0], t, .4, 17, 960, 480, (.8, .8))
def S_leiout(t, t0): return cam('lei_out', 'leiout', t, plus(jolt(t, t0, 58, .4, 18), slow(t)))[0]
def S_two(t, t0): return card_in(cam('bai_two', 'two', t, slow(t), key=say('bai_two', t, '12'))[0], CARD_CHA, t, CARD12, (1480, 160))                       # 12
def S_get(t, t0):                                                                                                                                         # 13
    img = cam('logan_get', 'get', t, slow(t), key=say('logan_get', t, '13'))[0]; return comp(img, CARD_CHA) if t < CARD12_END else img
def wet(img, x, y, t, t0, ang, n=40, seed=2, sp=1300): return spray(img, x, y, t, t0, ang, n, seed, .55, sp)
def S_swing(t, t0): return cam('si_hit', 'swing', t, plus(jolt(t, t0, 24, .35, 19), hand(t, 8)), key=say('si_hit', t, '14'))[0]                            # 14
def S_whap(t, t0):
    a, b = CAM['whap']; u = U('whap', t); w_ = max((1 - ease_out((t - h_) / .22)) if t >= h_ else 0 for h_ in WH); img, M = view(IM['bai_hit'], lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) + .09 * w_, rot=1.6 * w_, sh=plus(jolt(t, WH[0], 40, .35, 20), plus(jolt(t, WH[1], 40, .35, 21), hand(t, 5))))
    x, y = pt(M, *PT['whap'])
    for i, h_ in enumerate(WH): img = wet(img, x, y, t, h_, -60 + 40 * i, 46, 22 + i)
    return img
def S_sit(t, t0): return cam('si_sit', 'sit', t, slow(t), key=say('si_sit', t, '15'))[0]                                                                    # 15
WALL = ui8.farewell_screen()
BAND = np.clip((842 - np.arange(H)) / 90, 0, 1).astype(np.float32)[:, None, None]; BAND = .05 + .95 * BAND      # the wall fades out above the caption: comments and caption never share a line
def S_comm(t, t0): u = U('comm', t); a, b = CAM['comm']; return mv(WALL, a, b, u, sh=slow(t, .6))[0] * BAND
def S_quiet(t, t0): return cam('bai_quiet', 'quiet', t, slow(t, .8), key=say('bai_quiet', t, '16'))[0]                                                      # 16
def S_hands(t, t0): return card_in(cam('bai_hands', 'hands', t, slow(t), key=say('bai_hands', t, '17'))[0], CARD_FU, t, CARD17, (460, 160))                 # 17
def S_pull(t, t0): q = t - t0; return cam('pull', 'pull', t, plus(jolt(t, t0 + .04, 16, .3, 24), (2 * math.sin(q * 5), 7 * math.sin(q * 5.6))), ease=ease_out)[0]
FN = {k[2:]: v for k, v in list(globals().items()) if k.startswith('S_')}
NOFIN = ('comm',)
def frame(t):
    name, t0 = shot_at(t); img = np.clip(FN[name](t, t0), 0, 1); return img if name in NOFIN else finish(img)

if __name__ == '__main__':
    out = sys.argv[1]
    if '--preview' in sys.argv:
        for i, t in enumerate(float(x) for x in sys.argv[sys.argv.index('--preview') + 1].split(',')): Image.fromarray((np.clip(frame(t), 0, 1) * 255).astype(np.uint8)).save(f'{out}_{i:02d}_{t:.2f}.jpg', quality=88)
        sys.exit()
    nf = int(round(T_END * FPS))
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-tune', 'animation', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(nf):
        p.stdin.write((np.clip(frame(i / FPS), 0, 1) * 255 + 0.5).astype(np.uint8).tobytes())
        if i % 240 == 0: print('frame', i, '/', nf, shot_at(i / FPS)[0], flush=True)
    p.stdin.close(); p.wait(); print('wrote', out)
