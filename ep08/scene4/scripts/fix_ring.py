# ly_bun shows his RIGHT ear, and the silver hoop belongs in the LEFT one: taken out.  The untouched drawing is kept in gen/raw.
import os, shutil, numpy as np, cv2
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gen', ''); raw = G + 'raw/ly_bun.png'
if not os.path.exists(raw): shutil.copy(G + 'ly_bun.png', raw)
im = cv2.imread(raw); Z = 8; X, Y, N = 890, 278, 28; s = cv2.resize(im[Y:Y + N, X:X + N], None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC); P = lambda *q: np.int32([((x - X) * Z, (y - Y) * Z) for x, y in q])
skin, neck = [tuple(map(float, im[y - 1:y + 2, x - 1:x + 2].reshape(-1, 3).mean(0))) for x, y in ((906, 288), (906, 297))]
cv2.fillPoly(s, [P((899.2, 286), (904.6, 286), (904.6, 293), (899.2, 293))], skin); cv2.fillPoly(s, [P((899.2, 293), (904.6, 293), (904.6, 302), (899.2, 302))], neck)
cv2.polylines(s, [P((896.5, 291.6), (899, 293), (902, 293.6), (905, 293.2), (907.5, 292.4))], False, (38, 40, 58), 6, cv2.LINE_AA)
im[Y:Y + N, X:X + N] = cv2.resize(s, (N, N), interpolation=cv2.INTER_AREA); cv2.imwrite(G + 'ly_bun.png', im)
