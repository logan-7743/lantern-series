# labelled contact sheet of candidates.  usage: candsheet.py OUT.jpg "title" [--cols N] label=path[=note] ...   (a label starting with * is the pick)
import sys
from PIL import Image, ImageDraw, ImageFont
out, title = sys.argv[1], sys.argv[2]; a = sys.argv[3:]; cols = 3
if a and a[0] == '--cols': cols = int(a[1]); a = a[2:]
F = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 44); f2 = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 26)
tw, th = 960, 640; rows = (len(a) + cols - 1) // cols
S = Image.new('RGB', (cols * tw, rows * (th + 70) + 70), (18, 18, 22)); d = ImageDraw.Draw(S)
d.text((20, 14), title, font=F, fill=(255, 255, 255))
for i, it in enumerate(a):
    p = it.split('=', 2); lab, path = p[0], p[1]; note = p[2] if len(p) > 2 else ''
    pick = lab.startswith('*'); lab = lab.lstrip('*')
    x, y = (i % cols) * tw, 70 + (i // cols) * (th + 70)
    im = Image.open(path).convert('RGB'); im.thumbnail((tw - 8, th - 8)); S.paste(im, (x + 4, y + 4))
    if pick: d.rectangle([x + 1, y + 1, x + tw - 2, y + th + 66], outline=(90, 230, 120), width=7)
    d.rectangle([x + 4, y + 4, x + 84, y + 64], fill=(0, 0, 0)); d.text((x + 22, y + 10), lab, font=F, fill=(90, 230, 120) if pick else (255, 255, 255))
    d.text((x + 12, y + th + 14), ('PICK  ' if pick else '') + note, font=f2, fill=(90, 230, 120) if pick else (210, 210, 210))
S.save(out, quality=88); print(out, S.size)
