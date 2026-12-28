"""Voice-print scores for the v4 test, using the same model and helpers as ../../v3-sts/tools/spk.py.
1) spk.py itself is run for the three 18-line sets (see README). 2) This script adds: repeat takes of one request, and stitched lines.
usage: SB_CACHE=<dir> <venv with torch+speechbrain>/python spk_v4.py  -> ../identity_extra.json"""
import sys, os, json, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); LAB = os.path.normpath(HERE + '/..'); sys.path.insert(0, os.path.normpath(LAB + '/../v3-sts/tools'))
from spk import load, emb, NAMES
V3 = os.path.normpath(LAB + '/../v3-episode/takes') + '/'; V4 = LAB + '/takes/'
E = lambda f: emb(load(f + '.mp3')); pairs = lambda es: [round(float(a @ b), 3) for a, b in itertools.combinations(es, 2)]
out = {'repeat_takes': {}, 'stitching': {}}
for k, fs in {'v3 shout': [V3 + f'con_shout_base_{i}' for i in (1, 2, 3)], 'v4 shout': [V4 + 's3r12', V4 + 'con_shout_2', V4 + 'con_shout_3'],
              'v3 quiet': [V3 + f'con_quiet_base_{i}' for i in (1, 2, 3)], 'v4 quiet': [V4 + 's5r15', V4 + 'con_quiet_2'],
              'v4 右 line, 4 plain/ipa takes': [V4 + n for n in ('s3r08', 's3r08_b', 'ipa_s3r08', 'ipa_s3r08_b')]}.items():
    p = pairs([E(f) for f in fs]); out['repeat_takes'][k] = dict(pairs=p, mean=round(float(np.mean(p)), 3))
ALL = {n: E(V4 + n) for n in NAMES}
def cen(skip): c = np.mean([ALL[n] for n in NAMES if n != skip], 0); return c / np.linalg.norm(c)
for base, prev, variants in (('s3r08', 's3r04', ['s3r08', 's3r08_b', 'st_text_s3r08', 'st_ids_s3r08']), ('s3r12', 's3r04', ['s3r12', 'con_shout_2', 'con_shout_3', 'st_ids_s3r12']),
                             ('s5r15', 's5r13', ['s5r15', 'con_quiet_2', 'st_ids_s5r15']), ('s5r19', 's5r13', ['s5r19', 'st_ids_s5r19'])):
    for v in variants:
        if os.path.exists(V4 + v + '.mp3'): e = E(V4 + v); out['stitching'][v] = dict(line=base, to_previous_line=round(float(e @ ALL[prev]), 3), to_other_17=round(float(e @ cen(base)), 3))
json.dump(out, open(LAB + '/identity_extra.json', 'w'), ensure_ascii=False, indent=1); print(json.dumps(out, ensure_ascii=False, indent=1))
