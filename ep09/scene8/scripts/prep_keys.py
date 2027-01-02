# Code repairs on the drawings: gen/raw/<k>.png (as delivered) -> gen/<k>.png.   usage: prep_keys.py [keys...]
import os as _os
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep09/sceneN/scripts/
import sys, os, shutil
import numpy as np, cv2
G = _R + '/ep09/scene8/gen/'
def spots(im, pts):
    """small drops of sweat the model added (the board's face has them): inpainted from the skin around."""
    m = np.zeros(im.shape[:2], np.uint8)
    for x, y, rx, ry in pts: cv2.ellipse(m, (int(x), int(y)), (rx, ry), 0, 0, 360, 255, -1)
    im[:] = cv2.inpaint(im, m, 3, cv2.INPAINT_TELEA)
def mark(im, x, y, r, wipe=True, seed=3, rx=1.55, ang=-12, k=0.8):
    """the red mark of row 9: the model draws a perfect disc.  The disc is closed from the skin round it, then an uneven, soft-edged flush (a glove on a forehead) is laid on the clean skin.  x, y, r measured on the drawing."""
    h, w = im.shape[:2]
    if wipe: m = np.zeros((h, w), np.uint8); cv2.circle(m, (int(x), int(y)), int(r * 1.28), 255, -1); im[:] = cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA)
    n = np.random.default_rng(seed).normal(0, 1, (h // 4 + 1, w // 4 + 1)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), max(.8, r / 9)), (w, h)); n /= n.std()
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); c, s_ = np.cos(np.radians(ang)), np.sin(np.radians(ang)); u = ((xx - x) * c + (yy - y) * s_) / (r * rx); v = (-(xx - x) * s_ + (yy - y) * c) / (r * .92); d = np.sqrt(u * u + v * v) + .10 * n
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); skin = cv2.GaussianBlur(((hsv[..., 2] > 70) & ((hsv[..., 0] < 22) | (hsv[..., 0] > 165))).astype(np.float32), (0, 0), 1.2)
    a = np.clip((1.12 - d) / .75, 0, 1) * skin * .85 * k; f = im.astype(np.float32); t = f * np.float32([.70, .66, 1.06]); im[:] = np.clip(f * (1 - a[..., None]) + t * a[..., None], 0, 255).astype(np.uint8)
def two_(im): mark(im, 989, 208, 9, rx=1.5)
def wide_(im): spots(im, [(1322, 511, 5, 7), (1314, 490, 2, 3)]); mark(im, 1307, 487, 5, rx=1.3)
def lface_(im): mark(im, 731, 364, 35)
def lhear_(im): mark(im, 1007, 251, 15)
def stand_(im): mark(im, 698, 151, 10, rx=1.3)
def siyudoor_(im):
    """the model hung HATS on the wall: that strip of wall is taken from the wide drawing of this same scene (the same wall, the same camera side, the twelve pairs of gloves), its light matched.  And a stray dark stick in her left hand (the glasses lie on the table) is closed."""
    wd = cv2.imread(G + 'wide.png'); src = np.float32([[6, 300], [466, 420], [466, 560], [6, 600]]); dst = np.float32([[6, 262], [474, 398], [474, 548], [6, 592]])
    M = cv2.getPerspectiveTransform(src, dst); h, w = im.shape[:2]; p = cv2.warpPerspective(wd, M, (w, h)).astype(np.float32); m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.int32([[-40, 278], [470, 405], [470, 540], [-40, 560]])], 255)
    ring = (cv2.dilate(m, np.ones((31, 31), np.uint8)) > 0) & (m == 0); ring[:, 470:] = False; p *= (np.median(im[ring], 0) + 1) / (np.median(p[ring], 0) + 1); a = cv2.GaussianBlur(m, (0, 0), 9).astype(np.float32)[..., None] / 255; a[:, 476:] = 0
    im[:] = np.clip(im * (1 - a) + p * a, 0, 255).astype(np.uint8)
    q = np.zeros((h, w), np.uint8); cv2.fillPoly(q, [np.int32([[916, 708], [936, 706], [966, 698], [972, 704], [964, 722], [940, 726], [918, 720]])], 255); im[:] = cv2.inpaint(im, q, 4, cv2.INPAINT_TELEA)
def lsay_(im): mark(im, 1014, 280, 32)
def stay_(im):
    """the model hung cloth BAGS on the wall: gloves from the wide drawing instead, up to his shoulder; and the mark softened."""
    wd = cv2.imread(G + 'wide.png'); src = np.float32([[6, 300], [300, 377], [300, 571], [6, 600]]); dst = np.float32([[-10, 268], [310, 390], [310, 548], [-10, 566]])
    h, w = im.shape[:2]; p = cv2.warpPerspective(wd, cv2.getPerspectiveTransform(src, dst), (w, h), borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.int32([[-40, 290], [60, 296], [306, 388], [306, 418], [286, 436], [256, 462], [240, 500], [233, 540], [-40, 540]])], 255)
    ring = (cv2.dilate(m, np.ones((25, 25), np.uint8)) > 0) & (m == 0); ring[:, 232:] = False; p *= (np.median(im[ring], 0) + 1) / (np.median(p[ring], 0) + 1)
    a = cv2.GaussianBlur(cv2.erode(m, np.ones((5, 5), np.uint8)), (0, 0), 3).astype(np.float32)[..., None] / 255; im[:] = np.clip(im * (1 - a) + p * a, 0, 255).astype(np.uint8)
    mark(im, 463, 318, 7, rx=1.3)
def tlbowl_(im): spots(im, [(680, 428, 4, 8)])
FIX = {'tlbowl': tlbowl_, 'lsay': lsay_, 'lhear': lhear_, 'siyudoor': siyudoor_, 'stand': stand_, 'stay': stay_, 'two': two_, 'wide': wide_, 'lface': lface_}
if __name__ == '__main__':
    for k in sys.argv[1:] or list(FIX):
        if not os.path.exists(G + f'raw/{k}.png'): shutil.copy(G + f'{k}.png', G + f'raw/{k}.png')
        im = cv2.imread(G + f'raw/{k}.png'); FIX[k](im); cv2.imwrite(G + f'{k}.png', im); print('fixed', k)
