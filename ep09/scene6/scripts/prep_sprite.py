# The thrown gloves: cut the pair off its flat green tile -> gen/layers/gloves.png (opaque cut-out, 1 px edge)
import numpy as np, cv2
from PIL import Image
from prep_crops import A
im = np.array(Image.open(A + 'crops/gloves.png').convert('RGB').resize((512, 512), Image.LANCZOS)).astype(np.float32) / 255
g = im[..., 1] - np.maximum(im[..., 0], im[..., 2]); m = (g < 0.14).astype(np.uint8); m[:12] = m[-12:] = 0; m[:, :12] = m[:, -12:] = 0
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 1500]).astype(np.uint8); m = cv2.erode(m, np.ones((3, 3), np.uint8))
im[..., 1] = np.minimum(im[..., 1], np.maximum(im[..., 0], im[..., 2]) + 0.01); ys, xs = np.where(m > 0); y0, y1, x0, x1 = ys.min() - 3, ys.max() + 4, xs.min() - 3, xs.max() + 4
a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 0.7); Image.fromarray((np.dstack([im, a])[y0:y1, x0:x1] * 255).astype(np.uint8), 'RGBA').save(A + 'layers/gloves.png'); print(x1 - x0, y1 - y0)
