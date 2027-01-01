# Ep08 scene 8 (纸飞机, script rows 1-16) shared timeline, seconds.
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import json
E = _R + '/ep08/'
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
SWEEP0 = 0.0                                  # 1: he sweeps, left-handed.  白师父 asleep on his feet
STROKES = (0.25, 1.15, 2.05)                  #    the broom
BAG0 = 2.75                                   #    a folded paper by her suitcase; the broom stops
PAGE0 = BAG0 + 1.9                            # 2: the contract
FING0 = PAGE0 + 3.1                           # 3: "只……签……一人。"
L['03'] = FING0 + 0.55
READ0 = end('03') + 0.25                      # 4: ……这个，我看懂了。
L['04'] = READ0 + 0.60
COUNT = L['04'] + wt('04', '懂') + 0.35       #    真的听懂：7 → 8
DOOR0 = COUNT + 1.75                         # 5: 你的票，我也看见了。  (the counter stays up over the cut)
L['05'] = DOOR0 + 0.45
POCK0 = L['05'] + wt('05', '星期五') - 0.14   #    星期五。……今天。
AFR0 = end('05') + 0.55                       # 6: 我怕。
L['06'] = AFR0 + 0.80
SAFR0 = end('06') + 0.75                      # 7: 我也怕。
L['07'] = SAFR0 + 0.40
CARD_PA = L['07'] + 0.20
LISN0 = L['07'] + wt('07', '两张') - 0.04      #    两张床。 (on him)
GIVE0 = end('07') + 0.55                      # 8: 五万。你签吧。
L['08'] = GIVE0 + 0.50
SGIV0 = end('08') + 0.45                      # 9: 头等舱。你飞吧。
L['09'] = SGIV0 + 0.40
HOLD0 = end('09') + 0.40                      # 10: three seconds
CITY0 = HOLD0 + 2.1
FOLD0 = CITY0 + 1.5                           # 11: ……你会折飞机吗？
CREASE = FOLD0 + 0.25
L['11'] = FOLD0 + 1.05
CARD_ZHE = L['11'] + 0.20
ENG0 = CARD_ZHE + 2.65                        # 12: I'm an ENGINEER.
L['12'] = ENG0 + 1.05
LSTAY0 = end('12') + 0.80                     # 13: 我不走。
L['13'] = LSTAY0 + 0.85
SPARK = L['13'] + wt('13', '走') + 0.25
SSTAY0 = end('13') + 1.0                      # 14: ……我也不走。
L['14'] = SSTAY0 + 0.75
THROW0 = end('14') + 0.85                     # 15: they throw
REL = THROW0 + 0.12
FLY0 = THROW0 + 2.7                           #     hers, over the whole city
EDGE0 = FLY0 + 3.3                            # 16: ……我的飞机，走了。
L['16'] = EDGE0 + 0.95
LAUGH0 = end('16') + 0.45                     #     she laughs
VAN0 = LAUGH0 + 2.3                           #     the street
T_END = VAN0 + 3.3
SHOTS = [('sweep', SWEEP0), ('bag', BAG0), ('page', PAGE0), ('fing', FING0), ('read', READ0), ('door', DOOR0), ('pock', POCK0), ('afr', AFR0), ('safr', SAFR0), ('lisn', LISN0), ('give', GIVE0), ('sgiv', SGIV0), ('hold', HOLD0), ('city', CITY0),
         ('fold', FOLD0), ('eng', ENG0), ('lstay', LSTAY0), ('sstay', SSTAY0), ('throw', THROW0), ('fly', FLY0), ('edge', EDGE0), ('laugh', LAUGH0), ('van', VAN0)]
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
