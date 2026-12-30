# median pitch + per-word contour of a voice_test take: f0.py id ...   (tracker from ep06/scene7/scripts/pitch.py, female range)
import sys, json, os, re
R='/Users/loganbishop/Documents/Personal/lantern-series/'; D=R+'ep07/ref/voice_test/'
src=open(R+'ep06/scene7/scripts/pitch.py').read()
ids=sys.argv[1:]; sys.argv=['x','--f']; J={i:json.load(open(D+i+'.json')) for i in ids}
src=src.replace("J = json.load(open(AU + 'lines.json'))","J = {}")
JJ=J; exec(src); J=JJ
AU=D
for i in ids:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D+i+'.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    ts,f=f0track(x); v=f[f>0]; print(i,'median',int(np.median(v)),'10-90%',[int(q) for q in np.percentile(v,[10,90])],'dur',J[i]['dur'])
    for w0,wd,w in J[i]['words']: print('  ',w,' '.join(str(int(q)) if q else '.' for q in f[(ts>=w0)&(ts<=w0+wd)][::3]))
