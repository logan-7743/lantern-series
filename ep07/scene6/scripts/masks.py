# masks for the HUD: the lit arms and the gold ghost leg (source px).   -> gen/layers/mask_<k>.png
import numpy as np, cv2, os
from PIL import Image
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene6/gen/'
def rd(k): return np.array(Image.open(next(p for p in (G + f'layers/key_{k}.png', G + k + '.png') if os.path.exists(p))).convert('RGB')).astype(np.int32)
def skin(k, poly, white=False):
    if rd(k).shape[1] == 1820: poly = [(x + 142, y) for x, y in poly]
    im = rd(k); m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(poly)], 1); r, g, b = im[..., 0], im[..., 1], im[..., 2]
    s = (r - b > 28) & (r > 90)
    if white: s = s | ((im.min(2) > 105))
    m = (m * s).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((13, 13), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1 + st[1:, 4].argmax()).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); return cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.0)
def save(k, m):
    Image.fromarray((m * 255).astype(np.uint8)).save(G + f'layers/mask_{k}.png'); im = rd(k.replace('_gh', '_gh')).astype(np.float32); im = im * (1 - .5 * m[..., None]) + np.array([255, 0, 0]) * .5 * m[..., None]; Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(G + f'../qc/mask_{k}.jpg'); print(k, int(m.sum()))
if __name__ == '__main__':
    save('pov9', skin('pov9', [(636, 455), (700, 390), (812, 395), (830, 470), (990, 830), (985, 845), (900, 895), (840, 850), (735, 745), (680, 600)]))
    save('pov9_gh', skin('pov9_gh', [(815, 370), (930, 380), (1080, 335), (1135, 340), (1165, 420), (1150, 465), (1085, 440), (985, 445), (955, 490), (900, 470), (815, 440)]))
