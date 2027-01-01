# Ep08 scene 5 (上来, script rows 1-14) shared timeline, seconds.   (pipeline copied from ep06/scene7/scripts/times.py)
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import json
E = _R + '/ep08/'
E1 = _R + '/ep01/'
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
# ------------------------------------------------------------------ one block per script row (rows 1, 4, 7, 9, 14 have no voice)
def at(lid, i, d=-0.08): return L[lid] + wi(lid, i) + d          # i = index of the word boundary (see the printout of times.py)
POSTER0 = 0.0                                   # 1: tape; the notice on the street door
QUEUE0 = 3.0                                    # 2: the roof, the queue, the sheet that is now a screen
FAM0 = QUEUE0 + 2.2
L['02'] = FAM0 + 0.25
STAIRS0 = at('02', 2, -0.12)                    #    灯先说，你再打: down nine floors
CARD2 = at('02', 3, 0.0)
RIDER0 = end('02') + 1.15                       # 3: 我只有两分钟
L['03'] = RIDER0 + 0.25
SHEET3 = end('03') + 0.15                       #    预测：右拳，然后看手机
PUNCH0 = SHEET3 + 1.75                          # 4: nobody there
RPH0 = PUNCH0 + 1.15                            #    he looks at his phone
OH0 = RPH0 + 1.35                               #    哦——！！
DAMA0 = OH0 + 1.45                              # 5: 我早就想打他了
L['05'] = DAMA0 + 0.30
SHEET5 = end('05') + 0.20
FACE0 = SHEET5 + 1.35                           # 6: 低头！
L['06'] = FACE0 + 0.42
CARD6 = L['06'] + 0.25
DUCK0 = end('06') - 0.10
SPARK6 = DUCK0 + 0.55
SHEET7 = DUCK0 + 2.30                           # 7: ？？？
SLAP0 = SHEET7 + 0.85
DTWO0 = SLAP0 + 1.05                            # 8: 两下
L['08'] = DTWO0 + 0.30
CHEEK0 = at('08', 1, -0.14)                     #    年轻人只会算一下: Logan, counting
COMM0 = end('08') + 0.45                        # 9: comments, 410万
CT = tuple(COMM0 + x for x in (0.20, 1.00, 1.70, 2.40))
LEID0 = COMM0 + 3.90                            # 10: nine floors, no lift
L['10'] = LEID0 + 0.70
FISTS0 = at('10', 3, -0.22)
SHEET10 = end('10') + 0.20
BACK0 = SHEET10 + 1.35
CRACK = BACK0 + 0.10
CARD10 = CRACK + 0.45
FLOOR0 = BACK0 + 3.10                           # 11: flat on his face
L['11'] = FLOOR0 + 0.45
ENVUP0 = at('11', 4, -0.16)                     #     我付钱
COUNT = at('11', 7, 0.05)                       #     今天: the corner spins 0 -> 100
HUND0 = COUNT + 2.05                            # 12: 一百天！！
L['12'] = HUND0 + 0.18
ENV0 = end('12') + 0.45                         #     sees the rib, hugs the envelope
SIGN0 = ENV0 + 2.35                             # 13: 公司地址……天台
L['13'] = SIGN0 + 0.40
CARD13 = at('13', 1, 0.0)
PAPER0 = at('13', 2, -0.14)
QUIET0 = PAPER0 + 2.75                          # 14: the queue goes quiet
HAND0 = QUIET0 + 2.20
PLACE = HAND0 + 0.12
STONE0 = HAND0 + 1.90
RED0 = STONE0 + 2.40
RED_STEPS = (0.0, 0.50, 1.05)                   #     its three lines, Chinese and English together
T_END = RED0 + 3.60                             # hard cut on the red sheet

SHOTS = [('poster', POSTER0), ('queue', QUEUE0), ('fam', FAM0), ('stairs', STAIRS0), ('rider', RIDER0), ('sh3', SHEET3), ('punch', PUNCH0), ('rph', RPH0), ('oh', OH0), ('dama', DAMA0), ('sh5', SHEET5), ('face', FACE0), ('duck', DUCK0), ('sh7', SHEET7), ('slap', SLAP0),
         ('dtwo', DTWO0), ('cheek', CHEEK0), ('comm', COMM0), ('leid', LEID0), ('fists', FISTS0), ('sh10', SHEET10), ('back', BACK0), ('floor', FLOOR0), ('envup', ENVUP0), ('hund', HUND0), ('env', ENV0), ('sign', SIGN0), ('paper', PAPER0),
         ('quiet', QUIET0), ('hand', HAND0), ('stone', STONE0), ('red', RED0)]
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
