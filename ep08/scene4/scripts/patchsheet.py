# QC: closed (base) vs patched key side by side, nearest-neighbour zoom, for every patch in prep_crops.CROPS.  usage: patchsheet.py out_prefix [keys...]
import sys, numpy as np
from PIL import Image, ImageDraw
from prep_crops import CROPS, A
def rd(p): return np.array(Image.open(p).convert('RGB'))
ks = sys.argv[2:] or list(CROPS); tiles = []
for k in ks:
    src, _, ell = CROPS[k][:3]; cx, cy, rx, ry = [int(round(v)) for v in ell[:4]]
    base = rd(A + src + '.png'); comp = base.copy()
    p = np.array(Image.open(A + f'layers/{k}.png')).astype(np.float32) / 255; x, y = map(int, open(A + f'layers/{k}.txt').read().split())
    reg = comp[y:y + p.shape[0], x:x + p.shape[1]].astype(np.float32) / 255
    comp[y:y + p.shape[0], x:x + p.shape[1]] = ((reg * (1 - p[..., 3:4]) + p[..., :3] * p[..., 3:4]) * 255 + .5).astype(np.uint8)
    hw = int(max(rx * 1.9, 60)); hh = int(hw * 0.8); Z = max(1, int(round(300 / hw)))
    t = np.hstack([base[max(0, cy - hh):cy + hh, max(0, cx - hw):cx + hw], comp[max(0, cy - hh):cy + hh, max(0, cx - hw):cx + hw]])
    im = Image.fromarray(t).resize((t.shape[1] * Z, t.shape[0] * Z), Image.NEAREST).resize((960, int(960 * t.shape[0] / t.shape[1])), Image.LANCZOS)
    ImageDraw.Draw(im).text((8, 6), f'{k}  x{Z}', fill=(255, 255, 0)); tiles.append(im)
per = 4
for s in range(0, len(tiles), per):
    grp = tiles[s:s + per]; sh = Image.new('RGB', (960, sum(t.size[1] for t in grp))); y = 0
    for t in grp: sh.paste(t, (0, y)); y += t.size[1]
    sh.save(f'{sys.argv[1]}_{s // per}.jpg', quality=92)
