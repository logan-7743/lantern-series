# Final QC: extract frames from an mp4 (in / mid / out of every shot + mouth-open frames per spoken line + card/HUD/prop frames) -> contact sheets under qc/.
# usage: qc_frames.py scene3.mp4 [prefix]
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
from lib3 import flap
mp4 = sys.argv[1]; pre = sys.argv[2] if len(sys.argv) > 2 else 'fin'
Q = '/private/tmp/claude-501/s/727487045136/scratchpad/e5s2/' + pre + '/'; os.makedirs(Q, exist_ok=True)
for f in os.listdir(Q): os.remove(Q + f)
ts = []
for n, t0 in SHOTS:
    t1 = shot_end(n); ts += [(t0 + 0.08, n + '_in'), ((t0 + t1) / 2, n + '_mid'), (t1 - 0.06, n + '_out')]
for lid in L:
    t = L[lid]; k = 0
    while t < end(lid) and k < 2:
        if flap(lid, t): ts.append((t + 0.01, f'L{lid}_flap{k}')); k += 1; t += 0.5
        t += 1 / 24
ts += [(SIGN + 0.6, 'sign'), (REC_ON - 0.1, 'rec_before'), (REC_ON + 0.4, 'rec_on'), (CARDS + 0.8, 'cardSha'), (HUD7 + 0.3, 'hud7a'), (HUD7B + 0.3, 'hud7b'), (HUD7C + 0.4, 'hud7c'),
       (POT0 + 0.04, 'pot_impact'), (POT0 + 0.4, 'dong'), (CARDL + 0.8, 'cardLie'), (HL9 + 0.4, 'contract_hl'), (TIP0 + 1.5, 'tip'), (CARDZ + 0.8, 'cardZhenghao'),
       (CARDB + 0.6, 'cardBuzhun'), (TICK - 0.2, 'count4'), (TICK + 0.6, 'count5'), (TAG[0] + 0.6, 'tag1'), (TAG[1] + 0.6, 'tag2'), (TAG[2] + 0.8, 'tag3'),
       (REDF0 + 0.04, 'red_flash'), (REDF0 + 1.2, 'red_face'), (HUD17 + 0.8, 'hud17'), (GLUG + 0.5, 'drink'), (CARDY + 0.8, 'cardYoudie'), (STRIKE_T - 0.1, 'strike_before'),
       (STRIKE_T + 0.5, 'strike'), (CARDBS + 0.8, 'cardBashi'), (GURGLE + 0.6, 'gurgle'), (HUD21 + 1.0, 'hud21'), (T_END - 0.05, 'last')]
ts = [(min(t, T_END - 0.13), n) for t, n in ts]; ts.sort()
fs = []
for i, (t, nm) in enumerate(ts):
    p = f'{Q}{i:03d}_{t:05.2f}_{nm}.jpg'; fs.append(p)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-q:v', '3', p], check=True)
subprocess.run([sys.executable, S2 + 'scripts/sheet.py', S2 + 'qc/' + pre, '4', '4'] + fs, check=True)
print(len(fs), 'frames')
