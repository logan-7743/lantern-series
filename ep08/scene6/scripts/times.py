# Ep08 scene 6 (左勾拳, script rows 1-17) shared timeline, seconds.  160 BPM: the band starts on the jab (A1), again on his foot (A2); it stops on the counter; A3 = the hook to the rib.
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import json, os, math
E = _R + '/ep08/'; E1 = _R + '/ep01/'
S3 = E + 'scene6/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
J = json.load(open(AU + 'lines2.json')); FPS = 24
def wt(lid, word, nth=0):
    k = 0
    for w in J[lid]['words']:
        if w[2].startswith(word):
            if k == nth: return w[0]
            k += 1
    raise KeyError((lid, word, [w[2] for w in J[lid]['words']]))
def wi(lid, i): return J[lid]['words'][i][0]
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return min(w[0] + w[1], dur(lid))
def end(lid): return L[lid] + dur(lid)
L = {}; SH = []
def shot(n, t): t = round(t * FPS) / FPS; SH.append((n, t)); return t
BPM = 160.0; BT = 60 / BPM; BAR = 4 * BT
def q(t, a, d=2): return a + math.ceil((t - a) / (BT / d) - 1e-6) * BT / d
COAT = shot('coat', 0.0)                                                # 1: the coat lands
SWIDE = shot('stone_wide', 1.05)
SFACE = shot('stone_face', SWIDE + 1.85)
WHISP = shot('whisper', SFACE + 1.05); L['02'] = WHISP + 0.35           # 2: he has never lost
FISTC = shot('fist', L['02'] + wt('02', '他', 1) - 0.10); CARD2 = L['02'] + wt('02', '左手') - 0.04
SFACE2 = shot('stone_face2', L['02'] + wt('02', '让') - 0.16)
BAOZI = shot('baozi', end('02') + 0.42); L['03'] = BAOZI + 0.45         # 3
JAB = shot('jab', end('03') + 0.40); A1 = JAB                           # 4 *: the band starts on the jab
JAB2 = shot('jab_none', A1 + 1.5 * BT)                                  # ... and nothing happens
HOOKB = shot('hook_body', A1 + 3 * BT)
KNEES = shot('knees', HOOKB + 1.25 * BT)                               # the hook is on the screen for under half a second
BUN = shot('lg_bun', KNEES + 3.75 * BT)
KICK = shot('kick', BUN + 3 * BT)                                       # 5
SNAP = shot('snapped', KICK + 2 * BT)
OFFER = shot('offer', SNAP + 4.5 * BT); L['06'] = OFFER + 1.05          # 6
TIE = shot('tie', L['06'] + wt('06', '戴') - 0.08)
READY = shot('ready', end('06') + 0.62); L['07'] = READY + 0.50         # 7
FEET = shot('feet', end('07') + 0.02); A2 = FEET + 2 / FPS              # his foot comes down on the first beat of the second cue
BAISEE = shot('bai_see', A2 + 2.5 * BT)
P1 = shot('miss1', A2 + 5 * BT)                                         # 8: ghost 0.3 s ahead, then the real punch; three times
P2 = shot('miss2', P1 + 2 * BT)
P3 = shot('miss3', P2 + 2 * BT)
CROWD = shot('crowd', P3 + 2.5 * BT)
BAISH = shot('bai_shout', CROWD + 2.5 * BT); L['09'] = BAISH + 0.04     # 9
FLICK = shot('flick', q(end('09') - 0.02, A2))
TWITCH = shot('twitch', FLICK + 1.5 * BT); TW = TWITCH + 0.25
WAIT = shot('wait', TWITCH + 3 * BT); L['10'] = WAIT + 0.35             # 10 *
GJAB = shot('ghost_jab', L['10'] + 0.86)                                # the gold jab, 0.3 s ahead
SLIP = shot('slip', GJAB + 0.30)
SHOUT = shot('lg_shout', L['10'] + wt('10', '待') - 0.03)
CTR = shot('counter', end('10') - 0.04)
TURN = shot('turned', CTR + 1.10)                                       # 11: the band has stopped on the punch
NOD = shot('nod', TURN + 1.75); NODT = NOD + 0.55
OH = shot('lg_oh', NOD + 1.45); L['12'] = OH + 0.30                     # 12
PRED = shot('pov_red', end('12') + 0.25); HUD12 = PRED + 0.05; GH13 = PRED + 1.05
ARM = shot('arm', PRED + 1.40)                                          # 13 *: the arm that will not lift
HOOKR = shot('hook_rib', ARM + 0.46); A3 = HOOKR
CATCH = shot('catch', HOOKR + 0.95)
ENOUGH = shot('enough', CATCH + 0.85); L['14'] = ENOUGH + 0.05          # 14
DOWN = shot('lg_down', end('14') + 0.22)
SHOU = shot('shou', DOWN + 1.75); L['15'] = SHOU + 0.45                 # 15
RED = shot('redroof', end('15') + 0.45)                                 # 16
LOAD = shot('load', RED + 2.70)
WALK = shot('bai_walk', LOAD + 1.05); L['17'] = WALK + 0.95             # 17
LOAD2 = shot('load2', end('17') + 0.40)
FISTL = shot('fistlens', LOAD2 + 0.42)
T_END = round((FISTL + 5 / 24) * FPS) / FPS                             # five frames: the cut IS the punch
NOCLK = ()
SHOTS = SH
def shot_at(t):
    cur = SHOTS[0]
    for s in SHOTS:
        if t >= s[1] - 1e-6: cur = s
    return cur
def shot_end(name):
    for i, s in enumerate(SHOTS):
        if s[0] == name: return SHOTS[i + 1][1] if i + 1 < len(SHOTS) else T_END
def shot_start(name):
    for s in SHOTS:
        if s[0] == name: return s[1]
if __name__ == '__main__':
    for n, t in SHOTS: print(f'{n:11s} {t:6.2f} {shot_end(n) - t:5.2f}')
    for k in L: print(k, round(L[k], 2), round(end(k), 2), end='; ')
    print('\nT_END', T_END, len(SHOTS)); assert all(a[1] < b[1] for a, b in zip(SHOTS, SHOTS[1:])), 'order'
