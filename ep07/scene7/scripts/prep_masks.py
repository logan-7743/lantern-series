# Silhouettes of the six monkeys in troop_a / troop_b (for the gold outlines): GrabCut seeded from a measured box + body ellipse.  -> gen/layers/<k>_mask.png (labels 1-6)
import numpy as np, cv2, sys
from PIL import Image
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene7/gen/'
BOX = {'troop_a': [(702, 24, 842, 240), (286, 160, 424, 374), (1116, 182, 1254, 364), (1200, 474, 1310, 618), (40, 510, 204, 702), (704, 682, 916, 948)],
       'troop_b': [(700, 22, 840, 240), (286, 158, 420, 376), (1128, 178, 1258, 380), (1198, 472, 1312, 618), (38, 504, 196, 700), (704, 682, 908, 948)]}
if __name__ == '__main__':
    for k, bs in BOX.items():
        im = cv2.imread(G + k + '.png'); lab = np.zeros(im.shape[:2], np.uint8); pv = im.copy()
        for i, (x0, y0, x1, y1) in enumerate(bs):
            p = 40; X0, Y0 = max(0, x0 - p), max(0, y0 - p); sub = im[Y0:y1 + p, X0:x1 + p].copy(); m = np.full(sub.shape[:2], cv2.GC_BGD, np.uint8)
            bx, by, bw, bh = x0 - X0, y0 - Y0, x1 - x0, y1 - y0; m[by:by + bh, bx:bx + bw] = cv2.GC_PR_FGD
            f = np.zeros_like(m); cv2.ellipse(f, (bx + bw // 2, by + int(bh * .58)), (int(bw * .3), int(bh * .32)), 0, 0, 360, 1, -1); m[f > 0] = cv2.GC_FGD
            cv2.grabCut(sub, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_MASK)
            g = ((m == 1) | (m == 3)).astype(np.uint8); g = cv2.morphologyEx(cv2.morphologyEx(g, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
            n, l, st, _ = cv2.connectedComponentsWithStats(g); g = (l == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
            cs, _ = cv2.findContours(g, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); g[:] = 0; cv2.drawContours(g, cs, -1, 1, -1)
            lab[Y0:Y0 + g.shape[0], X0:X0 + g.shape[1]][g > 0] = i + 1
            cv2.drawContours(pv, cs, -1, (60, 200, 255), 2, offset=(X0, Y0))
        Image.fromarray(lab).save(G + f'layers/{k}_mask.png'); cv2.imwrite(sys.argv[1] + k + '_mk.jpg', pv)
