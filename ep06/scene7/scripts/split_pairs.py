# two-panel drawings -> one file per panel (the black divider and 3 px on each side of it are dropped).   usage: split_pairs.py [pair...]
import sys, numpy as np, os
from PIL import Image
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/scene7/gen/'
P = {'tl_pair': ('tl_teeth', 'tl_cloud'), 'lg_pair': ('logan_worry', None), 'si_pair': ('si_bet', 'si_shut'), 'ins_a': ('ins_fist', 'ins_shoulder'), 'bai_pair': ('bai_gaze', 'bai_horizon'), 'ins_b': ('brow', 'hand_pov'), 'ly_pair': ('ly_point', 'ly_grin')}
for k in sys.argv[1:] or list(P):
    if not os.path.exists(G + k + '.png'): continue
    im = Image.open(G + k + '.png').convert('RGB'); a = np.array(im).astype(int).mean(2); r = a[670:860].mean(1); y = 670 + int(r.argmin()); lo = [i for i in range(y - 6, y + 7) if 670 <= i < 860 and r[i - 670] < max(14, r.min() + 12)]
    y0, y1 = (min(lo), max(lo)) if lo else (y, y); b = np.r_[a[:4].mean(1), a[-4:].mean(1)]; print(k, 'divider', y0, y1, 'min', r.min().round(), 'edge rows', b.round())
    for n, box in zip(P[k], ((4, 4, 1020, y0 - 3), (4, y1 + 4, 1020, 1532))):
        if n: im.crop(box).save(G + n + '.png'); print('  ', n, im.crop(box).size)
