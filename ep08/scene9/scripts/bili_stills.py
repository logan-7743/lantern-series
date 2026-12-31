# One captioned still per row that changes in the milder Bilibili version (BILI on): row 1 (card and phone) and row 3 (banner instead of candles).   usage: bili_stills.py
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import sys, os, json, subprocess, glob
S = _R + '/ep08/scene9/'; T = _TMP + '/e8s9/'; O = S + 'qc/bili/'; os.makedirs(O, exist_ok=True)
subprocess.run([sys.executable, S + 'scripts/subs.py', T + 'bili.subs.json', '--bili'], check=True, stdout=subprocess.DEVNULL)
ts = [('r01', 4.0), ('r03', 14.0)]
for f in glob.glob(T + 'bili_*'): os.remove(f)
subprocess.run([sys.executable, S + 'scripts/render.py', T + 'bili', '--bili', '--preview', ','.join(str(t) for _, t in ts)], check=True)
src = open(S + 'scripts/captions.py').read(); head, body = src.split('subs = json.load(open(subs_p))')
sys.argv = ['x', 'a', 'b', 'c', 'd']; exec(head)
draw = body.split('for c in subs[\'cues\']:\n')[1].split('    p = f"{TMP}')[0]; import textwrap; draw = compile(textwrap.dedent(draw), 'captions.py', 'exec')
cues = json.load(open(T + 'bili.subs.json'))['cues']
for (n, t), f in zip(ts, sorted(glob.glob(T + 'bili_*.jpg'))):
    b = Image.open(f).convert('RGBA')
    for c in cues:
        if c['start'] <= t <= c['end']: exec(draw); b.alpha_composite(im)
    b.convert('RGB').save(f'{O}{n}_{t:05.2f}.jpg', quality=90); os.remove(f)
