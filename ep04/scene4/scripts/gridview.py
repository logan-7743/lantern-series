# full-key grid views (source px).  usage: gridview.py out.jpg name[:flip] ...
import sys
from PIL import Image, ImageDraw, ImageOps
G='/Users/loganbishop/Documents/Personal/lantern-series/ep04/scene4/gen/'
ts=[]
for a in sys.argv[2:]:
    n,*o=a.split(':'); im=Image.open(G+n+'.png').convert('RGB')
    if o: im=ImageOps.mirror(im)
    t=im.resize((960,640)); d=ImageDraw.Draw(t)
    for x in range(0,1536,64):
        d.line([(x/1.6,0),(x/1.6,640)],fill=(255,255,0) if x%128==0 else (120,120,0),width=1)
        if x%128==0: d.text((x/1.6+2,2),str(x),fill=(255,255,0))
    for y in range(0,1024,64):
        d.line([(0,y/1.6),(960,y/1.6)],fill=(0,255,255) if y%128==0 else (0,120,120),width=1)
        if y%128==0: d.text((2,y/1.6+2),str(y),fill=(0,255,255))
    ts.append(t)
S=Image.new('RGB',(960*min(len(ts),2),640*((len(ts)+1)//2)))
for i,t in enumerate(ts): S.paste(t,(960*(i%2),640*(i//2)))
S.save(sys.argv[1],quality=88)
