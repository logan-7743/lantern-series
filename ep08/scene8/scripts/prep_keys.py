# Code repairs on the drawings: gen/raw/<k>.png (as delivered) -> gen/<k>.png.   usage: prep_keys.py [keys...]
import os as _os
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
import sys, os, shutil
import numpy as np, cv2
G = _R + '/ep08/scene8/gen/'
def spots(im, pts):
    """small drops of sweat the model added (the board's face has them): inpainted from the skin around."""
    m = np.zeros(im.shape[:2], np.uint8)
    for x, y, rx, ry in pts: cv2.ellipse(m, (int(x), int(y)), (rx, ry), 0, 0, 360, 255, -1)
    im[:] = cv2.inpaint(im, m, 3, cv2.INPAINT_TELEA)
def fill(im, poly, col, sd=0.8):
    m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(poly)], 255); a = cv2.GaussianBlur(m, (0, 0), sd).astype(np.float32)[..., None] / 255; im[:] = np.clip(im * (1 - a) + np.float32(col) * a, 0, 255).astype(np.uint8)
def edge_(im): spots(im, [(564, 298, 4, 9), (603, 371, 4, 7), (550, 468, 4, 9)])
def read_(im):
    """there is no door on this roof: the drawn door leaf becomes the dark inside of the stairwell."""
    fill(im, [(371, 236), (406, 236), (406, 730), (384, 716), (371, 700)], (12, 10, 12))
def throw_(im):
    """seen from behind he had thrown with his RIGHT arm, the one that will not lift.  He alone is turned over (no text, no prop, a plain hoodie); the sky behind him is closed first."""
    H, W = im.shape[:2]; x0, y0, x1, y1 = 262, 292, 690, 1024; gm = np.full((H, W), cv2.GC_BGD, np.uint8); gm[y0:y1, x0:x1] = cv2.GC_PR_BGD
    body = [(372, 400), (366, 350), (400, 305), (450, 305), (480, 345), (478, 400), (512, 428), (575, 430), (605, 395), (592, 372), (630, 335), (672, 380), (640, 460), (565, 535), (562, 700), (575, 760), (565, 1023), (340, 1023), (362, 700), (300, 682), (280, 640), (315, 510)]
    f = np.zeros((H, W), np.uint8); cv2.fillPoly(f, [np.int32(body)], 1); gm[(cv2.dilate(f, np.ones((13, 13), np.uint8)) > 0)] = cv2.GC_PR_FGD; gm[cv2.erode(f, np.ones((15, 15), np.uint8)) > 0] = cv2.GC_FGD
    cv2.grabCut(im, gm, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK); m = ((gm == 1) | (gm == 3)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
    cv2.imwrite(G + 'layers/throw_man.png', m * 255); big = cv2.dilate(m, np.ones((9, 9), np.uint8)); bg = im.astype(np.float32)
    # clean plate: the sky row by row between the clear columns left and right of him; the city and the wall from the clear strip on his left / right
    pl = bg.copy(); g = cv2.GaussianBlur(bg, (0, 0), 6)
    for y in range(y0 - 6, 1024):
        xs = np.where(big[y] > 0)[0]
        if len(xs) == 0: continue
        a, b = xs[0], xs[-1]
        w = b - a + 1; k = np.arange(w) % 300; k = np.where(k < 150, k, 299 - k); src = 696 + k      # clear columns 696-846, folded back and forth
        if y < 655: u = np.linspace(0, 1, w)[:, None]; pl[y, a:b + 1] = g[y, max(0, a - 22)] * (1 - u) + g[y, 700] * u + (bg[y, src] - g[y, src])
        else: pl[y, a:b + 1] = bg[y, src]
    ax = 462; M = np.float32([[-1, 0, 2 * ax], [0, 1, 0]]); fr = cv2.warpAffine(im, M, (W, H)).astype(np.float32); fm = cv2.GaussianBlur(cv2.warpAffine(m.astype(np.float32), M, (W, H)), (0, 0), 0.7)[..., None]
    im[:] = np.clip(pl * (1 - fm) + fr * fm, 0, 255).astype(np.uint8); cv2.imwrite(G + 'layers/throw_man.png', (fm[..., 0] * 255).astype(np.uint8))
def engin_(im): im[:] = im[:, ::-1].copy()                    # he held the plane up in his RIGHT hand: the whole drawing is turned over (nothing in it has a side: no text, no prop)
FIX = {'engin': engin_, 'edge': edge_, 'read': read_, 'throw': throw_}
if __name__ == '__main__':
    for k in sys.argv[1:] or list(FIX):
        if not os.path.exists(G + f'raw/{k}.png'): shutil.copy(G + f'{k}.png', G + f'raw/{k}.png')
        im = cv2.imread(G + f'raw/{k}.png'); FIX[k](im); cv2.imwrite(G + f'{k}.png', im); print('fixed', k)
