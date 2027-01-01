# The model's open mouths wiped out Boss Lei's moustache, so it would blink on and off with the flaps.  Here only the mouth itself (lips and opening) is cut from the edit and set on the original face; moustache and goatee stay the drawing's own.
# Coordinates: 5x enlargement of the 160 x 120 px window round the patch centre (as in the check picture qc/beard.jpg).   Run after prep_patches.py.   usage: prep_beard.py
import cv2, numpy as np
from prep_crops import CROPS, A, SCR
SPEC = {  # outline of the open mouth, (sx, sy, from point, to point) = how it is scaled and moved, stubs of the old closed line to paint over
 'lei_door_open': ([(268, 300), (280, 258), (318, 236), (400, 226), (482, 232), (525, 248), (549, 290), (532, 335), (502, 374), (440, 401), (400, 406), (345, 401), (298, 367), (274, 330)], (1.0, .98, (400, 226), (400, 234)), [(256, 282), (268, 276), (532, 262), (544, 268)]),
 'lei_fists_open': ([(250, 803), (275, 788), (330, 794), (400, 783), (470, 793), (522, 828), (550, 890), (547, 940), (522, 1012), (472, 1052), (400, 1070), (350, 1062), (322, 1020), (298, 950), (272, 880), (253, 832)], (.95, .78, (400, 783), (402, 842)), [(268, 882), (280, 874), (480, 843), (490, 845), (498, 847), (506, 849), (514, 852), (522, 856)]),
}
prev = []
for k, (poly, (sx, sy, a, b), stubs) in SPEC.items():
    yo = 600 if k == 'lei_fists_open' else 0; src = CROPS[k][0]; im = cv2.imread(A + src + '.png'); p = cv2.imread(A + f'layers/{k}.png', -1).astype(np.float32); x, y = map(int, open(A + f'layers/{k}.txt').read().split())
    e = CROPS[k][2]; x0, y0, s = CROPS[k][1]; var = cv2.imread(A + f'crops/{k}.png').astype(np.float32); bs = cv2.imread(A + f'crops/{k}_base.png').astype(np.float32); f = 1024 / s; cx, cy = x + p.shape[1] // 2, y + p.shape[0] // 2
    ring = np.zeros(var.shape[:2], np.uint8); c = (int((e[0] - x0) * f), int((e[1] - y0) * f)); cv2.ellipse(ring, c, (int(e[2] * f * 1.7), int(e[3] * f * 1.7)), e[4], 0, 360, 1, -1); cv2.ellipse(ring, c, (int(e[2] * f * 1.25), int(e[3] * f * 1.25)), e[4], 0, 360, 0, -1); var = np.clip(var * (bs[ring > 0].mean(0) / var[ring > 0].mean(0)), 0, 255)
    Z = 6; W, H = 160 * Z, 120 * Z                                                      # work at 6x on the window
    win = lambda img, ox, oy, g: cv2.warpAffine(img, np.float32([[Z / g, 0, -(cx - 80 - ox) * Z], [0, Z / g, -(cy - 60 - oy) * Z]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    base = win(im.astype(np.float32), 0, 0, 1); ed = win(var, x0, y0, f); q = Z / 5
    m0 = np.zeros((H, W), np.uint8)
    for sxp, syp in stubs: cv2.circle(m0, (int(sxp * q), int((syp - yo) * q)), 9, 255, -1)
    base = cv2.inpaint(np.clip(base, 0, 255).astype(np.uint8), m0, 7, cv2.INPAINT_TELEA).astype(np.float32)
    P = np.float32(poly) * q - (0, yo * q); A0 = np.float32(a) * q - (0, yo * q); B0 = np.float32(b) * q - (0, yo * q); M = np.float32([[sx, 0, B0[0] - sx * A0[0]], [0, sy, B0[1] - sy * A0[1]]])
    n = len(P); t = np.arange(n * 12) / 12; i = t.astype(int); u = (t - i)[:, None]; g = lambda d: P[(i + d) % n]; cur = .5 * (2 * g(0) + (g(1) - g(-1)) * u + (2 * g(-1) - 5 * g(0) + 4 * g(1) - g(2)) * u ** 2 + (3 * g(0) - g(-1) - 3 * g(1) + g(2)) * u ** 3)      # a smooth closed curve through the points
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(cur)], 255); ed2 = cv2.warpAffine(ed, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); m2 = cv2.GaussianBlur(cv2.warpAffine(m, M, (W, H)).astype(np.float32) / 255, (0, 0), 3.5)[..., None]
    out = np.clip(base * (1 - m2) + ed2 * m2, 0, 255); sm = cv2.resize(out, (160, 120), interpolation=cv2.INTER_AREA); alpha = np.zeros((120, 160), np.float32); alpha[4:-4, 4:-4] = 255
    d = np.abs(sm - im[cy - 60:cy + 60, cx - 80:cx + 80].astype(np.float32)).max(2); ch = cv2.dilate((cv2.resize(np.maximum(m2[..., 0], m0 / 255.), (160, 120), interpolation=cv2.INTER_AREA) > .02).astype(np.uint8), np.ones((3, 3), np.uint8)); alpha = cv2.GaussianBlur(ch.astype(np.float32), (0, 0), .6) * 255
    cv2.imwrite(A + f'layers/{k}.png', np.dstack([sm, alpha]).astype(np.uint8)); open(A + f'layers/{k}.txt', 'w').write(f'{cx - 80} {cy - 60}')
    al = alpha[..., None] / 255; b0 = im[cy - 60:cy + 60, cx - 80:cx + 80].astype(np.float32); prev.append(cv2.resize(np.hstack([b0, b0 * (1 - al) + sm * al]).astype(np.uint8), None, fx=5, fy=5, interpolation=cv2.INTER_CUBIC))
cv2.imwrite(SCR + 'beard.jpg', np.vstack(prev))
