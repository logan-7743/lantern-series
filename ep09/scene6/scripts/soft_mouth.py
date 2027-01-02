# A quieter version of an open mouth: the opening is pressed together toward its upper lip inside the patch (layers/<key>.png); below it the drawing's own chin shows again.   usage: soft_mouth.py key:factor ...   (run after prep_patches.py)
import sys, numpy as np, cv2
from PIL import Image
from prep_crops import A
for a in sys.argv[1:]:
    k, f = a.split(':'); f = float(f); p = A + f'layers/{k}.png'; im = np.array(Image.open(p)).astype(np.float32); h, w = im.shape[:2]
    full = im[..., 3] > 250; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); first = cv2.GaussianBlur(np.where(full.any(0), full.argmax(0), h / 2).astype(np.float32)[None], (0, 0), 3)
    y = np.where(yy < first, yy, first + (yy - first) / f); z = cv2.remap(np.dstack([im[..., :3] * im[..., 3:] / 255, im[..., 3]]), xx, y.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    out = np.dstack([z[..., :3] / np.maximum(z[..., 3:], 1) * 255, z[..., 3]]); Image.fromarray(out.clip(0, 255).astype(np.uint8), 'RGBA').save(p); print(k, w, h)
