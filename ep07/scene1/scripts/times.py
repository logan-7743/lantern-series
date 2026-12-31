# Ep07 scene 1 (起床, the train: script rows 1-15) shared timeline, seconds.   (pipeline copied from ep06/scene8)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/'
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
def wi(lid, i): return J[lid]['words'][i][0]
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return min(w[0] + w[1], dur(lid))
def end(lid): return L[lid] + dur(lid)
L = {}
WAKE0 = 0.0; L['01'] = 0.08                    # 1: his face, full brightness on frame 0
WIDE0 = end('01') + 0.40                       # 2: the horse stance, her phone.  CARD 星期一
CARD1 = WIDE0 + 0.12; L['02'] = WIDE0 + 0.25
FILM0 = L['02'] + wt('02', '起床') - 0.06
TROL0 = end('02') + 0.35                       # 3: the trolley
STOP = TROL0 + 0.30; L['03'] = TROL0 + 0.75
EYES0 = end('03') + 0.25                       # 4: only his eyes move
LOOK_L = EYES0 + 0.35; L['04'] = EYES0 + 0.75; CARD4 = L['04'] + 0.12
ONTR0 = CARD4 + 2.62; L['05'] = ONTR0 + 0.40   # 5: stock
POV5 = L['05'] + wt('05', '老师父') - 0.10
HUD5 = POV5 + 0.45
SIYU6 = HUD5 + 2.6; L['06'] = SIYU6 + 0.30     # 6
END0 = end('06') + 0.40; L['07'] = END0 + 0.35 # 7
HAND0 = end('07') + 0.30                       # 8: the glasses change hands
POVB = HAND0 + 1.55; HUDOFF = POVB + 0.45      #    his view: the HUD slides away, blur
SWING0 = POVB + 1.75; L['09'] = SWING0 + 0.30  # 9
WHACK0 = end('09') + 0.10                      # 10
DUCK0 = WHACK0 + 0.75
L['11'] = DUCK0 + 1.05                         # 11
EXPL0 = L['11'] + wt('11', '先') - 0.05
MAP = L['11'] + wt('11', '地') - 0.05; LOW = L['11'] + wt('11', '低') - 0.05
EDIT0 = end('11') + 0.30; L['12'] = EDIT0 + 0.35          # 12
FIST0 = end('12') + 0.40; L['13'] = FIST0 + 0.30          # 13
PUNCH = L['13'] + wt('13', '硬') - 0.06
HEADS0 = end('13') + 0.18
LOOK0 = HEADS0 + 1.65; L['14'] = LOOK0 + 0.85; CARD14 = L['14'] + 0.35   # 14
FIST2 = CARD14 + 2.62; L['15'] = FIST2 + 0.25  # 15: 也不用赢。 (he is still holding the fist up)
FEET0 = L['15'] + wt('15', '站') - 0.12        #     站，就是战。  tap, tap
TAP1 = L['15'] + wt('15', '站') + 0.24; TAP2 = L['15'] + wt('15', '战') + 0.36      # the taps fall just after the words, not on them
FEET2 = L['15'] + wt('15', '战') - 0.06
HIT0 = L['15'] + wt('15', '他') - 0.10         #     他打。
STAND0 = end('15') + 0.35                       #     the train jolts; he does not
JOLT = STAND0 + 0.02
TITLE0 = JOLT + 1.75
T_END = TITLE0 + 2.6
SHOTS = [('wake', WAKE0), ('wide', WIDE0), ('film', FILM0), ('trol', TROL0), ('eyes', EYES0), ('ontr', ONTR0), ('pov5', POV5), ('siyu6', SIYU6), ('end', END0), ('hand', HAND0), ('povb', POVB), ('swing', SWING0),
         ('whack', WHACK0), ('duck', DUCK0), ('expl', EXPL0), ('edit', EDIT0), ('fist', FIST0), ('fistp', PUNCH), ('heads', HEADS0), ('look', LOOK0), ('fist2', FIST2), ('feet', FEET0), ('feet2', FEET2), ('hit', HIT0), ('stand', STAND0), ('title', TITLE0)]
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
    for k in L: print(k, round(L[k], 2), round(end(k), 2), [w[2] for w in J[k]['words']])
    for n, t in SHOTS: print(f'{n:8s} {t:6.2f} {shot_end(n) - t:5.2f}')
    print('T_END', round(T_END, 2), 'shots', len(SHOTS))
    assert all(a[1] < b[1] for a, b in zip(SHOTS, SHOTS[1:])), 'shots out of order'
