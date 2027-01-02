# QC contact sheets: sheet.py out_prefix cols rows img1 img2 ...   (each tile 640x360, labelled with its file name)
import sys, os
from PIL import Image, ImageDraw
pre, cols, rows = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); fs = sys.argv[4:]; per = cols * rows
for s in range(0, len(fs), per):
    sh = Image.new('RGB', (640 * cols, 360 * rows))
    for i, f in enumerate(fs[s:s + per]):
        im = Image.open(f).convert('RGB').resize((640, 360), Image.LANCZOS); d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 250, 16], fill=(0, 0, 0)); d.text((4, 2), os.path.basename(f)[-28:], fill=(255, 255, 0))
        sh.paste(im, (640 * (i % cols), 360 * (i // cols)))
    sh.save(f'{pre}_{s // per}.jpg', quality=88)
