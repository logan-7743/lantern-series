# Code repairs on the drawings: gen/raw/<k>.png (as delivered) -> gen/<k>.png.   usage: prep_keys.py [keys...]
import os as _os
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file
import sys, os, shutil
import numpy as np, cv2
G = _R + '/ep09/scene1/gen/'
def soft(im, poly, s=.6):
    m = np.zeros(im.shape[:2], np.float32); cv2.fillPoly(m, [np.int32(np.array(poly) * 16)], 1.0, cv2.LINE_AA, 4); return cv2.GaussianBlur(m, (0, 0), s)[..., None]
def plain_arm(im, poly):
    """the gold barrel belongs on the wearer's RIGHT arm only (viewer's left): on the other arm turn it into the frame's dark grey, keeping the shading."""
    f = im.astype(np.float32); lum = f.mean(2, keepdims=True); g = np.float32([47, 46, 47]) * (.55 + .6 * np.clip(lum / 150, 0, 1.3)); a = soft(im, poly); im[:] = np.clip(f * (1 - a) + g * a, 0, 255).astype(np.uint8)
def palms(im):
    plain_arm(im, [(1139, 190.5), (1149, 189.5), (1149, 198), (1139, 199)])
    # her blouse came back navy in the shadow: it is teal
    h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(np.float32); reg = np.zeros(im.shape[:2], np.float32); cv2.fillPoly(reg, [np.int32([(0, 560), (150, 540), (300, 575), (440, 700), (530, 815), (605, 1024), (0, 1024)])], 1.0); reg = cv2.GaussianBlur(reg, (0, 0), 6)
    v0 = h[..., 2]; b, r = im[..., 0].astype(np.float32), im[..., 2].astype(np.float32); cool = cv2.GaussianBlur((b > im[..., 1].astype(np.float32) - 1).astype(np.float32), (0, 0), 2); m = (reg * cool)[..., None]; v = h[..., 2:3]; teal = np.concatenate([v * 1.06, v * 1.0, v * .56], 2); im[:] = np.clip(im * (1 - m) + teal * m, 0, 255).astype(np.uint8)
def wrap(im):
    """behind the curtain is the dark yard, not a lit street."""
    f = im.astype(np.float32); reg = np.zeros(im.shape[:2], np.float32); cv2.fillPoly(reg, [np.int32([(1084, 225), (1182, 225), (1290, 225), (1290, 640), (1084, 640)])], 1.0); warm = (f[..., 2] > f[..., 0] * 1.05) & (f[..., 2] > 45); m = cv2.GaussianBlur((reg * warm).astype(np.float32), (0, 0), 1.2)[..., None]
    lum = f.mean(2, keepdims=True); im[:] = np.clip(f * (1 - m) + lum * .34 * np.float32([1.15, .95, .85]) * m, 0, 255).astype(np.uint8)
def sacks(im):
    """ten sacks came back, the script has eleven: the eleventh is the pillow, a rigid opaque copy of the bottom left one (same drawing, same light), with a contact shadow on the blanket."""
    P = np.float32([(56, 588), (100, 562), (132, 526), (172, 482), (212, 462), (260, 452), (330, 449), (392, 455), (430, 474), (452, 510), (464, 550), (466, 582), (440, 598), (432, 636), (385, 658), (280, 661), (180, 655), (112, 628), (66, 606)]) / 2 + (90, 580)
    k = .88; c = P.mean(0); d = np.float32([300, 646]); d = np.float32([318, 606]); M = np.float32([[k, 0, d[0] - k * c[0]], [0, k, d[1] - k * c[1]]]); h, w = im.shape[:2]
    m = np.zeros((h, w), np.float32); cv2.fillPoly(m, [np.int32(P * 16)], 1.0, cv2.LINE_AA, 4); m = cv2.GaussianBlur(m, (0, 0), .7); a = cv2.warpAffine(m, M, (w, h))[..., None]; p = cv2.warpAffine(im, M, (w, h), flags=cv2.INTER_AREA).astype(np.float32) * 1.12
    sh = np.zeros((h, w), np.float32); cv2.ellipse(sh, (int(d[0] + 8), int(d[1] + 47)), (98, 11), 0, 0, 360, 1.0, -1); sh = cv2.GaussianBlur(sh, (0, 0), 5)[..., None]; f = im.astype(np.float32) * (1 - .6 * sh); im[:] = np.clip(f * (1 - a) + p * a, 0, 255).astype(np.uint8); Q = P @ M[:, :2].T + M[:, 2]; cv2.polylines(im, [np.int32(Q[2:12] * 16)], False, (22, 34, 52), 2, cv2.LINE_AA, 4)
def taste(im):
    """the bowl she gave him holds plain tofu: the green garnish becomes soybeans."""
    h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); y, x = np.mgrid[0:im.shape[0], 0:im.shape[1]]; m = ((h[..., 0] > 20) & (h[..., 0] < 75) & (h[..., 1] > 78) & (x > 740) & (x < 1060) & (y > 725) & (y < 815)).astype(np.uint8); m = cv2.GaussianBlur(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), .8)[..., None]; m = np.clip(m * 1.7, 0, 1)
    v = im.astype(np.float32).max(2, keepdims=True); t = np.clip(v * 1.25 + 20, 0, 238) * np.float32([.58, .80, 1.0]); im[:] = np.clip(im * (1 - m) + t * m, 0, 255).astype(np.uint8)
FIX = {'taste': taste, 'sacks': sacks, 'palms': palms, 'wrap': wrap, 'horror': lambda im: plain_arm(im, [(1006, 338), (1015, 327.5), (1015.5, 342), (1010, 347)]), 'ear': lambda im: plain_arm(im, [(724, 432.5), (730, 432), (730, 442), (724, 443)]), 'open': lambda im: plain_arm(im, [(1003, 271), (1008.5, 271), (1008.5, 281), (1003, 281)])}
if __name__ == '__main__':
    for k in [x for x in (sys.argv[1:] or list(FIX)) if x in FIX]:
        if not os.path.exists(G + f'raw/{k}.png'): shutil.copy(G + f'{k}.png', G + f'raw/{k}.png')
        im = cv2.imread(G + f'raw/{k}.png'); FIX[k](im); cv2.imwrite(G + f'{k}.png', im); print('fixed', k)
