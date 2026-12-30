# Ep06 scene 6 (筷子, the noodle stall: script rows 1-23) shared timeline, seconds.   (pipeline copied from ep06/scene5/scripts/times.py)
import json, math
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S3 = E + 'scene6/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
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
TURN0 = 0.0                                   # 1: hard cut from scene 5: the glasses in the chopsticks, up to two eyes, back to the whole man
EYES = 0.62; WIDE = 1.62
L['01'] = 1.78                                #    眼镜。/ 也是你的？
BAI1 = L['01'] + wt('01', '也是') - 0.08
HAND0 = end('01') + 0.35                      # 2: 是我的！谢谢师傅！  he is shaking a monkey's hand
L['02'] = HAND0 + 0.3
LAND0 = end('02') + 0.4                       # 3: 老六 lands on the table
BAI4 = LAND0 + 1.7                            # 4: 老六。坐。
L['04a'] = BAI4 + 0.35
L['04b'] = end('04a') + 0.42
SIT0 = end('04b') + 0.28                      #    the monkey shuts its mouth; the bowl is up in his left hand
BUNUP0 = SIT0 + 1.2                           # 5: the bun in the air / the glasses into the jacket / the monkey eating
POCKET0 = BUNUP0 + 1.15
BUNNED0 = POCKET0 + 1.45
PICK0 = BUNNED0 + 1.9                         # 6: 管猴的没教你？拿吃的换。
L['06'] = PICK0 + 0.35
LG7A = end('06') + 0.4                        # 7: 他教了。我……没听懂。  the turn
L['07'] = LG7A + 0.5
LG7B = L['07'] + wt('07', '没') - 0.28
CARD7 = L['07'] + wt('07', '没') - 0.05
COUNT7 = L['07'] + wt('07', '懂') + 0.1; COUNT7B = COUNT7 + 1.0
SP8 = end('07') + 1.25                        # 8: 老人家，那个眼镜是我们的。
L['08'] = SP8 + 0.4
SWEEP0 = end('08') + 0.12                     # 9: the foot sweep: insert, white frame, air, ground, soup, tuft
WHITE9 = SWEEP0 + 0.42
AIR0 = WHITE9 + 0.09
LANDED0 = AIR0 + 0.80
SOUP0 = LANDED0 + 0.95
TUFT0 = SOUP0 + 1.30
TUFTB = TUFT0 + 1.15                          # 10: ……告诉老板。胸毛，找到了。
L['10'] = TUFTB + 0.35
POSE0 = end('10') + 0.35                      # 11: he stands up into the film-poster stance / 我们是游客。
FLEE0 = POSE0 + 1.35
L['11'] = FLEE0 + 0.45
POSE12 = end('11') + 0.45                     # 12: still in the pose.  Crack.  哎哟……我的腰。
CRACK1 = POSE12 + 0.75
EYES12 = CRACK1 + 0.30
L['12'] = EYES12 + 0.35
POSEB = L['12'] + wt('12', '我') - 0.1
CARD12 = L['12'] + wt('12', '腰') - 0.08
TLIN0 = end('12') + 0.8                      # 13: 师父。说了多少次，别摆姿势。
L['13'] = TLIN0 + 0.7
KNEE0 = L['13'] + wt('13', '别') - 0.12
CRACK2 = end('13') + 0.12
UP0 = CRACK2 + 0.22                           #     upright.  The warm low theme starts.  CARD 白师父 / 替身
CARD13 = UP0 + 0.35
UPB = UP0 + 2.35
SIYU14 = UP0 + 4.1                            # 14: ……谁？
L['14'] = SIYU14 + 0.4
CHAT0 = end('14') + 0.35
CHAT = tuple(CHAT0 + x for x in (0.12, 0.55, 0.98, 1.41, 1.84))
READ0 = CHAT0 + 3.0                           # 15: “他还活着”？龟儿子。
L['15'] = READ0 + 0.55
CARD15 = L['15'] + wt('15', '龟') - 0.08
HAND16 = end('15') + 1.35                     # 16: the hand-over / he sees / his view: blur, then sharp; the HUD
LG16 = HAND16 + 2.1
POV16 = LG16 + 1.35
SNAP = POV16 + 1.0
HUD1 = SNAP + 0.40; TAGS = SNAP + 1.35; HUD2 = SNAP + 2.35
LG17 = SNAP + 4.35                            # 17: ……The monkey got ninety-six?
L['17'] = LG17 + 0.3
BAI18 = end('17') + 0.3                       # 18: 我喊了两次“低头”。第一次，你说“地图”。
L['18'] = BAI18 + 0.35
TAP18 = L['18'] + wt('18', '第一次') - 0.14
TAPS = (TAP18 + 0.06, L['18'] + wt('18', '地图') + 0.02)
TAP19 = end('18') + 0.35                      # 19: 第二次，你听懂了。没戴眼镜。
L['19a'] = TAP19 + 0.3
L['19b'] = end('19a') + 0.45
TAPG = L['19b'] - 0.18
POV20 = end('19b') + 0.45                     # 20: 眼镜替你听。你自己，不听。  the HUD writes it out
L['20'] = POV20 + 0.65
CARD20 = L['20'] + wt('20', '替') - 0.05
LG20 = end('20') + 0.55
PH21 = LG20 + 3.1                             # 21: 手机。牛肉面味的。
L['21'] = PH21 + 0.45
SCR22 = end('21') + 0.45                      # 22: the wet screen / ……你要走？
BAI22 = SCR22 + 3.0
L['22'] = BAI22 + 0.55
LG23 = end('22') + 0.75                       # 23: three faces, wind, hard cut
TL23 = LG23 + 2.0
SI23 = TL23 + 1.8
PHDOWN = SI23 + 0.95
T_END = SI23 + 2.4
SHOTS = [('turn', TURN0), ('bai1', BAI1), ('hand', HAND0), ('land', LAND0), ('bai4', BAI4), ('sit', SIT0), ('bunup', BUNUP0), ('pocket', POCKET0), ('bunned', BUNNED0), ('pick', PICK0), ('lg7a', LG7A), ('lg7b', LG7B),
         ('spies', SP8), ('sweep', SWEEP0), ('white', WHITE9), ('air', AIR0), ('landed', LANDED0), ('soup', SOUP0), ('tuft', TUFT0), ('tuftb', TUFTB), ('pose', POSE0), ('flee', FLEE0), ('pose12', POSE12), ('eyes12', EYES12), ('poseb', POSEB),
         ('tlin', TLIN0), ('knee', KNEE0), ('up', UP0), ('upb', UPB), ('siyu14', SIYU14), ('chat', CHAT0), ('read', READ0), ('hand16', HAND16), ('lg16', LG16), ('pov16', POV16), ('lg17', LG17), ('bai18', BAI18), ('tap18', TAP18),
         ('tap19', TAP19), ('pov20', POV20), ('lg20', LG20), ('ph21', PH21), ('scr22', SCR22), ('bai22', BAI22), ('lg23', LG23), ('tl23', TL23), ('si23', SI23)]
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
