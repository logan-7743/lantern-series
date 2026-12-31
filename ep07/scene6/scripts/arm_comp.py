# The raised arm: the first drawing hung it on the NEAR shoulder, the repair removed it.  Here the arm of the first is put into the repaired drawing and cut along the upper contour of the chest,
# so it rises from the FAR (right) shoulder, behind the body.   gen/pov_arm.png + gen/pov_arm2.png -> gen/pov_arm3.png
import numpy as np, cv2
from PIL import Image
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene6/gen/'
rd = lambda p: np.array(Image.open(G + p).convert('RGB')).astype(np.float32)
a, b = rd('pov_arm.png'), rd('pov_arm2.png'); h, w = a.shape[:2]
poly = np.zeros((h, w), np.uint8); cv2.fillPoly(poly, [np.int32([(706, 215), (820, 215), (862, 290), (850, 350), (825, 440), (845, 500), (842, 590), (870, 660), (885, 740), (930, 830), (780, 830), (766, 760), (756, 620), (738, 560), (738, 420), (715, 330)])], 1)
lum = a.mean(2); skin = (a[..., 0] - a[..., 2] > 26) & (a[..., 0] > 85); white = a.min(2) > 88
m = ((skin | white) & (poly > 0)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1 + st[1:, 4].argmax()).astype(np.uint8)
m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))          # its own dark outline comes along
cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); _o = m.copy(); m = np.zeros_like(m); m0 = m.copy(); cv2.drawContours(m, cs, -1, 1, -1)
fg = np.zeros_like(m)          # above the glove only the four fingers count (his neck has the same colour)
for q in ([(710, 262), (716, 253), (726, 256), (739, 290), (722, 296)], [(740, 240), (746, 231), (755, 231), (761, 240), (766, 280), (746, 280)], [(769, 232), (774, 223), (783, 223), (790, 234), (794, 277), (771, 277)], [(794, 238), (799, 231), (808, 231), (813, 240), (818, 277), (795, 279)]): cv2.fillPoly(fg, [np.int32(q)], 1)
m[:274] = fg[:274]; m[274:300] = (_o[274:300] & ((skin | white)[274:300])) | fg[274:300]
# the body in front: bare skin of the repaired drawing below this line (chest contour, traced)
body = ((b[..., 0] - b[..., 2] > 22) & (b[..., 0] > 80)).astype(np.uint8); body[:690] = 0; body[:, :640] = 0; body[:, 1010:] = 0; body = cv2.morphologyEx(body, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
for x in range(640, 1010):
    ys = np.where(body[:, x])[0]
    if len(ys): body[max(0, ys[0] - 3):, x] = 1
top = np.array([np.where(body[:, x])[0][0] if body[:, x].any() else 1023 for x in range(640, 1010)], np.float32); top = cv2.GaussianBlur(top[None], (0, 0), 5)[0]
body[:] = 0
for i, x in enumerate(range(640, 1010)): body[int(top[i]) + 1:, x] = 1
Image.fromarray(np.dstack([a, m * 255.]).astype(np.uint8), 'RGBA').save(G + 'crops/armcut.png')
SH = 28; m = np.roll(m, SH, 1); a = np.roll(a, SH, 1)                                # the far shoulder is nearer the neck
mf = cv2.GaussianBlur((m * (1 - body)).astype(np.float32), (0, 0), .7)[..., None]
sh = cv2.GaussianBlur((m * (1 - body)).astype(np.float32), (0, 0), 14)[..., None] * .25 * (1 - body[..., None])      # a soft contact shadow on his shirt
o = b * (1 - sh * (1 - mf)) ; o = o * (1 - mf) + a * mf
Image.fromarray(o.clip(0, 255).astype(np.uint8)).save(G + 'pov_arm3.png')
Image.fromarray((mf[..., 0] * 255).astype(np.uint8)).save(G + 'layers/mask_pov_arm.png')
