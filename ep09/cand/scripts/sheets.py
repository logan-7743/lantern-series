# One labelled contact sheet per position: single_leg.jpg, inside_overhand.jpg, knee_tap.jpg.  Letters and "my pick" are code.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../ref/scripts'))
from paths import CAND as C
from ui7 import F
from PIL import Image, ImageDraw
S = {'single_leg': 'Scene 4 rows 6, 8: the stuck single leg', 'inside_overhand': 'Scene 7 row 9: inside the overhand', 'knee_tap': 'Scene 7 row 10: the knee tap'}
for k, t in S.items():
    ls, pick = 'ABC', 'A'; W, H, B, Q = 1080, 720, 80, 60; im = Image.new('RGB', (W * 2 + 30, B + 2 * (H + Q + 10)), (24, 24, 28)); d = ImageDraw.Draw(im); d.text((20, B / 2), t, font=F(44), fill=(255, 240, 205), anchor='lm')
    for i, l in enumerate(ls):
        x, y = 10 + (i % 2) * (W + 10), B + (i // 2) * (H + Q + 10); im.paste(Image.open(C + f'{k}_{l}.png').convert('RGB').resize((W, H), Image.LANCZOS), (x, y)); on = l == pick
        d.rounded_rectangle([x + 16, y + 16, x + 156, y + 156], 22, fill=(255, 205, 90) if on else (20, 20, 24), outline=(255, 205, 90), width=5); d.text((x + 86, y + 86), l, font=F(108), fill=(20, 20, 24) if on else (255, 205, 90), anchor='mm')
        if on: d.text((x + 10, y + H + Q / 2), 'my pick', font=F(42), fill=(255, 205, 90), anchor='lm')
    im.save(C + k + '.jpg', quality=90)
