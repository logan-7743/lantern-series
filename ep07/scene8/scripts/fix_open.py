# After prep_patches.py (all patches): small repairs to the open-mouth patches.
# ask_open, last_open: the closed mouth's corners stay as small marks beside the open mouth -> skin over them.  lock_open: the inside of the mouth came out grey-green -> dark red-brown.
import cv2, numpy as np
from PIL import Image
G = '../gen/'
def fix(src, key, marks, clip=None, tint=None):
    base = np.array(Image.open(G + src + '.png').convert('RGB')); p = Image.open(G + f'layers/{key}.png'); x, y = map(int, open(G + f'layers/{key}.txt').read().split())
    im = Image.fromarray(base); im.paste(p, (x, y), p); full = np.array(im); m = np.zeros(full.shape[:2], np.uint8)
    for cx, cy, rx, ry, a in marks: cv2.ellipse(m, (cx, cy), (rx, ry), a, 0, 360, 255, -1)
    if clip: m[:, clip:] = 0
    out = full.astype(np.float32)
    if marks:
        fx = cv2.inpaint(full, m, 4, cv2.INPAINT_TELEA); a = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 1.0)[..., None]; out = out * (1 - a) + (fx + np.random.default_rng(1).normal(0, 1.5, fx.shape)) * a
    if tint:
        poly, col = tint; q = np.zeros(full.shape[:2], np.uint8); cv2.fillPoly(q, [np.int32(np.array(poly) * 16)], 255, cv2.LINE_AA, 4); q = cv2.GaussianBlur(q.astype(np.float32) / 255, (0, 0), 0.5) * np.clip((96.0 - full.max(2).astype(np.float32)) / 30.0, 0, 1); q = q[..., None]
        out = out * (1 - q) + np.array(col, np.float32) * q
    b = (x - 25, y - 15, x + p.width + 25, y + p.height + 5); al = (np.abs(out - base).max(2) > 0.9).astype(np.float32); al = np.clip(cv2.GaussianBlur(cv2.dilate(al, np.ones((3, 3))), (0, 0), 0.7), 0, 1)
    Image.fromarray(np.clip(np.dstack([out, al * 255])[b[1]:b[3], b[0]:b[2]], 0, 255).astype(np.uint8), 'RGBA').save(G + f'layers/{key}.png'); open(G + f'layers/{key}.txt', 'w').write(f'{b[0]} {b[1]}')
fix('logan_ask', 'ask_open', [(819, 457, 10, 6, -8)], 827)
fix('last', 'last_open', [(525, 378, 5, 4, 0), (597, 370, 6, 4, 0)])
fix('siyu_lock', 'lock_open', [], None, ([(662.5, 378.5), (668, 374), (680, 373.5), (676, 380), (671, 384), (666, 382)], (56, 26, 26)))
