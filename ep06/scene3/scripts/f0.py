# robust f0 (YIN-style cumulative difference) for short shouts.  usage: f0.py file.mp3|wav [lo hi]
import sys,subprocess,numpy as np
SR=16000
def f0(x,lo=70,hi=450,hop=.01,win=.032,th=.2):
    n=int(win*SR);out=[];tm=int(SR/lo);pk=np.sqrt((x**2).mean())
    for i in range(0,len(x)-n-tm,int(hop*SR)):
        a=x[i:i+n]
        if np.sqrt((a**2).mean())<pk*.15: out.append((i/SR,0));continue
        d=np.array([((a-x[i+k:i+k+n])**2).sum() for k in range(tm+1)]);c=d*0+1;c[1:]=d[1:]*np.arange(1,tm+1)/np.maximum(np.cumsum(d[1:]),1e-9)
        k0=int(SR/hi);k=next((k for k in range(k0,tm) if c[k]<th and c[k]<=c[k+1]),None)
        out.append((i/SR,SR/k if k else 0))
    return out
if __name__=='__main__':
    lo,hi=(float(v) for v in sys.argv[2:4]) if len(sys.argv)>3 else (70,450)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    print(' '.join(f'{f:.0f}' if f else '.' for t,f in f0(x,lo,hi)))
