# Code repairs on the drawings: gen/raw/<k>.png (as delivered) -> gen/<k>.png.   usage: prep_keys.py [keys...]
# The image model draws the slap mark as thin scratches, and in three-quarter views on the wrong cheek.  ERASE removes red streaks inside a box; PRINT draws the
# flat, soft-edged print of four short fingers (ep06/ref/README.md) at a measured place; LINE is the red line across the thin spy's forehead.
import sys, os, shutil
import numpy as np, cv2
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/scene4/gen/'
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
def redline(im, pts, w=2.2, a=0.75):
    m = np.zeros(im.shape[:2], np.float32); cv2.polylines(m, [np.int32(np.array(pts) * 8)], False, 1.0, max(1, int(round(w))), cv2.LINE_AA, 3); m = cv2.GaussianBlur(m, (0, 0), 0.6)[..., None] * a
    im[:] = np.clip(im * (1 - m) + np.array([48, 40, 176], np.float32) * m, 0, 255).astype(np.uint8)
FIX = {
 'trio': lambda im: (erase(im, (366, 332, 402, 376)), printmark(im, 453, 352, 15, -60, 0.55, 0.6, [(444, 335), (461, 335), (461, 372), (446, 372)]), redline(im, [(1099, 263), (1108, 261), (1117, 262)], 2)),
 'land': lambda im: (erase(im, (812, 580, 848, 632)), printmark(im, 829, 605, 34, -52)),
 'teach': lambda im: (erase(im, (800, 258, 836, 312)), printmark(im, 817, 285, 35, -55)),
 'spies': lambda im: wipe(im, [[(538, 269), (533, 263), (535, 256), (540, 252.5), (548, 251), (556, 252), (569, 256)], [(556, 253), (561, 261), (562, 270)]]),
}
if __name__ == '__main__':
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fixes.py')).read()) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fixes.py')) else None
    for k in sys.argv[1:] or list(FIX):
        if not os.path.exists(G + f'raw/{k}.png'): shutil.copy(G + f'{k}.png', G + f'raw/{k}.png')
        im = cv2.imread(G + f'raw/{k}.png'); FIX[k](im); cv2.imwrite(G + f'{k}.png', im); print('fixed', k)
