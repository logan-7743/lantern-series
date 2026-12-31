# two-panel drawings -> one file per panel (the black divider and 3 px on each side of it are dropped).   usage: split_pairs.py [pair...]
import sys, os, numpy as np
from PIL import Image
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene3/gen/'
P = {'ly_pair': ('ly_terms', 'ly_quiet'), 'lg_pair': ('lg_corner', 'lg_kind'), 'si_pair': ('si_deal', 'si_palm'), 'hands_pair': ('ins_shake', 'ins_take'), 'bai_pair': ('bai_corner', 'bai_brow'), 'lyk_pair': ('lyk_fist', 'lyk_bow'), 'sig_pair': ('si_on', 'si_shock'), 'monkey_pair': ('lg_monkey', 'lg_bare')}
for k in sys.argv[1:] or list(P):
    if not os.path.exists(G + k + '.png'): continue
    im = Image.open(G + k + '.png').convert('RGB'); a = np.array(im).astype(int).mean(2); r = a[670:860].mean(1); y = 670 + int(r.argmin()); lo = [i for i in range(y - 6, y + 7) if 670 <= i < 860 and r[i - 670] < max(14, r.min() + 12)]
    y0, y1 = (min(lo), max(lo)) if lo else (y, y); print(k, 'divider', y0, y1, 'min', r.min().round())
    for n, box in zip(P[k], ((4, 4, 1020, y0 - 3), (4, y1 + 4, 1020, 1532))): im.crop(box).save(G + n + '.png'); print('  ', n, im.crop(box).size)
