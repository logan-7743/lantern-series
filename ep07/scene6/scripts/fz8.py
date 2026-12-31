# freeze7 aligned to the row 9 drawing -> layers/key_freeze.png (1820 wide): new picture right of x=300, old left edge before it
import cv2, numpy as np
G = '../gen/'; OX = 284; b = cv2.imread(G + 'layers/key_pov9_gh.png').astype(np.float32); n = cv2.imread(G + 'freeze7.png')
g = lambda i: cv2.GaussianBlur(cv2.cvtColor(i.astype(np.uint8), 6), (0, 0), 2).astype(np.float32) / 255
m = np.zeros((1024, 1536), np.uint8); m[20:1000, 5:660] = 1; W = np.eye(2, 3, dtype=np.float32)
_, W = cv2.findTransformECC(g(b[:, OX:]), g(n), W, cv2.MOTION_AFFINE, (3, 300, 1e-7), m, 5); print(W)
n = cv2.warpAffine(n, W, (1536, 1024), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
o = b.copy(); a = np.clip((np.arange(1536) - 6) / 14, 0, 1)[None, :, None]; gain = b[:, OX:OX + 60].mean((0, 1)) / n[:, :60].mean((0, 1)); print(gain)
gm = 1 + (gain - 1) * np.clip(1 - np.arange(1536) / 400, 0, 1)[None, :, None]; o[:, OX:] = b[:, OX:] * (1 - a) + n * gm * a
cv2.imwrite(G + 'layers/key_freeze.png', o.clip(0, 255).astype(np.uint8))
# his left ear: the small silver hoop of the board instead of the dark stud the model drew
i = cv2.imread(G + 'layers/key_freeze.png'); m = np.zeros(i.shape[:2], np.uint8); cv2.circle(m, (1548, 151), 4, 255, -1); i = cv2.inpaint(i, m, 3, cv2.INPAINT_TELEA)
S = 8; x0, y0 = 1530, 135; c = cv2.resize(i[y0:y0 + 40, x0:x0 + 40], None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC); C = (int((1549 - x0) * S), int((155.5 - y0) * S))
for w, col in ((13, (35, 32, 40)), (7, (165, 160, 160))): cv2.ellipse(c, C, (int(3.2 * S), int(4.8 * S)), 0, 0, 360, col, w, cv2.LINE_AA)
cv2.ellipse(c, C, (int(3.2 * S), int(4.8 * S)), 0, 100, 200, (225, 222, 222), 4, cv2.LINE_AA)
i[y0:y0 + 40, x0:x0 + 40] = cv2.resize(c, (40, 40), interpolation=cv2.INTER_AREA); cv2.imwrite(G + 'layers/key_freeze.png', i)
