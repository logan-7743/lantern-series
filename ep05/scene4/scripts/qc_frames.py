# Final QC: extract frames from an mp4 (in / mid / out of every shot + mouth-open frames per spoken line + card/HUD/prop frames) -> contact sheets under qc/.
# usage: qc_frames.py scene4.mp4 [prefix]
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
mp4 = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else 'fin'
Q = '/private/tmp/claude-501/s/727487045136/scratchpad/e5s4/' + pre + '/'; os.makedirs(Q, exist_ok=True)
for f in os.listdir(Q): os.remove(Q + f)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < (3 if lid in ('03',) else 2):
        if flap(lid, t): ts.append((t + 0.01, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(GURGLE + 0.2, 'gurgle'), (STAMP + 0.5, 'stamp'), (CARDL + 0.8, 'cardLa'), (ROUTE + 0.5, 'route_half'), (HUD4 + 0.6, 'hud340'), (RUN0 + 0.04, 'run_whip'), (RUN0 + 0.6, 'run_trail'),
       (GRP0 + 0.3, 'scan'), (GRP0 + 1.2, 'hud31'), (CARDJ + 0.6, 'cardJie'), (EH + 0.2, 'eh'), (CHASE0 + 1.0, 'hud280'), (L['09'] + 0.5, 'megaphone'), (SPARK + 0.12, 'spark'),
       (PING11 + 1.2, 'shortcut'), (DIVE0 + 0.2, 'dive'), (CARDY + 0.8, 'cardLuye'), (BURST0 + 0.3, 'burst'), (CRASH0 + 0.01, 'white'), (CRASH0 + 0.05, 'impact1'), (CRASH0 + 0.09, 'impact2'),
       (CRASH0 + 0.13, 'impact3'), (BROKEN0 + 0.2, 'chips'), (HUDK + 0.25, 'ghost_up'), (HUDK + 0.9, 'ghost_done'), (STILL + 0.5, 'dontmove'), (KICK0 + 0.01, 'kick_bw'), (KICK0 + 0.2, 'kick_wind'),
       (KICK0 + 2.0, 'kick_hold'), (CARDD + 0.8, 'cardDuo'), (L['17'] + 0.5, 'teeth'), (LFACE0 + 1.2, 'gloom'), (CNT0 + 0.5, 'count2'), (CNT1 + 0.5, 'count3'), (SLAM + 0.02, 'slam'),
       (SLAM + 0.6, 'door_after'), (REC_ON - 0.1, 'rec_before'), (REC_ON + 0.5, 'rec_on'), (T_END - 0.05, 'last')]
ts = [(min(t, T_END - 0.13), n) for t, n in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S4 + 'scripts/sheet.py', S4 + 'qc/' + pre, '4', '4'] + fs, check=True)
print(len(fs), 'frames')
