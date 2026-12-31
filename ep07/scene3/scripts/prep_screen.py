# The dark screen area of a drawing by flood fill from seeds (its colour is flat) -> "everything else" = mask for ui7.wall_on.  gen/layers/<k>_mask.png (255 = not screen).  usage: prep_screen.py
import numpy as np, cv2, sys
from PIL import Image
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene3/gen/'
SEED = {'fam': ([(400, 200), (1200, 200), (400, 430), (1200, 430), (300, 530), (1200, 530), (400, 700), (1200, 700), (250, 620), (1300, 620), (600, 408), (960, 408), (1200, 490), (1150, 490), (190, 530), (1010, 645), (1000, 610), (195, 560)], 13), 'lg_salute': ([(300, 150), (1250, 150), (300, 420), (1250, 420), (300, 520), (1250, 520), (300, 600), (1250, 600), (400, 150), (400, 460), (400, 560), (400, 665), (1150, 150), (1150, 460), (1150, 560), (1150, 665), (620, 300), (660, 372), (940, 300), (900, 372), (1000, 372), (690, 330), (870, 330), (530, 160), (1047, 160), (400, 715), (1150, 715), (560, 340), (1000, 330)], 17)}
BODY = {'fam': [(666, 238), (690, 300), (700, 330), (838, 322), (858, 262), (862, 222), (840, 190), (760, 170), (690, 195)],
        'lg_salute': [(720, 360), (714, 380), (640, 402), (600, 421), (569, 451), (551, 491), (543, 520), (640, 560), (655, 640), (648, 750), (895, 750), (890, 640), (900, 570), (1013, 532), (1007, 506), (992, 461), (962, 421), (922, 397), (855, 380), (845, 360)]}      # dark hair / black rashguard, same tone as the screen: measured outlines
if __name__ == '__main__':
    for k, (ss, tol) in SEED.items():
        im = cv2.imread(G + k + '.png'); h, w = im.shape[:2]; b = cv2.GaussianBlur(im, (0, 0), 0.8); m = np.zeros((h + 2, w + 2), np.uint8)
        if k in BODY: bb = np.zeros((h, w), np.uint8); cv2.fillPoly(bb, [np.int32(BODY[k])], 1); m[1:-1, 1:-1] = bb
        for s in ss:
            if im[s[1], s[0]].max() < 110: cv2.floodFill(b, m, s, 0, (tol,) * 3, (tol,) * 3, 4 | (255 << 8) | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE)
        f = np.where(m[1:-1, 1:-1] == 255, 255, 0).astype(np.uint8); f = cv2.morphologyEx(f, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); f = cv2.dilate(f, np.ones((5, 5), np.uint8))
        Image.fromarray(255 - f).save(G + f'layers/{k}_mask.png'); pv = im.copy(); pv[f > 0] = (60, 200, 60); cv2.imwrite('/private/tmp/claude-501/s/727487045136/scratchpad/e7s3/' + k + '_scr.jpg', pv)
