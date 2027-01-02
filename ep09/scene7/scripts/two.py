# two drawings on one sheet, for looking at them.   usage: two.py out.jpg a.png b.png
import sys
from PIL import Image
o = Image.new('RGB', (1400, 1870))
for i, p in enumerate(sys.argv[2:4]): o.paste(Image.open(p).convert('RGB').resize((1400, 933), Image.LANCZOS), (0, i * 936))
o.save(sys.argv[1], quality=90)
