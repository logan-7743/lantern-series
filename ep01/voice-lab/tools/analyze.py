"""Measure every lab take and print per-line tables. usage: analyze.py [lineFilter]  -> also writes ../analysis.json"""
import json, sys, os, re, difflib
sys.path.insert(0, os.path.dirname(__file__))
from measure import measure, f0_window
import numpy as np
from pypinyin import lazy_pinyin
LAB = os.path.dirname(os.path.abspath(__file__)) + '/../'
R = json.load(open(LAB + 'results.json')); flt = sys.argv[1] if len(sys.argv) > 1 else ''
norm = lambda s: re.sub(r'[^\w]', '', (s or '').lower()).replace('_', '')
def sim(a, b):
    a, b = norm(a), norm(b)
    if not b: return 0, 0
    c = difflib.SequenceMatcher(None, a, b).ratio()
    p = difflib.SequenceMatcher(None, lazy_pinyin(a), lazy_pinyin(b)).ratio()   # toneless pinyin: forgives homophone character choices
    return round(c, 2), round(p, 2)
def tail(k, v, lo_hi):
    # pitch movement inside the LAST word (from word-boundary timing): + = rising (question-like), - = falling (statement/exclamation)
    if not v.get('words'): return ''
    t0, d, w = v['words'][-1]; f = f0_window(LAB + 'audio/' + k + '.mp3', t0, t0 + d + 0.08)
    f = [x for x in f if lo_hi[0] <= x <= lo_hi[1]]
    if len(f) < 8: return ''
    n = max(3, len(f) // 4); return round(float(12 * np.log2(np.median(f[-n:]) / np.median(f[:n]))), 1)
out = {}; groups = {}
for k, v in R.items():
    if k.startswith('probe_') or 'line' not in v or (flt and flt not in k): continue
    groups.setdefault((v['line'], v['who']), []).append(k)
for (line, who), ks in groups.items():
    print(f"\n### {line} {who} — expect: {R[ks[0]]['expect']}")
    print('| take | dur | talk | pauses | f0 | range st | sd st | final st | lastword st | loud dB | words/vis | STT char/pinyin | STT heard |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for k in sorted(ks, key=lambda x: x.split('__')[1]):
        v = R[k]; t = k.split('__')[1]
        if v.get('error'): print(f"| {t} | ERROR: {v['error'][:90]} |"); out[k] = dict(error=v['error']); continue
        m = measure(LAB + 'audio/' + k + '.mp3', 100 if who == 'siyu' else 60, 500 if who == 'siyu' else 350)
        c, p = sim(v['expect'], v.get('stt')); m['tail_st'] = tail(k, v, (100, 500) if who == 'siyu' else (60, 350)); m.update(stt_char=c, stt_pinyin=p, nWords=v['nWords'], nVis=v['nVis'], stt=v.get('stt'), line=line, who=who); out[k] = m
        m['dur'] = v['dur']; print(f"| {t} | {m['dur']} | {m['talk']} | {' '.join(str(x) for x in m['pauses'])} | {m.get('f0_med','')} | {m.get('range_st','')} | {m.get('sd_st','')} | {m.get('final_st','')} | {m['tail_st']} | {m['loud_range_db']} | {v['nWords']}/{v['nVis']} | {c}/{p} | {v.get('stt','')} |")
if not flt: json.dump(out, open(LAB + 'analysis.json', 'w'), ensure_ascii=False, indent=1)
