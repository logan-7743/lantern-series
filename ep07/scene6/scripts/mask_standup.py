# One masked edit of stand-up C: the guarding arm of D.  The mask leaves the face, the planted hand, both legs and the hips untouched.
import numpy as np, cv2, json
from PIL import Image
R = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/'; G = R + 'scene6/gen/'
m = np.full((1024, 1536), 255, np.uint8)
cv2.fillPoly(m, [np.int32([(700, 292), (770, 306), (806, 270), (815, 215), (800, 175), (800, 85), (930, 80), (1170, 230), (1170, 350), (1050, 420), (1015, 420), (960, 440), (780, 440), (560, 400), (540, 300), (570, 180), (600, 190), (640, 265), (690, 270)])], 0)
Image.fromarray(np.dstack([np.zeros((1024, 1536, 3), np.uint8), m]), 'RGBA').save(G + 'crops/standup_mask.png')
im = np.array(Image.open(G + 'standup.png').convert('RGB')); c, _ = cv2.findContours((m < 128).astype(np.uint8), 0, 2); cv2.drawContours(im, c, -1, (255, 0, 0), 2); Image.fromarray(im).save(R + 'scene6/qc/mask.jpg')
