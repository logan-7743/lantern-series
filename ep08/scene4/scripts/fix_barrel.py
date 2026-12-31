# Paint the small ribbed matte-gold barrel on the glasses' temple arm at HIS RIGHT ear (viewer's left) where the drawing left it out.
# usage: fix_barrel.py key x0 y0 x1 y1 half_height     line from the ear end to the hinge, source px.  The untouched drawing is kept as gen/raw/<key>.png.
import os, sys, shutil, numpy as np, cv2
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gen', '')
k = sys.argv[1]; x0, y0, x1, y1, h = map(float, sys.argv[2:7]); raw = G + f'raw/{k}.png'
if not os.path.exists(raw): shutil.copy(G + k + '.png', raw)
im = cv2.imread(raw); Z = 8; X, Y = int(min(x0, x1)) - 12, int(min(y0, y1)) - 12; w_, h_ = int(abs(x1 - x0)) + 24, int(abs(y1 - y0)) + 24
s = cv2.resize(im[Y:Y + h_, X:X + w_], None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC); a = np.array([x0 - X, y0 - Y]) * Z; b = np.array([x1 - X, y1 - Y]) * Z; u = (b - a) / np.linalg.norm(b - a); n = np.array([-u[1], u[0]])
def q(t0, t1, r): return np.int32([a + (b - a) * t0 - n * r, a + (b - a) * t1 - n * r, a + (b - a) * t1 + n * r, a + (b - a) * t0 + n * r])
cv2.fillPoly(s, [q(-.06, 1.06, (h + .9) * Z)], (34, 32, 36), cv2.LINE_AA); cv2.fillPoly(s, [q(0, 1, h * Z)], (62, 128, 176), cv2.LINE_AA)
cv2.fillPoly(s, [np.int32([*q(0, 1, h * Z)[:2], *q(0, 1, h * Z * .25)[1::-1]])], (110, 186, 226), cv2.LINE_AA)
for t in np.linspace(.16, .84, 5): c = a + (b - a) * t; cv2.line(s, tuple(np.int32(c - n * h * Z)), tuple(np.int32(c + n * h * Z)), (40, 82, 118), 5, cv2.LINE_AA)
im[Y:Y + h_, X:X + w_] = cv2.resize(s, (w_, h_), interpolation=cv2.INTER_AREA); cv2.imwrite(G + k + '.png', im); print(k, 'barrel')
if k == 'lg_glasses':                       # the model put a second gold hinge at his LEFT ear: painted over with the frame's own dark grey
    im = cv2.imread(G + k + '.png'); m = np.zeros(im.shape[:2], np.float32); cv2.fillPoly(m, [np.int32([(949, 323), (959, 324), (959, 333), (949, 335)])], 1); m = cv2.GaussianBlur(m, (0, 0), .7)[..., None]; cv2.imwrite(G + k + '.png', (im * (1 - m) + np.float32([54, 50, 52]) * m).astype(np.uint8))
