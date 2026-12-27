# v3 slip keys: align asst_slip1/2 to asst_walk (one global homography on the shared background = same camera), then
# person(+cup/tray/puddle) masks from where each key differs from BOTH others.  -> gen/asst_slip{1,2}a.png, layers/m_asst_{walk,slip1,slip2}.png
import numpy as np, cv2
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene3/gen/'
rd = lambda k: cv2.imread(G + k + '.png')
W0 = rd('asst_walk'); fgw = cv2.imread(G + 'layers/fg_asst_walk.png', 0)
orb = cv2.ORB_create(6000)
def align(k):
    im = rd(k); fg = cv2.imread(G + f'layers/fg_{k}.png', 0)
    m1 = (cv2.dilate(fgw, np.ones((41, 41))) == 0).astype(np.uint8) * 255; m1[700:] = 0   # bg only, no floor reflections
    m2 = (cv2.dilate(fg, np.ones((41, 41))) == 0).astype(np.uint8) * 255; m2[700:] = 0
    k1, d1 = orb.detectAndCompute(cv2.cvtColor(W0, cv2.COLOR_BGR2GRAY), m1)
    k2, d2 = orb.detectAndCompute(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), m2)
    mt = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(d2, d1)
    p2 = np.float32([k2[m.queryIdx].pt for m in mt]); p1 = np.float32([k1[m.trainIdx].pt for m in mt])
    Hm, inl = cv2.findHomography(p2, p1, cv2.RANSAC, 2.0)
    c = np.float32([[0, 0], [1536, 0], [1536, 1024], [0, 1024]]).reshape(-1, 1, 2)
    print(k, 'inliers', int(inl.sum()), 'corner shift px', np.abs(cv2.perspectiveTransform(c, Hm) - c).max().round(1))
    out = cv2.warpPerspective(im, Hm, (1536, 1024), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    cv2.imwrite(G + k + 'a.png', out); return out
S1, S2 = align('asst_slip1'), align('asst_slip2')
def d(a, b):
    x = cv2.GaussianBlur(np.abs(a.astype(np.float32) - b.astype(np.float32)).max(2), (0, 0), 2.0)
    return x > 28
def clean(m, keep=600):
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    out = np.zeros_like(m)
    for i in range(1, n):
        if st[i, 4] >= keep: out[lab == i] = 1
    # fill holes
    ff = out.copy() * 255; h, w = ff.shape; msk = np.zeros((h + 2, w + 2), np.uint8); cv2.floodFill(ff, msk, (0, 0), 128)
    out[ff == 0] = 1
    return out * 255
for name, a, b, c in (('walk', W0, S1, S2), ('slip1', S1, W0, S2), ('slip2', S2, W0, S1)):
    m = clean(d(a, b) & d(a, c))
    cv2.imwrite(G + f'layers/m_asst_{name}.png', m); print(name, 'mask px', int((m > 0).sum()))
# combine: depth silhouette above the floor line (minus what is foreground in all three = chairs/table), diff mask on the floor (shoes, cup, puddle, tray)
FL = 690
dw = cv2.imread(G + 'layers/fg_asst_walk.png', 0) > 127
d1 = cv2.imread(G + 'layers/fg_asst_slip1a.png', 0) > 127
d2 = cv2.imread(G + 'layers/fg_asst_slip2a.png', 0) > 127
common = cv2.erode((dw & d1 & d2).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
yy = np.arange(1024)[:, None] < FL
BOX = {'walk': [(320, 690, 700, 920)], 'slip1': [(590, 690, 760, 940)],
       'slip2': [(190, 690, 890, 930), (880, 720, 1250, 935)]}   # floor parts that belong to him (shoes, tray, cup + puddle), x0 y0 x1 y1 (walk px)
for name, dk in (('walk', dw), ('slip1', d1), ('slip2', d2)):
    df = cv2.imread(G + f'layers/m_asst_{name}.png', 0) > 127
    bx = np.zeros_like(df)
    for x0, y0, x1, y1 in BOX[name]: bx[y0:y1, x0:x1] = True
    m = (dk & ~common & yy) | (df & ~yy & bx)
    m = clean(m, 400)
    cv2.imwrite(G + f'layers/m_asst_{name}.png', m); print(name, 'final mask px', int((m > 0).sum()))
# GrabCut refinement inside each figure's box (dark trousers on the dark floor are missed by the depth/diff masks)
FIG = {'walk': (130, 20, 780, 930), 'slip1': (250, 40, 1300, 950), 'slip2': (190, 330, 1260, 940)}
for name, img in (('walk', W0), ('slip1', S1), ('slip2', S2)):
    m0 = cv2.imread(G + f'layers/m_asst_{name}.png', 0) > 127
    x0, y0, x1, y1 = FIG[name]
    gc = np.full(m0.shape, cv2.GC_BGD, np.uint8)
    gc[y0:y1, x0:x1] = cv2.GC_PR_BGD
    gc[(cv2.dilate(m0.astype(np.uint8), np.ones((25, 25), np.uint8)) > 0) & (gc == cv2.GC_PR_BGD)] = cv2.GC_PR_FGD
    gc[cv2.erode(m0.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0] = cv2.GC_FGD
    bg, fgm = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut(img, gc, None, bg, fgm, 6, cv2.GC_INIT_WITH_MASK)
    m = ((gc == cv2.GC_FGD) | (gc == cv2.GC_PR_FGD))
    m = clean(m, 400)
    cv2.imwrite(G + f'layers/m_asst_{name}.png', m); print(name, 'grabcut mask px', int((m > 0).sum()))
# floor clean-up: below the floor line keep only neutral (grey/black/white) pixels = trousers, shoes, tray, cup; plus the puddle box in slip2.
# Remove the chair slip1's GrabCut grabbed; drop small islands.
def clean_nofill(m, keep):
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    out = np.zeros_like(m)
    for i in range(1, n):
        if st[i, 4] >= keep: out[lab == i] = 255
    return out
for name, img in (('walk', W0), ('slip1', S1), ('slip2', S2)):
    m = cv2.imread(G + f'layers/m_asst_{name}.png', 0) > 127
    f = img.astype(np.float32) / 255; b, g, r = f[..., 0], f[..., 1], f[..., 2]
    neutral = (np.abs(r - b) < 0.07) & (np.abs(g - b) < 0.07)
    neutral = cv2.morphologyEx(neutral.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)) > 0
    floor = np.zeros_like(m); floor[{'walk': 690, 'slip1': 700, 'slip2': 820}[name]:] = True
    blue = cv2.dilate(((b - r) > 0.08).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0     # window reflections on the floor; he has no blue
    keep = (~floor | neutral) & ~blue
    if name == 'slip2': keep[760:935, 900:1250] = True
    if name == "slip1": m[380:700, 1000:1210] = False; m[590:700, 930:1210] = False
    if name == "slip2": m[560:772, 190:282] = False; m[560:672, 536:700] = False; m[905:, 190:560] = False
    m = clean_nofill(m & keep, 3000)
    cv2.imwrite(G + f'layers/m_asst_{name}.png', m); print(name, 'final', int((m > 0).sum()))
