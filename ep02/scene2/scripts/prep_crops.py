# Square crops (1024x1024) + edit masks (transparent = editable ellipse) for aligned mouth / blink / cow edits.
# CROPS[name] = (src image in scene1/gen, crop box x0 y0 size (source px), edit ellipse cx cy rx ry (source px))
import os, sys
from PIL import Image, ImageDraw
A = '/Users/loganbishop/Documents/Personal/lantern-series/ep02/scene2/gen/'
SCR = '/Users/loganbishop/Documents/Personal/lantern-series/ep02/scene2/qc/'
os.makedirs(A + 'crops', exist_ok=True)
CROPS = {   # ep02 scene 2: (src, (x0, y0, crop size), (cx, cy, rx, ry, angle deg)); mouth line measured on the keys at 4x (qc/mz*.jpg)
    'trophy_open': ('l_trophy', (617, 170, 342), (788, 341, 57, 24, 15.5)),
    'oflat_open': ('o_flat', (584, 268, 220), (694, 378, 40, 15, -3)),
    'clink_open': ('s_clink', (704, 260, 222), (815, 371, 37, 18, -1)),
    'slump_open': ('l_slump', (661, 281, 264), (793, 413, 44, 20, 15)),
    'talk_open': ('s_talk', (493, 296, 220), (603, 406, 35, 17, 0)),
    'rich_open': ('l_rich', (645, 272, 252), (771, 398, 42, 22, -7)),
    'eat_open': ('s_eat', (653, 331, 220), (763, 441, 33, 16, -3)),
    'yes_open': ('l_yes', (571, 159, 390), (766, 354, 65, 26, 12.5)),
    'grab_open': ('s_grab', (655, 294, 220), (765, 404, 35, 17, 0)),
    'small_open': ('l_small', (589, 348, 246), (712, 471, 41, 20, 4)),
    'point_open': ('s_point', (704, 283, 220), (814, 393, 35, 17, 0)),
    'nod_open': ('l_nod', (535, 278, 306), (688, 431, 51, 22, 20)),
    'film_open': ('s_film', (700, 288, 220), (810, 398, 34, 17, -11.5)),
    'yell_open': ('s_yell', (849, 138, 220), (959, 248, 22, 11, 3)),
    'xia_open': ('l_xia', (579, 159, 360), (759, 339, 60, 24, 16)),     # v3 pass: line 5a.  closed line measured (720,325)-(797,347)
    'rect_open': ('l_rect', (605, 183, 282), (746, 324, 47, 21, 17)),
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
