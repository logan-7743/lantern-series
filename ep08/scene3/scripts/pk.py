# QC: closed drawing beside the drawing with its mouth patch.  usage: pk.py OUT.png key ...
import cv2,sys,os,numpy as np
from prep_crops import CROPS
G=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../gen/');R=[]
for k in sys.argv[2:]:
    src,_,e=CROPS[k][:3];x,y=int(e[0]),int(e[1]);s=int(e[2]*2.4)
    b=cv2.imread(G+src+'.png');p=cv2.imread(G+f'layers/{k}.png',-1).astype(float)/255;px,py=map(int,open(G+f'layers/{k}.txt').read().split());c=b.copy().astype(float)/255;h,w=p.shape[:2];r=c[py:py+h,px:px+w];c[py:py+h,px:px+w]=r*(1-p[...,3:])+p[...,:3]*p[...,3:];c=(c*255).astype(np.uint8)
    R.append(np.hstack([cv2.resize(i[y-s:y+s,x-s:x+s],(460,460),interpolation=cv2.INTER_CUBIC) for i in (b,c)]))
if len(R)%2: R.append(R[-1]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+2]) for i in range(0,len(R),2)]))
