# Ep06 scene 2 ("抢", the bridge: script rows 1-23) shared timeline, seconds.
import json, os, math
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S3 = E + 'scene2/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
J = json.load(open(AU + 'lines2.json'))
FPS = 24
def wt(lid, word, nth=0):
    k = 0
    for w in J[lid]['words']:
        if w[2].lstrip('…“”"').lower().startswith(word.lower()):
            if k == nth: return w[0]
            k += 1
    raise KeyError((lid, word, [w[2] for w in J[lid]['words']]))
def wi(lid, i): return J[lid]['words'][i][0]
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return min(w[0] + w[1], dur(lid))
def end(lid): return L[lid] + dur(lid)
L = {}; SH = []
def shot(n, t): SH.append((n, t)); return t
WIDE0 = shot('wide', 0.0)                                  # 1
WARD0 = shot('warden', 3.5)                                # 2: 莫怕！东西拿稳！它们只抢，不咬！
L['02'] = WARD0 + 0.35; CARD2 = WARD0 + 0.3
PACK0 = shot('backpack', L['02'] + wt('02', '一般') - 0.2)  #    ……一般不咬。
SI3_0 = shot('siyu3', end('02') + 0.75)                    # 3: 玉米举高一点。脸，笑。
L['03'] = SI3_0 + 0.3
SMILE0 = shot('smile', end('03') + 0.1)
POV4 = shot('pov4', SMILE0 + 1.7)                          # 4: the thump, the HUD
THUMP = POV4 + 0.05; TAG4 = POV4 + 0.65; ADV4 = POV4 + 1.45
OFFER0 = shot('offer', ADV4 + 2.3)                         # 5
L['05'] = OFFER0 + 0.35; SPARK5 = L['05'] + wt('05', '猴子') - 0.05
TAKEN0 = shot('taken', end('05') + 0.3)                    # 6: BEAT 1a, the corn is gone
SLAP0 = shot('slap', TAKEN0 + 1.05)                        #    BEAT 1b, the slap
MARK0 = shot('mark', SLAP0 + 1.0)                         #    the hand is gone, its print is not
SI7_0 = shot('siyu7', SLAP0 + 1.62)                        # 7
L['07'] = SI7_0 + 0.3; CARD7 = L['07'] + 0.1
GLARE0 = shot('glare', max(end('07') + 0.35, CARD7 + 2.7)) # 8: BEAT 2, the glare
L['08'] = GLARE0 + 0.42
POV8 = shot('pov8', L['08'] + speech_end('08') + 0.06); TAG8 = POV8 + 0.1; EYES8 = POV8 + 16 / 24        # cut on the end of the line; closer on the eyes after 0.67 s
HAND1 = shot('hand1', POV8 + 1.4)                          # 9: BEAT 3a, a human hand, two centimetres short
REACH0 = shot('reach', HAND1 + 0.84)                       #    ... and something else is quicker
HAND2 = shot('hand2', REACH0 + 0.46)                        #    BEAT 3b, a monkey's hand got there first
TUMB0 = shot('tumble', HAND2 + 0.75)                       # 10: the glasses' own view, tumbling away
BLUR0 = shot('blur', TUMB0 + 2.15)                         #    BEAT 4: his view, bare, silent
LSLAP0 = shot('lao_slap', BLUR0 + 1.75)                    # 11
PANG0 = shot('pang', LSLAP0 + 1.7)
NOS0 = shot('nosight', PANG0 + 1.9)                        # 12: 我的眼镜！丝雨，我看不清！
L['12'] = NOS0 + 0.3
BLUR12 = shot('blur12', L['12'] + wt('12', '丝雨') - 0.08); CARD12 = L['12'] + wt('12', '看') - 0.1
KNEEL0 = shot('kneel', max(end('12') + 0.5, CARD12 + 2.6)) # 13
L['13'] = KNEEL0 + 0.3
SHOUT0 = shot('shout', end('13') + 0.35)                   # 14: 救命！猴子有枪！
L['14'] = SHOUT0 + 0.25
FLOOR0 = shot('floor', end('14') + 0.1); CARD14 = FLOOR0 + 0.45
CR0 = shot('crouch', CARD14 + 2.65)                        # 15
L['15'] = CR0 + 0.25
WRONG0 = shot('wrong', end('15') + 0.3)                    # 16: 不是！它……墙了我的眼镜！
L['16'] = WRONG0 + 0.3
TEACH0 = shot('teach', end('16') + 0.35)                   # 17
L['17'] = TEACH0 + 0.3
GETUP0 = shot('getup', L['17'] + wt('17', '枪') - 0.12)     #    on 枪，它没得: the tourists learn there is no gun
TEACH2 = shot('teach2', L['17'] + wt('17', '墙') - 0.15); CARD17 = TEACH2 + 0.2
THREE0 = shot('three', max(end('17') + 0.35, CARD17 + 2.8)) # 18
L['18'] = THREE0 + 0.2; CARD18 = L['18'] + 0.1
BLANK0 = shot('blank', L['18'] + wt('18', '拿') - 0.08)
THUMB0 = shot('thumb', end('18') + 0.75)                   # 19
L['19'] = THUMB0 + 0.35; COUNT19 = end('19') + 0.05; TICK19 = COUNT19 + 0.6
TOW1 = shot('tower1', TICK19 + 2.0)                        # 20
TOW2 = shot('tower2', TOW1 + 1.8); CHIME20 = TOW2 + 0.35
POV20 = shot('pov20', TOW2 + 1.8); HELLO = POV20 + 0.25; TAG20 = POV20 + 1.0
SI21 = shot('siyu21', TAG20 + 2.75)                        # 21
L['21'] = SI21 + 0.3
MUS0 = shot('run', math.ceil((end('21') + 0.4) * FPS) / FPS)                        # 22: music in, on the cut
BPM = 160.0; BAR = 4 * 60 / BPM; NBARS = 8                 # 1.5 s a bar; the scene ends exactly on the bar line after bar 8
L['22'] = MUS0 + 0.2
CHASE0 = shot('chase', max(MUS0 + 2 * BAR, end('22') + 0.1))
PHONE0 = shot('phone', MUS0 + 4 * BAR + 0.0)               # 23
L['23'] = PHONE0 + 0.35; LIVE0 = PHONE0 + 0.45
RUN23 = shot('siyu_run', MUS0 + 6 * BAR + BAR * 0.5)
T_END = MUS0 + NBARS * BAR                                 # hard cut on the bar line
SHOTS = SH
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
    for n, t in SHOTS: print(f'{n:9s} {t:6.2f} {shot_end(n) - t:5.2f}')
    print('T_END', round(T_END, 3), 'shots', len(SHOTS), 'MUS0', round(MUS0, 3))
    assert all(a[1] < b[1] for a, b in zip(SHOTS, SHOTS[1:])), 'shots out of order'
