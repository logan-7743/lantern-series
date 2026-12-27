# Square crops (1024x1024) + edit masks (transparent = editable ellipse) for aligned mouth / blink / cow edits.
# CROPS[name] = (src image in scene1/gen, crop box x0 y0 size (source px), edit ellipse cx cy rx ry (source px))
import os, sys
from PIL import Image, ImageDraw
A = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene6/gen/'
SCR = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene6/qc/'
os.makedirs(A + 'crops', exist_ok=True)
CROPS = {   # scene 6: (src, (x0, y0, crop size), (cx, cy, rx, ry[, angle deg])) measured on the keys at 4x (mouth line midpoint, rx = 0.65*w+8)
    'leihand_open':  ('lei_hand',   (538, 33, 360), (718, 213, 60, 28, -8)),
    'laughc_open':   ('lei_laugh',  (513, 0, 390), (708, 170, 65, 30, -3)),
    'scage_open':    ('siyu_cage',  (661, 234, 220), (771, 344, 26, 13, 10)),
    'sphone_open':   ('siyu_phone', (788, 223, 222), (898, 333, 37, 17, 3)),
    'ssmile_open':   ('siyu_smile', (774, 312, 258), (903, 441, 43, 21, 8)),
    'limp_open':     ('logan_limp', (695, 51, 220), (805, 161, 32, 16, -14)),
    'ayi_open':      ('ayi_cu',     (616, 242, 288), (760, 386, 48, 24, -14)),
    'ice_open':      ('logan_ice',  (685, 50, 222), (796, 161, 37, 17, -8)),
    'shake_eye':     ('handshake',  (478, 109, 220), (588, 219, 30, 14, 0)),
    'shake_open':    ('handshake',  (507, 168, 220), (617, 278, 28, 16, -7)),
    'pharm_open':    ('pharm_wide', (313, 57, 220), (423, 167, 31, 15, 16)),
    'rex_open':      ('rex_face',   (440, 151, 654), (767, 478, 100, 31, 0)),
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
