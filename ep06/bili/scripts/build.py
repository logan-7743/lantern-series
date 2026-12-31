#!/usr/bin/env python3
"""Bilibili soft cut of one episode.  Each changed scene is rebuilt by its OWN scripts in a throw-away mirror folder: patched copies of the scripts,
links to the drawings and voice clips, and new files only for what soft_config.py changes.  Nothing inside epNN/sceneN is ever written.

    build.py mirror N            make the mirror (softened drawings, edited voice clips, patched scripts) and print the new shot times
    build.py sound N             the scene's audio.py + subs.py in the mirror  -> audio/sceneN.wav, subs/sceneN.subs.json
    build.py preview N t1,t2..   single frames of the soft cut into the mirror's pv/ folder (no lock needed)
    build.py render N            picture + captions + mux, under the shared render lock
    build.py join                all scenes -> epNN-bili.mp4, epNN-bili.clean.mp4, .srt and .subs.json, under the lock
New voice lines (VOICE) are made once by the scene's own tts.mjs and kept in bili/audio/, so a rebuild costs nothing."""
import sys, os, re, json, shutil, subprocess, time, contextlib
import numpy as np
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import soft_config as CFG
B = os.path.dirname(HERE) + '/'; E = os.path.dirname(B[:-1]) + '/'; EP = os.path.basename(E[:-1]); R = os.path.dirname(E[:-1]) + '/'
TMP = os.environ.get('BILI_TMP', '/private/tmp/claude-501/s/727487045136/scratchpad/bili456/') + EP + '/'
LOCK = R + 'ep02/.render.lock'; PY = sys.executable; SR = 48000
os.environ['PATH'] = '/opt/homebrew/bin:' + os.path.expanduser('~/.nvm/versions/node/v24.12.0/bin:') + os.environ['PATH']; os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
def M(n): return f'{TMP}scene{n}/'
def run(*a, **k): subprocess.run(['nice', *map(str, a)], check=True, **k)
def rdwav(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
def wrwav(p, x):
    import wave
    if os.path.lexists(p): os.remove(p)
    with wave.open(p, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())
def fades(x, ms=5):
    k = min(int(ms / 1000 * SR), len(x) // 2); x = x.copy(); w = np.sin(np.linspace(0, np.pi / 2, k)) ** 2; x[:k] *= w; x[-k:] *= w[::-1]; return x
def bleep(d): t = np.arange(int(d * SR)) / SR; return fades((np.sin(2 * np.pi * 1000 * t) + 0.12 * np.sin(2 * np.pi * 2000 * t)).astype(np.float32), 6)

def noink(c): return {k: noink(v) if k == 'then' else v for k, v in c.items() if k != 'ink'}      # an open mouth has no closed mouth line
def drawings(n, c, d):
    """gen/: links, except softened drawings and the mouth patches that sit on them (cut again from the softened drawing)."""
    src = E + f'scene{n}/gen/'; soft, base, sub = c.get('soft', {}), c.get('patch_base', {}), c.get('replace', {})
    if not (soft or sub): os.symlink(src, d + 'gen'); return
    import soften; from PIL import Image
    rd = lambda p: np.array(Image.open(p).convert('RGB')).astype(np.float32) / 255
    os.makedirs(d + 'gen/layers')
    for rel in [f for f in os.listdir(src) if f != 'layers'] + ['layers/' + f for f in os.listdir(src + 'layers')]:
        p, q = src + rel, d + 'gen/' + rel; k = os.path.basename(rel)[:-4]
        if rel in sub:                                                       # another file, at this file's size
            a = Image.open(R + sub[rel]).convert('RGB'); s = Image.open(p).size; (a if a.size == s else a.resize(s, Image.LANCZOS)).save(q)
        elif rel in soft: Image.fromarray((soften.apply_cfg(rd(p), soft[rel]) * 255 + .5).astype(np.uint8)).save(q)
        elif rel.startswith('layers/') and rel.endswith('.png') and base.get(k) in soft:
            im = rd(src + base[k]); pa = np.array(Image.open(p)).astype(np.float32) / 255; x, y = map(int, open(p[:-4] + '.txt').read().split()); h, w = pa.shape[:2]; a = pa[..., 3:4]
            im[y:y + h, x:x + w] = im[y:y + h, x:x + w] * (1 - a) + pa[..., :3] * a; o = soften.apply_cfg(im, c.get('patch_soft', {}).get(k) or noink(soft[base[k]]))[y:y + h, x:x + w]
            Image.fromarray((np.concatenate([o, pa[..., 3:4]], 2) * 255 + .5).astype(np.uint8), 'RGBA').save(q)
        else: os.symlink(p, q)

def voices(n, c, d):
    """audio/: links to the scene's clips.  VOICE lines: the scene's tts.mjs once (kept in bili/audio), then the scene's prep_audio.py over all lines."""
    src = E + f'scene{n}/audio/'; os.makedirs(d + 'audio'); v = c.get('voice', {}); keep = B + 'audio/'
    for f in os.listdir(src):
        if f in ('lines.json', 'lines2.json'): shutil.copy(src + f, d + 'audio/' + f)
        elif re.fullmatch(r'[\w-]+\.(mp3|wav)', f) and not f.startswith(f'scene{n}') and f[:-4] not in v and not (v and f.endswith('.wav')): os.symlink(src + f, d + 'audio/' + f)
    for f in os.listdir(src):                                               # scene 2's frozen chase-music hand-off to scene 3 (read only)
        if '.chase_' in f: os.symlink(src + f, d + 'audio/' + f)
    if v:
        L = json.load(open(d + 'scripts/lines.src.json')); J = json.load(open(d + 'audio/lines.json')); hit = 0
        for l in L:
            if l[0] in v: l[2] = v[l[0]][0]; l[3:] = [{**(l[3] if len(l) > 3 else {}), **(v[l[0]][1] if len(v[l[0]]) > 1 else {})}]; hit += 1
        assert hit == len(v), 'voice id not found'; json.dump(L, open(d + 'scripts/lines.src.json', 'w'), ensure_ascii=False)
        for lid in v:
            mp3, js = keep + f'scene{n}_{lid}.mp3', keep + f'scene{n}_{lid}.json'
            if os.path.exists(js) and json.load(open(js))['want'] == [l for l in L if l[0] == lid][0]: J[lid] = json.load(open(js))['got']; json.dump(J, open(d + 'audio/lines.json', 'w'), ensure_ascii=False)
            else:
                if '--voices' not in sys.argv: sys.exit(f'{EP} scene {n} line {lid} has no kept take: rerun with --voices to call the voice service')
                run('node', d + 'scripts/tts.mjs', '--force', lid, cwd=d); J = json.load(open(d + 'audio/lines.json'))
                assert os.path.exists(d + f'audio/{lid}.mp3'), 'voice call failed'
                shutil.copy(d + f'audio/{lid}.mp3', mp3); json.dump({'want': [l for l in L if l[0] == lid][0], 'got': J[lid]}, open(js, 'w'), ensure_ascii=False)
            if not os.path.exists(d + f'audio/{lid}.mp3'): shutil.copy(mp3, d + f'audio/{lid}.mp3')
        run(PY, d + 'scripts/prep_audio.py', stdout=subprocess.DEVNULL)
        a, b = json.load(open(src + 'lines2.json')), json.load(open(d + 'audio/lines2.json'))
        bad = [k for k in b if k not in v and (k not in a or abs(a[k]['dur'] - b[k]['dur']) > .002)]
        if bad: print('  NOTE untouched lines prepared differently from the full cut, taken from the full cut instead:', bad)
        for k in a:
            if k in v: continue
            b[k] = a[k]; p = d + f'audio/{k}.wav'
            if os.path.lexists(p): os.remove(p)
            if os.path.exists(src + k + '.wav'): os.symlink(src + k + '.wav', p)
        json.dump(b, open(d + 'audio/lines2.json', 'w'), ensure_ascii=False)
    if c.get('clips'):
        J = json.load(open(d + 'audio/lines2.json'))
        for lid, ops in c['clips'].items():
            x = rdwav(d + f'audio/{lid}.wav'); sp = np.sqrt(np.mean(x[np.abs(x) > .02] ** 2))
            for op, a, b in ops:                                            # times inside the clip; the clip keeps its length, so nothing after it moves
                i, j = int(a * SR), int(b * SR); f = int(.005 * SR); g = np.ones(len(x), np.float32); g[i:j] = 0; g[max(0, i - f):i] = np.linspace(1, 0, i - max(0, i - f)); g[j:j + f] = np.linspace(0, 1, len(g[j:j + f])); x = x * g
                if op == 'bleep': y = bleep(b - a) * sp * 1.0; x[i:i + len(y)] += y
                else: J[lid]['visemes'] = [q for q in J[lid]['visemes'] if not a <= q[0] < b] + [[a, 0]]; J[lid]['visemes'].sort()
            wrwav(d + f'audio/{lid}.wav', x)
        json.dump(J, open(d + 'audio/lines2.json', 'w'), ensure_ascii=False)

def mirror(n):
    c = CFG.S[n]; d = M(n); s = E + f'scene{n}/'
    if os.path.isdir(d): assert d.startswith(TMP) and TMP.endswith(EP + '/'); shutil.rmtree(d)
    os.makedirs(d + 'scripts'); os.makedirs(d + 'pv'); os.makedirs(d + 'qc'); pt = {k: list(v) for k, v in c.get('patch', {}).items()}
    for f in sorted(os.listdir(s + 'scripts')):
        if not re.search(r'\.(py|mjs|json)$', f): continue
        t = open(s + 'scripts/' + f).read()
        for old, new in pt.pop(f, []):
            if t.count(old) != 1: sys.exit(f'ERROR scene{n}/scripts/{f}: expected exactly one {old!r}, found {t.count(old)}')
            t = t.replace(old, new)
        t = t.replace(s, d).replace(f"E + 'scene{n}/", f"'{d}")
        if f == 'captions.py': t, k = re.subn(r'(?m)^TMP = .*$', f'TMP = {d + "caps/"!r}', t); assert k == 1
        open(d + 'scripts/' + f, 'w').write(t)
    assert not pt, pt
    drawings(n, c, d); voices(n, c, d)
    run(PY, 'scripts/times.py', cwd=d)

def sound(n):
    d = M(n); run(PY, 'scripts/audio.py', f'audio/scene{n}.wav', cwd=d); run(PY, 'scripts/subs.py', f'scene{n}.subs.json', cwd=d)
    j = json.load(open(d + f'scene{n}.subs.json')); j['id'] += '-bili'; json.dump(j, open(d + f'scene{n}.subs.json', 'w'), ensure_ascii=False, indent=1)
    shutil.copy(d + f'scene{n}.subs.json', B + 'subs/'); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', d + f'audio/scene{n}.wav', '-c:a', 'flac', B + f'audio/scene{n}_mix.flac'], check=True)

def preview(n, ts): run(PY, 'scripts/render.py', 'pv/f', '--preview', ts, cwd=M(n))

@contextlib.contextmanager
def lock():
    while True:
        if os.path.exists(R + 'ep02/.render.hold'): time.sleep(5); continue      # someone else needs the lock next
        try: os.mkdir(LOCK); break
        except FileExistsError: time.sleep(5)
    try: print('locked', time.strftime('%H:%M:%S'), flush=True); yield
    finally: os.rmdir(LOCK); print('unlocked', time.strftime('%H:%M:%S'), flush=True)

def render(n):
    d = M(n); w = f'audio/scene{n}.wav'
    with lock():
        run(PY, 'scripts/render.py', 'video.mp4', cwd=d, stdout=subprocess.DEVNULL)
        run(PY, 'scripts/captions.py', f'scene{n}.subs.json', 'video.mp4', w, 'cap.mp4', cwd=d)
        run('ffmpeg', '-y', '-v', 'error', '-i', 'video.mp4', '-i', w, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', 'clean.mp4', cwd=d)
    os.replace(d + 'cap.mp4', d + f'scene{n}.mp4'); os.replace(d + 'clean.mp4', d + f'scene{n}.clean.mp4'); os.remove(d + 'video.mp4'); print('DONE scene', n, flush=True)

def join():
    p = lambda n, suf: (M(n) if n in CFG.S else E + f'scene{n}/') + f'scene{n}{suf}'; ss = range(1, CFG.N + 1)
    with lock():
        for suf in ('.mp4', '.clean.mp4'):
            run('sh', R + 'skills/anime-scene/scripts/join_scenes.sh', B + EP + '-bili' + suf, *[p(n, suf) for n in ss])
    subprocess.run([PY, R + 'skills/anime-scene/scripts/export_srt.py', EP + '-bili.mp4', *[p(n, '.mp4') for n in ss]], cwd=B, check=True); print('DONE join', flush=True)

if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'join': join()
    elif c == 'preview': preview(int(sys.argv[2]), sys.argv[3])
    else: {'mirror': mirror, 'sound': sound, 'render': render}[c](int(sys.argv[2]))
