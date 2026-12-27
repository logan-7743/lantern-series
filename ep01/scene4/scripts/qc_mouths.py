# 100% (and 2x) crops of every face patch: base | patched, side by side.  usage: qc_mouths.py out.jpg key:patch ...
import sys, numpy as np, cv2
from PIL import Image
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene4/gen/'
def rd(p): return np.array(Image.open(p).convert('RGB')).astype(np.float32) / 255
rows = []
for kp in sys.argv[2:]:
    k, pk = kp.split(':')
    base = rd(G + k + '.png'); p = np.array(Image.open(G + f'layers/{pk}.png')).astype(np.float32) / 255
    x, y = map(int, open(G + f'layers/{pk}.txt').read().split())
    out = base.copy(); reg = out[y:y + p.shape[0], x:x + p.shape[1]]; a = p[..., 3:4]
    out[y:y + p.shape[0], x:x + p.shape[1]] = reg * (1 - a) + p[..., :3] * a
    cx, cy = x + p.shape[1] // 2, y + p.shape[0] // 2; r = 110
    b = base[max(0, cy - r):cy + r, max(0, cx - r):cx + r]; o = out[max(0, cy - r):cy + r, max(0, cx - r):cx + r]
    t = np.hstack([b, o]); t = cv2.resize(t, (t.shape[1] * 2, t.shape[0] * 2), interpolation=cv2.INTER_NEAREST)
    t = np.ascontiguousarray((t * 255).astype(np.uint8)); cv2.putText(t, pk, (8, 28), 0, 0.9, (255, 255, 0), 2); rows.append(t.astype(np.float32) / 255)
w = max(r.shape[1] for r in rows)
rows = [np.pad(r, ((0, 0), (0, w - r.shape[1]), (0, 0))) for r in rows]
Image.fromarray((np.vstack(rows) * 255).astype(np.uint8)).save(sys.argv[1], quality=90)
