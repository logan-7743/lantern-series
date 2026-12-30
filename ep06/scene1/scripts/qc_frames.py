# Final QC: extract frames from an mp4 (in / mid / out of every shot + mouth-open frames per spoken line + card/HUD/prop frames) -> contact sheets under qc/.
# usage: qc_frames.py scene1.mp4 [prefix]
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
mp4 = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else 'fin'
Q = '/private/tmp/claude-501/s/727487045136/scratchpad/e6s1/qc_' + pre + '/'; os.makedirs(Q, exist_ok=True)
for f in os.listdir(Q): os.remove(Q + f)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < 2:
        if flap(lid, t): ts.append((t + 0.01, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(UNDER3 + 0.2, 'under3'), (HUD3 + 0.8, 'hud3'), (PAID4 + 0.3, 'paid4'), (TICK4 + 0.4, 'tick4'), (CARD5A + 0.4, 'card5a'), (CARD5B + 1.0, 'card5b'), (CARD7 + 1.0, 'card7'), (PAID8 + 0.8, 'paid8'),
       (PUNCH10 + 0.1, 'punch10'), (CARD10 + 1.2, 'card10'), (TAG11 + 0.8, 'tag11'), (CARD13 + 1.0, 'card13')] + [(x + 0.2, f'pop14_{i}') for i, x in enumerate(POP14)] + [(PRED14 + 0.8, 'pred14'),
       (LIU0 + 1.2, 'liu'), (CARD16 + 1.0, 'card16'), (HUD17 + 0.4, 'hud17'), (HUD17 + 1.5, 'hud17b'), (TITLE0 + 0.2, 'title'), (T_END - 0.05, 'last')]
ts = [(min(t, T_END - 0.13), n) for t, n in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S3 + 'scripts/sheet.py', S3 + 'qc/' + pre, '4', '4'] + fs, check=True)
print(len(fs), 'frames')
