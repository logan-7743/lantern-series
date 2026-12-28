"""Measure every take, merge with the synthesis records, write measurements.json, settings.json and a markdown table to stdout."""
import json, os, subprocess, sys, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from measure import measure
LAB = os.path.dirname(os.path.abspath(__file__)) + '/../'; A = LAB + 'audio/'
R = json.load(open(LAB + 'results.json')); E = json.load(open(LAB + 'el_results.json'))
VERS = ['A', 'B', 'C', 'C2', 'D', 'D2']; M = {}; S = {}
for n in range(1, 9):
    for v in VERS:
        k = f'{n}_{v}'; f = A + k + '.mp3'
        if not os.path.exists(f): continue
        m = measure(f); r = R.get(k, {}); e = E.get(k, {})
        m.update(stt=r.get('stt'), words=r.get('nWords') if v[0] != 'D' else None, visemes=r.get('nVis') if v[0] != 'D' else None,
                 el_chars_timed=len([c for c in e['alignment']['characters']]) if e.get('alignment') else None)
        M[k] = m
        S[k] = ({'engine': 'Azure Speech', 'voice': r.get('voice'), 'ssml': r.get('ssml')} if v[0] != 'D' else
                {'engine': 'ElevenLabs', 'endpoint': e.get('endpoint'), 'voice': e.get('voice'), 'request': e.get('request'), 'credits': e.get('credits_header')})
        S[k].update(line=n, version=v, text=r.get('text') or R[f'{n}_A']['text'], mood=R[f'{n}_A']['mood'])
json.dump(M, open(LAB + 'measurements.json', 'w'), ensure_ascii=False, indent=1)
json.dump(S, open(LAB + 'settings.json', 'w'), ensure_ascii=False, indent=1)
print('| take | speech s | median Hz | range st | level dB | heard as |'); print('|---|---|---|---|---|---|')
for k, m in M.items(): print(f"| {k} | {m['speech']} | {m.get('f0_med','-')} | {m.get('range_st','-')} | {m['rms_db']} | {m['stt']} |")
print('\n| version | mean range st | spread of median pitch across lines (st, max-min) | sd st | spread of level across lines (dB) | total speech s |'); print('|---|---|---|---|---|---|')
for v in VERS:
    ms = [M[f'{n}_{v}'] for n in range(1, 9) if f'{n}_{v}' in M]
    if not ms: continue
    med = [12 * math.log2(m['f0_med']) for m in ms if 'f0_med' in m]; rng = [m['range_st'] for m in ms if 'range_st' in m]; lv = [m['rms_db'] for m in ms]
    print(f"| {v} | {np.mean(rng):.1f} | {max(med)-min(med):.1f} | {np.std(med):.1f} | {max(lv)-min(lv):.1f} | {sum(m['speech'] for m in ms):.1f} |")
