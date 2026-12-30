# The hoodie sheet came back with the gold barrel on BOTH temple arms. Paint the two on HIS LEFT arm dark (code, no image call).
from PIL import Image, ImageDraw, ImageFilter
p = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/ref/'
im = Image.open(p + 'rejected/logan_hoodie_before_gold_fix.png').convert('RGB'); S = 8
def poly(im, box, pts, col, hi=None):
    x0, y0, x1, y1 = box; c = im.crop(box).resize(((x1 - x0) * S, (y1 - y0) * S), Image.LANCZOS)
    d = ImageDraw.Draw(c); d.polygon([((x - x0) * S, (y - y0) * S) for x, y in pts], fill=col)
    if hi: d.line([((x - x0) * S, (y - y0) * S) for x, y in hi], fill=(84, 92, 106), width=S)
    r = c.resize((x1 - x0, y1 - y0), Image.LANCZOS); im.paste(r, (x0, y0))
poly(im, (1322, 294, 1350, 314), [(1329, 299.6), (1342.5, 298.8), (1342.5, 305.8), (1329, 308.8)], (44, 47, 56), [(1329, 301.6), (1342, 300.6)])
poly(im, (648, 108, 668, 124), [(654, 114.0), (663, 114.0), (663, 117.6), (654, 117.6)], (48, 56, 68))
im.save(p + 'logan_hoodie.png')
z = lambda b, k: im.crop(b).resize(((b[2] - b[0]) * k, (b[3] - b[1]) * k), 0)
a, b = z((1300, 280, 1400, 340), 9), z((580, 95, 710, 145), 7)
s = Image.new('RGB', (900, 900)); s.paste(a, (0, 0)); s.paste(b, (0, 545)); s.save('/private/tmp/claude-501/s/727487045136/scratchpad/g.png')
