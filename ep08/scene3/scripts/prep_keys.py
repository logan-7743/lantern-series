# Code repairs on the drawings: gen/raw/<k>.png (as delivered) -> gen/<k>.png.   usage: prep_keys.py [keys...]
# ARM: from 3.3 on the LEFT dummy has lost its UPPER arm; where the model drew it whole again behind somebody, the arm is taken out and the loose arm laid on the floor.
# slip: the drawing is mirrored, because in the delivered one the stretched-out arm is his RIGHT (chest toward us, arm on the viewer's left); mirrored it is his LEFT.  His right temple then faces us, so the gold barrel is added.
import os as _os
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
import sys, os, shutil
import numpy as np, cv2
G = _R + '/ep08/scene3/gen/'
def stroke(shape, pts, w):                                                   # antialiased
    Z = 4; m = np.zeros((shape[0] * Z, shape[1] * Z), np.uint8); cv2.polylines(m, [np.int32(np.array(pts) * Z)], False, 255, max(1, int(round(w * Z))), cv2.LINE_AA)
    return cv2.resize(m, (shape[1], shape[0]), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
def put(im, m, col): im[:] = np.clip(im * (1 - m) + np.array(col, np.float32) * m, 0, 255).astype(np.uint8)
def gold(im, x, y, s, ang, w=3.4, col=(52, 132, 178)):
    c, n = np.cos(np.radians(ang)), np.sin(np.radians(ang)); p = lambda d: (x + c * d, y + n * d)
    for ww, cc in ((w + 1.4, (24, 34, 44)), (w, col)): put(im, stroke(im.shape[:2], [p(-s / 2), p(s / 2)], ww), cc)
    for d in (-0.25, 0.0, 0.25): q = p(d * s); put(im, stroke(im.shape[:2], [(q[0] - n * w / 2, q[1] + c * w / 2), (q[0] + n * w / 2, q[1] - c * w / 2)], 0.6) * 0.6, (30, 70, 100))
def noarm(im, post_x, tip_x, y0, y1, up, sock, pale, dark):
    """take one dummy arm out: over the post copy the wood from `up` px higher, beyond the post inpaint the little piece of skyline; then a pale round socket."""
    a, b = post_x; im[y0:y1, a:b] = im[y0 - up:y1 - up, a:b]
    m = np.zeros(im.shape[:2], np.uint8); m[y0:y1, b:tip_x] = 255; im[:] = cv2.inpaint(im, m, 4, cv2.INPAINT_TELEA)
    x, y, r = sock; Z = 8; M_ = lambda rr: cv2.resize(cv2.circle(np.zeros((im.shape[0] * 4, im.shape[1] * 4), np.uint8), (int(x * 4), int(y * 4)), int(rr * 4), 255, -1, cv2.LINE_AA), (im.shape[1], im.shape[0]), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
    put(im, M_(r + 1), dark); put(im, M_(r), pale)
def noarm2(im, post, tip, y0, y1, up, dy, sock, r, pale, dark):
    """the same, with the background copied from dy px away instead of inpainted (skyline texture stays)."""
    a, b = post; o = im.copy(); im[y0:y1, a:b] = o[y0 - up:y1 - up, a:b]; m = np.zeros(im.shape[:2], np.float32); m[y0:y1, b:tip] = 1; m = cv2.GaussianBlur(m, (0, 0), 0.7)[..., None]; m[:, :b] = 0
    s = o.copy(); s[y0 - 4:y1 + 4, b:tip + 4] = o[y0 - 4 + dy:y1 + 4 + dy, b:tip + 4]; im[:] = (im * (1 - m) + s * m).astype(np.uint8)
    x, y = sock; M_ = lambda rr: cv2.resize(cv2.circle(np.zeros((im.shape[0] * 4, im.shape[1] * 4), np.uint8), (int(x * 4), int(y * 4)), int(rr * 4), 255, -1, cv2.LINE_AA), (im.shape[1], im.shape[0]), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
    put(im, M_(r + 1), dark); put(im, M_(r), pale)
def loose(im, p0, p1, w, wood, pale, dark, shade=0.45):
    """the broken-off arm lying on the concrete: outline, wood, a pale broken end, a contact shadow."""
    p0, p1 = np.array(p0, float), np.array(p1, float); sh = stroke(im.shape[:2], [p0 + (1, w * 0.55), p1 + (1, w * 0.55)], w * 0.8); im[:] = (im * (1 - sh * shade)).astype(np.uint8)
    put(im, stroke(im.shape[:2], [p0, p1], w + 2), dark); put(im, stroke(im.shape[:2], [p0, p1], w), wood); e = (p1 - p0) / np.linalg.norm(p1 - p0); put(im, stroke(im.shape[:2], [p0 - e, p0 + e], w * 0.8), pale)
def pig_(im): noarm(im, (88, 107), 142, 264, 283, 26, (97, 273, 5), (150, 190, 215), (40, 62, 84)); loose(im, (112, 472), (152, 480), 9, (66, 98, 130), (150, 190, 215), (28, 42, 58))
def nwide_(im): noarm(im, (118, 139), 186, 272, 292, 24, (131, 282, 5), (62, 92, 122), (12, 18, 28)); loose(im, (186, 503), (234, 512), 10, (26, 46, 74), (62, 92, 122), (8, 12, 20), 0.6)
def feint_(im): noarm2(im, (113, 132), 181, 455, 473, 17, -20, (122, 464), 5.5, (140, 180, 205), (34, 52, 72)); loose(im, (150, 742), (196, 752), 10, (52, 84, 118), (140, 180, 205), (22, 34, 48))
def teach2_(im): noarm2(im, (132, 153), 199, 476, 496, -30, -21, (142, 486), 6, (120, 160, 188), (26, 40, 58)); loose(im, (96, 782), (150, 796), 12, (48, 82, 120), (120, 160, 188), (20, 30, 44))
def belly_(im): gold(im, 680.5, 258, 11, -78, 4.2); noarm2(im, (113, 136), 185, 453, 472, -33, -21, (124, 462), 6, (120, 160, 188), (24, 38, 54)); loose(im, (120, 792), (176, 806), 12, (48, 82, 120), (120, 160, 188), (20, 30, 44))
def rabbit_(im): noarm2(im, (52, 78), 118, 410, 434, -35, -26, (63, 421), 6.5, (70, 118, 170), (14, 24, 44)); loose(im, (150, 772), (208, 786), 13, (26, 52, 92), (70, 118, 170), (10, 18, 34))
def rice(im, x, y, L_, w, ang):
    c, n = np.cos(np.radians(ang)) * L_ / 2, np.sin(np.radians(ang)) * L_ / 2; put(im, stroke(im.shape[:2], [(x - c + 1.5, y - n + 2.5), (x + c + 1.5, y + n + 2.5)], w) * 0.35, (50, 60, 90))
    put(im, stroke(im.shape[:2], [(x - c, y - n), (x + c, y + n)], w + 2), (96, 112, 128)); put(im, stroke(im.shape[:2], [(x - c, y - n), (x + c, y + n)], w), (232, 242, 246))
def glasses_(im): noarm2(im, (44, 62), 99, 426, 443, -28, -24, (52, 435), 5, (140, 180, 205), (34, 52, 72)); loose(im, (74, 694), (122, 704), 11, (56, 90, 124), (140, 180, 205), (22, 34, 48)); rice(im, 692, 333, 11, 8, -28)
def slip_(im): im[:] = im[:, ::-1].copy(); gold(im, 1535 - 1012, 178, 9, 20, 3.2, (58, 118, 176))
def ground_(im):      # the model broke the LEFT dummy's lower arm off as well: the RIGHT dummy's lower arm (same drawing, same light) is put in its place
    o = im.copy(); im[343:379, 387:418] = o[334:370, 420:451]; im[362:379, 372:387] = o[379:396, 372:387]
    Z = 4; m = np.zeros((im.shape[0] * Z, im.shape[1] * Z), np.uint8); P_ = np.array([(1260.5, 364), (1263, 355), (1270, 350.3), (1373, 352.7), (1380.5, 360), (1380.5, 367), (1374, 374), (1275, 379.5), (1265, 375)]) + (-914, -11)
    cv2.fillPoly(m, [np.int32(P_ * Z)], 255, cv2.LINE_AA); m = cv2.resize(m, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
    s = np.roll(o, (-11, -914), (0, 1)); im[:] = (im * (1 - m) + s * m).astype(np.uint8)
def amazed_(im): noarm2(im, (110, 129), 171, 484, 502, -28, 27, (119, 493), 5.5, (70, 118, 170), (14, 24, 44)); loose(im, (120, 734), (172, 746), 11, (26, 52, 92), (70, 118, 170), (10, 18, 34)); gold(im, 630, 293.5, 13, 24, 5)
def nstop_(im):       # the script has him look at the young man (viewer's left); the model turned his eyes to the door: the two irises are moved across, inside the same lids
    Z = 8
    def ell(cx, cy, rx, ry):
        m = np.zeros((60 * Z, 60 * Z), np.uint8); x0, y0 = int(cx) - 30, int(cy) - 30; cv2.ellipse(m, (int((cx - x0 + .5) * Z), int((cy - y0 + .5) * Z)), (int(rx * Z), int(ry * Z)), 0, 0, 360, 255, -1, cv2.LINE_AA)
        o = np.zeros(im.shape[:2], np.float32); o[y0:y0 + 60, x0:x0 + 60] = cv2.resize(m, (60, 60), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; return o[..., None]
    for (cx, cy, rx, ry), col, dx, dy, top in (((662.6, 345.2, 9.0, 10.2), 649, -21, 0, 336), ((792.2, 339.4, 9.2, 10.4), 779, -21, -1, 0)):
        o = im.copy(); h = ell(cx, cy, rx + 1.2, ry + 0.8); h[:top] = 0; plate = np.repeat(o[:, col:col + 1], im.shape[1], 1); im[:] = (im * (1 - h) + plate * h).astype(np.uint8)
        m = ell(cx + dx, cy + dy, rx, ry); im[:] = (im * (1 - m) + np.roll(o, (dy, dx), (0, 1)) * m).astype(np.uint8)
    for q in ([(652, 356.6), (660, 355.9), (667, 354.2), (674, 352.0)], [(784, 350.6), (791, 350.0), (797, 348.2), (802, 345.6)]): put(im, stroke(im.shape[:2], q, 1.3), (34, 52, 92))
def kick_(im):
    noarm2(im, (80, 108), 174, 297, 323, -50, -27, (92, 310), 6.5, (140, 180, 205), (34, 52, 72)); r = im[295:328, 78:110].copy(); im[295:328, 78:110] = cv2.GaussianBlur(r, (0, 0), 0.9)      # soft like the rest of that background
def fist_(im): im[:] = im[:, ::-1].copy()      # as delivered the hand is a RIGHT one, coming from the right; mirrored it is his LEFT and matches the staging of 'slip'
FIX = {'pig': pig_, 'nwide': nwide_, 'slip': slip_, 'feint': feint_, 'teach2': teach2_, 'belly': belly_, 'rabbit': rabbit_, 'glasses': glasses_, 'fist': fist_, 'ground': ground_, 'amazed': amazed_, 'nstop': nstop_, 'kick': kick_}
if __name__ == '__main__':
    for k in sys.argv[1:] or list(FIX):
        if not os.path.exists(G + f'raw/{k}.png'): shutil.copy(G + f'{k}.png', G + f'raw/{k}.png')
        im = cv2.imread(G + f'raw/{k}.png'); FIX[k](im); cv2.imwrite(G + f'{k}.png', im); print('fixed', k)
