# Square crops (1024x1024) + edit masks (transparent = editable area) for aligned mouth edits.
# CROPS[name] = (src image in scene3/gen, crop box x0 y0 size (source px), edit ellipse cx cy rx ry angle (source px)[, polygon])
# Rex's big curved grins do not fit an ellipse (the corners sit far above the middle), so those use a BAND polygon that follows the measured
# closed-mouth line: `up` px above it, `dn` px below it, ends extended.  Mouth lines measured on the keys at 2-4x (qc/mz*.jpg).
import os, sys
import numpy as np, cv2
from PIL import Image, ImageDraw
A = '/Users/loganbishop/Documents/Personal/lantern-series/ep05/scene3/gen/'
SCR = '/Users/loganbishop/Documents/Personal/lantern-series/ep05/scene3/qc/'
os.makedirs(A + 'crops', exist_ok=True)
def band(src, line, up=8, dn=30, ext=9, pad=2.1):
    p = np.array(line, np.float32)
    # resample the line densely, extend both ends along their tangents
    d0 = p[0] - p[1]; d0 /= np.linalg.norm(d0); d1 = p[-1] - p[-2]; d1 /= np.linalg.norm(d1)
    p = np.vstack([p[0] + d0 * ext, p, p[-1] + d1 * ext])
    t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; tt = np.linspace(0, t[-1], 40)
    q = np.stack([np.interp(tt, t, p[:, 0]), np.interp(tt, t, p[:, 1])], 1)
    k = np.ones(5) / 5; q[:, 1] = np.convolve(np.pad(q[:, 1], 2, 'edge'), k, 'valid')
    taper = np.sin(np.linspace(0, np.pi, len(q))) ** 0.5                      # the band narrows toward the corners
    top = q - np.c_[np.zeros(len(q)), up * (0.6 + 0.4 * taper)]; bot = q + np.c_[np.zeros(len(q)), dn * (0.25 + 0.75 * taper)]
    poly = np.vstack([top, bot[::-1]])
    x0, y0 = poly.min(0); x1, y1 = poly.max(0); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
    s = int(max(pad * (x1 - x0), 300))
    return (src, (int(cx - s / 2), int(cy - s / 2), s), (cx, cy, rx * 0.8, ry * 0.9, 0), [tuple(map(float, v)) for v in poly])
def ell(src, e):
    cx, cy, rx, ry = e[:4]; s = int(max(6 * rx, 220)); return (src, (int(cx - s / 2), int(cy - s / 2), s), e)
def polyc(src, box, poly):
    xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
    return (src, box, ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, (max(xs) - min(xs)) / 2, (max(ys) - min(ys)) / 2, 0), [tuple(map(float, v)) for v in poly])
CROPS = {
    'two_siyu_open': ell('two', (1024, 379.5, 17, 10, 6)),
    'two_logan_open': ell('two', (482, 265.5, 30, 14, 0)),
    'cond_open': ell('logan_cond', (753, 281, 33, 15, 0)),
    'wave_open': ell('logan_wave', (742, 322, 56, 23, 0)),
    'kid_open': ell('kid_mum', (600, 489, 29, 15, 6)),
    'point_open': ell('logan_point', (556, 293, 32, 15, -12)),
    'kplain_open': ell('keeper_plain', (792, 244.5, 28, 13, 0)),
    'collar_open': ell('collar', (1108, 323.5, 17, 10, 14)),
    # fixes: his sore RIGHT arm must not be the one raised (row 9); her phone must not be in her left hand (row 17)
    'crowd_arm': polyc('crowd', (430, 370, 440), [(588, 432), (722, 432), (722, 600), (662, 660), (662, 742), (588, 742)]),
    'collar_phone': polyc('collar', (1000, 290, 520), [(1150, 362), (1285, 362), (1305, 480), (1405, 560), (1405, 770), (1250, 770), (1150, 570)]),
}
def make(k):
    src, (x0, y0, s), e = CROPS[k][:3]
    cx, cy, rx, ry = e[:4]; ang = e[4] if len(e) > 4 else 0
    poly = CROPS[k][3] if len(CROPS[k]) > 3 else None
    im = Image.open(A + src + '.png').convert('RGB').crop((x0, y0, x0 + s, y0 + s)).resize((1024, 1024), Image.LANCZOS)
    im.save(A + f'crops/{k}_base.png')
    f = 1024 / s
    mm = np.full((1024, 1024), 255, np.uint8)
    if poly: cv2.fillPoly(mm, [np.int32([((x - x0) * f, (y - y0) * f) for x, y in poly])], 0, cv2.LINE_AA)
    else: cv2.ellipse(mm, (int(round((cx - x0) * f)), int(round((cy - y0) * f))), (int(round(rx * f)), int(round(ry * f))), ang, 0, 360, 0, -1, cv2.LINE_AA)
    Image.fromarray(np.dstack([np.zeros((1024, 1024, 3), np.uint8), mm]), 'RGBA').save(A + f'crops/{k}_mask.png')
    a_ = np.array(im)
    cs, _ = cv2.findContours((mm < 128).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(a_, cs, -1, (255, 0, 0), 3)
    pv = Image.fromarray(a_); ImageDraw.Draw(pv).text((10, 10), k, fill=(255, 255, 0))
    return pv.resize((480, 480))
if __name__ == '__main__':
    ks = sys.argv[1:] or list(CROPS)
    pvs = [make(k) for k in ks]
    cols = 4; rows = (len(pvs) + cols - 1) // cols
    for s0 in range(0, len(pvs), 8):
        grp = pvs[s0:s0 + 8]; sheet = Image.new('RGB', (480 * cols, 480 * ((len(grp) + cols - 1) // cols)))
        for i, p in enumerate(grp): sheet.paste(p, (480 * (i % cols), 480 * (i // cols)))
        sheet.save(SCR + f'crops_{s0 // 8}.jpg')
    print(ks)
