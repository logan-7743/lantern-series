import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from measure import measure, f0_window
import numpy as np
R = json.load(open(os.path.dirname(__file__) + '/../results.json')); A = os.path.dirname(__file__) + '/../audio/'
def tail_f0(name, word='头子', nth=0):
    ws = [w for w in R[name]['words'] if w[2] == word]
    if len(ws) <= nth: return None
    t0, d, _ = ws[nth]; f = f0_window(A + name + '.mp3', t0, t0 + d)
    if len(f) < 6: return None
    h = len(f) // 2; a, b = np.median(f[:h]), np.median(f[h:])
    return round(12 * np.log2(b / a), 1)   # 2nd half vs 1st half of the word, semitones
fams = sorted({k.split('_')[1] for k in R if k.startswith('probe_')}, key=lambda f: list(R).index(f'probe_{f}_0plain'))
for f in fams:
    g = lambda s: R.get(f'probe_{f}_{s}', {}); m = {}
    for s in ['0plain', '1rate-30', '2pitch+25', '3break1500', '4phon_zi1', '5contour']:
        if 'dur' in g(s): m[s] = measure(A + f'probe_{f}_{s}.mp3')
    if '0plain' not in m: print(f, 'ERR', g('0plain').get('error')); continue
    p = m['0plain']; r = lambda s, k: m[s][k] if s in m else None
    print(f"{f:9s} words={g('0plain')['nWords']} vis={g('0plain')['nVis']} | rate-30: talk {p['talk']}->{r('1rate-30','talk')} | pitch+25: f0 {p['f0_med']}->{r('2pitch+25','f0_med')} | break1500: pauses {r('3break1500','pauses')} | contour final_st {p['final_st']}->{r('5contour','final_st')} | zi-vs-tou st plain {tail_f0(f'probe_{f}_0plain')} / forced zi1 {tail_f0(f'probe_{f}_4phon_zi1') if '4phon_zi1' in m else None} | stt plain: {g('0plain').get('stt')} | phon: {g('4phon_zi1').get('stt') or g('4phon_zi1').get('error')}")
