# ep06 scene 4: the crops are packed six to a 1536x1024 sheet (512 px tiles) and edited in ONE masked call per sheet (tiles.py), to save image calls.
# Square crops (1024x1024) + edit masks (transparent = editable area) for aligned mouth edits.
# CROPS[name] = (src image in scene3/gen, crop box x0 y0 size (source px), edit ellipse cx cy rx ry angle (source px)[, polygon])
# Rex's big curved grins do not fit an ellipse (the corners sit far above the middle), so those use a BAND polygon that follows the measured
# closed-mouth line: `up` px above it, `dn` px below it, ends extended.  Mouth lines measured on the keys at 2-4x (qc/mz*.jpg).
import os, sys
import numpy as np, cv2
from PIL import Image, ImageDraw
A = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene2/gen/'
SCR = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene2/qc/'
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
    'door_open': m('door', 398.5, 586, 12.5, 5, 0.6, 1), 'logan_hero_open': m('logan_hero', 521, 192, 20, -5, 0.6, 3), 'bai_pose_open': m('bai_pose', 711, 322, 34, -5, 0.42, 1),
    'si_desk_open': m('si_desk', 949.5, 399, 17, 14, 0.62, 1), 'bai_slump_open': m('bai_slump', 880, 341, 25, 6, 0.42, 1), 'logan_excuse_open': m('logan_excuse', 602, 385, 42, -12, 0.42, 6), 'logan_sign_open': m('logan_sign', 533.5, 316, 37, -12, 0.44, 5),
    'trio_open': m('trio', 791, 196, 16, -5, 0.6, 2), 'desk_b_open': m('desk_b', 772.5, 374, 26, 0, 0.5, 2), 'desk_a_open': m('desk_a', 767, 382, 27, 0, 0.5, 2), 'desk_c_open': m('desk_c', 744, 372, 23, 4, 0.5, 2), 'desk_d_open': m('desk_d', 756, 473, 33, 6, 0.48, 3), 'desk_e_open': m('desk_e', 763.5, 675, 50, 0, 0.46, 5), 'si_nod_open': m('si_nod', 581, 435, 18, 4, 0.6, 1),
    'hero_eyes': ('logan_hero', (964, 122, 240), (1084, 242, 48, 11, 0), [(1038, 233), (1130, 233), (1130, 252), (1038, 252)]),
    'tuft': ('bai_pose', (580, 260, 260), (690, 375, 70, 40, 0), [(636, 346), (748, 340), (752, 402), (612, 402)]),
}
SHEETS = {'sheet1': ['logan_hero_open', 'logan_sign_open', 'logan_excuse_open', 'bai_pose_open', 'bai_slump_open', 'si_desk_open'],
          'sheet2': ['desk_a_open', 'desk_c_open', 'desk_d_open', 'desk_e_open', 'si_nod_open', 'door_open'],
          'sheet3': ['desk_b_open', 'trio_open', 'hero_eyes', 'tuft']}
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
