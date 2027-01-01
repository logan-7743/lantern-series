# Ep08 scene 5 renderer (上来, script rows 1-14).  Pipeline copied from ep06/scene7/scripts/render.py.
# Held key drawings + camera moves, mouth flaps on twos from aligned masked-edit patches, code-drawn bedsheet screen, poster, contract, cards, comments and status corner (ref/scripts/ui8.py).
# Rules from ep01/qc-lessons.md: no warps of drawings, gestures are separate keys joined by hard cuts, overlays are opaque, small punctuation drawn as
# shapes, on-screen text drawn in code.   usage: render.py OUT_clean.mp4 [--preview t1,t2,...]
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
import ui8
BILI = False      # Bilibili cut: the only changed row here is 5.1, the poster (来打鹰哥)
KEYS = ['poster', 'queue', 'si_fam', 'stairs', 'rider', 'rider_ph', 'screen', 'punch', 'crowd_oh', 'dama_roll', 'dama_two', 'lg_face', 'lg_cheek', 'duck', 'slap', 'si_tripod', 'lei_door', 'lei_fists', 'lei_back', 'lei_floor', 'env_up', 'si_hundred', 'si_env', 'si_sign', 'ins_paper', 'quiet', 'hand', 'stone']
IM = {k: rd(G + k + '.png') for k in KEYS}
from prep_crops import CROPS
for pk in CROPS:                                                              # open mouths
    if pk.endswith('_open'): IM[CROPS[pk][0] + '_o'] = patch_on(IM[CROPS[pk][0]], pk)
for k in KEYS: IM.setdefault(k + '_o', IM[k])
IM['stairs_w'] = np.concatenate([IM['stairs'], IM['stairs'][:, ::-1][:, 1:241]], 1)          # 240 px more bare wall on the right (its own mirror image, falling into shadow) so that the card fits beside the faces
IM['stairs_w'] *= (1 - 0.62 * np.clip((np.arange(IM['stairs_w'].shape[1]) - 1430) / 230, 0, 1) ** 1.2)[None, :, None].astype(np.float32)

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

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "shots.py")).read())
FN = {n: globals()['S_' + n] for n, _ in SHOTS}

def frame(t):
    name, t0 = shot_at(t)
    img = FN[name](t, t0)
    return finish(img)                                                 # starts on a cut and ends on a hard cut: no fades

if __name__ == '__main__':
    out = sys.argv[1]
    if '--bili' in sys.argv: BILI = True; _SRC.clear()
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
