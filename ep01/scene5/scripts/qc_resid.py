# per-shot: global-align consecutive frames (camera), accumulate residual -> shows local motion regions
import cv2, numpy as np, sys
V=sys.argv[1]; out=sys.argv[2]; shots=[(n,float(a),float(b)) for n,a,b in (s.split(':') for s in sys.argv[3:])]
cap=cv2.VideoCapture(V); fps=cap.get(5); frames=[]
while True:
    ok,f=cap.read()
    if not ok: break
    frames.append(cv2.resize(f,(960,540)))
orb=cv2.ORB_create(3000); tiles=[]
for n,a,b in shots:
    i0,i1=int(a*fps)+1,int(b*fps)-1
    acc=np.zeros((540,960),np.float32); worst=0
    for i in range(i0,i1):
        A,B=frames[i],frames[i+1]
        ga,gb=cv2.cvtColor(A,6),cv2.cvtColor(B,6)
        ka,da=orb.detectAndCompute(ga,None); kb,db=orb.detectAndCompute(gb,None)
        W=B
        if da is not None and db is not None and len(ka)>20 and len(kb)>20:
            m=cv2.BFMatcher(cv2.NORM_HAMMING,True).match(da,db)
            if len(m)>20:
                pa=np.float32([ka[x.queryIdx].pt for x in m]); pb=np.float32([kb[x.trainIdx].pt for x in m])
                M,_=cv2.estimateAffinePartial2D(pb,pa,method=cv2.RANSAC,ransacReprojThreshold=1.5)
                if M is not None: W=cv2.warpAffine(B,M,(960,540),borderMode=cv2.BORDER_REPLICATE)
        d=cv2.absdiff(A,W).max(2).astype(np.float32)
        d=cv2.GaussianBlur(d,(9,9),0)
        acc=np.maximum(acc,d)
    h=cv2.applyColorMap(np.clip(acc*4,0,255).astype(np.uint8),cv2.COLORMAP_INFERNO)
    mid=frames[(i0+i1)//2]
    t=np.hstack([mid,h]); t=cv2.resize(t,(960,270))
    cv2.putText(t,n,(10,30),0,1,(0,255,0),2); tiles.append(t)
cv2.imwrite(out,np.vstack(tiles),[cv2.IMWRITE_JPEG_QUALITY,85])
