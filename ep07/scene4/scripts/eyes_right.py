# row 19: the edit opened the old man's eyes but left them on her.  The irises are repainted at the other end of the slits (toward Logan).  Coordinates: 10x crop of source box (1030, 236).
import numpy as np, cv2
from PIL import Image
G='/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene4/gen/'; p=np.array(Image.open(G+'raw/towel_eyes_model.png')).astype(np.float32)/255; X,Y=map(int,open(G+'layers/towel_eyes.txt').read().split())
Z=10; h,w=p.shape[:2]; big=cv2.resize(p[...,:3],None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC).clip(0,1); O=np.array([1030-X,236-Y])*Z
yy,xx=np.mgrid[0:h*Z,0:w*Z].astype(np.float32); o=big.copy()
for poly,(cx,cy),(rx,ry) in ((((168,150),(270,118),(380,124),(440,150),(484,212),(462,228),(330,246),(250,240),(196,212)),(395,176),(58,72)), (((1040,226),(1058,160),(1170,148),(1300,156),(1420,196),(1436,214),(1380,264),(1260,286),(1170,277),(1088,256)),(1322,212),(62,76))):
    m=np.zeros(big.shape[:2],np.uint8); q=np.array(poly,np.int32)+O; cv2.fillPoly(m,[q],1); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),5)[...,None]
    top=np.interp(xx[0],q[1:6,0].astype(float),q[1:6,1].astype(float)); d=yy-top[None]; sc=np.array([.86,.82,.785])*(.70+.30*np.clip((d-16)/16,0,1))[...,None]
    r=np.sqrt(((xx-cx-O[0])/rx)**2+((yy-cy-O[1])/ry)**2); I=np.array([.36,.23,.16])*(np.where(r>.82,.38,.62+.5*np.clip((yy-cy-O[1])/ry,-.6,.8)))[...,None]; I=np.where((r<.42)[...,None],np.array([.06,.04,.04]),I)
    I=I*(.45+.55*np.clip((d-10)/22,0,1))[...,None]; a=np.clip((1-r)*12,0,1)[...,None]; e=sc*(1-a)+I*a; hl=(np.hypot(xx-cx-O[0]+20,yy-cy-O[1]+22)<10)[...,None]; e=np.where(hl,.95,e); o=o*(1-m)+e*m
p[...,:3]=cv2.resize(o.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA); Image.fromarray((p.clip(0,1)*255+.5).astype(np.uint8),'RGBA').save(G+'layers/towel_eyes.png')
