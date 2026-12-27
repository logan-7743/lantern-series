# person masks (Depth Anything V2 small, local cache) for pose-swap keys: lets render.py keep the ORIGINAL background
# everywhere except where the person is, so a hand-pose swap can never redraw/flicker the background.
import os, sys, numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('HF_HUB_OFFLINE', '1')
from times import G
from transformers import pipeline
def rd(p): return np.array(Image.open(p).convert('RGB')).astype(np.float32) / 255
def patch_on(img, k):
    p = np.array(Image.open(G + f'layers/{k}.png')).astype(np.float32) / 255
    x, y = map(int, open(G + f'layers/{k}.txt').read().split())
    out = img.copy(); reg = out[y:y + p.shape[0], x:x + p.shape[1]]; a = p[..., 3:4]
    out[y:y + p.shape[0], x:x + p.shape[1]] = reg * (1 - a) + p[..., :3] * a
    return out
P = pipeline('depth-estimation', model='depth-anything/Depth-Anything-V2-Small-hf')
def fg(img):
    a = (np.clip(img, 0, 1) * 255).astype(np.uint8)
    d = np.array(P(Image.fromarray(a))['depth'].resize((a.shape[1], a.shape[0]))).astype(np.uint8)
    t, m = cv2.threshold(d, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return m
for base, patch in [('sink', 'sink_flick')]:
    b = rd(G + f'n_{base}.png'); e = patch_on(b, patch)
    cv2.imwrite(G + f'layers/fg_{base}.png', fg(b)); cv2.imwrite(G + f'layers/fg_{patch}.png', fg(e))
    print('fg', base, patch)
