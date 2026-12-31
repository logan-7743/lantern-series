# two-panel drawings -> one file per panel (the black divider and 3 px on each side of it are dropped).   usage: split_pairs.py [pair...]
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import sys, numpy as np, os
from PIL import Image
G = _R + '/ep08/scene2/gen/'
P = {'lei_pair': ('lei_a', 'lei_b'), 'mgr_pair': ('mgr_a', 'mgr_b'), 'ins_pair': ('tube', 'paper'), 'bai_pair': ('alarm', 'foot'), 'face_pair': ('face_a', 'face_b'), 'si_pair': ('si_read', 'down')}
for k in sys.argv[1:] or list(P):
    if not os.path.exists(G + k + '.png'): continue
    im = Image.open(G + k + '.png').convert('RGB'); a = np.array(im).astype(int).mean(2); r = a[600:1000].mean(1); y = 600 + int(r.argmin()); lo = [i for i in range(y - 6, y + 7) if 600 <= i < 1000 and r[i - 600] < max(14, r.min() + 12)]
    y0, y1 = (min(lo), max(lo)) if lo else (y, y); b = np.r_[a[:4].mean(1), a[-4:].mean(1)]; print(k, 'divider', y0, y1, 'min', r.min().round(), 'edge rows', b.round())
    for n, box in zip(P[k], ((4, 4, 1020, y0 - 3), (4, y1 + 4, 1020, 1532))):
        if n: im.crop(box).save(G + n + '.png'); print('  ', n, im.crop(box).size)
