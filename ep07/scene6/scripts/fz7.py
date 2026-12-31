# crops/freeze7_base.png: freeze6 (hair, torso, standing leg) with the raised leg of freeze4 turned about the hip as one rigid piece; mask: the shorts where it joins, and the toes of the standing foot
import cv2, numpy as np, sys
G = '../gen/'; ANG = float(sys.argv[1]) if len(sys.argv) > 1 else 30; P = (1105, 400)
o = cv2.imread(G + 'freeze6.png').astype(np.float32); s = cv2.imread(G + 'crops/freeze6_base.png').astype(np.float32); K = cv2.imread(G + 'crops/freeze6_mask.png', -1)[..., 3]
z = lambda pts: [(x / 1.6 + 640, y / 1.6) for x, y in pts]
leg = np.zeros((1024, 1536), np.uint8)
cv2.fillPoly(leg, [np.int32(z([(150, 640), (240, 598), (340, 590), (500, 541), (545, 533), (575, 517), (605, 508), (650, 510), (690, 520), (730, 548), (765, 600), (790, 760), (700, 800), (600, 770), (570, 712), (420, 712), (395, 800), (330, 800), (170, 700)]))], 255)
cl = np.zeros_like(leg); cv2.fillPoly(cl, [np.int32([(806, 640), (850, 540), (925, 375), (960, 352), (1000, 347), (1075, 346), (1112, 372), (1128, 420), (1120, 560), (1040, 535), (930, 640), (860, 735), (812, 735)])], 255); dark = np.median(o[300:340, 780:900].reshape(-1, 3), 0)
k = cv2.GaussianBlur(cl.astype(np.float32) / 255, (0, 0), 2)[..., None]; o = o * (1 - k) + dark * k
M = cv2.getRotationMatrix2D(P, ANG, 1.0); r = cv2.warpAffine(s, M, (1536, 1024), flags=cv2.INTER_CUBIC); a = cv2.warpAffine(leg.astype(np.float32) / 255, M, (1536, 1024)); a = cv2.GaussianBlur(a, (0, 0), 1.5)[..., None]
o = o * (1 - a) + r * a; o = o.clip(0, 255).astype(np.uint8); cv2.imwrite(G + 'crops/freeze7_base.png', o)
m = np.zeros((1024, 1536), np.uint8); cv2.fillPoly(m, [np.int32([(1062, 490), (1108, 470), (1112, 430), (1085, 362), (1090, 340), (1122, 350), (1130, 385), (1160, 420), (1160, 530), (1125, 545), (1100, 530), (1060, 525)])], 255); cv2.fillPoly(m, [np.int32([(1106, 925), (1150, 928), (1172, 950), (1170, 985), (1148, 985), (1143, 955), (1106, 945)])], 255)
cv2.fillPoly(m, [np.int32([(993, 388), (998, 345), (1092, 338), (1086, 364), (1040, 362), (1010, 382)])], 255)
cv2.imwrite(G + 'crops/freeze7_mask.png', np.dstack([np.zeros((1024, 1536, 3), np.uint8), 255 - m])); v = o.astype(np.float32); cs, _ = cv2.findContours(m, 0, 1); v = o.copy(); cv2.drawContours(v, cs, -1, (0, 0, 255), 2); cv2.imwrite('../qc/z.jpg', v)
