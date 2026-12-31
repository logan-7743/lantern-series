# pov_charge was drawn with 陆野's LEFT foot forward; the script wants the RIGHT (it is the leg Logan takes).  He and his shadow are turned over about x = 440 on the plain background; Logan is untouched.
import numpy as np, cv2
from PIL import Image
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene5/gen/'
a = np.array(Image.open(G + 'pov_charge.png').convert('RGB')).astype(np.float32); h, w = a.shape[:2]
f = cv2.warpAffine(a, np.float32([[-1, 0, 880], [0, 1, 0]]), (w, h), borderMode=cv2.BORDER_REFLECT)
m = np.zeros((h, w), np.float32); m[:745, 215:745] = 1; m[745:, :872] = 1; m[745:775, :140] = 0; m = cv2.GaussianBlur(m, (0, 0), 6)
r = np.clip((870 - np.arange(w)) / 190., 0, 1); r = r * r * (3 - 2 * r); m[738:] = np.minimum(m[738:], r[None]); m = m[..., None]
Image.fromarray((a * (1 - m) + f * m).clip(0, 255).astype(np.uint8)).save(G + 'layers/key_pov_charge.png')
# si_throw2: the gold speck on her LEFT hinge goes dark (the gold barrel is on her right temple only)
b = np.array(Image.open(G + 'si_throw2.png').convert('RGB')); r = b[224:252, 902:924].astype(int); g = ((r[..., 0] - r[..., 2] > 45) & (r[..., 0] > 110)).astype(np.uint8)
k = np.zeros(b.shape[:2], np.uint8); k[226:250, 908:919] = g[2:26, 6:17]; k = cv2.dilate(k, np.ones((3, 3), np.uint8)); b[k > 0] = (44, 42, 42); Image.fromarray(b).save(G + 'layers/key_si_throw.png')
