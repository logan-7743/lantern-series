# try.py key   -> before/after crop pair of one configured drawing (review helper).  key like scene3/logan_touch.png
import sys, os, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib, soften, soft_config
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep03/'
def pair(key, scale=None, pad=40):
    cfg = soft_config.SOFT[key]; sc, _, rel = key.partition('/')
    a = np.array(Image.open(E + sc + '/gen/' + rel).convert('RGB')).astype(np.float32) / 255
    b = soften.apply_cfg(a, cfg)
    pts = []
    for k in ('dry', 'clean', 'pale'):
        for s in cfg.get(k) or []:
            pts += ([(s[0], s[1]), (s[2], s[3])] if not isinstance(s[0], (list, tuple)) else list(s))
    for s in (cfg.get('skin') or {}).get('shapes', []): pts += ([(s[0], s[1]), (s[2], s[3])] if not isinstance(s[0], (list, tuple)) else list(s))
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x0, x1, y0, y1 = max(0, min(xs) - pad), min(a.shape[1], max(xs) + pad), max(0, min(ys) - pad), min(a.shape[0], max(ys) + pad)
    ca, cb = a[y0:y1, x0:x1], b[y0:y1, x0:x1]
    s = scale or max(1, min(4, 700 // max(1, (x1 - x0))))
    im = Image.fromarray((np.concatenate([ca, np.ones((ca.shape[0], 6, 3), np.float32), cb], 1) * 255).astype(np.uint8))
    return im.resize((im.width * s, im.height * s), Image.LANCZOS), np.abs(a - b).max(2) > 0.02
if __name__ == '__main__':
    out = sys.argv[1]
    for i, key in enumerate(sys.argv[2:]):
        im, ch = pair(key); im.save(f'{out}_{i}.jpg', quality=92); print(key, 'changed px', int(ch.sum()))
