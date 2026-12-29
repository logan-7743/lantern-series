# Align each masked-edit variant to its base crop (ECC affine fitted outside the edit ellipse), gain-match colour,
# cut a feathered ellipse patch and map it back to source-image space.  out: gen/layers/{k}.png + {k}.txt ("x y")
import os, cv2, numpy as np
from PIL import Image
from prep_crops import CROPS, TILES, A
TILE_OF = {k: (t, i) for t, ks in TILES.items() for i, k in enumerate(ks)}
def quad(path, i):
    """one 512-px panel of a 2x2 mouth sheet, brought up to 1024 so the rest of this script works in the usual crop space."""
    a = rd(path); ox, oy = 512 * (i % 2), 512 * (i // 2)
    return cv2.resize(a[oy:oy + 512, ox:ox + 512], (1024, 1024), interpolation=cv2.INTER_CUBIC)
OUT = A + 'layers/'; os.makedirs(OUT, exist_ok=True)
def rd(p): return np.array(Image.open(p).convert('RGB')).astype(np.float32) / 255
yy, xx = np.mgrid[0:1024, 0:1024].astype(np.float32)
prev = []
PSCALE = {}
SOLID = {}
DEF = (1.12, 1.25, 2)   # mouth patches: a little larger than the edit ellipse
import sys
ONLY = sys.argv[1:]
for k, _v in CROPS.items():
    src, (x0, y0, s), ell = _v[:3]
    cx, cy, rx, ry = ell[:4]; ang = np.radians(ell[4] if len(ell) > 4 else 0)
    if ONLY and k not in ONLY: continue
    tl, ti = TILE_OF[k]
    if not os.path.exists(A + f'crops/{tl}.png'): print('missing', k); continue
    base, var = quad(A + f'crops/{tl}_base.png', ti), quad(A + f'crops/{tl}.png', ti)
    f = 1024 / s
    sxp, syp, dyp = PSCALE.get(k, DEF if k.endswith('_open') else (1.04, 1.1, 0))
    ccx, ccy, crx, cry = (cx - x0) * f, (cy + dyp - y0) * f, rx * f * sxp, ry * f * syp
    u_ = (xx - ccx) * np.cos(ang) + (yy - ccy) * np.sin(ang); v_ = -(xx - ccx) * np.sin(ang) + (yy - ccy) * np.cos(ang)
    r = np.sqrt((u_ / crx) ** 2 + (v_ / cry) ** 2)
    POLY = _v[3] if len(_v) > 3 else None
    if POLY:   # band-shaped edit (Rex's curved grin): distances from the polygon replace the ellipse radius
        pm = np.zeros((1024, 1024), np.uint8); cv2.fillPoly(pm, [np.int32([((px - x0) * f, (py - y0) * f) for px, py in POLY])], 255)
        dist = cv2.distanceTransform(255 - pm, cv2.DIST_L2, 5) / f          # source px outside the polygon (0 inside)
    g0, g1 = [cv2.GaussianBlur(cv2.cvtColor((v * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255, (0, 0), 2) for v in (base, var)]
    fit = (((dist > 8) & (dist < 70)) if POLY else ((r > 1.3) & (r < 3.5))).astype(np.uint8)
    Wm = np.eye(2, 3, dtype=np.float32)
    try:
        _, Wm = cv2.findTransformECC(g0, g1, Wm, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-7), fit, 5)
    except cv2.error:
        print('ECC fail', k)
    if np.abs(Wm[:, 2]).max() > 3 or np.abs(Wm[:, :2] - np.eye(2)).max() > 0.01: print('  ECC rejected ->identity', k); Wm = np.eye(2, 3, dtype=np.float32)
    al = cv2.warpAffine(var, Wm, (1024, 1024), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    FP = 1.5 * f / min(crx, cry) if k.endswith('_open') else 0.3   # mouths: ~1.5 source-px feather (crisp lower lip), others soft
    m = np.clip((1.12 - r) / FP, 0, 1)                       # feathered ellipse, slightly larger than the edit mask
    if POLY: m = np.clip((3.0 - dist) / 2.0, 0, 1)
    if k in SOLID:   # an arm that runs off the frame edge must be fully opaque to the edge (no feather ring through the sleeve)
        sm = np.zeros((1024, 1024), np.float32)
        cv2.fillPoly(sm, [np.int32([((px - x0) * f, (py - y0) * f) for px, py in SOLID[k]])], 1.0)
        m = np.maximum(m, cv2.GaussianBlur(sm, (0, 0), 6))
    ring = ((dist > 5) & (dist < 22)) if POLY else ((r > 1.25) & (r < 2.0))
    gain = (base[ring].mean(0) + 1e-3) / (al[ring].mean(0) + 1e-3)
    al = np.clip(al * gain, 0, 1)
    err = np.abs(al - base).mean(2)[ring].mean()
    print(f'{k}: shift {Wm[:, 2].round(1)} gain {gain.round(3)} ring-err {err:.4f}')
    ys, xs = np.where(m > 0.003)
    sx0, sy0 = int(np.floor(x0 + xs.min() / f)), int(np.floor(y0 + ys.min() / f))
    sx1, sy1 = int(np.ceil(x0 + (xs.max() + 1) / f)), int(np.ceil(y0 + (ys.max() + 1) / f))
    M = np.array([[f, 0, (sx0 - x0) * f], [0, f, (sy0 - y0) * f]], np.float32)
    patch = cv2.warpAffine(np.dstack([al, m]), M, (sx1 - sx0, sy1 - sy0), flags=cv2.INTER_AREA | cv2.WARP_INVERSE_MAP)
    Image.fromarray((patch.clip(0, 1) * 255 + .5).astype(np.uint8), 'RGBA').save(OUT + f'{k}.png')
    open(OUT + f'{k}.txt', 'w').write(f'{sx0} {sy0}')
    # preview: base vs composited in source space
    full = rd(A + src + '.png')
    comp = full.copy(); reg = comp[sy0:sy1, sx0:sx1]; a = patch[..., 3:4]
    comp[sy0:sy1, sx0:sx1] = reg * (1 - a) + patch[..., :3] * a
    pad = 60
    box = (max(0, sx0 - pad), max(0, sy0 - pad), sx1 + pad, sy1 + pad)
    tile = np.hstack([full[box[1]:box[3], box[0]:box[2]], comp[box[1]:box[3], box[0]:box[2]]])
    prev.append(cv2.resize(tile, (600, int(600 * tile.shape[0] / tile.shape[1]))))
H = sum(p.shape[0] for p in prev)
Image.fromarray((np.vstack(prev) * 255).astype(np.uint8)).save('/Users/loganbishop/Documents/Personal/lantern-series/ep05/scene5/qc/patches' + ('_' + '_'.join(ONLY) if ONLY else '') + '.jpg')
