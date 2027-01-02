# Ep09 scene 1 (豆腐: script rows 1-14) shared timeline, seconds.
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep09/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import json
E = _R + '/ep09/'
E1 = _R + '/ep01/'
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
OPEN0 = 0.0; L['01'] = 0.05                     # 1: his face, full brightness on frame 0, voice at once
MA0 = end('01') + 0.62; L['02'] = MA0 + 0.85    # 2: she looks first, then asks
WIDE0 = end('02') + 0.80                        # 3: his point of view: the sign, the HUD
HUD0 = WIDE0 + 0.45
TRIO0 = WIDE0 + 3.25; L['04'] = TRIO0 + 0.35    # 4
BELT0 = end('04') + 0.30; L['05'] = BELT0 + 0.45       # 5
CARD5 = BELT0 + 1.05
POLI0 = BELT0 + 3.75; L['06'] = POLI0 + 0.25    # 6
EYES0 = L['06'] + wt('06', '铁兰') - 0.05       #    her eyes: half shut, then open
STOP0 = end('06') + 0.72                        # 7: the cleaver stops, and with it every sound
EAR0 = STOP0 + 2.55; L['08'] = EAR0 + 0.15      # 8
CARD8 = L['08'] + wt('08', '是') - 0.08
HORR0 = max(CARD8 + 2.62, end('08') + 0.10)     #    he looks at his hands
PALM0 = HORR0 + 1.45; L['09'] = PALM0 + 0.12    # 9
BOWL0 = end('09') + 0.25; L['10'] = BOWL0 + 0.80       # 10
CARD10 = L['10'] + wt('10', '亏') - 0.05
SACK0 = CARD10 + 2.62; L['11'] = SACK0 + 0.40   # 11
WRAP0 = SACK0 + 2.70; L['12'] = WRAP0 + 0.55    # 12
FIST0 = end('12') + 0.35; L['13'] = FIST0 + 0.25       # 13
CARD13 = L['13'] + wt('13', '声调') - 0.05
MUTT0 = CARD13 + 2.62; L['14'] = MUTT0 + 0.60   # 14
TAST0 = end('14') + 0.55
TITLE0 = TAST0 + 1.45
T_END = TITLE0 + 2.90
SHOTS = [('open', OPEN0), ('ma', MA0), ('wide', WIDE0), ('trio', TRIO0), ('belt', BELT0), ('poli', POLI0), ('stop', STOP0), ('ear', EAR0), ('horr', HORR0), ('palm', PALM0), ('bowl', BOWL0), ('sack', SACK0), ('wrap', WRAP0), ('fist', FIST0), ('mutt', MUTT0), ('tast', TAST0), ('title', TITLE0)]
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
