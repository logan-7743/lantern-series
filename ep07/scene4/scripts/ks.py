# contact sheet of drawings, 960x640 tiles.  usage: ks.py out.jpg cols key ...
import sys
from PIL import Image, ImageDraw
G='/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene4/gen/'; c=int(sys.argv[2]); ks=sys.argv[3:]
r=(len(ks)+c-1)//c; sh=Image.new('RGB',(960*c,640*r))
for i,k in enumerate(ks):
    im=Image.open(G+k+'.png').convert('RGB').resize((960,640),Image.LANCZOS); ImageDraw.Draw(im).text((6,6),k,fill=(255,0,0)); sh.paste(im,(960*(i%c),640*(i//c)))
sh.save(sys.argv[1],quality=90)
