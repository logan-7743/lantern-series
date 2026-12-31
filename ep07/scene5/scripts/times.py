# Ep07 scene 5 (地图, script rows 1-21) shared timeline, seconds.  160 BPM: the band starts on the duck (A1) and again on the shove (A2); cuts in between sit on beats or half beats counted from there.
import json, os, math
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/'; E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S3 = E + 'scene5/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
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
FIST = shot('si_fist', 0.0); L['01'] = 0.55                             # 1
GLNC = shot('pov_glance', L['01'] + wt('01', '他') - 0.10)               # ... "he" is 陆野
FIST2 = shot('si_fist2', end('01') + 0.30)
THROW = shot('si_throw', FIST2 + 0.95); L['02'] = THROW + 0.60          # 2
PHIGH = shot('pov_high', end('02') + 0.55)                              # 3
MAP = shot('si_map', PHIGH + 0.95); L['03'] = MAP + 0.04
HEAR = shot('lg_hear', end('03') - 0.02)
BEAM = shot('beam', HEAR + 0.42)
HEAR2 = shot('lg_hear2', BEAM + 0.25)
DUCK = shot('duck', HEAR2 + 0.21); A1 = DUCK                            # 4: the whole band
DUCKC = shot('duck_close', A1 + 4 * BT)
WHAT = shot('ly_what', A1 + 6 * BT); L['05'] = WHAT + 0.18              # 5
WALLA = shot('wall_a', q(end('05') + 0.10, A1)); CMTA = [WALLA + 0.22, WALLA + 1.05]
PLEFT = shot('pov_left', WALLA + 6.5 * BT)                              # 6
MIAN = shot('si_mian', PLEFT + 2.5 * BT); L['06'] = MIAN + 0.04
PARRY = shot('parry7', q(end('06') - 0.02, A1))                         # 7
STR = shot('straight', PARRY + 2 * BT)
TEETH = shot('teeth', STR + 3 * BT)
HUMAN = shot('ly_human', TEETH + 3 * BT); L['08'] = HUMAN + 0.10        # 8
HAIR = shot('si_hair', q(end('08') + 0.14, A1)); L['09'] = HAIR + 0.06  # 9
THINK = shot('lg_think', q(end('09') + 0.06, A1))
DIVE = shot('dive', THINK + 2 * BT)
LOCK = shot('lock', DIVE + 1.5 * BT); CARD9 = LOCK + 0.20                # 10
HANDS = shot('hands', LOCK + 10.5 * BT)                                 # the grip: palm to palm
WALLD = shot('wall_d', HANDS + 2.5 * BT); CMTD = [WALLD + 0.22, WALLD + 1.20]        # 11
SMILE = shot('bai_smile', WALLD + 7 * BT)
POVL = shot('pov_ly', SMILE + 4.5 * BT); L['12'] = POVL + 0.45          # 12: the band is gone, one drum
WHISP = shot('whisper', L['12'] + wt('12', '打断') - 0.12)
OVER = shot('over1', end('12') + 0.35); L['13'] = OVER + 0.50           # 13
OVER2 = shot('over2', end('13') + 0.55); L['14'] = OVER2 + 0.40         # 14
CARD14 = L['14'] + wt('14', 'That') - 0.05; WR0 = end('14') + 0.05; WR1 = WR0 + 0.75; TICK14 = WR1 + 0.15
CRY = shot('ly_cry', TICK14 + 0.60); L['15'] = CRY + 0.22               # 15
NO = shot('lg_no', end('15') + 0.12); L['16'] = NO + 0.03               # 16
SHOVE = shot('shove', end('16') + 0.10); A2 = SHOVE                     # 17
TUI = shot('si_tui', A2 + 2.5 * BT); L['17'] = TUI + 0.04
PCHG = shot('pov_charge', q(end('17') + 0.02, A2))
CHG = shot('ly_charge', PCHG + 3 * BT); L['18'] = CHG + 0.04            # 18, cut off
LEVEL = shot('level', L['18'] + dur('18') + 0.01)                       # 19: on the axis, behind 陆野: the camera crosses to the other side of the ring here
SINGLE = shot('single', q(LEVEL + 1.6 * BT, A2)); CARD19 = SINGLE + 0.35
HOP = shot('hop', SINGLE + 8.5 * BT); L['20'] = HOP + 0.12              # 20
FOOT = shot('bai_foot', q(end('20') + 0.12, A2))                        # 21
HOOK = shot('hook', FOOT + 3 * BT)
FALL = shot('fall', HOOK + 1.5 * BT)
DOWN = shot('down', FALL + 1.25 * BT)
T_END = round((DOWN + 1.5) * FPS) / FPS
# ---- the round clock, in seconds left.  Real time inside a shot and across the cuts not named; jumps only on the cuts named here; never backward.
CLK = {'si_fist': 90.98, 'duck': 82, 'pov_left': 75.5, 'ly_human': 70, 'lock': 58, 'wall_d': 52, 'shove': 34, 'single': 29, 'down': 21.45}
NOCLK = ('beam', 'pov_ly', 'whisper', 'over1', 'over2', 'ly_cry', 'lg_no')         # rows 12-16: the clock is out of the picture (ref/README)
def clock(t):
    v = None
    for n, t0 in SHOTS:
        if t0 > t + 1e-6: break
        if n in CLK: v = CLK[n]; a = t0
    return max(20.02, v - (t - a) - 1e-3)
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
    ct = lambda s: f'{int(math.ceil(s - 1e-6)) // 60}:{int(math.ceil(s - 1e-6)) % 60:02d}'
    for n, t in SHOTS: print(f'{n:10s} {t:6.2f} {shot_end(n) - t:5.2f}  {ct(clock(t))} -> {ct(clock(shot_end(n) - .02))}')
    for k in L: print(k, round(L[k], 2), round(end(k), 2), end='; ')
    print('\nT_END', T_END, len(SHOTS))
    assert all(a[1] < b[1] for a, b in zip(SHOTS, SHOTS[1:])), 'order'
    pv = 999
    for i in range(int(T_END * 24)):
        c = clock(i / 24); assert c <= pv + 1e-6, ('clock runs back', i / 24, c, pv); pv = c
