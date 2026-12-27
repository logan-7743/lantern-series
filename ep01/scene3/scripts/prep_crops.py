# Square crops (1024x1024) + edit masks (transparent = editable ellipse) for aligned mouth / blink / cow edits.
# CROPS[name] = (src image in scene1/gen, crop box x0 y0 size (source px), edit ellipse cx cy rx ry (source px))
import os, sys
from PIL import Image, ImageDraw
A = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene3/gen/'
SCR = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene3/qc/'
os.makedirs(A + 'crops', exist_ok=True)
CROPS = {
    'pang_open':   ('v_int',      (305, 200, 240), (425, 322, 40, 16)),
    'pang_look':   ('v_int',      (300, 118, 240), (420, 238, 74, 22)),
    'rise_open':   ('logan_rise', (547, 135, 288), (691, 279, 48, 13, -11)),   # r4: 033a is now said in the leaned-over pose
    'shou_open':   ('v_int',      (1037, 211, 220), (1147, 321, 33, 16)),   # r4: re-centred on the real mouth line (y 319, x 1125-1170); old ellipse sat 17 px low -> two mouths
    'shou_look':   ('v_int',      (1030, 140, 240), (1150, 262, 82, 24)),
    'zphone_open': ('z_phone',    (581, 190, 240), (701, 310, 46, 18)),
    'leia_open':   ('lei_a',      (663, 151, 240), (783, 271, 40, 15)),
    'leiecu_open': ('lei_ecu',    (600, 425, 480), (840, 665, 170, 60)),
    'zseat_open':  ('zhou_seat',  (746, 202, 240), (866, 322, 38, 14)),
    'siyu_open':   ('siyu_seat',  (786, 265, 200), (886, 365, 22, 11)),
    'ssteps_open': ('siyu_steps', (845, 255, 200), (945, 355, 22, 11)),
    'thumbs_open': ('logan_thumbs', (692, 131, 240), (828, 256, 56, 20)),
    'watch_open':  ('lei_watch',  (628, 170, 240), (748, 290, 38, 14)),
    'siyu_blink':  ('siyu_seat',  (780, 165, 200), (880, 265, 80, 22)),
    'pitch_open':  ('logan_pitch', (645, 142, 240), (771, 259, 58, 20)),
    'shady_open':  ('logan_shady', (584, 371, 240), (708, 487, 82, 24)),
    'finger_open': ('logan_finger', (716, 282, 240), (838, 394, 62, 20)),
    'frown_open':  ('lei_frown',  (655, 258, 240), (781, 379, 56, 18)),
    'panic_open':  ('zhou_panic', (724, 214, 240), (844, 334, 60, 22)),
}
def make(k):
    src, (x0, y0, s), ell = CROPS[k][:3]
    cx, cy, rx, ry = ell[:4]; ang = ell[4] if len(ell) > 4 else 0
    poly = CROPS[k][3] if len(CROPS[k]) > 3 else None
    im = Image.open(A + src + '.png').convert('RGB').crop((x0, y0, x0 + s, y0 + s)).resize((1024, 1024), Image.LANCZOS)
    im.save(A + f'crops/{k}_base.png')
    f = 1024 / s
    m = Image.new('RGBA', (1024, 1024), (0, 0, 0, 255))
    if poly: ImageDraw.Draw(m).polygon([((x - x0) * f, (y - y0) * f) for x, y in poly], fill=(0, 0, 0, 0))
    else:
        import numpy as np, cv2
        mm = np.full((1024, 1024), 255, np.uint8)
        cv2.ellipse(mm, (int(round((cx - x0) * f)), int(round((cy - y0) * f))), (int(round(rx * f)), int(round(ry * f))), ang, 0, 360, 0, -1, cv2.LINE_AA)
        m = Image.fromarray(np.dstack([np.zeros((1024, 1024, 3), np.uint8), mm]), 'RGBA')
    m.save(A + f'crops/{k}_mask.png')
    pv = im.copy(); d = ImageDraw.Draw(pv)
    if poly: d.polygon([((x - x0) * f, (y - y0) * f) for x, y in poly], outline=(255, 0, 0), width=4)
    else:
        import numpy as np, cv2
        a_ = np.array(pv); cv2.ellipse(a_, (int((cx - x0) * f), int((cy - y0) * f)), (int(rx * f), int(ry * f)), ang, 0, 360, (255, 0, 0), 4, cv2.LINE_AA); pv = Image.fromarray(a_); d = ImageDraw.Draw(pv)
    d.text((10, 10), k, fill=(255, 255, 0))
    return pv.resize((300, 300))
if __name__ == '__main__':
    ks = sys.argv[1:] or list(CROPS)
    pvs = [make(k) for k in ks]
    cols = 5; rows = (len(pvs) + cols - 1) // cols
    sheet = Image.new('RGB', (300 * cols, 300 * rows))
    for i, p in enumerate(pvs): sheet.paste(p, (300 * (i % cols), 300 * (i // cols)))
    sheet.save(SCR + 'crops.jpg')
    print(ks)
