# finger_open: the edit thinned 胖哥's moustache.  Lay the open mouth 5 px lower and keep the drawing's own moustache on top.
import numpy as np, cv2
from PIL import Image
from prep_crops import A, srcp
p = np.array(Image.open(A + 'layers/finger_open.png')).astype(np.float32); x, y = map(int, open(A + 'layers/finger_open.txt').read().split())
h, w = p.shape[:2]; y += 5; b = np.array(Image.open(srcp('finger')).convert('L')).astype(np.float32)[y:y + h, x:x + w]
yy = np.arange(h)[:, None] + y; keep = np.clip((758 - yy) / 3, 0, 1) * np.ones((1, w)); p[..., 3] *= 1 - keep
Image.fromarray(p.clip(0, 255).astype(np.uint8), 'RGBA').save(A + 'layers/finger_open.png'); open(A + 'layers/finger_open.txt', 'w').write(f'{x} {y}')
