# hit_c came back as a LEFT over-hand; a jab is his RIGHT.  Mirrored (no set, text or prop reads backwards) and the hoop, now on the wrong ear, painted out.
import numpy as np, cv2
G='/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene4/gen/'; a=cv2.flip(cv2.imread(G+'hit_c.png'),1); m=np.zeros(a.shape[:2],np.uint8); b=a[434:464,447:478].astype(int); sat=b.max(2)-b.min(2)
m[434:464,447:478]=((sat<48)&(b.max(2)>90)).astype(np.uint8)*255; m=cv2.dilate(m,np.ones((3,3),np.uint8),iterations=2); cv2.imwrite(G+'hit_c_m.png',cv2.inpaint(a,m,4,cv2.INPAINT_TELEA))
