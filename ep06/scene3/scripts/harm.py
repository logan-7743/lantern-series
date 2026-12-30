# f0 by harmonic sum on a 64 ms spectrum (for creaky voices the time-domain tracker cannot read).  usage: harm.py file lo hi
import sys,subprocess,numpy as np
SR=16000
def track(x,lo,hi,win=.064,hop=.02):
    n=int(win*SR);N=8192;o=[];pk=np.sqrt((x**2).mean());fr=np.fft.rfftfreq(N,1/SR);c=np.arange(lo,hi,1.)
    for i in range(0,len(x)-n,int(hop*SR)):
        a=x[i:i+n]
        if np.sqrt((a**2).mean())<pk*.25: o.append((round((i+n/2)/SR,2),0,0));continue
        S=np.log(np.abs(np.fft.rfft(a*np.hanning(n),N))+1e-3*pk*n**.5); S-=np.convolve(S,np.ones(205)/205,'same')
        sc=np.array([sum((np.interp(f*k,fr,S)-np.interp(f*(k-.5),fr,S))/k**.5 for k in range(1,9)) for f in c]); j=sc.argmax(); o.append((round((i+n/2)/SR,2),int(c[j]),round(float(sc[j]),1)))
    return o
if __name__=='__main__':
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    print(' '.join(f'{t}:{f}({s})' if f else '.' for t,f,s in track(x,float(sys.argv[2]),float(sys.argv[3]))))
