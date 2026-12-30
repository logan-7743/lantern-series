#!/usr/bin/env python3
"""Bilibili cut of episode 1.  Runs each scene's OWN audio / render / caption code with the changes in soft_config.py.  Reads ep01/sceneN and
ep01/music, writes only inside ep01/bili.

    build.py audio N      edited voice clips -> scene sound -> same music stem, gain and limiter as the full cut -> audio/sceneN_mix.wav
    build.py subs N       subs/sceneN.subs.json
    build.py render N OUT [--preview t1,t2]
    build.py captions N CLEAN WAV OUT
    build.py join         all six scenes -> ep01-bili.mp4, ep01-bili.clean.mp4
build_scene.sh N runs the first four under the shared render lock."""
import sys, os, re, json, math, subprocess, types
import numpy as np
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import soft_config as CFG
B = os.path.dirname(HERE) + '/'; E = os.path.dirname(B[:-1]) + '/'
TMP = os.environ.get('BILI_TMP', '/private/tmp/claude-501/s/727487045136/scratchpad/bili12/ep01/'); os.makedirs(TMP, exist_ok=True)
SR = 48000

def rd(p, ch=1): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vn', '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, ch).copy()
def wr(p, x):
    x = np.ascontiguousarray(x, np.float32); ch = 1 if x.ndim == 1 else x.shape[1]
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', str(ch), '-i', '-', '-c:a', 'pcm_f32le' if ch == 1 else 'pcm_s24le', p], input=x.tobytes(), check=True)
def swap(src, pairs, what):
    for old, new in pairs:
        if src.count(old) != 1: sys.exit(f'ERROR {what}: expected exactly one {old!r}, found {src.count(old)} (changed upstream: update soft_config.py)')
        src = src.replace(old, new)
    return src
def fades(x, ms=5):
    k = min(int(ms / 1000 * SR), len(x) // 2); x = x.copy(); w = np.sin(np.linspace(0, np.pi / 2, k)) ** 2; x[:k] *= w; x[-k:] *= w[::-1]; return x
def bleep(d):
    t = np.arange(int(d * SR)) / SR; return fades((np.sin(2 * np.pi * 1000 * t) + 0.12 * np.sin(2 * np.pi * 2000 * t)).astype(np.float32), 6)
def comic():
    """slide whistle up, a wobble at the top, then a two-note bell."""
    d = 0.62; t = np.arange(int(d * SR)) / SR; u = np.clip(t / 0.42, 0, 1); f = 520 * 3.4 ** (u ** 1.3) * (1 + 0.025 * np.sin(2 * np.pi * 14 * t) * (u >= 1))
    ph = 2 * np.pi * np.cumsum(f) / SR; w = (np.sin(ph) + 0.18 * np.sin(2 * ph) + 0.06 * np.sin(3 * ph)) * np.minimum(t / 0.03, 1) * np.clip((d - t) / 0.12, 0, 1)
    out = np.zeros(int(1.7 * SR)); out[:len(t)] += w
    for t0, fr in ((0.60, 2093.0), (0.70, 3136.0)):
        s = np.arange(int(0.95 * SR)) / SR; y = (np.sin(2 * np.pi * fr * s) + 0.35 * np.sin(2 * np.pi * fr * 2.76 * s) * np.exp(-s * 9)) * np.exp(-s * 5.5) * np.minimum(s / 0.002, 1)
        k = int(t0 * SR); out[k:k + len(y)] += 0.8 * y
    return fades(out.astype(np.float32), 4)

def clips(n):
    src = E + f'scene{n}/audio/'; paths = {}
    for lid, pieces in CFG.CLIPS.get(n, {}).items():
        x = rd(src + lid + '.wav')[:, 0]; y = np.zeros_like(x)
        for a, b, at in pieces:
            s = x[int(a * SR):int(b * SR)]
            s = fades(s); k = int(at * SR); s = s[:len(y) - k]; y[k:k + len(s)] += s
        os.makedirs(B + 'audio', exist_ok=True); paths[lid] = B + f'audio/{n}_{lid}.wav'; wr(paths[lid], y)
    return paths

def stage(n, soft):
    """run the scene's audio.py up to its mix block; soft=True with the edited clips."""
    path = E + f'scene{n}/scripts/audio.py'; src = open(path).read(); mark = src.index('# ---------------------------------------------------------------- mix:')
    src = src[:mark]; c = "AU + lid + '.wav'"; assert c in src
    src = src.replace(c, 'CLIP(lid)')
    if soft: src = swap(src, CFG.AUDIO_SWAPS.get(n, []), f'scene{n}/scripts/audio.py')
    own = clips(n) if soft else {}; sys.path.insert(0, os.path.dirname(path)); sys.argv = ['audio.py', '/dev/null']
    ns = {'__name__': 'x', '__file__': path}
    ns['CLIP'] = lambda lid: own.get(lid, E + f'scene{n}/audio/{lid}.wav')
    ns['COMIC'] = lambda t0: ns['add'](comic(), t0, 0.075, 0)
    exec(compile(src, path, 'exec'), ns)
    return ns

def audio(n):
    a, b = stage(n, False), stage(n, True); tt, N, T = a['tt'], a['N'], a['T_END']
    def rms_win(x, w=0.4):
        k = int(w * SR); c = np.cumsum(np.concatenate([[0], x.astype(np.float64) ** 2])); return np.sqrt(np.maximum((c[k:] - c[:-k]) / k, 1e-12))
    v = a['voice']; v_peak = np.abs(v).max(); vr = rms_win(v); v_rms = np.percentile(vr[vr > 1e-3], 95)
    fa = np.stack([a['FL'], a['FR']], 1); f_rms = rms_win(fa.mean(1)).max(); lim = v_rms * 10 ** (6 / 20); g = min(1, lim / f_rms); ceil = v_peak * 10 ** (6 / 20)
    def bus(ns):
        fx = np.tanh(np.stack([ns['FL'], ns['FR']], 1) * g / ceil) * ceil + ns['voice'][:, None]
        return (fx * np.clip(np.minimum(tt / 0.05, (T - tt) / 0.8), 0, 1)[:, None])[:int(T * SR)]
    vb = b['voice'].copy()
    for lid, p, q in CFG.BLEEPS.get(n, []):                                  # after the room echo: the bleep is dry
        k = int((a['L'][lid] + p) * SR); y = bleep(q - p) * v_rms * 1.0; vb[k:k + len(y)] += y
    b['voice'] = vb
    A, Bm = bus(a), bus(b); stem = E + f'scene{n}/audio/scene{n}.sfx_dialogue.wav'
    ref = rd(stem if n == 5 else E + f'scene{n}/audio/scene{n}.wav', 2); m = min(len(A), len(ref)); A, Bm, ref = A[:m], Bm[:m], ref[:m]
    # the scene's loudness pass rides the level over time, so follow it: gain = how loud the full cut is against the rebuild, over 0.1 s
    from scipy.signal import fftconvolve
    f = np.hanning(int(.1 * SR)); f /= f.sum(); ls = lambda a, b: fftconvolve((a.astype(np.float64) * b).sum(1), f, 'same')
    k = (ls(A, ref) / (ls(A, A) + 1e-9)).astype(np.float32)[:, None]; err = ref - k * A
    print(f'scene {n}: rebuild of the full-cut sound matches to {10 * math.log10((err ** 2).mean() / (ref ** 2).mean()):.1f} dB')
    new = k * Bm; diff = k * (Bm - A)                                         # used only around the edits; the original mix stays everywhere else
    # the music pass of ep01/music/build_full.py: same stem (it already holds the gain), same gain, same limiter
    rep = next(s for s in json.load(open(E + 'music/build_report.json'))['scenes'] if s['scene'] == n); gain = 10 ** (rep['mix_gain_db'] / 20)
    st = rd(E + f'music/stems/scene{n}_music.wav', 2); full = rd(E + f'music/mix/scene{n}_mix.wav', 2)
    lims = open(E + 'music/build_full.py').read(); i = lims.index('def limiter('); j = lims.index('# ----', i); ns = {'np': np, 'math': math, 'SR': SR}; exec(lims[i:j], ns)
    def mix(x):
        y = np.zeros_like(st); y[:min(len(x), len(st))] = x[:len(st)]; return ns['limiter'](y * gain + st, rep['limiter_ceiling'])[0]
    chk = mix(ref); print(f'  music mix rebuild matches the full cut to {10 * math.log10(((chk - full) ** 2).mean() / (full ** 2).mean()):.1f} dB')
    out = mix(new); d = np.abs(diff).max(1); w = np.where(d > 1e-4)[0]; keep = full.copy()
    if len(w):                                                                # use the new mix only around the edits, the original mix elsewhere
        env = np.zeros(len(full), np.float32); grp = np.split(w, np.where(np.diff(w) > SR * 0.3)[0] + 1)
        for q in grp:
            p0, p1 = max(0, q[0] - int(.05 * SR)), min(len(env), q[-1] + int(.05 * SR)); env[p0:p1] = 1; r = int(.02 * SR); ra = np.linspace(0, 1, r)
            env[p0 - r:p0] = np.maximum(env[p0 - r:p0], ra); env[p1:p1 + r] = np.maximum(env[p1:p1 + r], ra[::-1][:len(env[p1:p1 + r])]); print(f'  edited {p0 / SR:.2f}-{p1 / SR:.2f} s')
        keep = full * (1 - env[:, None]) + out * env[:, None]
    wr(B + f'audio/scene{n}_mix.wav', keep); print('  peak', round(20 * math.log10(np.abs(keep).max()), 2), 'dBFS')

def subs(n):
    d = json.load(open(E + f'scene{n}/scene{n}.subs.json')); sw = CFG.CAPTIONS.get(n, {}); hit = set(); tg = set(d.get('targets', [])); cues = []
    for c in d['cues']:
        if c['zh'] in sw:
            hit.add(c['zh']); s = sw[c['zh']]
            if s is None: continue
            for f in ('zh', 'py', 'en'): c[f] = s.get(f, c[f])
            c['end'] = round(c['end'] + s.get('end', 0), 3)
            if 'tokens' in s:
                c['tokens'] = [dict(zip('tpe', p.split('|')), **({'target': True} if p.split('|')[0] in tg else {})) for p in s['tokens'].split(' ; ')]
        cues.append(c)
    miss = set(sw) - hit
    if miss: sys.exit(f'ERROR caption lines not found: {miss}')
    for i, c in enumerate(cues): c['i'] = i
    d['cues'] = cues; d['id'] += '-bili'; json.dump(d, open(B + f'subs/scene{n}.subs.json', 'w'), ensure_ascii=False, indent=1); print(f'subs scene {n}: {len(hit)} changed, {len(cues)} captions')

def render(n, argv):
    path = E + f'scene{n}/scripts/render.py'; sys.path.insert(0, os.path.dirname(path)); src = swap(open(path).read(), CFG.RENDER_SWAPS.get(n, []), f'scene{n}/scripts/render.py')
    import times                                                              # mouth flaps follow the edited voice; shot times stay as they are
    for lid, pieces in CFG.CLIPS.get(n, {}).items():
        if n == 4: continue                                                   # he still mouths the bleeped word
        v = times.J[lid]['visemes']; new = [[0, 0]]
        for a, b, at in pieces: new += [[t - a + at, x] for t, x in v if a <= t < b] + [[b - a + at, 0]]
        end = times.speech_end(lid); times.J[lid]['visemes'] = sorted(new, key=lambda q: q[0])
    sys.argv = ['render.py'] + argv; exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})

def captions(n, argv):
    path = E + f'scene{n}/scripts/captions.py'; tmp = TMP + f'caps{n}/'; os.makedirs(tmp, exist_ok=True)
    src, k = re.subn(r'(?m)^TMP = .*$', f'TMP = {tmp!r}', open(path).read()); assert k == 1
    sys.argv = ['captions.py', B + f'subs/scene{n}.subs.json'] + argv; exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})

def probe(p, what='stream=duration', sel='v:0'): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', sel, '-show_entries', what, '-of', 'csv=p=0', p]).split()[0])

def join():
    mixes = []
    for n in CFG.SCENES:
        s = B + f'scenes/scene{n}'
        if n not in CFG.CAPTIONS:
            for suf in ('.mp4', '.clean.mp4', '.subs.json'):
                if os.path.lexists(s + suf): os.remove(s + suf)
                os.symlink(f'../../scene{n}/scene{n}{suf}', s + suf)
            mixes.append(rd(E + f'music/mix/scene{n}_mix.wav', 2))
        else: mixes.append(rd(B + f'audio/scene{n}_mix.wav', 2))
        assert abs(len(mixes[-1]) / SR - probe(s + '.mp4')) < 0.002, f'scene {n}: picture and sound differ in length'
    wav = TMP + 'full.wav'; wr(wav, np.concatenate(mixes)); total = sum(len(m) for m in mixes) / SR
    for suf in ('.mp4', '.clean.mp4'):
        lst = TMP + 'list.txt'; open(lst, 'w').write(''.join(f"file '{os.path.realpath(B + f'scenes/scene{n}{suf}')}'\nduration {len(m) / SR:.6f}\n" for n, m in zip(CFG.SCENES, mixes)))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', wav, '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-t', f'{total:.4f}',
                        '-movflags', '+faststart', B + 'ep01-bili' + suf], check=True)
        print('ep01-bili' + suf, round(probe(B + 'ep01-bili' + suf), 3), 's, scenes', round(total, 3))

if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'join': join()
    else: {'audio': lambda n, a: audio(n), 'subs': lambda n, a: subs(n), 'render': render, 'captions': captions}[c](int(sys.argv[2]), sys.argv[3:])
