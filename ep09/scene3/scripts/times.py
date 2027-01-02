# Ep09 scene 3 (替身: script rows 1-15) shared timeline, seconds.
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep09/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import json
E = _R + '/ep09/'
E1 = _R + '/ep01/'
S3 = E + 'scene3/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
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
def at(lid, word, nth=0, d=-0.08): return L[lid] + wt(lid, word, nth) + d
WALL = 0.0                                      # 1: twelve pairs of gloves, nobody under them
L['01'] = 0.45
SIQ = at('01', '没有', 0, -0.06)
TL2 = end('01') + 0.35                          # 2: she stops sweeping
L['02'] = TL2 + 0.40
COLDS = at('02', '星期三', 0, -0.06)             #    twelve messages
COLD_T = [COLDS + 0.22 + 0.105 * i for i in range(12)]
CARD2 = at('02', '感冒', 0, -0.05)
NOTE = max(end('02') + 1.1, CARD2 + 2.65)       # 3: the note in the tofu box
COIN = NOTE + 0.55
LY4 = NOTE + 3.6                                # 4
L['04'] = LY4 + 0.35
CARD4 = at('04', '左撇子', 0, -0.05)
TL5 = CARD4 + 2.6                               # 5: nobody answers for a moment
L['05'] = TL5 + 0.50
LY6 = end('05') + 0.35                          # 6
L['06'] = LY6 + 0.75
TL7 = end('06') + 0.40                          # 7
L['07'] = TL7 + 0.55
CARD7 = at('07', '对手', 0, -0.05)
PO7 = end('07') + 0.45                          #    the poster, full
LG8 = max(PO7 + 1.9, CARD7 + 2.6)               # 8
L['08'] = LG8 + 0.30
POV9 = at('08', 'She', 0, -0.10)                #    his view of the poster
HUD9 = POV9 + 0.30
L['09'] = end('08') + 0.40                      # 9
LG9 = max(at('09', 'She', 0, -0.10), HUD9 + 2.6)
TL10 = max(end('09'), LG9 + 1.2) + 0.85         # 10
L['10'] = TL10 + 0.40
LG10 = at('10', '所以', 0, -0.10)
SI11 = end('10') + 0.95                         # 11
L['11'] = SI11 + 0.35
TL12 = end('11') + 0.40                         # 12
L['12'] = TL12 + 0.30
BELT = at('12', '赢', 0, -0.10)
CARD12 = BELT + 0.20
BA13 = max(end('12') + 0.45, CARD12 + 2.6)      # 13
L['13'] = BA13 + 0.55
BR13 = L['13'] + wi('13', 3) - 0.12             #    你，是她。
BB13 = L['13'] + wi('13', 6) - 0.14             #    你是替身。
CARD13 = at('13', '替身', 0, -0.05)
LG14 = CARD13 + 2.6                             # 14
L['14'] = LG14 + 0.55
BH15 = end('14') + 0.55                         # 15
L['15'] = BH15 + 0.65
MATCH = end('15') + 0.15                        #    the same blond
NAIL = MATCH + 1.95                             #    the poster goes up on the wall and stays there
T_END = NAIL + 1.7                              # hard cut
SHOTS = [('wall', WALL), ('siq', SIQ), ('tl2', TL2), ('colds', COLDS), ('note', NOTE), ('ly4', LY4), ('tl5', TL5), ('ly6', LY6), ('tl7', TL7), ('po7', PO7), ('lg8', LG8), ('pov9', POV9), ('lg9', LG9), ('tl10', TL10), ('lg10', LG10),
         ('si11', SI11), ('tl12', TL12), ('belt', BELT), ('ba13', BA13), ('br13', BR13), ('bb13', BB13), ('lg14', LG14), ('bh15', BH15), ('nail', NAIL)]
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
    for k in L: print(k, round(L[k], 2), round(end(k), 2), [(round(L[k] + w[0], 2), w[2]) for w in J[k]['words']])
    for n, t in SHOTS: print(f'{n:8s} {t:6.2f} {shot_end(n) - t:5.2f}')
    print('T_END', round(T_END, 2), 'shots', len(SHOTS))
    assert all(a[1] < b[1] for a, b in zip(SHOTS, SHOTS[1:])), 'shots out of order'
