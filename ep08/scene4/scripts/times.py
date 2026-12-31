# Ep08 scene 4 (假: script rows 1-16) shared timeline, seconds.
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import json
E = _R + '/ep08/'
E1 = _R + '/ep01/'
S3 = E + 'scene4/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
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
def at(lid, word, nth=0, d=-0.08): return L[lid] + wt(lid, word, nth) + d
PHONE1 = 0.0                                    # 1: the phone on the door.  Not ringing.
CARD1 = 0.45
HEAD = 3.05                                     # 2: her phone: the headline
READ = HEAD + 1.75                              #    he reads it over her shoulder
L['02'] = READ + 0.30
ARMS = at('02', '放假', 0, -0.10)                #    放假的假！ both arms up
RIB = end('02') - 0.22                          #    the rib brings one down
SI3 = RIB + 1.45                                # 3
L['03'] = SI3 + 0.25
CARD3 = at('03', '假', 0, -0.05)
HEAD3 = max(at('03', '我们', 0, -0.12), CARD3 + 2.55)      #    the headline again, 假赛 marked
V1 = end('03') + 0.25                           # 4: four cuts of Episode 7 in a phone frame
V1A = V1 + 0.14                                 #    the original recording of 打赏，一人一半
V2 = V1A + 1.95
V2A = V2 + 0.25                                 #    朋友嘛
V3 = V2A + 0.95
V4 = V3 + 1.20
RED1 = V2 + 0.12; RED2 = V3 + 0.12              #    他们是朋友。 / 他们分钱。
LG5 = V4 + 1.80                                 # 5
L['05'] = LG5 + 0.45
SI6 = end('05') + 0.45                          # 6
L['06'] = SI6 + 0.35
EDIT = at('06', '放', 0, -0.22)                  #    the four clips on an editor's timeline
JOIN = at('06', '一起', 0, 0.10); STAMP = at('06', '假', 0, 0.0)
REX = end('06') + 0.95                          # 7
L['07'] = REX + 0.55
LG7 = at('07', 'in', 0, -0.14)                  #    "In MY sport?" on Logan's face
LIST = end('07') + 0.55                         # 8: the list un-signs itself
UN = [LIST + 0.55 + 0.17 * i - 0.004 * i * i for i in range(11)]      # 12 -> 1
UNLAST = UN[-1] + 0.80                          #    the last: 雷总
NOTE = UNLAST + 0.30
DOOR = NOTE + 2.25                              #    marker on the door
LY9 = DOOR + 2.0                                # 9
L['09'] = LY9 + 0.55
GLASS = at('09', '钱', 0, 0.62)                  #    he puts the glasses on to look at him
POV9 = L['09'] + wi('09', 10) - 0.30      # 我收了, in his view, sharp
PING = end('09') + 0.45                         # 10
EV = PING + 0.95                                #    the picture from Episode 7 scene 3
SI11 = EV + 3.05                                # 11
L['11'] = SI11 + 0.30
CARD11 = L['11'] + 0.10
LY12 = CARD11 + 2.60                            # 12
L['12'] = LY12 + 0.40
CARD12 = at('12', '赔', 0, -0.05)
LG12 = at('12', '钱', 0, 0.42)                   #    the pause: Logan looks at him
LY12B = at('12', '发', 1, -0.22)                 #    发吧
LG13 = max(end('12') + 0.30, CARD12 + 2.6)      # 13
L['13'] = LG13 + 0.45
DEL = end('13') + 0.35                          #    he deletes it
TAPD = DEL + 0.95; GONE = TAPD + 0.55
SIW = GONE + 1.15                               #    she watches it go
RING14 = SIW + 1.50                             # 14
PH14 = RING14
RINGS = (RING14 + 0.05,)
PICK = RING14 + 0.95
L['14'] = PICK + 0.15
LG15 = end('14') + 0.30                         # 15
L['15'] = LG15 + 0.45
HANGUP = end('15') + 0.30
WIDE = HANGUP + 0.35
BAI = WIDE + 2.75                               # 16
L['16'] = BAI + 0.45
DOORWAY = end('16') + 0.20
T_END = DOORWAY + 2.4                           # hard cut
SHOTS = [('phone1', PHONE1), ('head', HEAD), ('read', READ), ('arms', ARMS), ('rib', RIB), ('si3', SI3), ('head3', HEAD3), ('v1', V1), ('v2', V2), ('v3', V3), ('v4', V4), ('lg5', LG5), ('si6', SI6), ('edit', EDIT), ('rex', REX), ('lg7', LG7),
         ('list', LIST), ('door', DOOR), ('ly9', LY9), ('glass', GLASS), ('pov9', POV9), ('ev', EV), ('si11', SI11), ('ly12', LY12), ('lg12', LG12), ('ly12b', LY12B), ('lg13', LG13), ('del', DEL), ('siw', SIW), ('ph14', PH14), ('lg15', LG15),
         ('wide', WIDE), ('bai', BAI), ('doorway', DOORWAY)]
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
    for k in L: print(k, round(L[k], 2), round(end(k), 2), [(round(L[k] + w[0], 2), w[2]) for w in J[k]['words']])
    for n, t in SHOTS: print(f'{n:8s} {t:6.2f} {shot_end(n) - t:5.2f}')
    print('T_END', round(T_END, 2), 'shots', len(SHOTS))
    assert all(a[1] < b[1] for a, b in zip(SHOTS, SHOTS[1:])), 'shots out of order'
