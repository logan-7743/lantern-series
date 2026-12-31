# The frozen kick seen from behind Logan's right shoulder.  fz4.py base -> crops/freeze4_base.png + _mask.png (edit of the row 9 drawing);  fz4.py comp NAME -> layers/key_freeze.png
import sys, cv2, numpy as np
G = '../gen/'; OX = 284
EDGE = [(958, -5), (958, 420), (985, 490), (1036, 590), (1078, 700), (1108, 790), (1150, 838), (1190, 862), (1270, 884), (1350, 918), (1440, 950), (1445, 1030)]   # just outside his right arm and glove
base = cv2.imread(G + 'layers/key_pov9_gh.png'); assert base.shape[:2] == (1024, 1820)
m = np.zeros((1024, 1820), np.uint8); cv2.fillPoly(m, [np.int32(EDGE + [(1825, 1030), (1825, -5)])], 255)
if sys.argv[1] == 'base':
    b = base[:, OX:]; cv2.imwrite(G + 'crops/freeze4_base.png', b); mm = 255 - m[:, OX:]
    cv2.imwrite(G + 'crops/freeze4_mask.png', np.dstack([np.zeros((1024, 1536, 3), np.uint8), mm])); v = b.copy(); v[mm == 0] = v[mm == 0] // 2 + [0, 0, 127]; cv2.imwrite('../qc/z.jpg', v)
else:
    n = cv2.imread(G + sys.argv[2] + '.png'); full = base.copy(); full[:, OX:] = n
    a = cv2.GaussianBlur(cv2.erode(m, np.ones((5, 5), np.uint8)).astype(np.float32) / 255, (0, 0), 1.5)[..., None]
    cv2.imwrite(G + 'layers/key_freeze.png', (base * (1 - a) + full * a).astype(np.uint8))
