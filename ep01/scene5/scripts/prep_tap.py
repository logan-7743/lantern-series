# Build the "tap" key from tri_locked: A Biao's free LEFT hand rotated up off the mat about the wrist (code edit,
# because the image edit lifted Logan's hand instead). The vacated mat is inpainted; the hand is pasted with a hard mask.
import cv2, numpy as np
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene5/gen/'
im = cv2.imread(G + 'tri_locked.png')
disp = [(120,170),(290,140),(420,250),(540,350),(500,385),(450,520),(330,580),(230,560),(190,440),(160,330)]
poly = np.array([(x / 2 + 380, y / 2 + 560) for x, y in disp], np.int32)
m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [poly], 255); m = cv2.dilate(m, np.ones((7, 7), np.uint8))
for ang, dy, name in ((9, -8, 'tri_tapup'), (4, -3, 'tri_tapmid')):
    R = cv2.getRotationMatrix2D((470, 665), ang, 1.0); R[1, 2] += dy
    hand = cv2.warpAffine(im, R, im.shape[1::-1], flags=cv2.INTER_LINEAR)
    m2 = cv2.warpAffine(m, R, im.shape[1::-1], flags=cv2.INTER_NEAREST)
    md = cv2.dilate(m, np.ones((15, 15), np.uint8)); hole = md
    base = cv2.inpaint(im, hole, 9, cv2.INPAINT_TELEA)
    a = cv2.GaussianBlur((cv2.erode(m2, np.ones((5, 5), np.uint8)) > 0).astype(np.float32), (0, 0), 0.8)[..., None]
    out = (hand * a + base * (1 - a)).astype(np.uint8)
    cv2.imwrite(G + name + '.png', out)
cv2.imwrite('/private/tmp/claude-501/s/204119412458/scratchpad/s5tap.jpg', np.hstack([im[560:900, 380:720], cv2.imread(G + 'tri_tapup.png')[560:900, 380:720], out[560:900, 380:720]]))

# ---- tap insert: A Biao's forearm + glove lifted off Logan's thigh (scaled up about the off-frame elbow = closer to camera), plus a soft
# contact shadow where it was. Gives the slap cycle tap_insert (down) <-> tap_insert_up (up).
ti = cv2.imread(G + 'tap_insert.png')
poly = np.array([(525, 270), (600, 175), (700, 168), (770, 178), (850, 195), (905, 250), (960, 290), (1050, 560), (1200, 640), (1536, 830),
                 (1536, 1024), (1060, 1024), (900, 700), (700, 640), (610, 615), (530, 590), (520, 540), (560, 470), (540, 380)], np.int32)
m = np.zeros(ti.shape[:2], np.uint8); cv2.fillPoly(m, [poly], 255); m = cv2.dilate(m, np.ones((7, 7), np.uint8))
for s, name in ((1.035, 'tap_insert_up'), (1.017, 'tap_insert_mid')):
    R = cv2.getRotationMatrix2D((1650, 1150), -2.0 * (s - 1) / 0.07, s)
    arm = cv2.warpAffine(ti, R, ti.shape[1::-1], flags=cv2.INTER_LINEAR)
    m2 = cv2.warpAffine(m, R, ti.shape[1::-1], flags=cv2.INTER_NEAREST)
    base = cv2.inpaint(ti, cv2.dilate(m, np.ones((15, 15), np.uint8)), 9, cv2.INPAINT_TELEA)
    sh = cv2.GaussianBlur(((m > 0) & (m2 == 0)).astype(np.float32), (0, 0), 6)[..., None] * 0.45   # contact shadow in the strip the hand left
    base = (base * (1 - sh)).astype(np.uint8)
    a = cv2.GaussianBlur((cv2.erode(m2, np.ones((5, 5), np.uint8)) > 0).astype(np.float32), (0, 0), 0.8)[..., None]
    cv2.imwrite(G + name + '.png', (arm * a + base * (1 - a)).astype(np.uint8))
cv2.imwrite('/private/tmp/claude-501/s/204119412458/scratchpad/s5tap2.jpg', cv2.resize(np.hstack([ti, cv2.imread(G + 'tap_insert_up.png')]), (1536, 512)))

# ---- tap_mat (the insert actually used): glove + forearm lifted off the canvas = scaled up about a point above the frame (closer to camera)
# and moved up, with a soft contact shadow left on the mat. Cycle tap_mat (down) <-> tap_mat_up.
tm = cv2.imread(G + 'tap_mat.png')
poly = np.array([(290, 700), (330, 820), (480, 930), (780, 945), (1010, 855), (1100, 770), (1060, 650), (1040, 520), (1010, 360), (1000, 250),
                 (1340, 0), (780, 0), (800, 120), (700, 300), (560, 450), (420, 560), (300, 640)], np.int32)
m = np.zeros(tm.shape[:2], np.uint8); cv2.fillPoly(m, [poly], 255); m = cv2.dilate(m, np.ones((9, 9), np.uint8))
R = cv2.getRotationMatrix2D((1000, -400), 0, 1.05); R[1, 2] -= 45
arm = cv2.warpAffine(tm, R, tm.shape[1::-1], flags=cv2.INTER_LINEAR)
m2 = cv2.warpAffine(m, R, tm.shape[1::-1], flags=cv2.INTER_NEAREST)
base = cv2.inpaint(tm, cv2.dilate(m, np.ones((21, 21), np.uint8)), 15, cv2.INPAINT_TELEA)
sh = cv2.GaussianBlur((m > 0).astype(np.float32), (0, 0), 25)[..., None] * 0.45; sh[:500] = 0
base = (base * (1 - sh)).astype(np.uint8)
a = cv2.GaussianBlur((cv2.erode(m2, np.ones((5, 5), np.uint8)) > 0).astype(np.float32), (0, 0), 0.8)[..., None]
cv2.imwrite(G + 'tap_mat_up.png', (arm * a + base * (1 - a)).astype(np.uint8))
cv2.imwrite('/private/tmp/claude-501/s/204119412458/scratchpad/s5tap3.jpg', cv2.resize(np.hstack([tm, cv2.imread(G + 'tap_mat_up.png')]), (1536, 512)))
