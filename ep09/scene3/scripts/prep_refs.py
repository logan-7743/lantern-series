# Packed reference sheets for the image orders (one attached picture instead of three saves money): ref/ sheets cut and laid side by side -> gen/refs/*.png    Run from anywhere.
import os
import numpy as np, cv2
_R = os.environ.get('LANTERN_ROOT') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
REF = _R + '/ep09/ref/'; O = _R + '/ep09/scene3/gen/refs/'
def rd(n): return cv2.imread(REF + n + '.png')
BG = (180, 178, 176)
def fit(im, w, h):
    k = min(w / im.shape[1], h / im.shape[0]); r = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); c = np.full((h, w, 3), BG, np.uint8); y, x = (h - r.shape[0]) // 2, (w - r.shape[1]) // 2; c[y:y + r.shape[0], x:x + r.shape[1]] = r; return c
def sheet(name, parts):
    c = np.full((1024, 1536, 3), BG, np.uint8)
    for im, x, y, w, h in parts: c[y:y + h, x:x + w] = fit(im, w, h)
    cv2.imwrite(O + name + '.png', c)
os.makedirs(O, exist_ok=True)
lg, gl, tl, si, ly, bai, yard, shop = [rd(n) for n in ('logan_hoodie', 'lantern_glasses', 'tielan_apron', 'siyu_phone', 'luye', 'baishifu', 'set_yard_day', 'set_shop')]
LG = lg[:, 100:1536]; G1 = gl[575:960, 800:1480]; G2 = gl[185:290, 1030:1315]; SI = si[0:1024, 560:1260]; POST = cv2.imread(REF + 'casey.png')
Y = (yard, 960, 640, 576, 384)
sheet('L', [(LG, 0, 0, 960, 640), (G1, 960, 0, 576, 330), (G2, 960, 330, 576, 310), (yard[250:700, 400:1300], 0, 640, 960, 384), Y])
sheet('T', [(tl, 0, 0, 960, 640), (tl[80:640, 1000:1460], 960, 0, 576, 640), (yard[250:700, 400:1300], 0, 640, 960, 384), Y])
sheet('S', [(SI, 0, 0, 700, 1024), (yard[250:700, 400:1300], 700, 0, 836, 512), (yard, 700, 512, 836, 512)])
sheet('Y', [(ly, 0, 0, 960, 640), (yard[250:1000, 900:1536], 960, 0, 576, 640), (ly[0:560, 960:1440], 0, 640, 480, 384), (yard, 480, 640, 1056, 384)])
sheet('LB', [(LG, 0, 0, 840, 560), (bai, 0, 560, 696, 464), (bai[20:640, 1040:1440], 696, 560, 300, 464), (G1, 840, 0, 400, 280), (G2, 840, 280, 400, 280), (yard, 996, 560, 540, 464)])
sheet('LT', [(LG, 0, 0, 800, 540), (tl, 0, 540, 720, 484), (G1, 800, 0, 400, 270), (G2, 800, 270, 400, 270), (yard, 720, 540, 816, 484)])
