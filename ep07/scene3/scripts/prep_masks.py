# Figure masks (255 = person) by GrabCut from a hand-set polygon of "surely the person" and a wider one of "maybe".   usage: prep_masks.py [key]
import cv2, numpy as np, sys
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene3/gen/'
FIG = {'ly_bounce': dict(rect=(600, 85, 980, 965), sure=[[(790, 120), (875, 115), (880, 180), (840, 225), (800, 180)], [(810, 270), (950, 260), (940, 350), (900, 440), (825, 440)], [(810, 450), (905, 450), (895, 610), (740, 580)], [(730, 610), (780, 620), (740, 690), (765, 800), (730, 700), (700, 660)], [(830, 620), (870, 620), (900, 730), (930, 860), (900, 940), (915, 860), (850, 720)], [(630, 270), (650, 265), (665, 310), (640, 300)], [(690, 320), (800, 290), (740, 355)]]),
       'ly_pale': dict(rect=(222, 0, 1410, 1024), sure=[[(640, 180), (950, 180), (960, 560), (800, 640), (660, 560)], [(560, 760), (1050, 760), (1150, 1023), (450, 1023)], [(540, 660), (400, 740), (328, 785), (262, 935), (242, 1023), (1390, 1023), (1338, 885), (1270, 782), (1040, 660), (1000, 800), (600, 800)]], no=[[(655, 445), (682, 545), (650, 515), (640, 470)], [(925, 472), (958, 468), (960, 515), (922, 512)]])}
# traced by hand on a 5x zoom: the gaps between ears, neck and collar (0 = background, 1 = person)
TRACE = {'ly_pale': [(0, [(620, 447), (628, 456), (640, 467), (649, 469), (659, 465), (672, 490), (680, 506), (684, 532), (660, 540), (620, 558)]), (1, [(650, 440), (660, 464), (649, 467), (640, 465), (633, 455)]),
                     (0, [(928, 450), (936, 452), (951, 445), (959, 437), (971, 420), (992, 420), (992, 538), (955, 523), (923, 513), (924, 490)])]}
def run(k):
    im = cv2.imread(G + k + '.png'); h, w = im.shape[:2]; d = FIG[k]; m = np.full((h, w), cv2.GC_BGD, np.uint8); x0, y0, x1, y1 = d['rect']; m[y0:y1, x0:x1] = cv2.GC_PR_BGD
    if 'maybe' in d: cv2.fillPoly(m, [np.int32(d['maybe'])], cv2.GC_PR_FGD)
    for p in d['sure']: cv2.fillPoly(m, [np.int32(p)], cv2.GC_FGD)
    for p in d.get('no', []): cv2.fillPoly(m, [np.int32(p)], cv2.GC_BGD)
    cv2.grabCut(im, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK); o = ((m == 1) | (m == 3)).astype(np.uint8); o = cv2.morphologyEx(o, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); o = cv2.morphologyEx(o, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, l, s, _ = cv2.connectedComponentsWithStats(o); o = (l == 1 + np.argmax(s[1:, 4])).astype(np.uint8); n, l, s, _ = cv2.connectedComponentsWithStats(1 - o)
    for i in range(1, n):
        if s[i, 4] < 2500: o[l == i] = 1
    for v_, p in TRACE.get(k, []): cv2.fillPoly(o, [np.int32(p)], v_)
    if k == 'ly_pale': cv2.ellipse(o, (941, 451), (10, 17), 0, 0, 360, 1, -1)          # the earring
    cv2.imwrite(G + f'layers/{k}_mask.png', o * 255); v = im.copy(); v[o == 0] = v[o == 0] // 4 + np.array([90, 0, 90], np.uint8); return np.hstack([im, v])
ks = sys.argv[1:] or list(FIG); cv2.imwrite('/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene3/qc/masks.jpg', cv2.resize(np.vstack([run(k) for k in ks]), None, fx=.6, fy=.6))
