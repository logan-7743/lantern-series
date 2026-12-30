# zoom.py out.jpg key:x0:y0:x1:y1 ...  crops of the drawings side by side, 700 px wide each
import sys
from PIL import Image, ImageDraw
G='/Users/loganbishop/Documents/Personal/lantern-series/ep06/scene3/gen/'; t=[]
for a in sys.argv[2:]:
    k,*b=a.split(':'); import os; im=Image.open(G+('layers/key_' if os.path.exists(G+'layers/key_'+k+'.png') else '')+k+'.png').convert('RGB').crop(tuple(map(int,b))); im=im.resize((700,int(700*im.size[1]/im.size[0])),Image.LANCZOS); ImageDraw.Draw(im).text((6,4),k,fill=(255,255,0)); t.append(im)
h=max(i.size[1] for i in t); r=(len(t)+2)//3; s=Image.new('RGB',(2100,h*r))
for i,m in enumerate(t): s.paste(m,(700*(i%3),h*(i//3)))
s.save(sys.argv[1],quality=88)
