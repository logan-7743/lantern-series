# Small corrections on finished drawings, in code: gold painted on the WRONG temple arm of Logan's glasses -> frame grey; the soybean redrawn where the model made it look like sweat or a spot.   usage: fix_props.py key [...]
# The untouched drawing is kept in gen/raw/<key>.png and always read from there.
import os, sys, shutil
import numpy as np, cv2
_R = os.environ.get('LANTERN_ROOT') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
G = _R + '/ep09/scene3/gen/'
GOLD = {'lg_fourteen': [((836.6, 195.2), (840.2, 196.6), (840.2, 200.6), (836.8, 200))], 'tl_up': [((1017.6, 231.2), (1027.5, 231), (1028, 242.6), (1018.2, 242.8))], 'lg_nose': [((923, 342.6), (942, 338.3), (943.2, 349.6), (926, 355.2))], 'bai_hair': [((576.5, 249.4), (591, 249.0), (591, 255.2), (576.5, 256.0))], 'lg_solemn': [((1006.5, 397.2), (1022, 390.3), (1023, 399.2), (1008.5, 405.8)), ((1056, 377.4), (1066, 372.2), (1067, 377.8), (1058, 382.8))]}      # the stretch of temple arm that carries the gold, source px
SPOT = {'lg_fourteen': [(811, 276, 4), (812, 284, 8)], 'bai_round': [(712, 308, 5), (705, 332, 6)], 'lg_woman': [(894, 497, 17)]}                                # cx cy r: heal
BEAN = {'lg_fourteen': (811, 283, 4.8), 'bai_round': (707, 318, 5.2), 'lg_woman': (894, 497, 9.0)}
def bean(im, x, y, r):
    S = 8; p = int(r * 2.2); x0, y0 = int(x) - p, int(y) - p; n = 2 * p; t = cv2.resize(im[y0:y0 + n, x0:x0 + n], (n * S, n * S), interpolation=cv2.INTER_LINEAR); c = (int((x - x0) * S), int((y - y0) * S)); q = lambda a, b: (int(a * r * S), int(b * r * S))
    cv2.ellipse(t, (c[0] + int(.18 * r * S), c[1] + int(.25 * r * S)), q(1.08, .96), 12, 0, 360, (96, 128, 178), -1, cv2.LINE_AA); cv2.ellipse(t, c, q(1.08, .94), 12, 0, 360, (38, 70, 112), -1, cv2.LINE_AA); cv2.ellipse(t, c, q(.94, .80), 12, 0, 360, (132, 206, 236), -1, cv2.LINE_AA)
    cv2.ellipse(t, (c[0] + int(.18 * r * S), c[1] + int(.16 * r * S)), q(.72, .56), 12, 0, 360, (112, 188, 224), -1, cv2.LINE_AA); cv2.ellipse(t, (c[0] - int(.34 * r * S), c[1] - int(.28 * r * S)), q(.26, .18), 12, 0, 360, (222, 244, 252), -1, cv2.LINE_AA); cv2.ellipse(t, (c[0] + int(.30 * r * S), c[1] + int(.10 * r * S)), q(.09, .26), 12, 0, 360, (52, 92, 138), -1, cv2.LINE_AA)
    im[y0:y0 + n, x0:x0 + n] = cv2.resize(t, (n, n), interpolation=cv2.INTER_AREA)
for k in sys.argv[1:]:
    if not os.path.exists(G + f'raw/{k}.png'): shutil.copy(G + k + '.png', G + f'raw/{k}.png')
    im = cv2.imread(G + f'raw/{k}.png')
    for q in GOLD.get(k, ()):
        S = 8; q = np.float32(q); x0, y0 = np.floor(q.min(0)).astype(int) - 4; x1, y1 = np.ceil(q.max(0)).astype(int) + 4; t = cv2.resize(im[y0:y1, x0:x1], None, fx=S, fy=S, interpolation=cv2.INTER_LINEAR); p = ((q - [x0, y0]) * S).astype(np.int32)
        cv2.fillPoly(t, [p], (62, 52, 45), cv2.LINE_AA); [cv2.line(t, tuple(map(int, p[i])), tuple(map(int, p[j])), (34, 28, 26), 7, cv2.LINE_AA) for i, j in ((0, 1), (3, 2))]; im[y0:y1, x0:x1] = cv2.resize(t, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    if k in SPOT:
        mk = np.zeros(im.shape[:2], np.uint8); [cv2.circle(mk, (x, y), r, 255, -1) for x, y, r in SPOT[k]]; im = cv2.inpaint(im, mk, 5, cv2.INPAINT_TELEA)
    if k in BEAN: bean(im, *BEAN[k])
    cv2.imwrite(G + k + '.png', im)
