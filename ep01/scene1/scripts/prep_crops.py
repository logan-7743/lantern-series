# Square crops (1024x1024) + edit masks (transparent = editable ellipse) for aligned mouth / blink / cow edits.
# CROPS[name] = (src image in scene1/gen, crop box x0 y0 size (source px), edit ellipse cx cy rx ry (source px))
import os, sys
from PIL import Image, ImageDraw
A = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene1/gen/'
SCR = '/private/tmp/claude-501/s/204119412458/scratchpad/cs/'
os.makedirs(A + 'crops', exist_ok=True)
CROPS = {
    'umm_face': ('logan_hug', (553, 13, 430), (768, 228, 150, 108)),
    'lcage_open2': ('logan_cage', (608, 133, 378), (797, 322, 63, 32)),
    'cash_open2':  ('logan_cash',  (632, 196, 432), (848, 416, 72, 28, -12.3)),
    'plead_open2': ('logan_plead', (951, 156, 240), (1071, 276, 40, 22)),
    'hug_open2': ('logan_hug', (600, 115, 336), (768, 283, 58, 44)),   # r4: taller so the lower lip fits inside the mask
    'lei_open':     ('lei_cage',     (619, 126, 240), (739, 246, 40, 22)),
    'lei_blink':    ('lei_cage',     (593, 49, 240), (713, 169, 78, 26)),
    'biao_open':    ('biao_cage',    (600, 203, 220), (710, 313, 40, 20)),
    'lcage_open':   ('logan_cage',   (685, 211, 220), (795, 321, 38, 20)),
    'lcage_blink':  ('logan_cage',   (664, 118, 240), (784, 238, 82, 26)),
    'cash_open':    ('logan_cash',   (719, 298, 240), (842, 418, 55, 22)),
    'ups_open':     ('logan_upside', (646, 291, 240), (772, 411, 55, 22)),
    'hug_open':     ('logan_hug',    (648, 168, 220), (758, 278, 38, 18)),
    'ring_open':    ('siyu_ring',    (793, 277, 160), (873, 357, 26, 14)),
    'ring_blink':   ('siyu_ring',    (800, 173, 200), (900, 273, 90, 24)),
    'air_open':     ('siyu_air',     (835, 202, 140), (905, 272, 22, 12)),
    'air_blink':    ('siyu_air',     (841, 152, 140), (911, 222, 60, 18)),
    'hero_blink':   ('logan_hero',   (689, 70, 240), (809, 190, 85, 22)),
    'cow_turn':     ('farm',         (620, 500, 300), (770, 650, 62, 62)),
    'hugt_open':    ('hug_taxi',     (1199, 155, 90), (1244, 200, 11, 6)),
    'plead_open':   ('logan_plead',  (957, 152, 240), (1077, 274, 26, 13)),
    'hugs_open':    ('hug_siyu',     (748, 252, 160), (828, 333, 15, 8)),
}
def make(k):
    src, (x0, y0, s), el = CROPS[k][:3]
    cx, cy, rx, ry = el[:4]
    poly = CROPS[k][3] if len(CROPS[k]) > 3 else None
    if len(el) > 4:   # rotated ellipse -> polygon
        import math
        a = math.radians(el[4]); ca, sa = math.cos(a), math.sin(a)
        poly = [(cx + rx * math.cos(u) * ca - ry * math.sin(u) * sa, cy + rx * math.cos(u) * sa + ry * math.sin(u) * ca)
                for u in [i * 2 * math.pi / 72 for i in range(72)]]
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
