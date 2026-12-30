# Ep06 scene 5 (反应, the summit: script rows 1-23) shared timeline, seconds.   (pipeline copied from ep05/scene3/scripts/times.py)
import json, math
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S3 = E + 'scene5/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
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
SUMMIT0 = 0.0                                 # 1: the roof ridge with 老六 on it -> down the last flight -> Logan, hands on his knees.  CARD 山顶
CARD1 = 1.75
POV1 = 4.7                                    # 2: his POV of the sign: a bare blur lurching closer, then the sign itself, sharp (drawn in code)
SIGN0 = POV1 + 1.2
CARD2 = SIGN0 + 0.2
PASS1 = SIGN0 + 3.0                           # 3: 让一下。第六趟。  she passes him three times.  CARD 趟
L['03'] = PASS1 + 0.35
CARD3 = PASS1 + 0.9
PASS2 = end('03') + 0.35
PASS3 = PASS2 + 1.4
CRAWL0 = PASS3 + 1.6                          # 4: he arrives at paving height; two feet in front of him
SHADOW0 = CRAWL0 + 1.9                        #    tilt up: she shadow-boxes inside a ring of monkeys.  CARD 铁兰
CARD4 = SHADOW0 + 0.85
PUNCH = tuple(SHADOW0 + x for x in (0.35, 0.95, 1.2, 2.0, 2.6, 2.85))
TWO1 = SHADOW0 + 3.75                         # 5: 你好……我……Ummm……我有反应了。
L['05'] = TWO1 + 0.55
FAN0 = L['05'] + wt('05', '我', 1) - 0.12
SIL0 = end('05') + 0.35                       #    silence, wind, one dry leaf
TIE6 = SIL0 + 1.95                            # 6: ……离我远一点。
L['06'] = TIE6 + 0.95
TWO2 = end('06') + 0.35                       #    her foot slides back; the monkeys have moved back too
SIYU7 = TWO2 + 1.5                            # 7: 是"高原反应"！四个字都要说！
L['07'] = SIYU7 + 0.65
CARD7 = L['07'] + wt('07', '高原') - 0.08
PALMS0 = end('07') + 0.45                     # 8: 高原反应！高原！我对你没有反应！
L['08'] = PALMS0 + 0.3
PALMS1 = L['08'] + wt('08', '我') - 0.1
TIE9 = end('08') + 0.35                       # 9: ……这个也不用说。
BROW = TIE9 + 0.45
L['09'] = TIE9 + 0.8
CHAMP0 = end('09') + 0.45                     # 10: 铁兰？！GFC的冠军？！家人们——
L['10'] = CHAMP0 + 0.2
CARD10 = L['10'] + wt('10', '冠军') - 0.08
LENS0 = L['10'] + J['10']['dur']              # 11: slap.  不拍。
L['11'] = LENS0 + 0.4
CHAT0 = max(L['11'] + wt('11', '我') - 0.1, CARD10 + 2.55)                     #     我在训练。 over the live chat under a black picture.  CARD 训练
CARD11 = CHAT0 + 0.25
POINT0 = CHAT0 + 3.0                          # 12: 我的眼镜在上面！那是我的公司！
L['12'] = POINT0 + 0.3
POV12 = L['12'] + wt('12', '那') - 0.1
TIEUP0 = end('12') + 0.35                     # 13: 老六。上个星期，它抢了我的牙套。追不上。
L['13'] = TIEUP0 + 0.5
EAVE0 = L['13'] + wt('13', '上个') - 0.12       #     music in
M0 = EAVE0; BT = 0.5                          # 120 BPM: from here the cuts sit on the beat grid
def q(x, g=0.25): return M0 + math.ceil((x - M0) / g - 1e-6) * g
CARD13 = L['13'] + wt('13', '牙套') - 0.08
SIYU14 = q(end('13') + 0.2)                   # 14: 拿吃的换！管猴的说了，拿吃的换！
L['14'] = SIYU14 + 0.18
THREE0 = q(L['14'] + wt('14', '管') - 0.2)
MPOV0 = q(max(end('14') + 0.3, THREE0 + 3.0)) # 15: the monkey's POV
HUD15 = MPOV0 + 0.25; HUD15B = MPOV0 + 0.6; HUD15C = MPOV0 + 1.1
PHUP0 = MPOV0 + 3.5                           # 16: 换这个！
L['16'] = PHUP0 + 0.35
GRAB0 = PHUP0 + 1.75                          # 17: three things, one monkey
PRESS0 = GRAB0 + 1.0; TAP = PRESS0 + 0.62
SHOUT0 = PRESS0 + 1.0                         # 18: 别按！
L['18'] = SHOUT0 + 0.12
PASSP0 = SHOUT0 + 1.0; CARD18 = PASSP0 + 0.12
BITE0 = PASSP0 + 1.75; CRUNCH = BITE0 + 0.3
NET0 = BITE0 + 1.0                            # 19: the net, the burst, the burner
WHITE0 = NET0 + 0.62
BURST0 = WHITE0 + 0.13
BURNER0 = NET0 + 1.75; THUD = BURNER0 + 0.1
RAIL0 = BURNER0 + 1.75                        # 20: 在哪儿？我看不见！
L['20'] = RAIL0 + 0.1
POV20 = L['20'] + wt('20', '我') - 0.08
GFLY0 = max(end('20') + 0.05, POV20 + 1.1)    #     only we can see them go.  The music thins to one note
CHOP0 = GFLY0 + 1.9; CLICK = CHOP0 + 0.12     # 21: click
SPLASH0 = CHOP0 + 3.1                         # 22: plop
SETTLE0 = SPLASH0 + 0.85
BAI0 = SETTLE0 + 2.35                         # 23: ……谁的手机，掉在我的面里了？
L['23'] = BAI0 + 1.9
T_END = end('23') + 1.35                      # hard cut
SHOTS = [('summit', SUMMIT0), ('pov1', POV1), ('sign', SIGN0), ('pass1', PASS1), ('pass2', PASS2), ('pass3', PASS3), ('crawl', CRAWL0), ('shadow', SHADOW0), ('two1', TWO1), ('fan', FAN0),
         ('silence', SIL0), ('tie6', TIE6), ('two2', TWO2), ('siyu7', SIYU7), ('palms', PALMS0), ('tie9', TIE9), ('champ', CHAMP0), ('lens', LENS0), ('chat', CHAT0), ('point', POINT0),
         ('pov12', POV12), ('tieup', TIEUP0), ('eave', EAVE0), ('siyu14', SIYU14), ('three', THREE0), ('mpov', MPOV0), ('phoneup', PHUP0), ('grab', GRAB0), ('press', PRESS0), ('shout', SHOUT0),
         ('passp', PASSP0), ('bite', BITE0), ('net', NET0), ('white', WHITE0), ('burst', BURST0), ('burner', BURNER0), ('rail', RAIL0), ('pov20', POV20), ('gfly', GFLY0), ('chop', CHOP0),
         ('splash', SPLASH0), ('settled', SETTLE0), ('bai', BAI0)]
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
