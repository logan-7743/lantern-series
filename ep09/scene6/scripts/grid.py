# Enlarged crop with a source-pixel grid, for measuring.   usage: grid.py OUT.jpg key:x0,y0,w[,step] ...
import sys, os
from PIL import Image, ImageDraw
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../gen/'); T = 760; out = []
for a in sys.argv[2:]:
    k, r = a.split(':'); v = list(map(int, r.split(','))); x0, y0, w = v[:3]; st = v[3] if len(v) > 3 else 10; f = T / w
    im = Image.open(A + k + '.png').convert('RGB').crop((x0, y0, x0 + w, y0 + w)).resize((T, T), Image.LANCZOS); d = ImageDraw.Draw(im)
    for g in range((x0 // st + 1) * st, x0 + w, st): X = (g - x0) * f; d.line([(X, 0), (X, T)], fill=(0, 255, 255) if g % (5 * st) == 0 else (70, 110, 110)); (g % (2 * st) == 0) and d.text((X + 1, 1), str(g), fill=(255, 255, 0))
    for g in range((y0 // st + 1) * st, y0 + w, st): Y = (g - y0) * f; d.line([(0, Y), (T, Y)], fill=(0, 255, 255) if g % (5 * st) == 0 else (70, 110, 110)); (g % (2 * st) == 0) and d.text((1, Y + 1), str(g), fill=(255, 255, 0))
    d.text((T // 2, T - 14), k, fill=(255, 80, 80)); out.append(im)
n = min(3, len(out)); S = Image.new('RGB', (T * n, T * ((len(out) + n - 1) // n)))
for i, im in enumerate(out): S.paste(im, (T * (i % n), T * (i // n)))
S.save(sys.argv[1], quality=90)
