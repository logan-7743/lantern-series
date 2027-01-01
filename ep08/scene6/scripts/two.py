# the preview stills (or listed pictures) three to a row in the scratch folder, for a close look.   usage: two.py out.jpg cols file ...
import sys
from PIL import Image
c = int(sys.argv[2]); fs = sys.argv[3:]; w = 1920 // c; ims = [Image.open(f).convert('RGB') for f in fs]; h = int(w * max(i.size[1] / i.size[0] for i in ims)); o = Image.new('RGB', (w * c, h * ((len(fs) + c - 1) // c)))
for i, m in enumerate(ims): o.paste(m.resize((w, int(w * m.size[1] / m.size[0])), Image.LANCZOS), (w * (i % c), h * (i // c)))
o.save(sys.argv[1], quality=90)
