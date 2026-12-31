# One labelled contact sheet per position: hook_body.jpg, counter.jpg, hook_rib.jpg, fall.jpg.  Letters and "my pick" are code.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../ref/scripts'))
from paths import CAND as C
from ui7 import F
from PIL import Image, ImageDraw
S = {'hook_body': ('Scene 6 row 4: left hook to the body', 'ABC', 'A', {}), 'counter': ('Scene 6 row 10: the straight left', 'ABC', 'A', {}), 'hook_rib': ('Scene 6 row 13: hook to the taped rib', 'AB', 'A', {}),
     'fall': ('Scene 7 rows 1 to 3: the fall', 'ABCD', 'BCD', {'A': 'row 1', 'B': 'row 1', 'C': 'row 2', 'D': 'row 3'})}
for k, (t, ls, pick, sub) in S.items():
    W, H, B = 1080, 720, 70; Q = 64; R = (len(ls) + 1) // 2; im = Image.new('RGB', (W * 2 + 30, B + R * (H + Q + 10)), (24, 24, 28)); d = ImageDraw.Draw(im); d.text((20, B / 2), t, font=F(40), fill=(255, 240, 205), anchor='lm')
    for i, l in enumerate(ls):
        x, y = 10 + (i % 2) * (W + 10), B + (i // 2) * (H + Q + 10); im.paste(Image.open(C + f'{k}_{l}.png').convert('RGB').resize((W, H), Image.LANCZOS), (x, y)); on = l in pick
        d.rounded_rectangle([x + 16, y + 16, x + 116, y + 116], 18, fill=(255, 205, 90) if on else (20, 20, 24), outline=(255, 205, 90), width=4); d.text((x + 66, y + 66), l, font=F(76), fill=(20, 20, 24) if on else (255, 205, 90), anchor='mm')
        s = '  '.join(q for q in (sub.get(l), 'my pick' if on else None) if q)
        if s: d.text((x + 10, y + H + Q / 2), s, font=F(40), fill=(255, 205, 90) if on else (230, 230, 230), anchor='lm')
    im.save(C + k + '.jpg', quality=90)
