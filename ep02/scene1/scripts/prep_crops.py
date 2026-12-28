# Square crops (1024x1024) + edit masks (transparent = editable ellipse) for aligned mouth / blink / cow edits.
# CROPS[name] = (src image in scene1/gen, crop box x0 y0 size (source px), edit ellipse cx cy rx ry (source px))
import os, sys
from PIL import Image, ImageDraw
A = '/Users/loganbishop/Documents/Personal/lantern-series/ep02/scene1/gen/'
SCR = '/Users/loganbishop/Documents/Personal/lantern-series/ep02/scene1/qc/'
os.makedirs(A + 'crops', exist_ok=True)
CROPS = {   # ep02 scene 1: (src, (x0, y0, crop size), (cx, cy, rx, ry, angle deg)); mouth line measured on the keys at 4x (qc/mz*.jpg)
    'cap_open': ('logan_cap', (397, 197, 288), (541, 341, 48, 22, -19)),   # v1 patch, still used (line 3)
    'kidp_open': ('kid_point', (577, 400, 220), (687, 510, 14, 8, -5)),
    'kids_open': ('kid_sparkle', (714, 370, 276), (852, 508, 46, 22, -13)),
    'grin_open': ('logan_grin', (642, 118, 240), (762, 238, 34, 17, -13)),   # wardrobe round: re-measured on the redrawn keys (qc/mz6.jpg)
    'ltouch_open': ('logan_touch', (642, 352, 312), (798, 508, 52, 25, -8)),
    'desk_open': ('siyu_desk', (720, 241, 220), (830, 351, 26, 13, -14)),
    'dead2_open': ('siyu_dead', (673, 234, 220), (783, 344, 29, 14, -10)),
    'lphone_open': ('logan_phone', (630, 160, 230), (745, 276, 36, 18, -9)),
    'lok_open': ('logan_ok', (610, 249, 300), (760, 399, 54, 24, -7)),   # line 18 (confident key)
    'lift_open': ('logan_lift', (516, 358, 300), (666, 508, 50, 23, -22)),   # v3 line 2a: closed line measured (635,517)-(694,493) at 10x (qc/v3_mz_lift2.jpg)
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
