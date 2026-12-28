# Final QC: extract frames from an mp4 (in / mid / out of every shot + mouth-open frames per spoken line + card/HUD/prop frames) -> contact sheets under qc/.
# usage: qc_frames.py scene3.mp4 [prefix]
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
mp4 = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else 'fin'
Q = '/private/tmp/claude-501/s/727487045136/scratchpad/e4s5/' + pre + '/'; os.makedirs(Q, exist_ok=True)
for f in os.listdir(Q): os.remove(Q + f)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < (3 if lid in ('03', '05', '21', '23') else 2):
        if flap(lid, t): ts.append((t + 0.01, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(TAG0 + 0.6, 'tag'), (FILL0 + 0.3, 'fill'), (ROLL_T + 0.3, 'eyeroll'), (TICK + 0.5, 'tick'), (CARDD + 0.8, 'cardDai'), (ITEMS[2] + 0.1, 'list3'),
       (PALM0 + 0.5, 'palm'), (HAT0 + 0.15, 'palm_off'), (HATDONE + 0.3, 'hatdone'), (CARDHAT + 0.6, 'cardHat'), (HUDN + 1.2, 'hudnext'), (THROW - 0.3, 'count'),
       (FLY0 + 0.13, 'fly'), (DODGE0 + 0.12, 'dodge_hit'), (HAND0 + 1.7, 'module'), (FLY2_0 + 0.13, 'fly2'), (HIT0 + 0.04, 'impact'), (HIT0 + 0.4, 'whap'),
       (HOLDS0 + 0.4, 'holds_glasses'), (CARDZ + 0.8, 'cardZhai'), (SCAN_T + 0.25, 'scan'), (SCAT + 0.5, 'scatter'), (REDHUD + 0.8, 'redhud'),
       (L['17'] + 0.5, 'status_visa'), (L['17'] + wi('17', 2) + 0.4, 'status_money'), (CARDV + 0.8, 'cardVisa'), (BOOT + 0.25, 'boot'), (TAP - 0.3, 'post'),
       (TAP + 0.15, 'tap'), (POSTED + 0.5, 'posted'), (REC_ON - 0.1, 'rec_before'), (REC_ON + 0.4, 'rec_on'), (TAGRW + 0.15, 'rewrite'), (TAGRW + 0.8, 'trouble'),
       (CARDS + 0.8, 'cardSucai'), (ENDC0 + 1.5, 'end_half'), (TITLE0 - 0.6, 'end_full'), (TITLE0 + 1.5, 'title'), (T_END - 0.05, 'last')]
ts = [(min(t, T_END - 0.13), n) for t, n in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S5 + 'scripts/sheet.py', S5 + 'qc/' + pre, '4', '4'] + fs, check=True)
print(len(fs), 'frames')
