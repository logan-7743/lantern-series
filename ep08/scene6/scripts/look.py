# several drawings on one sheet, 1024 px wide each, for a close look.   usage: look.py key,key,...   -> qc/k.jpg
import sys, os
from PIL import Image, ImageDraw
G = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; ks = sys.argv[1].split(','); c = 1 if len(ks) == 1 else 2; w = 1536 if c == 1 else 1000; h = w * 2 // 3; im = Image.new('RGB', (w * c, h * ((len(ks) + c - 1) // c)))
for i, k in enumerate(ks): im.paste(Image.open(G + f'gen/{k}.png').convert('RGB').resize((w, h), Image.LANCZOS), (w * (i % c), h * (i // c))); ImageDraw.Draw(im).text((w * (i % c) + 6, h * (i // c) + 6), k, fill=(255, 255, 0))
im.save(G + 'qc/k.jpg', quality=90)
