# Row 19: the raised-eyebrow state as one clean drawing. brow_edit.py prep -> base, mask, job;  brow_edit.py cut N -> aligned, softly joined gen/brow_raised.png from try N
import sys, json, cv2, numpy as np
from times import G, S3
POLY = np.float32([(538, 428), (535, 330), (620, 190), (760, 70), (935, 80), (968, 190), (970, 345), (885, 386), (740, 386), (650, 405), (600, 432)])
C = G + 'crops/'; b = cv2.imread(G + 'brow.png'); h, w = b.shape[:2]; f = 1536 / w
base = cv2.resize(b, (1536, 1024), interpolation=cv2.INTER_CUBIC); poly = POLY * [f, 1024 / h]
pm = np.zeros((1024, 1536), np.uint8); cv2.fillPoly(pm, [np.int32(poly)], 255)
if sys.argv[1] == 'prep':
    cv2.imwrite(C + 'brow_r_base.png', base); a = np.dstack([base, 255 - pm]); cv2.imwrite(C + 'brow_r_mask.png', a)
    for n in (1, 2): json.dump([dict(out=C + f'brow_r{n}.png', prompt='@' + S3 + 'prompts/brow_raised.txt', size='1536x1024', quality='medium', refs=[C + 'brow_r_base.png'], mask=C + 'brow_r_mask.png', fidelity='high')], open(S3 + f'scripts/jobs_brow_r{n}.json', 'w'), indent=1)
else:
    v = cv2.imread(C + f'brow_r{sys.argv[2]}.png').astype(np.float32); d = cv2.distanceTransform(255 - pm, cv2.DIST_L2, 5)
    g = [cv2.GaussianBlur(cv2.cvtColor(np.uint8(x), cv2.COLOR_BGR2GRAY).astype(np.float32) / 255, (0, 0), 2) for x in (base, v)]
    W = np.eye(2, 3, dtype=np.float32); _, W = cv2.findTransformECC(g[0], g[1], W, cv2.MOTION_AFFINE, (3, 300, 1e-7), (d > 10).astype(np.uint8), 5)
    v = cv2.warpAffine(v, W, (1536, 1024), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    ring = (d > 2) & (d < 40); gain = np.median(base[ring], 0) / np.median(v[ring], 0); v = np.clip(v * gain, 0, 255)
    print('warp', W.round(4).tolist(), 'gain', gain.round(3), 'ring err', np.abs(v - base)[ring].mean().round(2), 'was', np.abs(base[ring] - v[ring]).max())
    m = np.clip((14 - d) / 12, 0, 1)[..., None]; o = base * (1 - m) + v * m
    cv2.imwrite(G + 'brow_raised.png', cv2.resize(np.uint8(o.clip(0, 255) + .5), (w, h), interpolation=cv2.INTER_AREA))
