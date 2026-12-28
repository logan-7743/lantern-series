# Final QC: extract frames from an mp4 (in / mid / out of every shot + mouth-open frames per spoken line + card/HUD/prop frames) -> contact sheets under qc/.
# usage: qc_frames.py scene3.mp4 [prefix]
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
mp4 = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else 'fin'
Q = '/private/tmp/claude-501/s/727487045136/scratchpad/e3s5/' + pre + '/'; os.makedirs(Q, exist_ok=True)
for f in os.listdir(Q): os.remove(Q + f)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < (4 if lid in ('08', '09b', '03a') else 2):
        if flap(lid, t): ts.append((t + 0.01, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(CARDG + 0.6, 'cardG'), (PROUD + 0.2, 'proud'), (RING_T + 0.2, 'ring'), (PHR0 + 0.8, 'call'), (ANS + 0.5, 'speaker'), (CLICK + 0.5, 'ended'),
       (REC_OUT - 0.1, 'rec_on'), (REC_OUT + 0.1, 'rec_out1'), (REC_OUT + 0.8, 'rec_out2'), (CARDH + 0.6, 'cardHuai'), (BUZZ + 0.2, 'buzz'), (BUB + 0.6, 'msg'),
       (CARDZ + 0.7, 'cardZanting'), (GLINT - 0.1, 'pre_glint'), (GLINT + 0.15, 'glint1'), (GLINT + 0.3, 'glint2'), (GLINT + 0.45, 'glint3'), (GLINT + 0.62, 'glint4'),
       (GLINT + 1.2, 'post_glint'), (ENDC0 + 1.5, 'end_half'), (TITLE0 - 0.6, 'end_full'), (TITLE0 + 1.5, 'title'), (T_END - 0.05, 'last')]
ts = [(min(t, T_END - 0.13), n) for t, n in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S5 + 'scripts/sheet.py', S5 + 'qc/' + pre, '3', '3'] + fs, check=True)
print(len(fs), 'frames')
