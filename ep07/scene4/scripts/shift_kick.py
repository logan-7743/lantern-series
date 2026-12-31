# check2: 陆野 is slid toward Logan so that shin, not ankle, makes the contact.  The leg over Logan is cut on its ink line, the rest through the blurred background.
import numpy as np, cv2
from PIL import Image
G='/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene4/gen/'
JOB={'check2':('check_m',72,6,690,[(640,480),(668,491),(690,491),(710,496),(745,496),(775,503),(800,511),(835,520),(870,525),(892,519),(905,518),(915,524),(917,540),(915,565),(903,575),(890,574),(865,564),(840,559),(800,558),(775,562),(750,567),(730,566),(710,559),(695,550),(668,549),(640,552)],
  [(325,145),(500,145),(520,290),(560,400),(640,430),(700,470),(700,572),(600,600),(550,720),(520,975),(330,980),(340,860),(400,700),(365,560),(280,330),(280,270)])}
for k,(o_,DX,DY,XS,leg,bod) in JOB.items():
    a=np.array(Image.open(G+k+'.png').convert('RGB')); h,w=a.shape[:2]; f=a.astype(np.float32)
    P=lambda p:cv2.fillPoly(np.zeros((h,w),np.uint8),[np.array(p,np.int32)],1); L,B=P(leg),P(bod); L[:,832:]=cv2.erode(L,np.ones((5,5),np.uint8))[:,832:]; X=np.arange(w)[None]
    m=np.maximum(cv2.GaussianBlur(B.astype(np.float32),(0,0),6)*(X<XS),cv2.GaussianBlur(L.astype(np.float32),(0,0),.8)*(X>=XS-4))
    hole=cv2.dilate(P(leg),np.ones((7,7),np.uint8)); hole[:,:XS]=0; bg=cv2.inpaint(a,hole,5,cv2.INPAINT_TELEA).astype(np.float32)
    bb=cv2.dilate(B,np.ones((27,27),np.uint8)); bb[:,XS:]=0; fill=bg.copy()
    for y in range(h):
        xs=np.where(bb[y]>0)[0]
        for r in (np.split(xs,np.where(np.diff(xs)>1)[0]+1) if len(xs) else []):
            x0,x1=max(1,r[0]),min(w-2,r[-1]+1); A=bg[y,max(0,x0-12):x0].mean(0); C=bg[y,x1:x1+12].mean(0) if x1<XS-2 else A; u=((np.arange(x0,x1)-x0)/(x1-x0))[:,None]; fill[y,x0:x1]=A*(1-u)+C*u
    fill=np.where(bb[...,None]>0,cv2.GaussianBlur(fill,(0,0),5),bg)
    M=np.float32([[1,0,DX],[0,1,DY]]); fs=cv2.warpAffine(f,M,(w,h),borderMode=cv2.BORDER_REPLICATE); ms=cv2.warpAffine(m,M,(w,h))[...,None]
    Image.fromarray((fill*(1-ms)+fs*ms).clip(0,255).astype(np.uint8)).save(G+o_+'.png')
