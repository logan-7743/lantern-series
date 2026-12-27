# Square crops (1024x1024) + edit masks (transparent = editable ellipse) for aligned mouth / blink / cow edits.
# CROPS[name] = (src image in scene1/gen, crop box x0 y0 size (source px), edit ellipse cx cy rx ry (source px))
import os, sys
from PIL import Image, ImageDraw
A = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene4/gen/'
SCR = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene4/qc/'
os.makedirs(A + 'crops', exist_ok=True)
CROPS = {
    'leiup_open':  ('lei_up',      (645, 98, 240),  (766, 219, 62, 24)),
    'leicir_open': ('lei_circle',  (636, 132, 240), (756, 252, 36, 18)),
    'calm_open':   ('logan_calm',  (752, 258, 240), (872, 378, 58, 20)),
    'fold_open':   ('lei_fold',    (673, 146, 240), (793, 266, 48, 19)),
    'steps_open':  ('logan_steps', (632, 200, 240), (752, 320, 52, 19)),
    'cnerd_open':  ('logan_cnerd', (678, 161, 180), (768, 251, 37, 14)),
    'siyu_look':   ('siyu_seat',   (780, 160, 200), (880, 258, 84, 32)),
    'lcage_brow':  ('lei_cage',    (593, 40, 240),  (713, 158, 88, 36)),
    'point_open':  ('logan_point', (570, 106, 240), (680, 226, 54, 19)),
    'bconf_open':  ('biao_confused', (720, 210, 220), (830, 330, 40, 15)),
    'scage_open':  ('siyu_cage',   (857, 193, 160), (937, 274, 25, 11)),
}
def make(k):
    src, (x0, y0, s), (cx, cy, rx, ry) = CROPS[k][:3]
    poly = CROPS[k][3] if len(CROPS[k]) > 3 else None
    im = Image.open(A + src + '.png').convert('RGB').crop((x0, y0, x0 + s, y0 + s)).resize((1024, 1024), Image.LANCZOS)
    im.save(A + f'crops/{k}_base.png')
    f = 1024 / s
    m = Image.new('RGBA', (1024, 1024), (0, 0, 0, 255))
    if poly: ImageDraw.Draw(m).polygon([((x - x0) * f, (y - y0) * f) for x, y in poly], fill=(0, 0, 0, 0))
    else: ImageDraw.Draw(m).ellipse([(cx - rx - x0) * f, (cy - ry - y0) * f, (cx + rx - x0) * f, (cy + ry - y0) * f], fill=(0, 0, 0, 0))
    m.save(A + f'crops/{k}_mask.png')
    pv = im.copy(); d = ImageDraw.Draw(pv)
    if poly: d.polygon([((x - x0) * f, (y - y0) * f) for x, y in poly], outline=(255, 0, 0), width=4)
    else: d.ellipse([(cx - rx - x0) * f, (cy - ry - y0) * f, (cx + rx - x0) * f, (cy + ry - y0) * f], outline=(255, 0, 0), width=4)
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
