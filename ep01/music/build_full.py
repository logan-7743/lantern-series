#!/opt/homebrew/bin/python3.11
# Ep01 music pass + final assembly.  One command:
#     /opt/homebrew/bin/python3.11 ep01/music/build_full.py
# For the scene files that exist right now it (a) fits every cue in cues.json to each scene's current duration,
# captions and shot timings, (b) synthesises the music, ducks it under speech and mixes it under each scene's audio,
# (c) concatenates the six scenes into ep01/ep01-full-music.mp4 (+ .clean.mp4), and (d) measures the result.
# It only READS ep01/sceneN/; everything it writes is in ep01/music/ plus the two output videos.
# Needs: numpy, ffmpeg, ffprobe.  See README.md.
import sys, os, json, re, math, subprocess, hashlib, argparse, tempfile, shutil

try:
    import numpy as np
except ImportError:
    sys.exit('numpy is missing for this interpreter. Run with /opt/homebrew/bin/python3.11 (it has numpy), e.g.\n  /opt/homebrew/bin/python3.11 ' + os.path.abspath(__file__))

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from synth import SR, level_db, filt, shelf, tapestop      # noqa: E402
from score import STYLES                                    # noqa: E402

STEMS, MIX, CACHE, VER = (os.path.join(HERE, d) for d in ('stems', 'mix', '.cache', 'verify'))
TARGET_LUFS, TP_MAX = -16.0, -1.5
WARN = []
USED = set()


def warn(s): WARN.append(s); print('  WARNING:', s)
def run(cmd, **k): return subprocess.run(cmd, capture_output=True, **k)


# ------------------------------------------------------------------ media helpers
def probe_dur(path, stream='v:0', wait=90):
    """Stream duration in seconds.  Another job may be rewriting the file right now, so retry for a while before giving up."""
    import time
    for i in range(max(1, wait // 5)):
        for args in (['-select_streams', stream, '-show_entries', 'stream=duration'], ['-show_entries', 'format=duration']):
            r = run(['ffprobe', '-v', 'error'] + args + ['-of', 'csv=p=0', path])
            try: return float(r.stdout.decode().strip().split('\n')[0])
            except ValueError: pass
        print(f'  {os.path.basename(path)} is not readable yet (being re-rendered?), retrying...'); time.sleep(5)
    sys.exit(f'{path} is not a readable media file (still being written, or broken). Re-run when the scene render has finished.')


def load_audio(path, n=None):
    raw = run(['ffmpeg', '-v', 'error', '-i', path, '-vn', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']).stdout
    x = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
    if n is not None:
        x = x[:n] if len(x) >= n else np.concatenate([x, np.zeros((n - len(x), 2), np.float32)])
    return x


def write_wav(path, x):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', path], stdin=subprocess.PIPE)
    p.communicate(np.ascontiguousarray(x, np.float32).tobytes())
    if p.returncode: sys.exit('ffmpeg failed writing ' + path)


def loudness(path_or_array):
    """(integrated LUFS, true peak dBTP) by ffmpeg's EBU R128 meter."""
    tmp = None
    if not isinstance(path_or_array, str):
        tmp = tempfile.NamedTemporaryFile(suffix='.wav', delete=False).name; write_wav(tmp, path_or_array); path = tmp
    else: path = path_or_array
    err = run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-']).stderr.decode(errors='replace')
    if tmp: os.unlink(tmp)
    s = err[err.rfind('Summary:'):]
    i = re.search(r'I:\s+(-?[\d.]+|-inf) LUFS', s); p = re.search(r'Peak:\s+(-?[\d.]+|-inf) dBFS', s)
    f = lambda m: float(m.group(1)) if m and m.group(1) != '-inf' else -120.0
    return f(i), f(p)


def limiter(x, ceil_db):
    """Look-ahead peak limiter (block max over +-5 ms, smoothed), transparent when nothing exceeds the ceiling."""
    c = 10 ** (ceil_db / 20); pk = np.abs(x).max(1)
    if pk.max() <= c: return x, 0
    blk = 48; nb = int(math.ceil(len(pk) / blk)); pad = np.zeros(nb * blk, np.float32); pad[: len(pk)] = pk
    bm = pad.reshape(nb, blk).max(1); w = 6
    ext = np.concatenate([np.zeros(w, np.float32), bm, np.zeros(w, np.float32)])
    sm = np.lib.stride_tricks.sliding_window_view(ext, 2 * w + 1).max(1)
    g = np.minimum(1.0, c / np.maximum(sm, 1e-9)); g = np.repeat(g, blk)[: len(pk)]
    k = 2 * blk; cs = np.cumsum(np.concatenate([np.full(k, g[0]), g, np.full(k, g[-1])]))
    gs = np.minimum(g, (cs[2 * k:] - cs[:-2 * k])[: len(g)] / (2 * k))
    return (x * gs[:, None]).astype(np.float32), int((pk > c).sum())


# ------------------------------------------------------------------ scene facts + anchors
DUMP = r'''
import json, sys
sys.path.insert(0, '.')
import times
v, shots = {}, {}
for k, x in vars(times).items():
    if k.startswith('_') or k == 'J': continue
    if isinstance(x, (int, float)) and not isinstance(x, bool): v[k] = float(x)
    elif isinstance(x, dict):
        for kk, xx in x.items():
            if isinstance(xx, (int, float)) and not isinstance(xx, bool): v['%s.%s' % (k, kk)] = float(xx)
    elif isinstance(x, (list, tuple)) and x and all(isinstance(e, (list, tuple)) and len(e) >= 2 and isinstance(e[0], str) and isinstance(e[1], (int, float)) for e in x):
        for e in x: shots.setdefault(e[0], float(e[1]))
print(json.dumps({'vars': v, 'shots': shots}))
'''


class Scene:
    def __init__(self, n):
        self.n = n; d = os.path.join(EP, f'scene{n}'); self.dir = d
        self.video = os.path.join(d, f'scene{n}.mp4'); self.clean = os.path.join(d, f'scene{n}.clean.mp4')
        if not os.path.exists(self.video): sys.exit(f'missing {self.video}')
        self.dur = probe_dur(self.video); self.N = int(round(self.dur * SR))
        self.subs = []
        sp = os.path.join(d, f'scene{n}.subs.json')
        if os.path.exists(sp):
            for c in json.load(open(sp)).get('cues', []):
                if 'start' in c and 'end' in c: self.subs.append((float(c['start']), float(c['end']), c.get('zh') or ''.join(t.get('t', '') for t in c.get('tokens', [])), c.get('s', '')))
        else: warn(f'scene {n}: no subs.json, music will not be ducked and sub: anchors will fail')
        if self.subs and max(e for _, e, _, _ in self.subs) > self.dur + 0.5: warn(f'scene {n}: subs.json runs past the end of the video (subs and video are out of step, probably mid-edit)')
        self.vars, self.shots, self.vars_ok = {}, {}, False
        tp = os.path.join(d, 'scripts', 'times.py')
        if os.path.exists(tp):
            r = run([sys.executable, '-c', DUMP], cwd=os.path.dirname(tp), env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
            try:
                j = json.loads(r.stdout.decode().strip().split('\n')[-1]); self.vars, self.shots = j['vars'], j['shots']
                te = self.vars.get('T_END')
                # times.py is only trusted while it still describes the rendered file (same end time, caption cues at the line starts)
                self.vars_ok = te is not None and abs(te - self.dur) < 0.2
                if not self.vars_ok: warn(f'scene {n}: times.py T_END={te} but the video is {self.dur:.2f}s (stale script or mid-edit); using caption anchors only')
            except Exception as e:
                warn(f'scene {n}: could not read scripts/times.py ({type(e).__name__}); using caption anchors only')
        # audio source: scene 5 prefers the stem that has no musical stings
        self.stem_used = False; src = self.video
        st = os.path.join(d, 'audio', f'scene{n}.sfx_dialogue.wav')
        if os.path.exists(st):
            if abs(probe_dur(st, 'a:0') - self.dur) < 0.15 and os.path.getmtime(st) >= os.path.getmtime(self.video) - 3600:
                src = st; self.stem_used = True
            else: warn(f'scene {n}: sfx_dialogue stem does not match the video (duration or age); using the scene mix')
        self.audio_src = src; self.audio = load_audio(src, self.N)

    ANCH = re.compile(r'^(var|shot|sub|scene):(.*?)(?:@(start|end|[0-9.]+))?([+-][0-9.]+)?$')

    def resolve1(self, a):
        m = self.ANCH.match(a)
        if not m: raise ValueError('bad anchor ' + a)
        kind, name, at, off = m.groups(); off = float(off or 0)
        if kind == 'scene': return (0.0 if name == 'start' else self.dur) + off
        if kind == 'var': return self.vars[name] + off if self.vars_ok and name in self.vars else None
        if kind == 'shot': return self.shots[name] + off if self.vars_ok and name in self.shots else None
        for s, e, zh, _ in self.subs:
            if name in zh:
                return (s if at in (None, 'start') else e if at == 'end' else s + float(at) * (e - s)) + off
        return None

    def resolve(self, anchors):
        """first anchor that resolves -> (time, anchor used, index)"""
        for i, a in enumerate(anchors if isinstance(anchors, list) else [anchors]):
            t = self.resolve1(a)
            if t is not None: return min(max(t, 0.0), self.dur), a, i
        return None, None, -1


# ------------------------------------------------------------------ cue fitting + rendering
def fit_cues(sc, sheet):
    dfl = sheet['defaults']; out = []
    for c in sheet['scenes'].get(str(sc.n), []):
        c = dict(dfl, **c)
        if c.get('needs_stem') and not sc.stem_used:
            warn(f"{c['id']}: skipped, the scene mix already carries its own sting here (no usable stem)"); continue
        t0, a0, i0 = sc.resolve(c['start']); t1, a1, i1 = sc.resolve(c['end'])
        if t0 is None or t1 is None: warn(f"{c['id']}: no anchor resolved, cue skipped"); continue
        if out and t0 < out[-1]['t1'] and not c.get('layer'): out[-1]['t1'] = t0
        if t1 - t0 < c.get('min', 0.4): warn(f"{c['id']}: only {t1 - t0:.2f}s between its anchors, cue skipped"); continue
        marks = {}
        for name, items in c.get('marks', {}).items():
            ts = [sc.resolve(it)[0] for it in items]
            marks[name] = [round(t - t0, 3) for t in ts if t is not None and t0 <= t < t1]
        c.update(t0=t0, t1=t1, a0=a0, a1=a1, fallback=(i0 > 0 or i1 > 0), rmarks=marks); out.append(c)
    return [c for c in out if c['t1'] - c['t0'] >= c.get('min', 0.4)]


def code_sig():
    h = hashlib.sha1()
    for f in ('synth.py', 'score.py'): h.update(open(os.path.join(HERE, f), 'rb').read())
    return h.hexdigest()[:10]


def render_cue(c, sig):
    dur = round(c['t1'] - c['t0'], 3)
    key = hashlib.sha1(json.dumps([sig, c['style'], dur, c.get('params', {}), c['rmarks']], sort_keys=True).encode()).hexdigest()[:16]
    path = os.path.join(CACHE, key + '.npy')
    USED.add(key)
    if os.path.exists(path): return np.load(path)
    x = STYLES[c['style']](dur, c.get('params', {}), c['rmarks']).astype(np.float32)
    np.save(path, x); return x


def speech_mask(sc):
    """0..1 envelope: 1 while a caption cue is being spoken, ramping down 0.25 s before and up over 0.45 s after."""
    iv = []
    for s, e, _, _ in sorted(sc.subs):
        a, b = s - 0.05, e + 0.10
        if iv and a - iv[-1][1] < 0.5: iv[-1][1] = max(iv[-1][1], b)
        else: iv.append([a, b])
    t = np.arange(sc.N) / SR; m = np.zeros(sc.N, np.float32)
    for a, b in iv:
        m = np.maximum(m, np.interp(t, [a - 0.25, a, b, b + 0.45], [0, 1, 1, 0]).astype(np.float32))
    return m, iv


def build_scene(sc, sheet, sig):
    cues = fit_cues(sc, sheet); raw = np.zeros((sc.N, 2), np.float32); duck = np.zeros(sc.N, np.float32)
    mask, iv = speech_mask(sc)
    for c in cues:
        x = render_cue(c, sig); dur = c['t1'] - c['t0']; nd = int(dur * SR)
        x = shelf(filt(x, 40.0, 16000.0), 70.0, -7.0, 1.0)             # tame the sub-bass so the level is set by what small speakers can play
        g = 10 ** ((c['level'] - level_db(x[:nd])) / 20)
        g = min(g, 0.6 / max(1e-6, float(np.abs(x).max())))          # keep transients below about -4.5 dBFS
        x = x * g; mode = c['end_mode']; t = np.arange(len(x)) / SR
        if mode == 'tapestop': tp = min(c.get('tape', 0.6), dur * 0.5); x = tapestop(x, dur - tp, tp); x[nd:] = 0
        elif mode == 'fade': fo = min(c.get('fade_out', 0.5), dur * 0.5); x = x * np.clip((dur - t) / fo, 0, 1)[:, None]
        elif mode == 'ring': rg = c.get('ring', 1.0); x = x * np.clip((dur + rg - t) / max(rg, 0.05), 0, 1)[:, None] ** 2
        else: x = x * np.clip((dur - t) / 0.025, 0, 1)[:, None]      # cut: 25 ms fade so the stop is clean, not a click
        x = x * np.clip(t / max(c['fade_in'], 0.005), 0, 1)[:, None]
        k0 = int(c['t0'] * SR); n = min(len(x), sc.N - k0)
        raw[k0:k0 + n] += x[:n]
        k1 = min(sc.N, k0 + nd); duck[k0:k1] = np.maximum(duck[k0:k1], c['duck_db'])
        c['k0'], c['k1'] = k0, k1
    nz = duck > 0
    if nz.any():                                                     # forward-fill duck depth into gaps (tails)
        idx = np.where(nz, np.arange(sc.N), 0); np.maximum.accumulate(idx, out=idx); duck = duck[idx]
    raw = shelf(raw, 2500.0, -3.0, 1.0)                              # small presence dip to leave room for speech
    raw *= 10 ** (sheet['defaults'].get('music_trim_db', 0.0) / 20)
    raw *= np.clip((sc.N - np.arange(sc.N)) / (0.03 * SR), 0, 1)[:, None].astype(np.float32)   # no click at the scene cut
    stem = raw * (10 ** (-duck * mask / 20))[:, None]
    # hard guarantee: in every spoken stretch the music sits at least margin_db under the scene's own audio
    margin = sheet['defaults']['margin_db']; t = np.arange(sc.N) / SR; capped = 0
    for _ in range(2):
        for s0, e0, _zh, _who in sc.subs:
            ka, kb = max(0, int(s0 * SR)), min(sc.N, int(e0 * SR))
            if kb - ka < 2400: continue
            d = level_db(sc.audio[ka:kb]); m = level_db(stem[ka:kb])
            if m > d - margin + 0.05:
                extra = d - margin - m; capped += 1
                stem *= (10 ** (extra * np.interp(t, [s0 - 0.3, s0 - 0.05, e0 + 0.1, e0 + 0.5], [0, 1, 1, 0]) / 20))[:, None].astype(np.float32)
    mix = sc.audio + stem
    before, tp_before = loudness(sc.audio)
    l0, _ = loudness(mix); gain = 10 ** ((TARGET_LUFS - l0) / 20); mix = mix * gain
    ceil_db = -2.3; lim = 0
    for _ in range(6):
        y, lim = limiter(mix, ceil_db); after, tp = loudness(y)
        if tp <= TP_MAX - 0.3: break
        ceil_db -= 0.4
    mix = y
    write_wav(os.path.join(STEMS, f'scene{sc.n}_music.wav'), stem * gain)
    write_wav(os.path.join(STEMS, f'scene{sc.n}_music_unducked.wav'), raw)
    write_wav(os.path.join(MIX, f'scene{sc.n}_mix.wav'), mix)
    rep = verify_scene(sc, cues, raw, stem, mix, iv)
    rep.update(lufs_before=before, tp_before=tp_before, lufs_after=after, tp_after=tp, mix_gain_db=20 * math.log10(gain), limiter_ceiling=ceil_db,
               limited_samples=lim, capped_lines=capped, audio_source=os.path.relpath(sc.audio_src, EP), times_py_trusted=sc.vars_ok, duration=sc.dur)
    return mix, rep


# ------------------------------------------------------------------ measurements
def verify_scene(sc, cues, raw, stem, mix, iv):
    sp = np.zeros(sc.N, bool)
    for a, b in iv: sp[max(0, int(a * SR)):min(sc.N, int(b * SR))] = True
    ratios = []
    for s, e, zh, who in sc.subs:
        ka, kb = int(s * SR), min(sc.N, int(e * SR))
        m = level_db(stem[ka:kb])
        if kb - ka > 2400 and m > -90: ratios.append((level_db(sc.audio[ka:kb]) - m, s, zh))
    rows = []
    for c in cues:
        k0, k1 = c['k0'], c['k1']; seg = stem[k0:k1]; g = ~sp[k0:k1]
        rows.append(dict(id=c['id'], style=c['style'], start=round(c['t0'], 2), end=round(c['t1'], 2), start_anchor=c['a0'], end_anchor=c['a1'], used_fallback=c['fallback'],
                         end_mode=c['end_mode'], marks=c['rmarks'], desc=c['desc'],
                         gap_seconds=round(float(g.sum()) / SR, 2), gap_level_db=round(level_db(seg[g]), 1) if g.sum() > 4800 else None,
                         speech_level_db=round(level_db(seg[~g]), 1) if (~g).sum() > 4800 else None,
                         # the cue must really stop where intended: level in the 150 ms after the end vs. the last 300 ms inside
                         after_end_db=round(level_db(stem[k1 + 2400:k1 + 9600]), 1) if c['end_mode'] in ('cut', 'tapestop') and k1 + 9600 <= sc.N else None))
    X = np.abs(np.fft.rfft(stem.mean(1))) ** 2; f = np.fft.rfftfreq(sc.N, 1 / SR); tot = X.sum() + 1e-20
    music_t = sum(c['t1'] - c['t0'] for c in cues)
    return dict(scene=sc.n, cues=rows,
                speech_margin_min_db=round(min(r[0] for r in ratios), 1) if ratios else None,
                speech_margin_median_db=round(float(np.median([r[0] for r in ratios])), 1) if ratios else None,
                speech_margin_worst_line=min(ratios)[2] if ratios else None, lines_with_music=len(ratios), lines_total=len(sc.subs),
                music_coverage=round(music_t / sc.dur, 2), silence_seconds=round(sc.dur - music_t, 1),
                stem_dc=float(np.abs(stem.mean(0)).max()), stem_frac_below_20hz=float(X[f < 20].sum() / tot), stem_frac_below_120hz=float(X[f < 120].sum() / tot), stem_frac_above_16khz=float(X[f > 16000].sum() / tot),
                stem_peak_db=round(20 * math.log10(float(np.abs(stem).max()) + 1e-9), 1), mix_peak_db=round(20 * math.log10(float(np.abs(mix).max()) + 1e-9), 1),
                mix_clipped_samples=int((np.abs(mix) >= 0.999).sum()))


def write_cue_sheet(reps, sheet):
    L = ['# Ep01 music cue sheet', '',
         'Generated by `build_full.py` from `cues.json` on every run. Edit `cues.json`, not this file.', '',
         'Cues are anchored to shots (`var:` / `shot:` from each scene\'s `scripts/times.py`) and to caption cues (`sub:` from `sceneN.subs.json`), never to absolute episode times.',
         'The times below are scene-relative and are what those anchors resolved to in the last build.', '',
         'Main theme: G major, opens G-C-D-G (the same figure as the scene 1 title SFX). It appears as: title sting (s1_title), taxi button (s1_taxi_out), music box (s2_lullaby), quoted in the demo payoff (s3_payoff), hero version in D (s4_reveal, s5_triangle), warm version (s5_release, s6_deal, s6_walk), end card (s6_endcard).', '']
    for r in reps:
        L += [f"## Scene {r['scene']} ({r['duration']:.2f} s, music on {int(r['music_coverage'] * 100)}%, {r['silence_seconds']} s without music)", '',
              '| cue | style | in | out | ends | start anchor | end anchor | what it is |', '|---|---|---|---|---|---|---|---|']
        for c in r['cues']:
            L.append(f"| {c['id']} | {c['style']} | {c['start']:.2f} | {c['end']:.2f} | {c['end_mode']} | `{c['start_anchor']}` | `{c['end_anchor']}` | {c['desc']}{' (FALLBACK anchor used)' if c['used_fallback'] else ''} |")
        L.append('')
    skipped = [c['id'] for n, cs in sheet['scenes'].items() for c in cs if c['id'] not in {x['id'] for r in reps for x in r['cues']} and any(r['scene'] == int(n) for r in reps)]
    if skipped: L += ['Cues skipped in the last build: ' + ', '.join(skipped), '']
    open(os.path.join(HERE, 'cues.md'), 'w').write('\n'.join(L))


def spectrograms(scenes):
    for n in scenes:
        run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(STEMS, f'scene{n}_music_unducked.wav'), '-lavfi', 'showspectrumpic=s=1600x500:legend=1:scale=log:fscale=log', os.path.join(VER, f'scene{n}_music_spectrogram.png')])


# ------------------------------------------------------------------ final assembly
def assemble(scenes, full, reencode):
    wav = os.path.join(MIX, 'ep01_full_mix.wav'); write_wav(wav, full)
    res = {}
    for label, attr, out in (('captions', 'video', os.path.join(EP, 'ep01-full-music.mp4')), ('clean', 'clean', os.path.join(EP, 'ep01-full-music.clean.mp4'))):
        files = [getattr(s, attr) for s in scenes]
        miss = [f for f in files if not os.path.exists(f)]
        if miss: warn(f'{label}: missing {miss}, output skipped'); continue
        for s, f in zip(scenes, files):
            if abs(probe_dur(f) - s.dur) > 0.05: warn(f'{label}: {os.path.basename(f)} is {probe_dur(f):.2f}s but scene{s.n}.mp4 is {s.dur:.2f}s (one of them is stale); audio may drift in this output')
        lst = os.path.join(MIX, f'concat_{label}.txt')
        # 'duration' pins each scene to its VIDEO length; otherwise the demuxer uses the container length (audio can be a few ms longer) and later scenes drift
        open(lst, 'w').write(''.join("file '%s'\nduration %.6f\n" % (f.replace("'", "'\\''"), s.dur) for s, f in zip(scenes, files)))
        total = sum(s.dur for s in scenes); tmp = out + '.tmp.mp4'
        for attempt in (['-c:v', 'copy'], ['-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p']):
            if reencode and attempt[1] == 'copy': continue
            r = run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', wav, '-map', '0:v:0', '-map', '1:a:0'] + attempt +
                    ['-c:a', 'aac', '-b:a', '256k', '-t', f'{total:.4f}', '-movflags', '+faststart', tmp])
            ok = r.returncode == 0 and os.path.exists(tmp) and abs(probe_dur(tmp) - total) < 0.1 and \
                not run(['ffmpeg', '-v', 'error', '-i', tmp, '-f', 'null', '-']).stderr.strip()
            if ok: break
            warn(f"{label}: {'stream copy' if attempt[1] == 'copy' else 're-encode'} failed or did not decode cleanly: {r.stderr.decode(errors='replace')[-300:]}")
        if not ok: continue
        os.replace(tmp, out)
        lufs, tp = loudness(out)
        res[label] = dict(frames=int(run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=nb_frames', '-of', 'csv=p=0', out]).stdout.decode().strip() or 0), path=out, video='copy' if attempt[1] == 'copy' else 'x264 crf 18', duration=probe_dur(out), audio_duration=probe_dur(out, 'a:0'), expected=total, lufs=lufs, true_peak=tp)
    return res


def main():
    ap = argparse.ArgumentParser(description='Fit, synthesise and mix the ep01 score, then assemble the full episode.')
    ap.add_argument('--scenes', default='1,2,3,4,5,6', help='scenes to include, e.g. 1,2,3 (default all six)')
    ap.add_argument('--no-video', action='store_true', help='stop after the per-scene mixes and measurements')
    ap.add_argument('--reencode', action='store_true', help='re-encode video at crf 18 instead of stream copy')
    ap.add_argument('--no-cache', action='store_true', help='re-synthesise every cue')
    a = ap.parse_args()
    for d in (STEMS, MIX, CACHE, VER): os.makedirs(d, exist_ok=True)
    if a.no_cache: shutil.rmtree(CACHE); os.makedirs(CACHE)
    sheet = json.load(open(os.path.join(HERE, 'cues.json'))); sig = code_sig()
    scenes, mixes, reps = [], [], []
    for n in [int(x) for x in a.scenes.split(',')]:
        print(f'scene {n}:'); sc = Scene(n); mix, rep = build_scene(sc, sheet, sig)
        scenes.append(sc); mixes.append(mix); reps.append(rep)
        print(f"  {rep['duration']:.2f}s  {len(rep['cues'])} cues  LUFS {rep['lufs_before']:.1f} -> {rep['lufs_after']:.1f}  TP {rep['tp_before']:.1f} -> {rep['tp_after']:.1f} dBTP  "
              f"speech margin min {rep['speech_margin_min_db']} / median {rep['speech_margin_median_db']} dB  clipped {rep['mix_clipped_samples']}")
    write_cue_sheet(reps, sheet); spectrograms([s.n for s in scenes])
    report = dict(target_lufs=TARGET_LUFS, true_peak_max=TP_MAX, scenes=reps, warnings=WARN)
    if not a.no_video:
        full = np.concatenate(mixes)
        for _ in range(3):                                           # AAC can overshoot the true peak slightly: trim and re-encode if it does
            out = assemble(scenes, full, a.reencode)
            worst = max([o['true_peak'] for o in out.values()] or [-99])
            if worst <= TP_MAX: break
            full = full * 10 ** (-(worst - TP_MAX + 0.15) / 20)
        report['outputs'] = out
        for k, o in out.items():
            print(f"{k}: {o['path']}\n  video {o['video']}, {o['duration']:.2f}s (audio {o['audio_duration']:.2f}s, expected {o['expected']:.2f}s), {o['lufs']:.1f} LUFS, true peak {o['true_peak']:.1f} dBTP")
    if len(scenes) == 6:                                             # drop cached cue renders no longer used by any scene
        for f in os.listdir(CACHE):
            if f[:-4] not in USED: os.unlink(os.path.join(CACHE, f))
    json.dump(report, open(os.path.join(HERE, 'build_report.json'), 'w'), ensure_ascii=False, indent=1)
    if WARN: print('\nWARNINGS:\n  ' + '\n  '.join(WARN))
    print('report: ' + os.path.join(HERE, 'build_report.json'))


if __name__ == '__main__':
    main()
