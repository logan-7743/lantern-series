# v2: silhouette of the DRAWN panda in gen/pov2.png (for the HUD's gold outline in the POV shot): a polygon traced on a 3x enlargement
# (GrabCut lost the ear and the far leg and took the contact shadow).  out: gen/layers/pov2_mask.png
import numpy as np, cv2
from PIL import Image
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep05/scene3/gen/'
im = cv2.imread(G + 'pov2.png'); X0, Y0, Z = 355, 360, 3.0                      # the enlargement: source px = (X0 + px / Z, Y0 + py / Z)
PV = [(210, 420), (235, 390), (265, 330), (310, 285), (360, 255), (385, 243), (420, 260), (442, 290), (480, 268), (530, 235), (570, 224), (640, 211), (720, 204),
      (800, 211), (870, 238), (920, 272), (955, 298), (1010, 318), (1070, 348), (1122, 353), (1128, 385), (1102, 430), (1062, 462), (1012, 464), (1002, 500),
      (960, 512), (900, 502), (740, 500), (665, 500), (612, 516), (560, 506), (450, 490), (330, 472), (280, 452), (245, 444), (215, 440)]
poly = np.float32([(X0 + x / Z, Y0 + y / Z) for x, y in PV])
a = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(a, [np.int32(np.round(poly * 8))], 255, cv2.LINE_AA, 3)
Image.fromarray(a).save(G + 'layers/pov2_mask.png')
pv = cv2.resize(im[Y0:Y0 + 240, X0:X0 + 445], None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC); cv2.polylines(pv, [np.int32(PV)], True, (0, 220, 255), 2)
cv2.imwrite('/private/tmp/claude-501/s/727487045136/scratchpad/e5fix/mask_pv.jpg', pv)
