# logan_on_back: the model put the slap print on the cheek nearest the camera = HIS RIGHT.  Moved in code to HIS LEFT cheek (the upper one in the picture).  Original in gen/rejected/.
import numpy as np, cv2, os, shutil
from PIL import Image
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/scene3/gen/'; O = G + 'rejected/logan_on_back_wrong_cheek.png'
if not os.path.exists(O): shutil.copy(G + 'logan_on_back.png', O)
a = np.array(Image.open(O).convert('RGB')); x0, y0, x1, y1, Z = 220, 620, 460, 800, 6; f = 700 / 240                       # polygon points were read off a 700 px wide zoom of this crop
c = cv2.resize(a[y0:y1, x0:x1], None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC); q = lambda ps: np.int32([(p[0] / f * Z, p[1] / f * Z) for p in ps])
m = np.zeros(c.shape[:2], np.uint8); cv2.fillPoly(m, [q([(308, 312), (350, 300), (392, 308), (392, 356), (350, 364), (308, 358)])], 255)
c = cv2.inpaint(c, m, 9, cv2.INPAINT_TELEA); mf = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 6)[..., None]; c = c * (1 - mf) + cv2.GaussianBlur(c, (0, 0), 14) * mf
k = np.zeros(c.shape[:2], np.float32)                                         # foreshortened: four short bars across the upper cheek, between the mouth corner and the jaw line
for i in range(4):
    p = q([(384 + i * 15, 133 + i * 4), (381 + i * 15, 152 + i * 4)]); cv2.line(k, tuple(int(v) for v in p[0]), tuple(int(v) for v in p[1]), 1.0, 22, cv2.LINE_AA)
k = (cv2.GaussianBlur(k, (0, 0), 5) * 0.55)[..., None]; c = c * (1 - k) + np.array([200, 62, 54]) * k
s = cv2.resize(c.clip(0, 255).astype(np.uint8), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); w = np.zeros(a.shape[:2], np.uint8)
for ps in ([(290, 290), (410, 290), (410, 375), (290, 375)], [(375, 120), (480, 125), (480, 200), (375, 190)]): cv2.fillPoly(w, [np.int32([(x0 + p[0] / f, y0 + p[1] / f) for p in ps])], 1)
a[y0:y1, x0:x1] = np.where(w[y0:y1, x0:x1, None] == 1, s, a[y0:y1, x0:x1]); Image.fromarray(a).save(G + 'logan_on_back.png')
