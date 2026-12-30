# Ep06 scene 1 (猴子, the gate: script rows 1-17) shared timeline, seconds.   (pipeline copied from ep05/scene3/scripts/times.py)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S3 = E + 'scene1/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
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
EST0 = 0.0                                    # 1: the empty gate in the mist.  CARD 星期天 · 早上 · 峨眉山
BUS0 = 3.0                                    #    the coach door: Logan steps down, 丝雨 behind him, phone already up
SI2_0 = BUS0 + 2.7                            # 2: 家人们，今天，耳光哥，喂猴子。  (REC on)
L['02'] = SI2_0 + 0.3
SIGN0 = end('02') + 0.3                       # 3: 我不喂。牌子上写了：  (left hand on the noticeboard)
L['03'] = SIGN0 + 0.3
BOARD0 = L['03'] + wt('03', '不准') - 0.1      #    不准喂。 his POV: the board; the HUD underlines the last line
UNDER3 = end('03') + 0.1; HUD3 = UNDER3 + 0.35
PHONE0 = HUD3 + 2.0                           # 4: 门票，大巴，缆车。六百九。  (her phone, drawn in code)
L['04'] = PHONE0 + 0.3
PAID4 = L['04'] + wt('04', '六百九') - 0.05
TICK0 = end('04') + 0.75                      #    his POV: 钱够 4天 -> 3天, a small sad ping
TICK4 = TICK0 + 0.75
L['05'] = TICK0 + 1.95                        # 5: 打猴棍！ (heard before we see her) 十块一根！不买要后悔！
POPO0 = L['05'] + wt('05', '十块') - 0.1
CARD5A = L['05'] + wt('05', '一') - 0.05; CARD5B = L['05'] + wt('05', '后悔') - 0.05
CROUCH0 = CARD5B + 2.55                       # 6: 阿姨，这个棍子……是打孩子的吗？
L['06'] = CROUCH0 + 0.35
SHOE0 = end('06') + 0.35                      # 7: 打猴子的！打孩子，用拖鞋。 (the shoe is already up)
L['07'] = SHOE0 + 0.35
CARD7 = L['07'] + wt('07', '孩') - 0.1
PAY0 = CARD7 + 2.65                           # 8: 棍不买。玉米，一根。  (pay screen in code over the stall)
L['08'] = PAY0 + 0.25
PAID8 = L['08'] + wt('08', '玉米') - 0.35
CORN0 = max(end('08') + 0.25, PAID8 + 2.55)   #    insert: the cob, both hands on it
SI9_0 = CORN0 + 1.7                           # 9: 标题有了。
L['09'] = SI9_0 + 0.35
HOST0 = L['09'] + wt('09', '《玉米') - 0.12    #    《玉米地来的老外，喂猴子》  (her picture: the hostage video)
WALL0 = end('09') + 0.85                      # 10: 家人们！今天，我跟猴子比胆子！
L['10'] = WALL0 + 0.45
PUNCH10 = L['10'] + wt('10', '比') - 0.1; CARD10 = PUNCH10 + 0.12
EYES0 = CARD10 + 2.6                          # 11: 耳光哥！记住：别看它们的眼睛。  (his POV)
L['11'] = EYES0 + 0.35; TAG11 = EYES0 + 0.55
FRAME0 = end('11') + 0.45                     # 12: 眼镜！猴子不戴眼镜。
L['12'] = FRAME0 + 0.35
YE13 = end('12') + 0.4                        # 13: 眼睛！Eyes!
L['13a'] = YE13 + 0.2; L['13b'] = end('13a') + 0.12
TURN0 = end('13b') + 0.25                     #     ……算了。它们会教你。  (he has turned back to his camera)
L['13c'] = TURN0 + 0.4; CARD13 = TURN0 + 0.2
SCAN0 = max(end('13c') + 0.7, CARD13 + 3.0)   # 14: his POV: seventeen monkeys, one reticle on each pair of eyes, faster and faster
POP14 = [SCAN0 + 0.45 + x for x in (0.0, 0.52, 0.94, 1.26, 1.50, 1.68)]      # the six big ones; the small ones follow
HUD14 = SCAN0 + 0.35; PRED14 = POP14[-1] + 0.35
LIU0 = PRED14 + 1.75                          #     the big one on the ridge: two gold points in his eyes
SPY0 = LIU0 + 2.6                             # 15: 桥上人多。我拿眼镜，你拿香蕉。把耳朵摘了。
L['15'] = SPY0 + 0.3
EARS0 = L['15'] + wt('15', '把') - 0.08
PANG0 = end('15') + 0.3                       # 16: 三十块一个。不摘。
L['16'] = PANG0 + 0.4; CARD16 = PANG0 + 0.3
ASK0 = max(end('16') + 0.45, CARD16 + 2.65)   # 17: Lantern.  Why are they all looking at me?
L['17'] = ASK0 + 0.35
LOOK0 = L['17'] + wt('17', 'Why') - 0.2       #     his POV through the gate: every head has turned
HUD17 = end('17') + 0.05
TITLE0 = HUD17 + 2.7                          #     title slam
T_END = TITLE0 + 2.6                          # hard cut

SHOTS = [('est', EST0), ('bus', BUS0), ('si2', SI2_0), ('sign', SIGN0), ('board', BOARD0), ('phone', PHONE0), ('tick', TICK0), ('popo', POPO0),
         ('crouch', CROUCH0), ('shoe', SHOE0), ('pay', PAY0), ('corn', CORN0), ('si9', SI9_0), ('host', HOST0), ('wall', WALL0), ('eyes', EYES0),
         ('frame', FRAME0), ('eyes2', YE13), ('turn', TURN0), ('scan', SCAN0), ('liu', LIU0), ('spies', SPY0), ('ears', EARS0), ('pang', PANG0),
         ('ask', ASK0), ('look', LOOK0), ('title', TITLE0)]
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
