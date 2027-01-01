# Code repairs on the drawings: gen/raw/<k>.png (as delivered) -> gen/<k>.png.   usage: prep_keys.py [keys...]
import os as _os
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file
import sys, os, shutil
import numpy as np, cv2
G = _R + '/ep08/scene1/gen/'
def clear_sky(im):
    """row 4 says there is not a cloud in the sky: replace sky AND cloud pixels with one smooth vertical gradient taken from the blue ones. Hair strands (darker, brown) stay."""
    f = im.astype(np.float32); b, g, r = f[..., 0], f[..., 1], f[..., 2]; h = im.shape[0]
    blue = (b > 190) & (b - r > 70); cand = (b > 175) & (b - r > -4) & (g > 120); cand[:, 1340:] = True      # nothing but sky out there
    reg = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(reg, [np.int32([(860, 0), (1536, 0), (1536, 1024), (1046, 1024), (985, 960), (905, 760), (1000, 500), (1000, 240)])], 1); cv2.fillPoly(reg, [np.int32([(0, 470), (60, 640), (185, 860), (190, 905), (0, 962)])], 1)
    m = (cand & (reg > 0)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    ys = np.arange(h); sel = blue & (reg > 0); cols = []
    for c in range(3): med = np.array([np.median(f[y][sel[y], c]) if sel[y].sum() > 60 else np.nan for y in ys]); ok = ~np.isnan(med); cols.append(np.polyval(np.polyfit(ys[ok], med[ok], 1), ys))
    sky = np.repeat(np.stack(cols, 1)[:, None], im.shape[1], 1); a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), .6)[..., None]; im[:] = np.clip(f * (1 - a) + sky * a, 0, 255).astype(np.uint8)
def cut(dst, src, shape, dx, dy, flip=False):
    """copy the pixels of src inside shape (drawn at 4x, 1 px edge) to dst, moved by (dx, dy): a small rigid prop, opaque."""
    Z = 4; h, w = src.shape[:2]; m = np.zeros((h * Z, w * Z), np.uint8); shape(m, Z); m = cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; M = np.float32([[1, 0, dx], [0, 1, dy]])
    if flip is not False: M = np.float32([[-1, 0, 2 * flip + dx], [0, 1, dy]])
    a = cv2.warpAffine(m, M, (w, h))[..., None]; p = cv2.warpAffine(src, M, (w, h)); dst[:] = (dst * (1 - a) + p * a + .5).astype(np.uint8)
def rice_barrel(im):
    """front view of the glasses: the wearer's RIGHT arm is on the viewer's LEFT.  The gold barrel was drawn on the other side: move it."""
    raw = im.copy(); pl = lambda m, Z: cv2.fillPoly(m, [np.int32(np.array([(939, 383), (957, 379), (961.5, 395), (943, 399)]) * Z)], 255)
    q = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(q, [np.int32([(932, 379), (958, 376), (964, 397), (942, 402), (932, 393)])], 1); a = cv2.GaussianBlur(q.astype(np.float32), (0, 0), .8)[..., None]; im[:] = (im * (1 - a) + np.float32([54, 45, 38]) * a).astype(np.uint8)
    cv2.line(im, (957, 376), (963, 398), (30, 24, 20), 2, cv2.LINE_AA); cut(im, raw, pl, -949.5 + 467, -389 + 492.5, flip=949.5)
def wide_knob(im):
    """the table is the missing door: give it the brass knob of the set drawing, at the same end, with a contact shadow."""
    s = cv2.imread(_R + '/ep08/ref/set_roof_day.png'); dx, dy = -32, -29
    sh = np.zeros(im.shape[:2], np.float32); cv2.ellipse(sh, (1222 + dx, 769 + dy), (17, 4), 8, 0, 360, 1.0, -1, cv2.LINE_AA); im[:] = (im * (1 - .55 * cv2.GaussianBlur(sh, (0, 0), 1.5)[..., None])).astype(np.uint8)
    def shape(m, Z): cv2.ellipse(m, (int(1214.7 * Z), int(755 * Z)), (int(12 * Z), int(10 * Z)), 0, 0, 360, 255, -1); cv2.ellipse(m, (int(1213.5 * Z), int(768 * Z)), (int(13.5 * Z), int(3.6 * Z)), 0, 0, 360, 255, -1); cv2.fillPoly(m, [np.int32(np.array([(1208, 760), (1222, 760), (1223, 768), (1206, 768)]) * Z)], 255)
    cut(im, s, shape, dx, dy)
def glas_barrel(im):
    """front view, held by the wearer's RIGHT hinge (viewer's left): the gold barrel shows just where that arm comes out from under her fingers."""
    Z = 8; x0, y0, w, h = 556, 218, 48, 48; c = cv2.resize(im[y0:y0 + h, x0:x0 + w], None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC); u = np.array([.60, .80]); n = np.array([-.80, .60]); o = np.array([578.6, 237.2])
    P = lambda a, b: np.int32(((o + u * a + n * b) - (x0, y0) + .5) * Z); q = lambda a0, a1, b0, b1: [np.array([P(a0, b0), P(a1, b0), P(a1, b1), P(a0, b1)])]
    cv2.fillPoly(c, q(-4.9, 4.9, -4.7, 4.7), (28, 52, 84), cv2.LINE_AA); cv2.fillPoly(c, q(-4.0, 4.0, -3.8, 3.8), (62, 160, 214), cv2.LINE_AA); cv2.fillPoly(c, q(-4.0, 4.0, -2.6, -.6), (150, 222, 250), cv2.LINE_AA)
    for a in (-2.0, 0, 2.0): cv2.line(c, tuple(map(int, P(a, -3.8))), tuple(map(int, P(a, 3.8))), (36, 92, 140), 5, cv2.LINE_AA)
    im[y0:y0 + h, x0:x0 + w] = cv2.resize(c, (w, h), interpolation=cv2.INTER_AREA)
def bolt_poses(_):
    """row 2 from the two panic drawings: pose a (his right hand lands) and pose b (his left hand lands), each with the wide and the half mouth.
    The jacket flap that flies up at the left in pose a is gone in pose b, so the later pose a (a2) gets the plain wall there."""
    a = cv2.imread(G + 'bolt_panic.png').astype(np.float32); b = cv2.imread(G + 'bolt_b.png').astype(np.float32)
    e = np.zeros(a.shape[:2], np.float32); cv2.ellipse(e, (811, 252), (40, 43), 0, 0, 360, 1.0, -1, cv2.LINE_AA); e = cv2.GaussianBlur(e, (0, 0), 2)[..., None]
    a2 = a.copy(); wall = np.roll(a, 150, 1); m = np.zeros(a.shape[:2], np.float32); cv2.fillPoly(m, [np.int32([(392, 430), (505, 430), (522, 520), (556, 566), (500, 566), (455, 530), (392, 515)])], 1.0); m = cv2.GaussianBlur(m, (0, 0), 1.5)[..., None]
    low = np.clip((np.arange(a.shape[0]) - 524) / 10, 0, 1)[:, None, None]; a2 = a2 * (1 - m) + (wall * (1 - low) + b * low) * m
    for n, base, mouth in (('bolt_a_o', a, a), ('bolt_a', a, b), ('bolt_a2', a2, b), ('bolt_b_o', b, a), ('bolt_b', b, b)): cv2.imwrite(G + n + '.png', np.clip(base * (1 - e) + mouth * e, 0, 255).astype(np.uint8))
FIX = {'si_glasses': glas_barrel, 'open': clear_sky, 'rice': rice_barrel, 'wide': wide_knob}
if __name__ == '__main__':
    if not sys.argv[1:] or 'bolt' in sys.argv[1:]: bolt_poses(None); print('fixed bolt poses')
    for k in [x for x in (sys.argv[1:] or list(FIX)) if x in FIX]:
        if not os.path.exists(G + f'raw/{k}.png'): shutil.copy(G + f'{k}.png', G + f'raw/{k}.png')
        im = cv2.imread(G + f'raw/{k}.png'); FIX[k](im); cv2.imwrite(G + f'{k}.png', im); print('fixed', k)
