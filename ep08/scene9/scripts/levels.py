# levels in the music-free stem: voices, the hum between sounds, the loudest effect (120 ms windows)
import wave, sys, numpy as np
from times import *
w=wave.open(S3+'audio/scene9.sfx_dialogue.wav'); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).mean(1)/32768; SR=48000; n=int(.12*SR)
e=np.array([np.sqrt(np.mean(x[i:i+n]**2)+1e-14) for i in range(0,len(x)-n,n//4)]); t=(np.arange(len(e))*(n//4)+n/2)/SR; db=20*np.log10(e)
sp=np.zeros(len(t),bool)
for k in L: sp|=(t>L[k]-.05)&(t<L[k]+speech_end(k)+.1)
v=np.percentile(db[sp],[75,95]); s=(~sp)&(t<shot_start("black")-.1)
print('voices p75 %.1f p95 %.1f'%tuple(v)); print('hum (10th pct between lines) %.1f'%np.percentile(db[s],10),' = %.1f under voices p75'%(v[0]-np.percentile(db[s],10)))
i=np.where(s)[0]; i=i[np.argsort(-db[i])]; seen=[]
for q in i:
    if all(abs(t[q]-u)>.4 for u in seen): seen.append(t[q]); print('fx %.2f %s %.1f (%.1f vs voice p95)'%(t[q],shot_at(t[q])[0],db[q],db[q]-v[1]))
    if len(seen)>9: break
for k in L: m=(t>L[k])&(t<L[k]+speech_end(k)); print(k,'%.1f'%np.percentile(db[m],75),end='  ')
