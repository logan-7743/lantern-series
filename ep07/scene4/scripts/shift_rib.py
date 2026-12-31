# the body kick: 陆野 is moved toward Logan (and a little up) so that the middle of his shin, not the ankle, lies on the lower ribs.  rib2 -> rib_m
import numpy as np, cv2
from PIL import Image
G='/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene4/gen/'
a=np.array(Image.open(G+'rib2.png').convert('RGB')); h,w=a.shape[:2]; DX,DY=-88,-20
f=a.astype(np.float32); sat=f.max(2)-f.min(2)
# leg (skin) left of the shorts: bright warm pixels in the leg band
leg=np.zeros((h,w),np.uint8); cv2.fillPoly(leg,[np.array([(318,335),(470,325),(640,325),(800,345),(800,470),(640,425),(470,404),(318,412)],np.int32)],1)
skin=((f.max(2)>95)&(f[...,0]>f[...,2]+12)).astype(np.uint8)*leg
skin=cv2.morphologyEx(skin,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(skin); skin=(l==1+np.argmax(s[1:,4])).astype(np.uint8)
legm=cv2.dilate(skin,np.ones((5,5),np.uint8))
# body: a generous outline through the flat dark wall and the plain floor
bod=np.zeros((h,w),np.uint8); cv2.fillPoly(bod,[np.array([(705,330),(770,335),(840,335),(930,270),(950,60),(1190,50),(1250,220),(1250,420),(1100,560),(1080,740),(1040,975),(880,975),(890,640),(820,540),(780,520),(770,455),(700,430)],np.int32)],1)
Image.fromarray(np.where((legm|bod)[...,None]>0,a,(a*.25).astype(np.uint8))).save(G+'raw/_ribmask.png')
m=np.clip(cv2.GaussianBlur(bod.astype(np.float32),(0,0),5)*1.0,0,1); m=np.maximum(m*(np.arange(w)>690),cv2.GaussianBlur(legm.astype(np.float32),(0,0),.9))
# the place he leaves: legs over Logan are inpainted, the rest is wall / floor carried in from the right, row by row
hole=cv2.dilate(legm,np.ones((13,13),np.uint8)); hole[:,720:]=0
bg=cv2.inpaint(a,hole,7,cv2.INPAINT_TELEA).astype(np.float32)
bb=cv2.dilate(bod,np.ones((25,25),np.uint8)); bb[:,:690]=0; fill=bg.copy()
for y in range(h):
    xs=np.where(bb[y]>0)[0]
    if len(xs):
        x0,x1=max(0,xs[0]),min(w-1,xs[-1]); L=bg[y,max(0,x0-14):x0].mean(0); R=bg[y,x1:min(w,x1+14)].mean(0); u=((np.arange(x0,x1)-x0)/(x1-x0))[:,None]; fill[y,x0:x1]=L*(1-u)+R*u
fb=cv2.GaussianBlur(fill,(0,0),6); k=cv2.GaussianBlur(bb.astype(np.float32),(0,0),4)[...,None]; bg=np.where(bb[...,None]>0,fb+np.random.default_rng(1).normal(0,1.2,fb.shape),bg)
M=np.float32([[1,0,DX],[0,1,DY]]); fs=cv2.warpAffine(f,M,(w,h)); ms=cv2.warpAffine(m,M,(w,h))[...,None]
o=bg*(1-ms)+fs*ms; Image.fromarray(o.clip(0,255).astype(np.uint8)).save(G+'rib_m.png')
