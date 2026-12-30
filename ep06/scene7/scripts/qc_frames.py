# Final QC: extract frames from an mp4 (in / mid / out of every shot + mouth-open frames per spoken line + card/HUD/prop frames) -> contact sheets under qc/.
# usage: qc_frames.py scene7.mp4 [prefix]
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
mp4 = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else 'fin'
Q = '/private/tmp/claude-501/s/727487045136/scratchpad/e6s7/qc_' + pre + '/'; os.makedirs(Q, exist_ok=True)
for f in os.listdir(Q): os.remove(Q + f)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < 2:
        if flap(lid, t): ts.append((t + 0.01, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(CARD1 + 1.0, 'card1'), (GAN + 0.3, 'spark'), (RING3 + 0.6, 'ring'), (CARD4 + 0.06, 'flash'), (CARD4 + 1.2, 'card4'), (H5A + 0.4, 'h5a'), (H5B + 0.3, 'h5b'), (S1 - 0.03, 'fall1'), (S2 + 0.2, 's2'), (S3_ + 0.4, 's3'), (CARD6 + 0.6, 'card6'),
       (H7A + 0.4, 'h7a'), (H7B + 0.5, 'h7b'), (CARD8 + 0.3, 'card8'), (TAP9 + 0.25, 'ping'), (CRACK + 0.12, 'crk'), (CRACK + 0.7, 'crk2'), (TYPE[0] + 0.1, 'typ1'), (STAB + 0.05, 'stab'), (CARD15 + 1.0, 'card15'), (MOU17 + 0.15, 'mouth17'),
       (WHITE + 0.02, 'inv'), (WHITE + 0.15, 'white'), (TW[0] + 0.05, 'brow'), (HUD21 + 0.8, 'hud21'), (TICK22 + 0.5, 'tick')]
ts = [(min(t, T_END - 0.13), n) for t, n in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S3 + 'scripts/sheet.py', S3 + 'qc/' + pre, '4', '4'] + fs, check=True)
print(len(fs), 'frames')
