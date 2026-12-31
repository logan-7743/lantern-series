# members.png: the blond extra looked like Logan and the silver one like 陆野: their hair is darkened in code (flat multiply inside a colour mask); a squiggle on a waistband is painted out.
import numpy as np, cv2, shutil, os
G='/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene2/gen/'
if not os.path.exists(G+'raw/members.png'): shutil.copy(G+'members.png',G+'raw/members.png')
im=cv2.imread(G+'raw/members.png').astype(np.float32); hsv=cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_BGR2HSV)
def dye(poly,test,mul,skin_y=None):
    p=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(p,[np.int32(poly)],1); m=(p>0)&test; m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); a=cv2.GaussianBlur(m.astype(np.float32),(0,0),0.7)[...,None]
    im[:]=im*(1-a)+im*np.array(mul,np.float32)*a
H,S,V=[hsv[...,i].astype(int) for i in range(3)]
dye([(1333,362),(1350,344),(1370,340),(1400,350),(1413,376),(1410,412),(1403,413),(1399,401),(1389,389),(1381,379),(1372,381),(1365,391),(1358,402),(1350,408),(1343,414),(1334,398)],(H>5)&(H<34)&(S>32),(0.42,0.30,0.24))
dye([(873,335),(880,323),(898,319),(915,323),(928,335),(929,349),(922,357),(917,350),(908,357),(898,358),(893,364),(886,372),(877,366)],(S<60)&(V>85),(0.38,0.42,0.52))
o=im.astype(np.uint8); m=np.zeros(o.shape[:2],np.uint8); cv2.rectangle(m,(293,547),(304,561),1,-1); o=cv2.inpaint(o,m,3,cv2.INPAINT_TELEA); cv2.imwrite(G+'members.png',o)
cv2.imwrite('/private/tmp/claude-501/s/727487045136/scratchpad/e7s2/mm.jpg',np.hstack([cv2.resize(o[320:470,1290:1450],None,fx=4,fy=4),cv2.resize(o[300:450,820:980],None,fx=4,fy=4),cv2.resize(o[500:650,240:400],None,fx=4,fy=4)]))
