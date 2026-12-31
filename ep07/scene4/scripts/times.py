# Ep07 scene 4 (听得懂, script rows 1-20) shared timeline, seconds.  160 BPM: one beat = 9 frames; every cut before the rib sits on a beat or half beat.
import json, os, math
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/'; E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S3 = E + 'scene4/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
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
def q(t, d=1): return math.ceil(t / (BT / d) - 1e-6) * BT / d
WIDE0 = shot('wide', 0.0)                                   # 1
FEET0 = shot('feet', 6 * BT)
POV0 = shot('smear', 9 * BT)                                # 2: his view
JIN = shot('jab_in', POV0 + 4 * BT)                         # 3
HIT1 = shot('jab_hit', JIN + 1.5 * BT)
HIT2 = shot('jab_two', HIT1 + 1.5 * BT)
PLOW = shot('pov_low', HIT2 + 3 * BT); L['04'] = PLOW + 0.30          # 4
SICAN = shot('si_canvas', L['04'] + wt('04', '他') - 0.06)
CHECK = shot('check', q(end('04') + 0.12, 2))               # 5
THUMB = shot('thumb', CHECK + 5 * BT); L['06'] = THUMB + 0.12; TICK6 = L['06'] + dur('06') + 0.1       # 6
GRIN = shot('ly_glove', THUMB + 8 * BT); L['07'] = GRIN + 0.15        # 7
FEINT = shot('feint', q(end('07') + 0.1)); L['08'] = FEINT + 0.06     # 8
PARRY = shot('parry', L['08'] + wt('08', '左边', 1) + 0.02)
CROSS = shot('cross', q(end('08') + 0.05, 2))
BLEED = shot('bleed', CROSS + 2 * BT)
PBRK = shot('pov_break', BLEED + 4 * BT); L['09'] = PBRK + 0.12       # 9
BREAK1 = L['09'] + wt('09', '不对') - 0.05
SHOUT = shot('si_shout', L['09'] + wt('09', '左') - 0.10)
BAI0 = shot('bai', q(end('09') + 0.1)); L['10'] = BAI0 + 0.25         # 10
FEET2 = shot('feet2', q(end('10') + 0.1, 2))                # what he is looking at: the light feet of 陆野
WALL11 = shot('wall_c', FEET2 + 2 * BT)                # 11
HA = shot('hit_a', WALL11 + 9 * BT)                         # 12
HB = shot('hit_b', HA + 1.5 * BT)
HC = shot('hit_c', HB + 2 * BT)
GIFT = shot('wall_g', HC + 2.5 * BT)                        # 13
READ = shot('ly_read', GIFT + 8.5 * BT)
PHIGH = shot('pov_high', READ + 4.5 * BT); L['14'] = PHIGH + 0.12       # 14: she calls high
SICAN2 = shot('si_canvas2', L['14'] + wt('14', '手') - 0.08)
UP = shot('hands_up', q(end('14') - 0.02, 2))               # he covers high
CHAMB = shot('chamber', UP + 3 * BT)                        # the knee points at his head
RIB = shot('rib', CHAMB + 2 * BT)                           # 15: and drops
BONE = shot('bone', RIB + 0.625); CRACK = BONE + 0.21
SIL0 = shot('air', BONE + 1.125)                            # 16: nothing at all from here to C0
KNEE = shot('knee', SIL0 + 2.1)
C0 = shot('count1', KNEE + 1.75)                            # 17: the count, one a second, in real time
PDOWN = shot('pov_down', C0 + 0.92)
TOWEL = shot('towel', C0 + 3.0); L['18'] = TOWEL + 0.35     # 18
ASK = shot('ask', max(C0 + 5.5, end('18') + 0.1)); L['19'] = ASK + 0.22       # 19
KF1 = shot('kf1', end('19') + 0.12); L['20a'] = KF1 + 0.2   # 20
EIGHT = shot('eight', end('20a') + 0.02)
KF2 = shot('kf2', max(EIGHT + 0.6, C0 + 8.0)); L['20b'] = KF2 + 0.12
STAND = shot('stand', end('20b') + 0.06)
CMT = [WALL11 + 0.3, WALL11 + 1.05, WALL11 + 1.85]          # the three comments
T_END = round((C0 + 11.0 - 0.10) * FPS) / FPS if C0 + 10.9 > STAND + 1.4 else round((STAND + 1.6) * FPS) / FPS
# ---- the round clock, in seconds left.  It runs in real time inside a shot and jumps only on the cuts named here; never backward.
CLK = {'wide': 178, 'pov_low': 168, 'check': 163, 'ly_glove': 155.4, 'cross': 151, 'pov_break': 146, 'bai': 139, 'wall_c': 131, 'hit_a': 118, 'count1': 101}
def clock(t):
    v = None
    for n, t0 in SHOTS:
        if t0 > t + 1e-6: break
        if n in CLK: v = CLK[n]; a = t0
    return max(91, v - (t - a) - 1e-3)
def count(t): return int(t - C0 + 1e-6) + 1                 # 1..; he is up at 9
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
    for n, t in SHOTS: print(f'{n:9s} {t:6.2f} {shot_end(n) - t:5.2f}  {ct(clock(t))} -> {ct(clock(shot_end(n) - .02))}')
    for k in L: print(k, round(L[k], 2), round(end(k), 2), end='; ')
    print('\nT_END', T_END, len(SHOTS))
    assert all(a[1] < b[1] for a, b in zip(SHOTS, SHOTS[1:])), 'order'
    pv = 999
    for i in range(int(T_END * 24)):
        c = clock(i / 24); assert c <= pv + 1e-6, ('clock runs back', i / 24, c, pv); pv = c
