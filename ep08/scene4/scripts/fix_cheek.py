# lg_sad: the sunburn on the near cheek came out so strong that it could be read as a slap mark; softened toward the skin around it.  The untouched drawing is kept in gen/raw.
import os, shutil, numpy as np, cv2
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gen', ''); raw = G + 'raw/lg_sad.png'
if not os.path.exists(raw): shutil.copy(G + 'lg_sad.png', raw)
im = cv2.imread(raw).astype(np.float32); y, x = np.mgrid[0:1024, 0:1536].astype(np.float32); m = np.exp(-(((x - 855) / 95) ** 2 + ((y - 465) / 55) ** 2) ** 1.5)[..., None]
cv2.imwrite(G + 'lg_sad.png', np.clip(im * (1 + m * np.float32([.16, .16, .015])), 0, 255).astype(np.uint8))
