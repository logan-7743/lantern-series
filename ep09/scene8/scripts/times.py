# Ep09 scene 8 (陪, script rows 1-15) shared timeline, seconds.
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep09/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import json
E = _R + '/ep09/'
E1 = _R + '/ep01/'
S3 = E + 'scene8/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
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
WIDE0 = 0.0                                   # 1: the yard before dawn.  Two people on the bean sacks
TWO0 = 2.3                                    #    以前的陪练，给钱就来。
L['01'] = TWO0 + 0.45
GLOV0 = end('01') + 0.30                      # 2: 给更多的钱，就走了。  (on the gloves)
L['02'] = GLOV0 + 0.45
LSAY0 = end('02') + 0.70                      # 3: 我没走。……我没地方去。
L['03'] = LSAY0 + 0.45
BOWL0 = end('03') + 0.60                      # 4: 星期天，我怕没人在我后面。  (into the bowl)
L['04'] = BOWL0 + 0.70
HEAR0 = end('04') + 0.55                      # 5: he heard every word.  8 → 9
COUNT = HEAR0 + 0.95
TIEMA0 = HEAR0 + 3.3                          # 6: 陪练的"陪"，是"陪着你"的"陪"。
L['06'] = TIEMA0 + 0.70
CARD_PEI = L['06'] + wi('06', 2) - 0.05       #    card 陪, on the word
ANS0 = end('06') + 0.95                       # 7: 星期天，我陪你。
L['07'] = ANS0 + 0.70
SPARK = L['07'] + wt('07', '你') + 0.20
NOD0 = end('07') + 0.95                       #    she nods, once
NODT = NOD0 + 0.45
MILL0 = NOD0 + 1.7                            #    and goes to grind beans
DOOR0 = MILL0 + 2.5                           # 8: a phone lights up
PING = DOOR0 - 0.45
STAY0 = DOOR0 + 2.3                           #    she starts to go: stay
PHONE0 = STAY0 + 2.4                          #    妈妈 · 语音消息 · 0:14
PLAY = PHONE0 + 1.55
MSG_D = 14.0                                  #    the message runs its own fourteen seconds
L['09'] = PLAY + 0.35                         # 9
FACE0 = L['09'] + wt('09', 'we') - 0.10       #    his face in the light of the screen
TICK0 = end('09') + 0.30                      # 10: the ticket comes up under the second line
L['10'] = TICK0 + 0.25
SIYU0 = end('10') + 0.45                      # 11: 丝雨's face
L['11'] = SIYU0 + 0.55
CLICKOFF = PLAY + MSG_D
DONE0 = end('11') + 0.35                      #    the message is over
MOM0 = DONE0 + 1.35                       # 12: ……我妈，也想我陪她。
L['12'] = MOM0 + 0.95
ZHE0 = end('12') + 0.85                       # 13: ……这张，折不了飞机。
L['13'] = ZHE0 + 0.60
GLAS0 = end('13') + 0.80                      # 14: the glasses light up by themselves
LIT = GLAS0 + 0.40
NAME = LIT + 1.45                             #     安守仁 · 预测：？？？
STAND0 = NAME + 2.55                          # 15: 守仁！还有两下！
L['15'] = STAND0 + 0.15
BLACK0 = end('15') + 1.75
ENDC0 = BLACK0 + 0.5                          # end card: two pages of gold words
ENDC1 = ENDC0 + 0.2 + 32 * 0.05 + 1.9
TITLE0 = ENDC1 + 0.1 + 23 * 0.05 + 2.0                          # 未完待续……  第10集：《巅峰》
T_END = TITLE0 + 3.6
SHOTS = [('wide', WIDE0), ('two', TWO0), ('glov', GLOV0), ('lsay', LSAY0), ('bowl', BOWL0), ('hear', HEAR0), ('tiema', TIEMA0), ('ans', ANS0), ('nod', NOD0), ('mill', MILL0), ('door', DOOR0), ('stay', STAY0), ('phone', PHONE0), ('face', FACE0), ('tick', TICK0),
         ('siyu', SIYU0), ('done', DONE0), ('mom', MOM0), ('zhe', ZHE0), ('glas', GLAS0), ('stand', STAND0), ('black', BLACK0), ('endc', ENDC0), ('endc2', ENDC1), ('title', TITLE0)]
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
