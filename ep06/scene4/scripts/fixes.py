# exec'd by prep_keys.py: measured repairs for the second and third batch of drawings
def clean(im, *boxes):                                                       # maker's-name scribbles on cameras and pockets
    m = np.zeros(im.shape[:2], np.uint8)
    for (x0, y0, x1, y1) in boxes: m[y0:y1, x0:x1] = 1
    im[:] = cv2.inpaint(im, m, 4, cv2.INPAINT_TELEA)
def tiny_monkey(im):                                                         # the speck on the far roof, carried over from the same view in 'trio' (28 px wide)
    src = cv2.imread(G + 'raw/trio.png'); m = np.zeros(im.shape[:2], np.uint8); cv2.circle(m, (829, 231), 7, 1, -1); cv2.fillPoly(m, [np.int32([(823, 237), (835, 237), (841, 246), (842, 262), (819, 262), (818, 248)])], 1)
    M = np.float32([[1, 0, -2], [0, 1, -11]]); a = cv2.GaussianBlur(cv2.warpAffine(m, M, (1536, 1024)).astype(np.float32), (0, 0), 0.6)[..., None]; s = cv2.warpAffine(src, M, (1536, 1024)); im[:] = (im * (1 - a) + s * a).astype(np.uint8)
def gold(im, x, y, s, ang):
    m = np.zeros((*im.shape[:2], 3), np.uint8); a = np.zeros(im.shape[:2], np.float32); c, n = np.cos(np.radians(ang)), np.sin(np.radians(ang)); p = lambda d: tuple(int(v * 8) for v in (x + c * d, y + n * d))
    cv2.line(a, p(-s / 2), p(s / 2), 1.0, max(3, int(s * 0.3)), cv2.LINE_AA, 3); a = cv2.GaussianBlur(a, (0, 0), 0.4)[..., None]; im[:] = (im * (1 - a) + np.array([52, 146, 200]) * a).astype(np.uint8)
S0 = FIX['spies']
FIX.update({
 'spies': lambda im: (S0(im), clean(im, (468, 694, 498, 707), (520, 708, 542, 719), (1100, 681, 1122, 693), (530, 714, 538, 720))),
 'lookup': lambda im: (erase(im, (303, 314, 320, 348), 4, 3, 99), printmark(im, 309, 334, 24, -72, 0.6)),
 'grab': lambda im: (erase(im, (326, 276, 366, 320)), printmark(im, 418, 274, 15, -60, 0.55, 0.6, [(411, 258), (428, 262), (427, 292), (414, 290)])),
 'point': lambda im: (erase(im, (580, 234, 602, 270)), printmark(im, 591, 251, 30, -58, 0.8)),
 'whisper': lambda im: (erase(im, (370, 274, 402, 318)), printmark(im, 386, 295, 29, -50), clean(im, (1194, 636, 1214, 644)), tiny_monkey(im)),
 'wedge': lambda im: (erase(im, (778, 388, 832, 448)), printmark(im, 806, 416, 42, -52)),
 'phone': lambda im: (erase(im, (742, 474, 850, 616), 5, 9), printmark(im, 796, 545, 92, -42)),
 'mpov2': lambda im: (erase(im, (550, 308, 576, 334)), printmark(im, 622, 327, 18, -60, 0.6)),
 'ask': lambda im: clean(im, (912, 882, 954, 898)),
 'up': lambda im: clean(im, (1243, 610, 1272, 630)),
 'tilt': lambda im: clean(im, (626, 960, 690, 978)),
 'doors': lambda im: gold(im, 955, 249, 12, 14),
})
