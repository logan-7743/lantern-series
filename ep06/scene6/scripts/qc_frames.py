# Final QC: extract frames from an mp4 (in / mid / out of every shot + mouth-open frames per spoken line + card/HUD/prop frames) -> contact sheets under qc/.
# usage: qc_frames.py scene6.mp4 [prefix]
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
T20 = [L['20'] + x - 0.04 for x in (wt('20', '眼镜'), wt('20', '替'), wt('20', '你'), wt('20', '听'), wt('20', '你', 1), wt('20', '不'), wt('20', '听', 1))]
mp4 = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else 'fin'
Q = '/private/tmp/claude-501/s/727487045136/scratchpad/e6s6/qc_' + pre + '/'; os.makedirs(Q, exist_ok=True)
for f in os.listdir(Q): os.remove(Q + f)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < 2:
        if flap(lid, t): ts.append((t + 0.01, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(0.4, 'glint'), (1.2, 'eyes'), (BUNUP0 + 0.5, 'bun'), (BUNUP0 + 0.9, 'bun2'), (CARD7 + 0.6, 'card7'), (COUNT7 + 0.5, 'counter'), (TUFT0 + 0.9, 'tuft'), (CRACK1 + 0.08, 'crack1'), (EYES12 + 0.45, 'eyesL'), (EYES12 + 0.8, 'eyesR'), (CARD12 + 0.5, 'card12'),
       (CRACK2 + 0.08, 'crack2'), (CARD13 + 1.0, 'card13'), (CHAT[2] + 0.2, 'chat3'), (CHAT[4] + 0.6, 'chat5'), (CARD15 + 0.6, 'card15'), (POV16 + 0.5, 'boot'), (SNAP + 0.1, 'snap'), (HUD1 + 0.5, 'hudA'), (TAGS + 0.7, 'tags'), (HUD2 + 1.0, 'hudB'),
       (TAPS[0] + 0.05, 'tap1'), (TAPG + 0.05, 'tapg'), (T20[2] + 0.1, 'w20'), (T20[4] + 0.1, 'w20b'), (CARD20 + 0.8, 'card20'), (SCR22 + 1.5, 'wet'), (PHDOWN - 0.05, 'ph_up'), (PHDOWN + 0.6, 'ph_down'), (T_END - 0.1, 'last')]
ts = [(min(t, T_END - 0.13), n) for t, n in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S3 + 'scripts/sheet.py', S3 + 'qc/' + pre, '4', '4'] + fs, check=True)
print(len(fs), 'frames')
