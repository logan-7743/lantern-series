#!/usr/bin/env python3
"""Bilibili cut of episode 2.  Runs each scene's OWN timeline / audio / render / caption code with the changes in soft_config.py, so where time is cut
the music, effects and mouth shapes are rebuilt for the new length.  Reads ep02/sceneN, writes only inside ep02/bili.

    build.py times N                 the new timeline
    build.py audio N                 audio/sceneN.wav (+ stems)
    build.py subs N                  subs/sceneN.subs.json
    build.py render N OUT [--preview t1,t2]
    build.py captions N CLEAN WAV OUT
build_scene.sh N runs them under the shared render lock; join.sh joins the three scenes."""
import sys, os, re, json, subprocess, types
import numpy as np
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import soft_config as CFG
B = os.path.dirname(HERE) + '/'; E = os.path.dirname(B[:-1]) + '/'
TMP = os.environ.get('BILI_TMP', os.path.join(os.environ.get('TMPDIR', '/tmp'), 'bili-ep02', '')); os.makedirs(TMP, exist_ok=True)
SR = 48000

def rd(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
def wr(p, x): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_f32le', p], input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)
def swap(src, pairs, what):
    for old, new in pairs:
        if src.count(old) != 1: sys.exit(f'ERROR {what}: expected exactly one {old!r}, found {src.count(old)} (changed upstream: update soft_config.py)')
        src = src.replace(old, new)
    return src
def fades(x, ms=5):
    k = min(int(ms / 1000 * SR), len(x) // 2); x = x.copy(); w = np.sin(np.linspace(0, np.pi / 2, k)) ** 2; x[:k] *= w; x[-k:] *= w[::-1]; return x
def bleep(d):
    t = np.arange(int(d * SR)) / SR; return fades((np.sin(2 * np.pi * 1000 * t) + 0.12 * np.sin(2 * np.pi * 2000 * t)).astype(np.float32), 6)

def edit_lines(n, J):
    for lid, (pieces, length) in CFG.CLIPS.get(n, {}).items():
        if (n, lid) in CFG.MOUTH_KEEPS: continue
        r = J[lid]; words, vis = [], [[0, 0]]
        for a, b, at in pieces:
            words += [[w[0] - a + at] + list(w[1:]) for w in r['words'] if a - 0.02 <= w[0] < b - 0.03]
            vis += [[t - a + at, x] for t, x in r['visemes'] if a <= t < b] + [[b - a + at, 0]]
        words[-1][1] = min(words[-1][1], length - words[-1][0])
        r.update(words=words, visemes=sorted(vis, key=lambda q: q[0]), dur=length)
    return J

def scripts(n):
    """load the scene's timeline with the cuts applied; every module of the scene that does 'from times import *' then gets it."""
    d = E + f'scene{n}/scripts/'; src = swap(open(d + 'times.py').read(), CFG.TIMES.get(n, []), f'scene{n}/scripts/times.py')
    src = swap(src, [("J = json.load(open(AU + 'lines2.json'))\n", "J = EDIT(json.load(open(AU + 'lines2.json')))\n")], 'times.py')
    m = types.ModuleType('times'); m.EDIT = lambda J: edit_lines(n, J); m.__file__ = d + 'times.py'; exec(compile(src, d + 'times.py', 'exec'), m.__dict__); del m.EDIT
    sys.modules['times'] = m; sys.path.insert(0, d); return m, d

def audio(n):
    m, d = scripts(n); own = {}
    for lid, (pieces, length) in CFG.CLIPS.get(n, {}).items():
        x = rd(m.AU + lid + '.wav'); y = np.zeros(int(length * SR), np.float32)
        for a, b, at in pieces: s = fades(x[int(a * SR):int(b * SR)]); k = int(at * SR); s = s[:len(y) - k]; y[k:k + len(s)] += s
        own[lid] = B + f'audio/{n}_{lid}.wav'; wr(own[lid], y)
    src = open(d + 'audio.py').read(); src = swap(src, [("AU + lid + '.wav'", 'CLIP(lid)')], 'audio.py'); src = swap(src, CFG.AUDIO.get(n, []), f'scene{n}/scripts/audio.py')
    ns = {'__name__': '__main__', '__file__': d + 'audio.py', 'CLIP': lambda lid: own.get(lid, m.AU + lid + '.wav')}
    def put():
        for lid, a, b in CFG.BLEEPS.get(n, []):
            v = rd(m.AU + lid + '.wav'); ns['vadd'](bleep(b - a) * float(np.sqrt((v[int(.15 * SR):int(1.0 * SR)] ** 2).mean())) * 1.1, m.L[lid] + a, 1.0)
    ns['BLEEP'] = put; sys.argv = ['audio.py', B + f'audio/scene{n}.wav']; exec(compile(src, d + 'audio.py', 'exec'), ns)

def subs(n):
    m, d = scripts(n); full = json.load(open(m.AU + 'lines2.json'))
    for lid, r in full.items(): m.L.setdefault(lid, 1e5) if n != 3 else None          # lines that were cut: parked far away, then dropped below
    if n == 3: m.J['22']['words'].insert(-4, [3.2, .1, 'while'])       # subs.py asks for this word; the caption it times is replaced below
    out = TMP + f'subs{n}.json'; sys.argv = ['subs.py', out]
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(d + 'subs.py').read(), d + 'subs.py', 'exec'), {'__name__': '__main__', '__file__': d + 'subs.py'})
    j = json.load(open(out)); sw = CFG.CAPTIONS.get(n, {}); hit = set(); cues = []; tg = set(j['targets']) - CFG.UNTARGET
    for c in j['cues']:
        s = sw.get(c['zh'], {})
        if c['zh'] in sw: hit.add(c['zh'])
        if s is None: continue
        for f in ('zh', 'py', 'en'): c[f] = s.get(f, c[f])
        if 'at' in s: lid, a, b = s['at']; c['start'], c['end'] = round(m.L[lid] + a, 3), round(m.L[lid] + b, 3)
        if 'drop_tokens' in s: c['tokens'] = c['tokens'][s['drop_tokens']:]
        if 'tokens' in s: c['tokens'] = [dict(zip('tpe', p.split('|')), **({'target': True} if p.split('|')[0] in tg else {})) for p in s['tokens'].split(' ; ')]
        cues.append(c)
    if set(sw) - hit: sys.exit(f'ERROR caption lines not found: {set(sw) - hit}')
    for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], round(b['start'] - 0.02, 3))
    for i, c in enumerate(cues): c['i'] = i; assert 0 <= c['start'] < c['end'] <= m.T_END + .5, c
    j['cues'] = cues; j['targets'] = sorted(tg); j['id'] += '-bili'; json.dump(j, open(B + f'subs/scene{n}.subs.json', 'w'), ensure_ascii=False, indent=1)
    for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['zh']} | {''.join(t['t'] for t in c['tokens'])}")

def render(n, argv):
    m, d = scripts(n); src = swap(open(d + 'render.py').read(), CFG.RENDER.get(n, []), f'scene{n}/scripts/render.py')
    sys.argv = ['render.py'] + argv; exec(compile(src, d + 'render.py', 'exec'), {'__name__': '__main__', '__file__': d + 'render.py', 'SIGN': CFG.sign, 'PAY': CFG.pay})

def captions(n, argv):
    path = E + f'scene{n}/scripts/captions.py'; tmp = TMP + f'caps{n}/'; os.makedirs(tmp, exist_ok=True)
    src, k = re.subn(r'(?m)^TMP = .*$', f'TMP = {tmp!r}', open(path).read()); assert k == 1
    sys.argv = ['captions.py', B + f'subs/scene{n}.subs.json'] + argv; exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})

def times_(n):
    m, _ = scripts(n); print('scene', n, 'length', round(m.T_END, 3))
    for k in m.L: print(k, round(m.L[k], 2), round(m.end(k), 2))
    for a, t in m.SHOTS: print(f'{a:8s} {t:6.2f} {m.shot_end(a) - t:5.2f}')

if __name__ == '__main__':
    c, n, a = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
    if c in ('render', 'captions'): globals()[c](n, a)
    else: {'times': times_, 'audio': audio, 'subs': subs}[c](n)
