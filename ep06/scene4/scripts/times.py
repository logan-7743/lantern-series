# Ep06 scene 4 (缆车, the gondola: script rows 1-18) shared timeline, seconds.   (pipeline copied from ep05/scene3/scripts/times.py)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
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
def wi(lid, i): return J[lid]['words'][i][0]          # start of the i-th word boundary
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return min(w[0] + w[1], dur(lid))
def end(lid): return L[lid] + dur(lid)
L = {}
LAND0 = 0.0                                   # 1: he lands on the floor between two pairs of boots; doors shut, chime, tinny music
AHEAD0 = 2.3                                  #    the gondola ahead, 老六 on its roof.  CARD 缆车
CARD1 = AHEAD0 + 0.25
POV0 = CARD1 + 2.7                            # 2: 你们好！  his POV: two navy smears with two black dots each
L['02'] = POV0 + 0.45
TRIO0 = max(L['02'] + wt('02', '你们', 1) - 0.12, POV0 + 1.45)                #    你们也是游客吗？  the three of them
SPIES0 = end('02') + 0.75                     # 3: ……是。游客。我们喜欢熊猫。  (a beat of terror first)
L['03'] = SPIES0 + 0.65
CARD3 = L['03'] + wt('03', '游客') - 0.05
CEIL0 = max(end('03') + 0.55, CARD3 + 2.6)    # 4: 欢迎乘坐缆车。全程十二分钟。
L['04'] = CEIL0 + 0.4
LOOK0 = L['04'] + wt('04', '请') - 0.1         #    请不要喂猴子。  three faces turned up to the ceiling
BTN0 = end('04') + 0.75                       # 5: 师傅！这个烂车，能快一点吗？
L['05'] = BTN0 + 0.4
CEIL2 = end('05') + 0.3                       # 6: 烂车？！去年才换的！是缆车！三声！
L['06'] = CEIL2 + 0.35
CARD6 = L['06'] + wt('06', '是') - 0.05
L['07'] = max(end('06') + 0.45, CARD6 + 1.9)  # 7: 再说一次，我就停在这儿。
GRAB0 = end('07') + 0.12                      #    the cabin stops dead and swings
SWING0 = GRAB0 + 1.75                         #    the gondola ahead swings too
TURN0 = SWING0 + 0.95                         #    and the monkey on its roof looks back at them
MOVE0 = TURN0 + 0.75                          #    it moves again
ASK0 = TURN0 + 1.35                           # 8: 请问……你的胸毛，在哪里？
L['08'] = ASK0 + 0.5
TEACH0 = end('08') + 0.7                      # 9: 是"熊猫"。熊，二声。
L['09'] = TEACH0 + 0.5
CARD9 = L['09'] + wt('09', '熊', 1) - 0.1
NOTE0 = L['09'] + wt('09', '在') - 0.12    #    在成都。  the clipboard: 胸毛：在成都, underlined twice
WRITE9 = NOTE0 + 0.25
SHOU0 = max(end('09') + 0.7, NOTE0 + 2.6)     # 10: 你的眼镜呢？
L['10'] = SHOU0 + 0.55
POINT0 = end('10') + 0.55                     # 11: 被猴子抢了。抢，三声。
L['11'] = POINT0 + 0.4
CARD11 = L['11'] + wt('11', '抢') - 0.1
MPOV0 = max(end('11') + 0.55, CARD11 + 2.7)   # 12: the monkey's POV
HUD12 = MPOV0 + 0.45; HUD12B = HUD12 + 0.6; HUD12C = HUD12B + 0.95
WHIS0 = HUD12C + 2.4                          # 13: 他看不见。现在打他？
L['13'] = WHIS0 + 0.55
UP0 = end('13') + 0.4                         # 14: 有摄像头。
L['14'] = UP0 + 0.45
CARD14 = L['14'] + wt('14', '摄像头') - 0.05
CEIL3 = end('14') + 0.45                      # 15: 我也听得见。
L['15'] = CEIL3 + 0.3
UP2 = end('15') + 0.25                        #     caught
PHONE0 = max(UP2 + 1.1, CARD14 + 2.6)         # 16: a phone buzzes; he holds it against his nose
MSG0 = PHONE0 + 1.9                           #     妈妈's message, then the fare page
PAGE0 = MSG0 + 2.7
PHONE2 = PAGE0 + 2.5                          # 17: ……妈，我连山都看不见。
L['17'] = PHONE2 + 0.75
TILT0 = end('17') + 1.35                      #     opposite: 瘦哥 reads it upside down
NOTE2 = TILT0 + 1.5                           #     机票 · 今天 · $900
WRITE17 = NOTE2 + 0.2
DOORS0 = NOTE2 + 2.6                          # 18: the doors open on white light; 老六 jumps for the eave
WEDGE0 = DOORS0 + 1.5                         #     three men in one door
T_END = WEDGE0 + 1.75                         # hard cut to wind

PYLON = (TRIO0 + 1.35, ASK0 + 3.9, SHOU0 + 1.5, WHIS0 + 2.3, PHONE2 + 3.6)      # the cabin runs under a pylon: a shadow crosses it, clack-clack
SHOTS = [('land', LAND0), ('ahead', AHEAD0), ('pov', POV0), ('trio', TRIO0), ('spies', SPIES0), ('ceil', CEIL0), ('lookup', LOOK0), ('button', BTN0), ('ceil2', CEIL2),
         ('grab', GRAB0), ('swing', SWING0), ('turn', TURN0), ('ask', ASK0), ('teach', TEACH0), ('note', NOTE0), ('shou', SHOU0), ('point', POINT0), ('mpov', MPOV0),
         ('whisper', WHIS0), ('up', UP0), ('ceil3', CEIL3), ('up2', UP2), ('phone', PHONE0), ('msg', MSG0), ('phone2', PHONE2), ('tilt', TILT0), ('note2', NOTE2),
         ('doors', DOORS0), ('wedge', WEDGE0)]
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
    for k in L: print(k, round(L[k], 2), round(end(k), 2), [w[2] for w in J[k]['words']])
    for n, t in SHOTS: print(f'{n:8s} {t:6.2f} {shot_end(n) - t:5.2f}')
    print('T_END', round(T_END, 2), 'shots', len(SHOTS))
    assert all(a[1] < b[1] for a, b in zip(SHOTS, SHOTS[1:])), 'shots out of order'
