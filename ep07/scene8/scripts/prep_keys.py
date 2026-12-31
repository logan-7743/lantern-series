# Code repairs on the drawings: gen/raw/<k>.png (as delivered) -> gen/<k>.png.   usage: prep_keys.py [keys...]
# The image model draws the slap mark as thin scratches, and in three-quarter views on the wrong cheek.  ERASE removes red streaks inside a box; PRINT draws the
# flat, soft-edged print of four short fingers (ep07/ref/README.md) at a measured place; LINE is the red line across the thin spy's forehead.
import sys, os, shutil
import numpy as np, cv2
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene8/gen/'
def erase(im, box, thr=6, grow=5, dark=7):
    """red streaks (a* well above the local skin) inside the box -> inpainted from the skin around them, then the box is very lightly smoothed."""
    x0, y0, x1, y1 = box; p = 14; X0, Y0, X1, Y1 = x0 - p, y0 - p, x1 + p, y1 + p; sub = im[Y0:Y1, X0:X1].copy()
    lab = cv2.cvtColor(sub, cv2.COLOR_BGR2LAB).astype(np.float32); a = lab[..., 1]; base = np.median(np.r_[a[:p].ravel(), a[-p:].ravel(), a[:, :p].ravel()])
    Lm = cv2.GaussianBlur(lab[..., 0], (0, 0), 7); m = ((a > base + thr) | (lab[..., 0] < Lm - dark)).astype(np.uint8); m[:p] = 0; m[-p:] = 0; m[:, :p] = 0; m[:, -p:] = 0
    m = cv2.dilate(m, np.ones((grow, grow), np.uint8)); im[Y0:Y1, X0:X1] = cv2.inpaint(sub, m, 5, cv2.INPAINT_TELEA)
def printmark(im, cx, cy, s, ang, squash=1.0, a=0.62, clip=None):
    """four short fat finger pads side by side; s = length of the print across the four fingers (source px), ang = direction the fingers point (deg), squash = foreshortening across the cheek."""
    Z = 6; n = int(s * 2.4) * Z; m = np.zeros((n, n), np.float32); c = n / 2; f = s / 4.0
    for i, (ln, off) in enumerate(((0.92, 0.10), (1.10, 0.0), (1.06, 0.02), (0.80, 0.14))):
        v = (i - 1.5) * f * 1.02; L = s * 0.62 * ln
        p0 = np.array([-L / 2 + off * s * 0.3, v]); p1 = np.array([L / 2, v]); t = np.radians(ang); R = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
        q0, q1 = R @ p0, R @ p1; q0[0] *= squash; q1[0] *= squash
        cv2.line(m, tuple(int(x) for x in q0 * Z + c), tuple(int(x) for x in q1 * Z + c), 1.0, int(f * 0.64 * Z * (0.5 + 0.5 * squash)), cv2.LINE_AA)
    m = cv2.GaussianBlur(m, (0, 0), 0.036 * s * Z); k = n // Z; m = cv2.resize(m, (k, k), interpolation=cv2.INTER_AREA)
    x0, y0 = int(round(cx - k / 2)), int(round(cy - k / 2)); full = np.zeros(im.shape[:2], np.float32); full[y0:y0 + k, x0:x0 + k] = m
    if clip is not None: c_ = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(c_, [np.int32(clip)], 1); full *= cv2.GaussianBlur(c_.astype(np.float32), (0, 0), 0.7)
    I = im.astype(np.float32) / 255; tint = I * np.array([0.52, 0.50, 0.96], np.float32) + np.array([0.05, 0.05, 0.06], np.float32)          # BGR: a flat red multiplied onto the skin
    al = (full * a)[..., None]; im[:] = np.clip((I * (1 - al) + tint * al) * 255 + 0.5, 0, 255).astype(np.uint8)
def wipe(im, lines, w=5):
    m = np.zeros(im.shape[:2], np.uint8)
    for l in lines: cv2.polylines(m, [np.int32(np.array(l) * 8)], False, 1, w, cv2.LINE_8, 3)
    im[:] = cv2.inpaint(im, m, 3, cv2.INPAINT_TELEA)
def stroke(shape, pts, w):                                                   # antialiased (cv2 only smooths lines on 8-bit images)
    Z = 4; m = np.zeros((shape[0] * Z, shape[1] * Z), np.uint8); cv2.polylines(m, [np.int32(np.array(pts) * Z)], False, 255, max(1, int(round(w * Z))), cv2.LINE_AA)
    return cv2.resize(m, (shape[1], shape[0]), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
def redline(im, pts, w=1.6, a=0.7):
    m = stroke(im.shape[:2], pts, w) * a; im[:] = np.clip(im * (1 - m) + np.array([60, 52, 176], np.float32) * m, 0, 255).astype(np.uint8)
def gold(im, x, y, s, ang, w=3.4, col=(52, 132, 178)):
    c, n = np.cos(np.radians(ang)), np.sin(np.radians(ang)); p = lambda d: (x + c * d, y + n * d)
    for ww, cc in ((w + 1.4, (24, 34, 44)), (w, col)): m = stroke(im.shape[:2], [p(-s / 2), p(s / 2)], ww); im[:] = (im * (1 - m) + np.array(cc) * m).astype(np.uint8)
    for d in (-0.25, 0.0, 0.25): q = p(d * s); m = stroke(im.shape[:2], [(q[0] - n * w / 2, q[1] + c * w / 2), (q[0] + n * w / 2, q[1] - c * w / 2)], 0.6) * 0.6; im[:] = (im * (1 - m) + np.array((30, 70, 100)) * m).astype(np.uint8)
def ungold(im, box):                                                         # stray gold on the wrong temple arm -> the frame's dark grey, shading kept
    x0, y0, x1, y1 = box; s = im[y0:y1, x0:x1].astype(np.float32); h = cv2.cvtColor(im[y0:y1, x0:x1], cv2.COLOR_BGR2LAB).astype(np.float32)
    m = cv2.GaussianBlur((h[..., 2] > UG).astype(np.float32), (0, 0), 0.7)[..., None]; g = s.mean(2, keepdims=True) * 0.42 * np.array([1.12, 1.0, 0.95]); im[y0:y1, x0:x1] = (s * (1 - m) + g * m).astype(np.uint8)
UG = 158
def erase_k(im, box, *a, keep=80):
    """erase, then put back the drawing's own dark lines (the glasses frame) inside the box."""
    raw = im.copy(); erase(im, box, *a); x0, y0, x1, y1 = [v + d for v, d in zip(box, (-14, -14, 14, 14))]; r = raw[y0:y1, x0:x1]
    m = ((cv2.cvtColor(r, cv2.COLOR_BGR2GRAY) < keep) & (r[..., 2].astype(int) - r[..., 0] < 45)).astype(np.uint8); m[y0 * 0 + 14 + 12:, :m.shape[1] - 20] = 0; m = cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 0.6)[..., None]
    im[y0:y1, x0:x1] = (im[y0:y1, x0:x1] * (1 - m) + r * m).astype(np.uint8)
def door_props(im, lock, k, occ, env=True, gain=1.0):
    """the cap and the envelope of gen/door.png on the same handle in a smaller view of the door, BEHIND the figure (occ = the figure's outline).  lock = the keyhole here, k = scale."""
    D = cv2.imread(G + 'raw/door.png' if os.path.exists(G + 'raw/door.png') else G + 'door.png'); Z = 3; h, w = im.shape[:2]
    cap = [(955, 540), (978, 488), (992, 488), (1012, 548), (1040, 580), (1054, 640), (1052, 690), (1030, 765), (1018, 840), (985, 893), (930, 903), (870, 886), (850, 862), (856, 770), (838, 690), (838, 640), (862, 592), (900, 556)]; en = [(1040, 462), (1156, 500), (1079, 741), (1020, 720), (1013, 552)]
    m = np.zeros(D.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(cap)], 255)
    if env: cv2.fillPoly(m, [np.int32(en)], 255)
    M = np.float32([[k, 0, lock[0] - 976 * k], [0, k, lock[1] - 360 * k]]); b = cv2.warpAffine(cv2.GaussianBlur(D, (0, 0), 0.4 / k), M, (w, h)); a = cv2.warpAffine(cv2.GaussianBlur(m, (0, 0), 0.4 / k), M, (w, h)).astype(np.float32) / 255
    o = np.zeros((h, w), np.uint8); cv2.fillPoly(o, [np.int32(occ)], 1); a = (a * (1 - o))[..., None]; im[:] = np.clip(im * (1 - a) + b * gain * a, 0, 255).astype(np.uint8)
def last_(im):
    ungold(im, (432, 265, 441, 277)); door_props(im, (958, 507), 0.45, [(808, 487), (854, 510), (892, 526), (908, 541), (920, 567), (931, 599), (936, 637), (937, 675), (935, 1024), (300, 1024), (300, 487)], False, 0.75)
FIX = {
 'last': last_,
 'logan_chair': lambda im: ungold(im, (860, 312, 886, 334)),
 'phone_face_call': lambda im: door_props(im, (1118, 392), 0.41, [(1000, 490), (1036, 534), (1100, 553), (1150, 582), (1180, 640), (1180, 1024), (900, 1024)], True, 0.62),      # rows 5: before the envelope is taken
 'siyu_saw': lambda im: door_props(im, (556, 486), 0.47, [(800, 0), (742, 330), (690, 420), (660, 600), (640, 1024), (1536, 1024), (1536, 0)], False, 0.85),      # the cap is back on the handle behind her
 'pocket': lambda im: door_props(im, (518, 585), 0.345, [(556, 560), (572, 660), (560, 740), (552, 1024), (1536, 1024), (1536, 0), (420, 430), (420, 530)], False, 0.9),
}
SRC = {'phone_face_call': 'phone_face'}
if __name__ == '__main__':
    for k in sys.argv[1:] or list(FIX):
        s_ = SRC.get(k, k)
        if not os.path.exists(G + f'raw/{s_}.png'): shutil.copy(G + f'{s_}.png', G + f'raw/{s_}.png')
        im = cv2.imread(G + f'raw/{s_}.png'); FIX[k](im); cv2.imwrite(G + f'{k}.png', im); print('fixed', k)
