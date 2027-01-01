# Ep09 scene 2 (四声, script rows 1-15) shared timeline, seconds.
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep09/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import json
E = _R + '/ep09/'
E1 = _R + '/ep01/'
S3 = E + 'scene2/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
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
BEAT = 60 / 140                                # ep09/ref/scripts/combo.py
def sn(x): return round(x * FPS) / FPS          # on the frame grid: a contact drawing and its sound start on the same frame
L = {}
MILL0 = 0.0                                   # 1: 3 a.m.  She pushes the mill, he sleeps standing up
DATE = 0.25
HANG0 = 2.95                                  # 2: 四个声调，四个拳。
L['02'] = HANG0 + 0.45
CARD2 = HANG0 + 0.40
GA0 = max(end('02') + 0.35, CARD2 + 2.6)      # 3: 一声，平的。 -> a left jab
L['03'] = GA0 + 0.30
JAB = sn(end('03') + 0.32)
GB0 = JAB + 1.10                              # 4: 二声，往上。 -> a right uppercut
L['04'] = GB0 + 0.18
UPP = sn(end('04') + 0.32)
GC0 = UPP + 1.10                              # 5: 三声，下去，再上来。 -> no punch, a dip
L['05'] = GC0 + 0.18
DIP = sn(end('05') + 0.30)
DUP = sn(DIP + 1.35 * BEAT)                       #    and up again
L['06'] = DUP + 0.85                          # 6: 四声，往下。 -> an overhand right; the sack splits
OVR = sn(end('06') + 0.36)
RIB0 = OVR + 2.25                             # 7: 右边，我不打。你说话。
L['07'] = RIB0 + 0.45
GLOV0 = end('07') + 0.25                      # 8: 早饭，想吃什么？ (gloves up)
L['08'] = GLOV0 + 0.25
TRY0 = end('08') + 0.15                       # 9: 我想……睡觉！
L['09'] = TRY0 + 0.85
BOP0 = sn(end('09') + 0.12)                       #    the jab, on his forehead
CARD9 = BOP0 + 0.40
WATER0 = CARD9 + 2.95                         # 10: 水！给我一个被子！
L['10'] = WATER0 + 0.40
SLAP0 = sn(end('10') + 0.12)                      #    left cheek, left cheek: her right hand, twice
SLAP1 = sn(SLAP0 + BEAT)
QUILT0 = SLAP1 + 0.85
CARD10 = QUILT0 + 0.45
MAMA0 = CARD10 + 2.85                         # 11: 他很直接。
L['11'] = MAMA0 + 0.50
CARD11 = L['11'] + wt('11', '直接') - 0.1
WAR0 = CARD11 + 2.6                           # 12: 我准备好了！我要跟你上床！
L['12'] = WAR0 + 0.55
WARB0 = L['12'] + wt('12', '我', 1) - 0.06    #    closer, on the word that goes wrong
WIN0 = end('12') + 0.45                       # 13: 上场！是上场！！
L['13'] = WIN0 + 0.12
CARD13 = WIN0 + 0.35
C1 = sn(CARD13 + 2.85 + 0.12)                     # 14: one, three, four
C3 = C1 + BEAT
C4 = C1 + 2 * BEAT                            #    (the sound keeps the exact beat; the pictures are snapped to the nearest frame below, at most 20 ms away)
CJ0, CD0, CO0 = C1 - 0.12, C3 - 0.10, C4
DOWN0 = C4 + 0.34
TWO0 = DOWN0 + 2.9                            # 15: 这个，留下。
L['15'] = TWO0 + 0.55
BROW = sn(end('15') + 0.55)                       #    an eyebrow, one millimetre
T_END = round((BROW + 1.35) * 24) / 24
SHOTS = [('mill', MILL0), ('hang', HANG0), ('g1', GA0), ('jab', JAB), ('g2', GB0), ('upp', UPP), ('g3', GC0), ('dip', DIP), ('g4', DUP), ('ovr', OVR), ('rib', RIB0), ('glov', GLOV0), ('try', TRY0), ('bop', BOP0),
         ('water', WATER0), ('slap', SLAP0), ('quilt', QUILT0), ('mama', MAMA0), ('war', WAR0), ('war2', WARB0), ('win', WIN0), ('cj', CJ0), ('cd', CD0), ('co', CO0), ('down', DOWN0), ('two', TWO0)]
SHOTS = [(n, sn(t)) for n, t in SHOTS]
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
