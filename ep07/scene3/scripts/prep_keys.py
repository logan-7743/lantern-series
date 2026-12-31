# Code repairs on the drawings (raw copy kept small: only the changed file).   usage: prep_keys.py
#   the gold barrel painted on HIS LEFT temple arm by the model -> frame grey;  ins_arm mirrored (it was drawn as a left hand; nothing readable is in the picture)
import numpy as np, cv2, os, sys, json
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene3/gen/'
UNGOLD = {'lg_corner': [(580, 238, 612, 264)], 'lg_think': [(528, 352, 572, 392)]}
DONE = G + 'layers/keys_done.json'; done = json.load(open(DONE)) if os.path.exists(DONE) else []
for k, bs in UNGOLD.items():
    if k in done: continue
    im = cv2.imread(G + k + '.png').astype(np.float32)
    for x0, y0, x1, y1 in bs:
        s = im[y0:y1, x0:x1]; hsv = cv2.cvtColor((s / 255), cv2.COLOR_BGR2HSV); m = (((hsv[..., 0] > 32) & (hsv[..., 0] < 62) & (hsv[..., 1] > 0.52))).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(m)
        if n > 1: m = (l == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
        a = cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 0.6)[..., None]; lum = s.mean(2, keepdims=True); im[y0:y1, x0:x1] = s * (1 - a) + (lum * 0.22 + np.array([26, 20, 18], np.float32)) * a; print(k, int(m.sum()), 'px')
    cv2.imwrite(G + k + '.png', im.astype(np.uint8)); done.append(k)
if 'ins_arm' not in done and os.path.exists(G + 'ins_arm.png'): cv2.imwrite(G + 'ins_arm.png', cv2.imread(G + 'ins_arm.png')[:, ::-1]); done.append('ins_arm')
json.dump(done, open(DONE, 'w'))
# the gold rivet and collar at HER LEFT hinge -> frame grey (gold belongs at the wearer's right temple only).  Boxes measured on an 8x zoom.
HINGE = {'si_on': [(612, 294, 620, 300), (621, 291, 626, 302)], 'si_shock': [(626, 250, 634, 257), (635, 248, 639, 261)]}
for k, bs in HINGE.items():
    if k + '_hinge' in done: continue
    im = cv2.imread(G + k + '.png').astype(np.float32); m = np.zeros(im.shape[:2], np.float32)
    for x0, y0, x1, y1 in bs: m[y0:y1, x0:x1] = 1
    a = cv2.GaussianBlur(m, (0, 0), .5)[..., None]; cv2.imwrite(G + k + '.png', (im * (1 - a) + np.array([60, 56, 54], np.float32) * a).astype(np.uint8)); done.append(k + '_hinge')
json.dump(done, open(DONE, 'w'))
