# zoomed mouth crops with a source-pixel grid.  usage: mouthzoom.py out.jpg name:cx:cy:half ...
import sys
from PIL import Image, ImageDraw
G='/Users/loganbishop/Documents/Personal/lantern-series/ep04/scene4/gen/'
ts=[]
for a in sys.argv[2:]:
    n,cx,cy,h=a.split(':'); cx,cy,h=int(cx),int(cy),int(h)
    im=Image.open(G+n+'.png').convert('RGB').crop((cx-h,cy-h,cx+h,cy+h)).resize((640,640),Image.LANCZOS); d=ImageDraw.Draw(im); f=640/(2*h)
    st=20 if h<=160 else 40
    for x in range((cx-h)//st*st+st,cx+h,st):
        d.line([((x-cx+h)*f,0),((x-cx+h)*f,640)],fill=(255,255,0),width=1); d.text(((x-cx+h)*f+2,2),str(x),fill=(255,255,0))
    for y in range((cy-h)//st*st+st,cy+h,st):
        d.line([(0,(y-cy+h)*f),(640,(y-cy+h)*f)],fill=(0,255,255),width=1); d.text((2,(y-cy+h)*f+2),str(y),fill=(0,255,255))
    ts.append(im)
S=Image.new('RGB',(640*min(len(ts),3),640*((len(ts)+2)//3)))
for i,t in enumerate(ts): S.paste(t,(640*(i%3),640*(i//3)))
S.save(sys.argv[1],quality=88)
