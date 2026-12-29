# measuring aid: drawings with a labelled grid (source px).   usage: grid.py out.jpg cols key[:x0,y0,x1,y1] ...   (a crop box zooms that region to the cell)
import sys
from PIL import Image, ImageDraw, ImageFont
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep05/scene4/gen/'
out, cols = sys.argv[1], int(sys.argv[2]); cells = []
f = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 22)
for a in sys.argv[3:]:
    k, _, box = a.partition(':'); im = Image.open(G + k + '.png').convert('RGB')
    x0, y0, x1, y1 = map(int, box.split(',')) if box else (0, 0, im.width, im.height)
    s = 1536 / (x1 - x0); c = im.crop((x0, y0, x1, y1)).resize((1536, int((y1 - y0) * s)), Image.LANCZOS); d = ImageDraw.Draw(c)
    w = x1 - x0; st = 128 if w > 1000 else 64 if w > 500 else 32 if w > 250 else 16
    for x in range((x0 // st + 1) * st, x1, st):
        X = (x - x0) * s; d.line([(X, 0), (X, c.height)], fill=(255, 255, 0), width=1); d.text((X + 3, 3), str(x), font=f, fill=(255, 255, 0), stroke_width=3, stroke_fill=(0, 0, 0))
    for y in range((y0 // st + 1) * st, y1, st):
        Y = (y - y0) * s; d.line([(0, Y), (c.width, Y)], fill=(0, 255, 255), width=1); d.text((3, Y + 3), str(y), font=f, fill=(0, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0))
    d.text((c.width - 300, c.height - 34), k, font=f, fill=(255, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0)); cells.append(c)
h = max(c.height for c in cells); rows = (len(cells) + cols - 1) // cols
sh = Image.new('RGB', (1536 * cols, h * rows), (30, 30, 30))
for i, c in enumerate(cells): sh.paste(c, (1536 * (i % cols), h * (i // cols)))
sh.save(out, quality=88); print(out, sh.size)
