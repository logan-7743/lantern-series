# Row 4: the arm goes back on his own chest.  The edit model folded the NEAR (left) arm; here only Logan's arms and gloves are kept from that drawing (gen/fold2.png).
# The body is the repaired one (pov_arm2) and the RIGHT arm of the row-2 drawing is laid over the far edge of the chest, under Logan's fingers.   -> gen/fold3.png
import numpy as np, cv2, sys
from PIL import Image
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene6/gen/'
rd = lambda p: np.array(Image.open(G + p)).astype(np.float32)
f, b, c = rd('fold2.png')[..., :3], rd('pov_arm2.png')[..., :3], rd('crops/armcut.png'); h, w = f.shape[:2]
Z = 700 / 220
P = [[(247, 232), (300, 228), (330, 310), (352, 375), (345, 397), (322, 403), (300, 385), (275, 300)], [(357, 235), (405, 218), (445, 300), (482, 375), (480, 405), (455, 412), (432, 395), (395, 310)], [(437, 205), (497, 195), (530, 270), (558, 370), (548, 396), (520, 397), (500, 360), (465, 270)],
     [(487, 175), (535, 160), (565, 215), (585, 265), (592, 335), (575, 350), (555, 330), (530, 260)], [(640, 150), (693, 165), (672, 225), (620, 320), (605, 348), (582, 347), (573, 320), (595, 260)], [(700, 170), (760, 185), (730, 250), (692, 345), (672, 379), (640, 381), (622, 355), (650, 290)],
     [(790, 205), (830, 222), (795, 290), (752, 370), (730, 396), (700, 393), (693, 360), (730, 300)], [(880, 225), (925, 245), (905, 320), (877, 380), (850, 396), (828, 386), (832, 350), (860, 290)],
     [(120, 0), (480, 0), (540, 110), (590, 150), (603, 190), (560, 205), (487, 200), (437, 215), (405, 228), (357, 240), (300, 235), (247, 275), (205, 215), (150, 130)], [(700, 0), (1090, 0), (1005, 100), (935, 275), (880, 235), (830, 230), (790, 212), (760, 195), (700, 180), (640, 165), (590, 218), (562, 205), (640, 110), (690, 50)]]
hm = np.zeros((h, w), np.uint8)
for p in P: cv2.fillPoly(hm, [np.int32([((580 + x / Z) * 16, (640 + y / Z) * 16) for x, y in p])], 1, cv2.LINE_8, 4)
hm = cv2.dilate(hm, np.ones((3, 3), np.uint8)); hmf = cv2.GaussianBlur(hm.astype(np.float32), (0, 0), .8)[..., None]
up = np.clip((688 - np.mgrid[0:h, 0:w][0]) / 8, 0, 1).astype(np.float32)[..., None]
up[:, 985:] *= np.clip((650 - np.mgrid[0:h, 0:w - 985][0]) / 60, 0, 1).astype(np.float32)[..., None]; o = b * (1 - up) + f * up
# the arm: mirrored (thumb on his left = our side), turned to point at his feet; hand on the breastbone, elbow just over the far edge
A = c[:, ::-1]; ax = w - 1 - 785; s, ang = .74, float(sys.argv[1]) if len(sys.argv) > 1 else 138; M = cv2.getRotationMatrix2D((ax, 345), ang, s); M[:, 2] += np.array([790 - ax, 762 - 345])
al = cv2.GaussianBlur(A[..., 3] / 255, (0, 0), .6); keep = np.clip((640 - np.mgrid[0:h, 0:w][0]) / 1.5, 0, 1); cv2_e = np.zeros((h, w), np.float32); cv2.ellipse(cv2_e, (w - 1 - 800, 560), (56, 46), 0, 0, 360, 1.0, -1); cv2.rectangle(cv2_e, (0, 0), (w, 560), 1.0, -1)
sk = ((A[..., 0] - A[..., 2] > 26))[..., None]; A[..., :3] = np.where(sk, A[..., :3] * np.array([1.0, .985, 1.05]), A[..., :3]); pm = np.dstack([A[..., :3], al * cv2_e]); W_ = cv2.warpAffine(pm, M, (w, h), flags=cv2.INTER_AREA, borderValue=0); gy, gx = np.mgrid[0:h, 0:w]; vis = (np.clip((gy - 702) / 3, 0, 1) * np.clip((872 - gx) / 3, 0, 1)).astype(np.float32)          # beyond his glove the forearm is hidden by it and goes down on the far side
W_ = W_ * vis[..., None]; aw = W_[..., 3:4]
# outline at the cut elbow
cut = cv2.warpAffine((al * cv2_e > .5).astype(np.uint8), M, (w, h)); edge = cv2.GaussianBlur((cut * (vis > .5).astype(np.uint8) - cv2.erode(cut * (vis > .5).astype(np.uint8), np.ones((3, 3), np.uint8))).astype(np.float32) * np.clip((np.mgrid[0:h, 0:w][1] - 925) / 15, 0, 1).astype(np.float32), (0, 0), .6)[..., None]
sh = cv2.GaussianBlur(np.roll(aw[..., 0], 7, 0), (0, 0), 7)[..., None]; o = o * (1 - .38 * sh * (1 - aw)); o = o * (1 - aw) + (W_[..., :3] / np.maximum(vis, .05)[..., None]) * aw; o = o * (1 - edge * .75) + np.array([40, 24, 20]) * edge * .75
hs = cv2.GaussianBlur(np.roll(hm.astype(np.float32), 6, 0), (0, 0), 5)[..., None]; o = o * (1 - .35 * hs); o = o * (1 - hmf) + f * hmf
Image.fromarray(o.clip(0, 255).astype(np.uint8)).save(G + 'fold3.png')
