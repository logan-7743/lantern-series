# crops/freeze6_base.png: the fierce figure of freeze4 (92 %) on the row 9 drawing; crops/freeze6_mask.png: only the kicking leg and the cut-off hair top
import cv2, numpy as np
G = '../gen/'; b = cv2.imread(G + 'crops/freeze4_base.png').astype(np.float32); n = cv2.imread(G + 'freeze4.png').astype(np.float32)
f = .92; M = np.array([[f, 0, 1165 * (1 - f) + 15], [0, f, 975 * (1 - f)]], np.float32)
sh = 0; s = cv2.warpAffine(n, M, (1536, 1024), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
dark = np.median(n[20:120, 750:900].reshape(-1, 3), 0); print('dark', dark)
dark = np.median(s[82:110, 760:1000].reshape(-1, 3), 0); s[:79] = np.median(s[80:84], 0)[None] * 0 + dark; left = np.zeros((1024, 1536), np.uint8); cv2.fillPoly(left, [np.int32([(600, -5), (735, -5), (735, 440), (800, 560), (870, 760), (900, 829), (600, 829)])], 255); s[left > 0] = dark
E_ = [(x - 284, y) for x, y in [(958, -5), (958, 420), (985, 490), (1036, 590), (1078, 700), (1108, 790), (1150, 838), (1190, 862), (1270, 884), (1350, 918), (1440, 950), (1445, 1030)]]
m0 = np.zeros((1024, 1536), np.uint8); cv2.fillPoly(m0, [np.int32(E_ + [(1541, 1030), (1541, -5)])], 255)
a = cv2.GaussianBlur(m0.astype(np.float32) / 255, (0, 0), 1.5)[..., None]; o = b * (1 - a) + s * a; cv2.imwrite(G + 'crops/freeze6_base.png', o.astype(np.uint8))
leg = np.zeros_like(m0); cv2.fillPoly(leg, [np.int32(E_[:9] + [(x + sh, y) for x, y in [(1080, 905), (1122, 835), (1128, 740), (1152, 668), (1136, 632), (1116, 598), (1150, 520), (1150, 420), (1138, 365), (1118, 345), (1070, 333), (1000, 323), (974, 300), (974, -5)]])], 255)
cv2.rectangle(leg, (1100 + sh, 0), (1310 + sh, 100), 255, -1)
cv2.imwrite(G + 'crops/freeze6_mask.png', np.dstack([np.zeros((1024, 1536, 3), np.uint8), 255 - leg])); v = o.copy(); v[leg > 0] = v[leg > 0] * .5 + [0, 0, 110]; cv2.imwrite('../qc/z.jpg', v)
