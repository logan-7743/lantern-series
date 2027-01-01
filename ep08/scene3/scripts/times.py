# Ep08 scene 3 (三招, script rows 1-17) shared timeline, seconds.
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import json
E = _R + '/ep08/'
E1 = _R + '/ep01/'
S3 = E + 'scene3/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
J = json.load(open(AU + 'lines2.json'))
FPS = 24
def wt(lid, word, nth=0):
    k = 0
    for w in J[lid]['words']:
        if w[2].lstrip('…“”"').lower().startswith(word.lower()):
            if k == nth: return w[0]
            k += 1
    raise KeyError((lid, word))
def wi(lid, i): return J[lid]['words'][i][0]
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return min(w[0] + w[1], dur(lid))
def end(lid): return L[lid] + dur(lid)
L = {}
TOWEL0 = 0.0                                  # 1: 红，是别人给的。站，是自己的。
L['01'] = 0.45
ROW0 = end('01') + 0.40                       # 2: along the three dummies
L['02'] = ROW0 + 0.45
THREE0 = L['02'] + wt('02', '一个') - 0.12    #    one is real, two are props, which one is real?  (on him)
CARD2 = L['02'] + wt('02', '两个') - 0.12     #    CARD 道具 (over 2.5 s on screen)
FLICK0 = end('02') + 0.35                     # 3: he flicks the LEFT one
TAP = FLICK0 + 0.10
ARM0 = FLICK0 + 1.15                          #    its arm is on the floor
KICK0 = ARM0 + 2.0                            # 4: the shin meets the MIDDLE one
GROUND0 = KICK0 + 1.05
L['04'] = GROUND0 + 1.05
GLASS0 = end('04') + 0.75                     # 5: glasses back on, a grain of rice on the lens
CHIME = GLASS0 + 0.95
POV0 = GLASS0 + 2.0                           #    木人 · 预测：不动 · 100%
HUD5 = POV0 + 0.45
TEACH1 = POV0 + 3.4                           # 6: 第一招：打草惊蛇。
L['06'] = TEACH1 + 0.40
FEINT0 = end('06') + 0.15                     #    the left hand at his eyes
SNAP = FEINT0 + 0.02
BELLY0 = FEINT0 + 1.25                        #    the other hand is already on his belly
CARD6 = BELLY0 + 0.10
TEACH2 = BELLY0 + 2.75                         # 7: 第二招：守株待兔。
L['07'] = TEACH2 + 0.35
PIG0 = end('07') + 0.25                       # 8: 守猪？
L['08'] = PIG0 + 0.40
TREE0 = end('08') + 0.30                      # 9: 是树。没有猪。
L['09'] = TREE0 + 0.75
CARD9 = L['09'] + wt('09', '树') + 0.05
W10 = CARD9 + 3.0                             # 10: 你等。 (noon)  他来。 (four o'clock)  你打。 (sunset)
WAIT1 = W10
L['10'] = WAIT1 + 0.55
CARD10 = L['10'] - 0.05
WAIT2 = L['10'] + wt('10', '他') - 0.45
WAIT3 = L['10'] + wt('10', '你', 1) - 0.45
SWING0 = end('10') + 0.75                     # 11: 让开！收衣服！
L['11'] = SWING0 + 0.12
SLIP0 = end('11') + 0.08                      # 12: she misses; his left fist stops by itself
SWISH = SLIP0 - 0.05
FIST0 = SLIP0 + 1.55
AMAZ0 = FIST0 + 1.45
SPARK = AMAZ0 + 0.40
RABB0 = AMAZ0 + 1.75                          # 13: 嗯。兔子。
L['13'] = RABB0 + 0.60
NWIDE0 = end('13') + 0.65                     # 14: night, one bulb, noodles
NLOG0 = NWIDE0 + 2.5
L['14'] = NLOG0 + 0.45
NBAI0 = end('14') + 0.45                      # 15: 假戏真做。
L['15'] = NBAI0 + 0.55
NWIDE2 = L['15'] + wt('15', '太') - 0.22
CARD15 = NWIDE2 + 0.06                        #     你太年轻。要先摔四十年。 (the two of them)
NBAI2 = end('15') + 0.55                      # 16: 我打了四十年。……没真的打过一次。 (to his noodles; the poster behind him)
L['16'] = NBAI2 + 0.40
NLOG2 = end('16') + 0.70                      # 17: 可是，你真的摔了。
L['17'] = NLOG2 + 0.35
STOP0 = end('17') + 0.30                      #     the old man stops chewing
T_END = round((STOP0 + 3.3) * 24) / 24
SHOTS = [('towel', TOWEL0), ('row', ROW0), ('three', THREE0), ('flick', FLICK0), ('arm', ARM0), ('kick', KICK0), ('ground', GROUND0), ('glass', GLASS0), ('pov', POV0), ('teach1', TEACH1), ('feint', FEINT0), ('belly', BELLY0),
         ('teach2', TEACH2), ('pig', PIG0), ('tree', TREE0), ('wait1', WAIT1), ('wait2', WAIT2), ('wait3', WAIT3), ('swing', SWING0), ('slip', SLIP0), ('fist', FIST0), ('amaz', AMAZ0), ('rabb', RABB0),
         ('nwide', NWIDE0), ('nlog', NLOG0), ('nbai', NBAI0), ('nwide2', NWIDE2), ('nbai2', NBAI2), ('nlog2', NLOG2), ('stop', STOP0)]
def shot_at(t):
    cur = SHOTS[0]
    for s in SHOTS:
        if t >= s[1]: cur = s
    return cur
def shot_end(name):
    for i, s in enumerate(SHOTS):
        if s[0] == name: return SHOTS[i + 1][1] if i + 1 < len(SHOTS) else T_END
def shot_start(name):
    for s in SHOTS:
        if s[0] == name: return s[1]
if __name__ == '__main__':
    for k in L: print(k, round(L[k], 2), round(end(k), 2))
    for n, t in SHOTS: print(f'{n:8s} {t:6.2f} {shot_end(n) - t:5.2f}')
    print('T_END', round(T_END, 2), 'shots', len(SHOTS))
    assert all(a[1] < b[1] for a, b in zip(SHOTS, SHOTS[1:])), 'shots out of order'
