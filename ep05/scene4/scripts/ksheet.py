# labelled sheet of drawings.  usage: ksheet.py out.jpg cols width name[:label] ...   (names relative to gen/, or absolute paths)
import sys, os
from PIL import Image, ImageDraw, ImageFont
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep05/scene4/gen/'
out, cols, wd = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); items = [a.partition(':') for a in sys.argv[4:]]
ims = []
f = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 28)
for n, _, lab in items:
    p = n if n.startswith('/') else G + n + ('' if n.endswith('.png') else '.png')
    im = Image.open(p).convert('RGB'); im = im.resize((wd, int(im.height * wd / im.width)), Image.LANCZOS)
    d = ImageDraw.Draw(im); t = lab or os.path.basename(n); d.rectangle([0, 0, d.textlength(t, font=f) + 16, 38], fill=(0, 0, 0)); d.text((8, 4), t, font=f, fill=(255, 255, 0) if not t.endswith('*') else (90, 255, 90))
    ims.append(im)
h = max(i.height for i in ims); rows = (len(ims) + cols - 1) // cols
sh = Image.new('RGB', (wd * cols, h * rows), (30, 30, 30))
for i, im in enumerate(ims): sh.paste(im, (wd * (i % cols), h * (i // cols)))
sh.save(out, quality=88); print(out, sh.size)
