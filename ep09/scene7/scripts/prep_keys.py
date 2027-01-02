# Drawings as the renderer uses them: gen/<k>.png (or a shared one) -> gen/layers/key_<k>.png.   usage: prep_keys.py [key ...]
# inside, trip = the owner's choices of January 1, 2027 (inside_overhand A, knee_tap A).  K1 to K4 = scene 2's shared punches, graded cold.  The poster hangs on the yard wall since scene 3 row 15.
import os, sys
_R = os.environ.get('LANTERN_ROOT') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, _R + '/ep09/ref/scripts')
import ui9
G = _R + '/ep09/scene7/gen/'; SH = _R + '/ep09/scene2/gen/shared/'; C = _R + '/ep09/cand/'
SRC = {'K1': SH + 'K1_jab.png', 'K2': SH + 'K2_upper.png', 'K3': SH + 'K3_dip.png', 'K4': SH + 'K4_overhand.png', 'inside': C + 'inside_overhand_A.png', 'trip': C + 'knee_tap_A.png'}
def night(im):
    """scene 2's neutral grey plaster, near midnight: cold, darker at the edges, one warm bulb above her."""
    h, w = im.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); d = np.hypot((xx - 740) / 760, (yy - 300) / 640); k = np.clip(1.10 - .62 * d ** 1.3, .28, 1.1)[..., None]
    warm = np.exp(-(((xx - 740) / 360) ** 2 + ((yy - 60) / 420) ** 2))[..., None]; return np.clip(im * k * (np.float32([.74, .80, 1.02]) * (1 - warm) + np.float32([1.08, .94, .78]) * warm), 0, 1)
def poster(quad, a=1.0): return lambda im: ui9.on_paper(im, ui9.poster_paper() * a, quad)
def iris(pts, col, k=.5):
    """his iris came out near-black: a grey-blue wash inside its measured outline; the highlight and the lash line stay."""
    def f(im): m = np.zeros(im.shape[:2], np.float32); cv2.fillPoly(m, [np.int32(np.float32(pts) * 16)], 1.0, cv2.LINE_AA, 4); m = (m * (im.mean(2) < .55))[..., None] * k; return im * (1 - m) + np.float32(col) * m
    return f
def widen(pad):
    """3:2 -> wider: wall, floor and mat are mirrored at the sides (no body part is near an edge), so that heads, feet and the poster fit a 16:9 frame."""
    return lambda im: cv2.copyMakeBorder(im[:, 3:-3], 0, 0, pad + 3, pad + 3, cv2.BORDER_REFLECT)
def headroom(px, rows=14):
    """more night sky on top, for a tone mark over a head."""
    def f(im): r = np.random.default_rng(2); top = np.repeat(cv2.GaussianBlur(im[:rows].mean(0, keepdims=True), (0, 0), 25, borderType=cv2.BORDER_REPLICATE), px, 0) * np.linspace(.86, 1, px)[:, None, None]; top = top + r.normal(0, .004, (px, im.shape[1], 1)); return np.concatenate([top, im], 0).astype(np.float32)
    return f
PRE = {'dip': (iris([(918.5, 329), (923.5, 329), (927.5, 346), (925.5, 346)], (.36, .50, .66)), headroom(130)), 'land': widen(64), 'K1': night, 'K2': night, 'K3': night, 'K4': night, 'inside': (poster(((866, 84), (974, 84), (974, 245), (866, 245))), widen(64)), 'trip': poster(((838, 108), (940, 108), (940, 260), (838, 260))), 'faceoff': poster(((676, 292), (866, 292), (866, 575), (676, 575)))}
if __name__ == '__main__':
    for k in sys.argv[1:] or PRE:
        p = SRC.get(k, G + k + '.png')
        if not os.path.exists(p): print('no', k); continue
        im = np.array(Image.open(p).convert('RGB')).astype(np.float32) / 255
        for f in (PRE[k] if isinstance(PRE[k], tuple) else (PRE[k],)): im = f(im)
        Image.fromarray((im.clip(0, 1) * 255 + .5).astype(np.uint8)).save(G + f'layers/key_{k}.png'); print(k)
