# Square crops (1024x1024) + edit masks (transparent = editable ellipse) for aligned mouth / blink / cow edits.
# CROPS[name] = (src image in scene1/gen, crop box x0 y0 size (source px), edit ellipse cx cy rx ry (source px))
import os, sys
from PIL import Image, ImageDraw
A = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene5/gen/'
SCR = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene5/qc/'
os.makedirs(A + 'crops', exist_ok=True)
CROPS = {   # name: (key, crop (x0, y0, size), ellipse (cx, cy, rx, ry[, angle deg]))  rx = 0.65 x closed-line width + 8, ry ~ 0.5 rx
    'leipop_open':  ('lei_pop',        (617, 1, 450),   (842, 226, 75, 36)),
    'siyul_open':   ('siyu_lantern',   (759, 206, 220), (869, 316, 18, 9, 8)),
    'conf_open':    ('logan_confused', (611, 207, 306), (764, 360, 51, 24, 12)),
    'top_open':     ('logan_top',      (654, 136, 234), (771, 253, 39, 19, 5)),
    'hug_open':     ('bro_hug',        (495, 112, 366), (678, 295, 61, 29, -6)),
    'leidance_open': ('lei_dance',     (624, 58, 380),  (814, 248, 63, 30, -10)),
    'siyell_mid':   ('siyu_yell',      (703, 212, 220), (813, 322, 30, 27)),
    'dclose_open':  ('dance_close',    (799, 224, 336), (967, 392, 56, 27)),
    'becu_open':    ('biao_ecu',       (409, 354, 672), (745, 690, 105, 48, 10)),
    'shake_open':   ('logan_shake',    (1024, 382, 280),(1164, 522, 42, 20, 31)),
    'leiyes_open': ('lei_yes',(697,120,260),(827,250,48,22,4)),
    'd2_eye': ('dance2',(672,27,220),(782,138,24,16)),
    'tri3_eye': ('tri_locked3',(222,450,220),(332,560,32,24)),
    'shake3_eye': ('shake3',(220,453,220),(330,563,32,24)),
    'dclose_eye': ('dance_close',(822,130,300),(972,282,118,42)),
    'shake3_open': ('shake3',(269,490,220),(379,600,22,11,-20)),
    'calm_open': ('logan_calm',(552,347,500),(802,597,114,46,-5)),
    'hand_open': ('logan_hand',(522,291,500),(772,545,120,58,-8)),
    'd1_eye':       ('dance1',         (680, 18, 220),  (791, 128, 30, 20)),
}
import math
def epoly(el, x0, y0, f, n=72):
    cx, cy, rx, ry = el[:4]; a = math.radians(el[4] if len(el) > 4 else 0)
    return [((cx + rx * math.cos(t) * math.cos(a) - ry * math.sin(t) * math.sin(a) - x0) * f,
             (cy + rx * math.cos(t) * math.sin(a) + ry * math.sin(t) * math.cos(a) - y0) * f) for t in [2 * math.pi * i / n for i in range(n)]]
def make(k):
    src, (x0, y0, s), el = CROPS[k][:3]
    poly = CROPS[k][3] if len(CROPS[k]) > 3 else None
    im = Image.open(A + src + '.png').convert('RGB').crop((x0, y0, x0 + s, y0 + s)).resize((1024, 1024), Image.LANCZOS)
    im.save(A + f'crops/{k}_base.png')
    f = 1024 / s
    m = Image.new('RGBA', (1024, 1024), (0, 0, 0, 255))
    if poly: ImageDraw.Draw(m).polygon([((x - x0) * f, (y - y0) * f) for x, y in poly], fill=(0, 0, 0, 0))
    else: ImageDraw.Draw(m).polygon(epoly(CROPS[k][2], x0, y0, f), fill=(0, 0, 0, 0))
    m.save(A + f'crops/{k}_mask.png')
    pv = im.copy(); d = ImageDraw.Draw(pv)
    if poly: d.polygon([((x - x0) * f, (y - y0) * f) for x, y in poly], outline=(255, 0, 0), width=4)
    else: d.polygon(epoly(CROPS[k][2], x0, y0, f), outline=(255, 0, 0), width=4)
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
