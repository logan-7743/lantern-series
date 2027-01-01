# Ep08 scene 1 (火了: script rows 1-13) shared timeline, seconds.
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import json
E = _R + '/ep08/'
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
OPEN0 = 0.0; L['01'] = 0.05                     # 1: her face, full brightness on frame 0, voice at once
BOLT0 = end('01') + 0.36; L['02'] = BOLT0 + 0.14       # 2
SLAPS = [L['02'] + 0.515, end('02') + 0.03, end('02') + 0.22]      #    never on a word: between the two words, then twice after them
SEE0 = SLAPS[2] + 0.24                         #    he sees the bucket (his own eyes: soft edges)
BUCK0 = SEE0 + 0.50                             # 3: over his own head
DRIP0 = BUCK0 + 0.92                            #    and the old man behind him got it too
RAIN0 = DRIP0 + 1.75; L['04'] = RAIN0 + 0.75    # 4
PHONE0 = end('04') + 0.80; L['05'] = PHONE0 + 0.40     # 5
CARD5 = L['05'] + wt('05', '手机') - 0.10
CLIP1 = CARD5 + 2.60; L['06'] = CLIP1 + 0.25    # 6: ghost first, the real kick 0.3 s later, three times
GAP = 0.30
KICK1 = CLIP1 + 0.75; CLIP2 = CLIP1 + 1.30; KICK2 = CLIP2 + 0.68; CLIP3 = CLIP2 + 1.24; KICK3 = CLIP3 + 0.68
COMM0 = CLIP3 + 1.40                            # 7: comments
COMM = [COMM0 + 0.06 + 0.32 * i for i in range(4)]
WHO0 = COMM[3] + 2.45; L['08'] = WHO0 + 0.45    # 8
GLAS0 = end('08') + 0.40; L['09'] = GLAS0 + 0.95       # 9: she does not answer
RICE0 = L['09'] + wt('09', '放') - 0.08
WIDE0 = end('09') + 0.75; L['10'] = WIDE0 + 0.55       # 10
TABL0 = end('10') + 1.15; L['11'] = TABL0 + 0.55       # 11
DOOR0 = end('11') + 0.12
POST0 = DOOR0 + 2.10; L['12'] = POST0 + 0.22    # 12
WALK0 = end('12') + 0.45                        # 13: the phone comes across the door by itself
BUZZ = [WALK0 + 0.10, WALK0 + 0.80, WALK0 + 1.50]
SMILE0 = WALK0 + 3.85
TITLE0 = SMILE0 + 1.35
T_END = TITLE0 + 2.60
SHOTS = [('open', OPEN0), ('bolt', BOLT0), ('see', SEE0), ('buck', BUCK0), ('drip', DRIP0), ('rain', RAIN0), ('phone', PHONE0), ('clip1', CLIP1), ('clip2', CLIP2), ('clip3', CLIP3), ('comm', COMM0), ('who', WHO0), ('glas', GLAS0), ('rice', RICE0),
         ('wide', WIDE0), ('tabl', TABL0), ('door', DOOR0), ('post', POST0), ('walk', WALK0), ('smile', SMILE0), ('title', TITLE0)]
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
