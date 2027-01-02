# Ep09 scene 6 (成交, script rows 1-17) shared timeline, seconds.   (pipeline copied from ep07/scene8/scripts/times.py)
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep09/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import json
E = _R + '/ep09/'
E1 = _R + '/ep01/'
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
def wi(lid, i): return J[lid]['words'][i][0]
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return min(w[0] + w[1], dur(lid))
def end(lid): return L[lid] + dur(lid)
L = {}
W_ = lambda k, w, n=0: L[k] + wt(k, w, n)
FINE0 = 0.0                                   # 1: ping.  the bill, on her phone on the cutting board
GROUP0 = 2.7                                  #    everybody looks at it
TWO0 = GROUP0 + 1.45                           # 2: 陪……三百万？
L['02'] = TWO0 + 0.35
SI30 = end('02') + 0.15                       # 3: 是"赔"。赔钱。  CARD 陪 / 赔
L['03'] = SI30 + 0.35
CARD3 = W_('03', '赔') + 0.25 if any(w[2].startswith('赔') for w in J['03']['words']) else L['03'] + 0.5
RING0 = max(end('03') + 0.5, CARD3 + 2.65)    # 4: 老板 is calling
CALL0 = RING0 + 1.15
L['04'] = CALL0 + 0.30
CLV0 = W_('04', 'So', 1) - 0.10               #    So easy to knock down: the cleaver
LIS0 = end('04') + 0.35                       # 5: Logan listens
L['05'] = LIS0 + 0.25
MA0 = W_('05', 'And') - 0.10                  #    Mom's shop: 铁妈 pours tea for the phone
HARD0 = end('05') + 0.60                      # 6
L['06'] = HARD0 + 0.35
CALL2 = end('06') + 0.30                      # 7: I didn't do a thing.
L['07'] = CALL2 + 0.25
HAND0 = W_('07', 'You') - 0.10                #    his hand closes on the board
PICK0 = end('07') + 0.45                      # 8: her hand picks up the phone
SPH0 = PICK0 + 1.2
L['08'] = SPH0 + 0.45
SPH2 = W_('08', 'Here') - 0.08                #    Here's what I'M gonna do for YOU
LGB0 = end('08') + 0.20                       #    Logan
BAI0 = LGB0 + 1.25                            #    白师父 lowers his bowl
WR0 = BAI0 + 1.35                             # 9: She wins: no three million
L['09'] = WR0 + 0.30
DEAL1 = W_('09', 'And') - 0.10                #    and the GFC signs Lantern. Live on air.
WR2 = W_('09', 'Live') - 0.12                  #    Live on air: back on her face
PICK2 = end('09') + 0.40                      # 10: And when she loses? Sweetheart?
L['10'] = PICK2 + 0.25
LOOK0 = end('10') + 0.10                      #    she does not answer
LOGL0 = LOOK0 + 1.4                          #    she looks at Logan
OFF0 = LOGL0 + 1.0                           # 11: the glasses on the board
L['11'] = OFF0 + 1.35
DEAL2 = end('11') + 0.45
PICK3 = DEAL2 + 1.9                          # 12: Fine. But the kid pitches it himself.
L['12'] = PICK3 + 0.25
BLK0 = W_('12', 'On') - 0.10                  #     On my stage. In Chinese.  13: One wrong word
L['13'] = end('12') + 0.35
DEAL3 = W_('13', 'and') - 0.10                #     and it's off
BLK2 = DEAL3 + 2.2                           # 14: One WORD?
L['14'] = BLK2 + 0.55
SDL0 = end('14') + 0.60                       # 15: 成交。  CARD
L['15'] = SDL0 + 0.55
CARD15 = L['15'] + 0.15
OVER0 = end('15') + 0.45                      #     she hangs up on him
HANG = OVER0 + 0.10
WATER0 = OVER0 + 1.05                         #     her hand in the tofu water
FORTY0 = WATER0 + 2.2                        # 16: I get forty wrong a day
L['16'] = FORTY0 + 0.55
TL0 = end('16') + 0.45                        # 17: 铁兰 throws him his gloves
L['17'] = TL0 + 1.0
END0 = end('17') + 0.45                       #     they lie in front of him
T_END = END0 + 1.75
SHOTS = [('fine', FINE0), ('group', GROUP0), ('two', TWO0), ('si3', SI30), ('ring', RING0), ('call', CALL0), ('clv', CLV0), ('lis', LIS0), ('ma', MA0), ('hard', HARD0), ('call2', CALL2), ('hand', HAND0), ('pick', PICK0),
         ('sph', SPH0), ('sph2', SPH2), ('lgb', LGB0), ('bai', BAI0), ('wr', WR0), ('deal1', DEAL1), ('wr2', WR2), ('pick2', PICK2), ('look', LOOK0), ('logl', LOGL0), ('off', OFF0), ('deal2', DEAL2), ('pick3', PICK3), ('blk', BLK0),
         ('deal3', DEAL3), ('blk2', BLK2), ('sdl', SDL0), ('over', OVER0), ('water', WATER0), ('forty', FORTY0), ('tl', TL0), ('fin', END0)]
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
