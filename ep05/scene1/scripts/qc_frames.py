# Final QC: extract frames from an mp4 (in / mid / out of every shot + mouth-open frames per spoken line + card/HUD/prop frames) -> contact sheets under qc/.
# usage: qc_frames.py scene3.mp4 [prefix]
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
mp4 = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else 'fin'
Q = '/private/tmp/claude-501/s/727487045136/scratchpad/e5s1/' + pre + '/'; os.makedirs(Q, exist_ok=True)
for f in os.listdir(Q): os.remove(Q + f)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < (3 if lid in ('02', '05', '07', '15') else 2):
        if flap(lid, t): ts.append((t + 0.01, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(1.6, 'daycard'), (REC_ON + 0.3, 'rec_on'), (JOLT + 0.08, 'jolt'), (ASK0 + 0.3, 'rec_off'), (TICK0 + 0.5, 'ticket'), (RING + 0.6, 'ring'), (SPEND + 0.6, 'spend'),
       (DEC - 0.1, 'money8'), (DEC + 0.2, 'tick_down'), (DEC + 1.2, 'money7'), (TAP + 0.06, 'tap'), (EYE0 + 0.2, 'eye_shut'), (EYE0 + 0.9, 'eye_open'),
       (CARDW + 0.8, 'cardWu'), (SHUT + 0.3, 'eye_shut2'), (WHEEL0 + 0.1, 'wheel_hit'), (WHEEL0 + 1.0, 'wheel_pain'), (FLAT0 + 0.1, 'yelp'), (CARDZ + 0.8, 'cardZhan'),
       (SPARK + 0.2, 'sparkle'), (STATS + 1.2, 'stats'), (COMM[3] + 0.5, 'comments'), (MSG0 + 1.5, 'message'), (CARDS + 0.8, 'cardSponsor'), (BOX + 0.5, 'boxes'),
       (TAGS + 1.0, 'spy_tags'), (CARDR + 0.8, 'cardRuanwo'), (CURT + 0.2, 'curtain_half'), (CURT + 0.6, 'curtain_shut'), (RIP - 0.1, 'pinch'), (RIP + 0.02, 'rip0'),
       (RIP + 0.15, 'rip1'), (YELL0 + 0.1, 'yell'), (YELL0 + 1.5, 'heads'), (TITLE0 + 0.08, 'title_in'), (TITLE0 + 1.5, 'title'), (T_END - 0.05, 'last')]
ts = [(min(t, T_END - 0.13), n) for t, n in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S5 + 'scripts/sheet.py', S5 + 'qc/' + pre, '4', '4'] + fs, check=True)
print(len(fs), 'frames')
