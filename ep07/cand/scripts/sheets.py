# one labelled sheet per pose (A B / C D) and 16:9 versions of the picks (the drawings are 3:2 and use the full height: widen the sides, never crop)
import os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
H = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/cand/'; F = lambda s: ImageFont.truetype('/System/Library/Fonts/Hiragino Sans GB.ttc', s, index=2)
T = {'bodylock': 'BODY LOCK  5.10', 'single': 'STANDING SINGLE LEG  5.19', 'kob': 'KNEE ON BELLY  6.1', 'standup': 'TECHNICAL STAND-UP  6.8'}; PICK = {'bodylock': 'C', 'single': 'D', 'kob': 'C', 'standup': 'C'}
for k, t in T.items():
    s = Image.new('RGB', (2120, 1510), (245, 245, 242)); d = ImageDraw.Draw(s); d.text((24, 14), t, font=F(44), fill=(20, 20, 20)); d.text((2096, 14), f'my pick: {PICK[k]}', font=F(44), fill=(170, 60, 20), anchor='ra')
    for i, c in enumerate('ABCD'):
        im = Image.open(f'{H}{k}_{c}.png').convert('RGB').resize((1044, 696), Image.LANCZOS); x, y = 12 + (i % 2) * 1052, 86 + (i // 2) * 708; s.paste(im, (x, y))
        d.rectangle([x, y, x + 92, y + 92], fill=(255, 205, 60)); d.text((x + 46, y + 46), c, font=F(70), fill=(0, 0, 0), anchor='mm')
    s.save(f'{H}{k}.jpg', quality=90)
    a = np.array(Image.open(f'{H}{k}_{PICK[k]}.png').convert('RGB'))
    # sides: mirror the background; below the canvas line (kob, standup: a foot is near the edge) repeat a softened edge column instead, so no foot is doubled
    p = 142; o = np.pad(a, ((0, 0), (p, p), (0, 0)), 'reflect'); y = {'kob': 712, 'standup': 598}.get(k)
    if y:
        for col, sl in ((a[y:, :3], slice(0, p)), (a[y:, -3:], slice(-p, None))): o[y:, sl] = cv2.GaussianBlur(np.repeat(col.mean(1, keepdims=True).astype(np.float32), p, 1), (0, 0), 14)
    Image.fromarray(o).save(f'{H}{k}_{PICK[k]}_wide.png')
