# Final QC: extract frames from an mp4 (in / mid / out of every shot + mouth-open frames per spoken line + card/HUD/prop frames) -> contact sheets under qc/.
# usage: qc_frames.py scene3.mp4 [prefix]
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
mp4 = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else 'fin'
Q = '/private/tmp/claude-501/s/727487045136/scratchpad/e5fix/qc3_' + pre + '/'; os.makedirs(Q, exist_ok=True)
for f in os.listdir(Q): os.remove(Q + f)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < 2:
        if flap(lid, t): ts.append((t + 0.01, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(SCAN + 0.3, 'scan'), (TAG2 + 0.7, 'tag2'), (PUNCH4 + 0.2, 'punch4'), (SPARK4 + 0.15, 'spark4'), (CARD5 + 0.8, 'card5'), (CARD6 + 0.8, 'card6'),
       (HEARD + 0.7, 'heard'), (CARD8 + 0.8, 'card8'), (TAG8 + 0.6, 'tag8'), (PAN11 + 0.2, 'pan11'), (PAN11 + 1.2, 'mum'), (INS12 + 0.5, 'ins12'), (BACK12 + 0.3, 'back12'),
       (CARD13 + 0.9, 'card13'), (L['14'] + wt('14', '牛') + 0.22, 'cow14'), (SLEEP15 + 0.5, 'sleep15'), (CARD17 + 0.8, 'card17'), (HUD18 + 0.8, 'hud18'), (LUMP + 0.12, 'lump_fall'),
       (LUMP + 0.9, 'lump'), (SIGN0 + 1.5, 'sign'), (GURGLE + 0.5, 'gurgle'), (TAG21 + 0.9, 'tag21'), (T_END - 0.05, 'last')]
ts = [(min(t, T_END - 0.13), n) for t, n in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S3 + 'scripts/sheet.py', S3 + 'qc/' + pre, '4', '4'] + fs, check=True)
print(len(fs), 'frames')
