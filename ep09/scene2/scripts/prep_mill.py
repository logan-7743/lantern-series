# The model left the gloves off the wall in gen/mill.png. The camera is that of ref/set_yard_night.png, so the strip of wall with the gloves comes from there. 铁兰 stands in front of numbers 8 to 12.
import os as _os
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))
import numpy as np, cv2
G = _R + '/ep09/scene2/gen/'
a = cv2.imread(G + 'mill.png').astype(np.float32); b = cv2.imread(_R + '/ep09/ref/set_yard_night.png').astype(np.float32)
m = np.zeros(a.shape[:2], np.float32); cv2.fillPoly(m, [np.int32([(-20, 322), (60, 330), (200, 372), (343, 406), (343, 540), (300, 536), (200, 526), (60, 518), (-20, 518)])], 1.0)
ring = cv2.dilate(m, np.ones((25, 25))) - m; ring[:, 330:] = 0; g = a[ring > 0].mean(0) / b[ring > 0].mean(0)
w = cv2.GaussianBlur(m, (0, 0), 5)[..., None]
cv2.imwrite(G + 'mill_g.png', np.clip(a * (1 - w) + b * g * w, 0, 255).astype(np.uint8)); print('gain', g)
