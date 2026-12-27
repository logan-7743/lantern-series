# Square crops (1024x1024) + edit masks (transparent = editable ellipse) for aligned mouth / blink / cow edits.
# CROPS[name] = (src image in scene1/gen, crop box x0 y0 size (source px), edit ellipse cx cy rx ry (source px))
import os, sys
from PIL import Image, ImageDraw
A = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene2/gen/'
SCR = '/private/tmp/claude-501/s/204119412458/scratchpad/cs/'
os.makedirs(A + 'crops', exist_ok=True)
CROPS = {
    'tired_bagL_eyes': ('n_tired', (748, 262, 220), (858, 373, 22, 9)),
    'tired_bagR_eyes': ('n_tired', (816, 291, 220), (926, 401, 20, 8)),
    'nerd_bagL_eyes': ('n_nerd', (595, 215, 220), (705, 325, 26, 8)),
    'nerd_bagR_eyes': ('n_nerd', (718, 188, 220), (828, 298, 26, 8)),
    'jet_open2':   ('n_jet',   (698, 313, 288), (842, 457, 48, 27, 10.0)),
    'thank_open2': ('n_thank', (590, 192, 264), (722, 324, 42, 25, -17.0)),
    # round 4: tired eyes (heavier lids + under-eye bags), progressively heavier through the scene
    'tired_eyes': ('n_tired', (725, 220, 320), (885, 370, 78, 40)),
    'fork_eyes':  ('n_fork',  (626, 90, 400), (826, 290, 105, 50)),
    'fist_eyes':  ('n_fist',  (588, 134, 440), (808, 354, 110, 50)),
    'nerd_eyes':  ('n_nerd',  (518, 50, 500), (768, 300, 135, 48)),
    'wipe_eyes':  ('n_wipe',  (572, 75, 400), (772, 275, 100, 36)),
    'tired_open2': ('n_tired', (736, 308, 258), (868, 445, 49, 24, 20.8)),   # r4b: wider so the closed line's left tip is inside   # rotated ellipse along the sloped mouth line (keeps the nose out)
    'fork_open2': ('n_fork', (638, 166, 444), (860, 388, 74, 34)),
    'nerd_open2': ('n_nerd', (524, 138, 528), (788, 402, 88, 40)),
    'wipe_open2': ('n_wipe', (616, 197, 354), (793, 374, 59, 30)),
    'owner_open':  ('n_owner',  (608, 180, 240), (728, 300, 45, 18)),
    'siyu_open':   ('n_siyu',   (713, 294, 160), (793, 374, 22, 12)),
    'siyu_blink':  ('n_siyu',   (690, 190, 200), (790, 290, 86, 22)),
    'siyu2_open':  ('n_siyu2',  (792, 323, 160), (872, 403, 22, 12)),
    'nerd_open':   ('n_nerd',   (655, 288, 240), (775, 409, 48, 20)),
    'tired_open':  ('n_tired',  (761, 333, 220), (871, 443, 36, 14)),
    'pull_open':   ('n_pull',   (490, 208, 220), (600, 322, 36, 18)),
    'panic2_open': ('n_panic2', (596, 198, 264), (728, 330, 46, 34)),
    'panic_open':  ('n_panic',  (606, 188, 220), (716, 298, 40, 20)),
    'fork_open':   ('n_fork',   (740, 275, 240), (860, 396, 52, 18)),
    'offend_open': ('n_offend', (465, 148, 240), (585, 270, 42, 18)),
    'tired_wave':  ('n_tired',  (350, 240, 460), (552, 440, 135, 175)),
    'fork_stab':   ('n_fork',   (430, 270, 440), (640, 500, 165, 200)),
    'nerd_wave':   ('n_nerd',   (130, 100, 640), (390, 400, 220, 325)),
    'spoon_in':    ('n_spoon',  (360, 140, 600), (650, 440, 235, 218)),
    'wipe_open':   ('n_wipe',   (680, 260, 220), (790, 378, 40, 16)),
    'egg_clean':   ('n_egg',    (0, 0, 1024), (0, 0, 0, 0), [(0, 0), (430, 0), (720, 520), (890, 560), (890, 830), (600, 830), (540, 700), (0, 340)]),
    'sink_flick':  ('n_sink',   (600, 0, 936), (1050, 250, 500, 175)),
    'scis_nn':     ('n_scissor', (570, 430, 520), (826, 700, 62, 265)),
    'nerd_empty':  ('n_nerd',   (130, 100, 640), (390, 420, 200, 290)),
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
