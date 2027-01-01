# zoomed crop with a source-pixel ruler.  usage: zg.py OUT.png scale key:x0:y0:w:h ...
import cv2,numpy as np,sys,os
G=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../gen/')
f=int(sys.argv[2]);R=[]
for a in sys.argv[3:]:
    k,x0,y0,w,h=a.split(':');x0,y0,w,h=map(int,(x0,y0,w,h));s=cv2.imread(G+k+'.png')[y0:y0+h,x0:x0+w];h,w=s.shape[:2]
    im=cv2.resize(s,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);st=5 if f>7 else 10 if f>3 else 20
    for x in range((x0//st+1)*st,x0+w,st):
        cv2.line(im,((x-x0)*f,0),((x-x0)*f,7),(0,0,255),1)
        if x%(st*2)==0: cv2.putText(im,str(x),((x-x0)*f-10,19),0,.38,(0,0,255),1)
    for y in range((y0//st+1)*st,y0+h,st):
        cv2.line(im,(0,(y-y0)*f),(7,(y-y0)*f),(0,0,255),1)
        if y%(st*2)==0: cv2.putText(im,str(y),(9,(y-y0)*f+4),0,.38,(0,0,255),1)
    cv2.putText(im,k,(60,45),0,.6,(0,0,255),2);R.append(im)
H=max(i.shape[0] for i in R)
cv2.imwrite(sys.argv[1],np.hstack([cv2.copyMakeBorder(i,0,H-i.shape[0],0,6,cv2.BORDER_CONSTANT) for i in R]))
