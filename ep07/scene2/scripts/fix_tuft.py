# The wind-blown tuft patch, after prep_patches.py: the old tuft's tip that lay outside the edit is painted over, and the cut-off left end tapers to points.
import numpy as np, cv2, shutil, os
from PIL import Image
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../gen/layers/')
if not os.path.exists(G + 'tuft_raw.png'): shutil.copy(G + 'tuft.png', G + 'tuft_raw.png'); shutil.copy(G + 'tuft.txt', G + 'tuft_raw.txt')
p = np.array(Image.open(G + 'tuft_raw.png')).astype(np.float32); x0, y0 = map(int, open(G + 'tuft_raw.txt').read().split()); H = 412 - y0
q = np.zeros((H, p.shape[1], 4), np.float32); q[:p.shape[0]] = p; k = 8
def mask(pts): m = np.zeros((H * k, q.shape[1] * k), np.float32); cv2.fillPoly(m, [np.int32([((x - x0) * k, (y - y0) * k) for x, y in pts])], 1); return cv2.resize(m, (q.shape[1], H), interpolation=cv2.INTER_AREA)[..., None]
m = mask([(709.5, 385), (712, 390), (717.5, 393), (717.5, 401), (711.5, 409), (709.5, 409)]); col = np.float32([21, 32, 44, 255]); q = q * (1 - m) + col * m
cut = mask([(600, 340), (637, 340), (640, 354), (621, 359.5), (632, 361), (613, 366), (627, 367.5), (606, 371), (600, 380)]); q[..., 3:] *= 1 - cut
Image.fromarray(q.clip(0, 255).astype(np.uint8)).save(G + 'tuft.png'); open(G + 'tuft.txt', 'w').write(f'{x0} {y0}')
