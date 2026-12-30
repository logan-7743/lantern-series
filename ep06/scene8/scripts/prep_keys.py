# Code repairs on the drawings: gen/raw/<k>.png (as delivered) -> gen/<k>.png.   usage: prep_keys.py [keys...]
# The image model draws the slap mark as thin scratches, and in three-quarter views on the wrong cheek.  ERASE removes red streaks inside a box; PRINT draws the
# flat, soft-edged print of four short fingers (ep06/ref/README.md) at a measured place; LINE is the red line across the thin spy's forehead.
import sys, os, shutil
import numpy as np, cv2
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/scene8/gen/'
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
FIX = {
 'wide': lambda im: (erase(im, (520, 141, 534, 164), 3, 3, 99), gold(im, 528, 127, 7, 24, 2.4)),                                   # his right cheek is clean; we see his right temple
 'logan_face': lambda im: (erase_k(im, (812, 336, 854, 406), 6, 5, 99), printmark(im, 834, 370, 42, -52, 0.85), gold(im, 613, 304, 10, 84, 4.0), ungold(im, (842, 274, 858, 288))),
 'reflection': lambda im: (erase(im, (902, 402, 962, 492), 2.5, 7, 99), printmark(im, 730, 462, 50, 52 - 180, 0.75, 0.8)),         # mirrored: the print is on the viewer's left
 'away': lambda im: (erase_k(im, (820, 214, 836, 250), 6, 3, 99), printmark(im, 828, 234, 20, -60, 0.6, 0.6, [(812, 216), (838, 216), (838, 240), (828, 256), (812, 256)]), gold(im, 675, 188, 9, 50, 3.0)),
 'spies': lambda im: redline(im, [(928, 270.5), (944, 269.5), (961, 268)]),
}
if __name__ == '__main__':
    for k in sys.argv[1:] or list(FIX):
        if not os.path.exists(G + f'raw/{k}.png'): shutil.copy(G + f'{k}.png', G + f'raw/{k}.png')
        im = cv2.imread(G + f'raw/{k}.png'); FIX[k](im); cv2.imwrite(G + f'{k}.png', im); print('fixed', k)
