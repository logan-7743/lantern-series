# One captioned still per row that changes in the milder Bilibili version (BILI on): 4a (caption, white tissue) and the other close views of the tissue.   usage: bili_stills.py
import sys, os, json, subprocess, glob
S = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene8/'; T = '/private/tmp/claude-501/s/727487045136/scratchpad/e7s8/'; O = S + 'qc/bili/'; os.makedirs(O, exist_ok=True)
subprocess.run([sys.executable, S + 'scripts/subs.py', T + 'bili.subs.json', '--bili'], check=True, stdout=subprocess.DEVNULL)
ts = [('r04a', 20.6), ('r05', 27.0), ('r09', 54.4), ('r10', 56.9), ('r14', 79.7)]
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
