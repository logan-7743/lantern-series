# ep07 scene 3: the crops are packed six to a 1536x1024 sheet (512 px tiles) and edited in ONE masked call per sheet (tiles.py), to save image calls.
# Square crops (1024x1024) + edit masks (transparent = editable area) for aligned mouth edits.
# CROPS[name] = (src image in scene3/gen, crop box x0 y0 size (source px), edit ellipse cx cy rx ry angle (source px)[, polygon])
# Rex's big curved grins do not fit an ellipse (the corners sit far above the middle), so those use a BAND polygon that follows the measured
# closed-mouth line: `up` px above it, `dn` px below it, ends extended.  Mouth lines measured on the keys at 2-4x (qc/mz*.jpg).
import os, sys
import numpy as np, cv2
from PIL import Image, ImageDraw
A = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene3/gen/'
SCR = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene3/qc/'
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
def m(src, cx, cy, half, ang, ky=0.5, dy=0):                                # measured closed line: centre, half width, tilt
    rx = half * 1.3 + 8; return ell(src, (cx, cy + dy, rx, rx * ky, ang))
CROPS = {
    'fam_open': m('fam', 771, 352, 30, -11, 0.62, 3), 'ly_terms_open': m('ly_terms', 525.5, 343.5, 29.5, -21, 0.5, 2), 'ly_quiet_open': m('ly_quiet', 503, 440, 27, -2, 0.52, 2),
    'lg_kind_open': m('lg_kind', 544, 410, 59, -13, 0.48, 3), 'si_deal_open': m('si_deal', 461.5, 262, 10.5, -6, 0.62, 1), 'lg_think_open': ell('lg_think', (430, 537, 58, 17, -6)),
    'ly_pale_open': m('ly_pale', 790, 503, 38, -2, 0.44, 2), 'hand_sh_open': ell('hand_sh', (546, 382, 36, 20, 4)), 'lg_thumb_open': m('lg_thumb', 764, 419.5, 47, -6, 0.5, 3),
    'bai_brow_open': m('bai_brow', 614, 427, 49, -12, 0.42, 2), 'lyk_fist_open': m('lyk_fist', 500, 259.5, 14.5, -4, 0.55, 1), 'si_shock_open': m('si_shock', 511.5, 364, 21.5, 0, 0.62, 3),
    'lg_monkey_open': m('lg_monkey', 684, 349.5, 37, 0, 0.5, 4), 'lg_bare_open': m('lg_bare', 509, 466, 64, 0, 0.46, 5),
    'lg_salute_open': m('lg_salute', 774.5, 331, 23, -2, 0.52, 2),
}
SHEETS = {'sheet1': ['fam_open', 'ly_terms_open', 'ly_quiet_open', 'lg_kind_open', 'si_deal_open', 'lg_think_open'],
          'sheet2': ['ly_pale_open', 'hand_sh_open', 'lg_thumb_open', 'bai_brow_open', 'lg_salute_open'],
          'sheet3': ['lyk_fist_open', 'si_shock_open', 'lg_monkey_open', 'lg_bare_open']}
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
