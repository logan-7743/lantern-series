# Square crops (1024x1024) + edit masks (transparent = editable area) for aligned mouth edits.
# CROPS[name] = (src image in scene3/gen, crop box x0 y0 size (source px), edit ellipse cx cy rx ry angle (source px)[, polygon])
# Rex's big curved grins do not fit an ellipse (the corners sit far above the middle), so those use a BAND polygon that follows the measured
# closed-mouth line: `up` px above it, `dn` px below it, ends extended.  Mouth lines measured on the keys at 2-4x (qc/mz*.jpg).
import os, sys
import numpy as np, cv2
from PIL import Image, ImageDraw
A = '/Users/loganbishop/Documents/Personal/lantern-series/ep05/scene5/gen/'
SCR = '/Users/loganbishop/Documents/Personal/lantern-series/ep05/scene5/qc/'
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
    cx, cy, rx, ry, ang = e; cy += 3; ry *= 1.3; e = (cx, cy, rx, ry, ang)      # room below the closed line for the dropped lower lip
    s = int(max(6 * rx, 170)); return (src, (int(cx - s / 2), int(cy - s / 2), s), e)
# closed-mouth lines measured on the keys at 4-5x (scratch mz*.jpg): centre, half-width (+ a little), half-height of the edit, angle
CROPS = {
    'lphone_open': ell('luye_phone', (540, 271, 36, 14, -11)),
    'lback_open': ell('luye_back', (1068, 296, 34, 13, -6)),
    'lpoint_open': ell('luye_point', (563, 264, 33, 13, -8)),
    'two_open': ell('two', (466, 255, 17, 10, 2)),
    'spov_open': ell('siyu_pov', (767.5, 306.5, 22, 12, 0)),
    'shut_open': ell('siyu_shut', (554, 480, 42, 15, 1)),
    'touch_open': ell('logan_touch', (462, 446, 54, 18, -6)),
    'lclose_open': ell('logan_close', (802, 612, 78, 25, -3)),
    'shou_open': ell('spies', (1052, 424, 33, 13, -8)),
    'pang_open': ell('spies', (510, 460, 46, 15, 1)),
}
import json as _json
_x = os.path.dirname(os.path.abspath(__file__)) + '/crops_extra.json'            # mouths measured after the later drawings came in
if os.path.exists(_x):
    for _k, (_src, _e) in _json.load(open(_x)).items(): CROPS[_k] = ell(_src, tuple(_e))
# one masked edit opens four mouths: a 2x2 sheet of 512-px crops
TILES = {'tA': ['lphone_open', 'lback_open', 'lpoint_open', 'two_open'],
         'tB': ['spov_open', 'shut_open', 'touch_open', 'sboard_open'],
         'tC': ['lclose_open', 'fist_open', 'shou_open', 'pang_open']}
_LY = "the young man's mouth OPEN mid-word, a relaxed medium-open talking mouth: a dark mouth interior, a thin strip of upper teeth, his cocky look unchanged"
_SY = "the young woman's small mouth OPEN mid-word: a small neat oval, dark inside, a thin strip of upper teeth; soft natural lips"
_LG = "the man's mouth OPEN mid-word: a medium-open talking mouth, dark inside, a thin strip of upper teeth; plain lips"
DESC = {'lphone_open': _LY, 'lback_open': _LY, 'lpoint_open': _LY + "; he is seen from his right side in three-quarter view",
        'two_open': "the young man is in near-PROFILE facing right: his mouth OPEN mid-word, a small dark wedge opening at the front of the lips, a hint of upper teeth; the profile of nose and chin unchanged",
        'spov_open': _SY, 'shut_open': _SY + "; her eyes stay shut", 'sboard_open': _SY + ", excited", 'touch_open': _LG, 'lclose_open': _LG,
        'fist_open': _LG + ", shouting one word: a bigger open mouth, jaw dropped a little",
        'shou_open': "the thin young man's mouth OPEN mid-word, small and nervous: dark inside, a thin strip of upper teeth",
        'pang_open': "the heavy man's mouth OPEN mid-word under his moustache, talking with his mouth full: dark inside, lower lip dropped; the moustache unchanged"}
TILE_DESC = {t: [DESC[k] for k in ks] for t, ks in TILES.items()}
def make_tile(t):
    base = Image.new('RGB', (1024, 1024)); mm = np.full((1024, 1024), 255, np.uint8)
    for i, k in enumerate(TILES[t]):
        src, (x0, y0, s), e = CROPS[k][:3]; cx, cy, rx, ry, ang = e
        ox, oy = 512 * (i % 2), 512 * (i // 2); f = 512 / s
        base.paste(Image.open(A + src + '.png').convert('RGB').crop((x0, y0, x0 + s, y0 + s)).resize((512, 512), Image.LANCZOS), (ox, oy))
        cv2.ellipse(mm, (int(round(ox + (cx - x0) * f)), int(round(oy + (cy - y0) * f))), (int(round(rx * f)), int(round(ry * f))), ang, 0, 360, 0, -1, cv2.LINE_AA)
    base.save(A + f'crops/{t}_base.png')
    Image.fromarray(np.dstack([np.zeros((1024, 1024, 3), np.uint8), mm]), 'RGBA').save(A + f'crops/{t}_mask.png')
    a_ = np.array(base); cs, _ = cv2.findContours((mm < 128).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(a_, cs, -1, (255, 0, 0), 2)
    Image.fromarray(a_).save(SCR + f'crops_{t}.jpg', quality=88)
if __name__ == '__main__':
    for t in sys.argv[1:]: make_tile(t); print(t, TILES[t])
