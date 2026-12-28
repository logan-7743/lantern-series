"""Part C: median pitch of each consistency take (numpy tracker from ../tools/measure.py), spread per line and per setting."""
import sys, os, json, math, hashlib, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); LAB = os.path.normpath(HERE + '/..'); sys.path.insert(0, os.path.normpath(LAB + '/../tools'))
from measure import measure, load, pitch, SR
T = json.load(open(LAB + '/timestamps.json')); TK = LAB + '/takes/'
def seg_pitch(x, a, b):
    f0, rms = pitch(x[int(a * SR):int(b * SR)]); db = 20 * np.log10(rms + 1e-9); v = (f0 > 0) & (db > np.percentile(db, 95) - 28)
    if v.sum() < 8: return None, None
    st = 12 * np.log2(f0[v]); med = np.median(st); st = st[np.abs(st - med) < 12]
    return int(round(2 ** (np.median(st) / 12))), round(float(db[v].mean()), 1)
out = {}
for k in ('calm', 'shout', 'quiet'):
    for s in ('base', 'robust', 'seed'):
        for i in (1, 2, 3):
            n = f'con_{k}_{s}_{i}'; f = TK + n + '.mp3'
            if not os.path.exists(f): continue
            m = measure(f); out[n] = dict(line=k, setting=s, f0=m.get('f0_med'), dur=m['speech'], level=m['rms_db'], range_st=m.get('range_st'), md5=hashlib.md5(open(f, 'rb').read()).hexdigest()[:8])
ends = {'calm': '。', 'shout': '！', 'quiet': '。'}
for i in (1, 2, 3):
    n = f'con_joined_{i}'; f = TK + n + '.mp3'
    if not os.path.exists(f): continue
    al = T[n]; ch = al['characters']; st = al['character_start_times_seconds']; en = al['character_end_times_seconds']; txt = ''.join(ch); x = load(f)
    parts = txt.split('\n\n'); pos = 0
    for k, p in zip(('calm', 'shout', 'quiet'), parts):
        a = st[pos]; b = en[pos + len(p) - 1]; pos += len(p) + 2
        f0, lv = seg_pitch(x, a, b); out[f'{n}:{k}'] = dict(line=k, setting='joined', f0=f0, dur=round(b - a, 2), level=lv)
json.dump(out, open(LAB + '/consistency.json', 'w'), ensure_ascii=False, indent=1)
for n, m in out.items(): print(n, m)
print()
for s in ('base', 'robust', 'seed', 'joined'):
    row = []
    for k in ('calm', 'shout', 'quiet'):
        f = [m['f0'] for m in out.values() if m['line'] == k and m['setting'] == s and m['f0']]
        if f: row.append(f"{k}: {f} spread {12 * math.log2(max(f) / min(f)):.1f} st")
    print(s, '|', ' | '.join(row))
