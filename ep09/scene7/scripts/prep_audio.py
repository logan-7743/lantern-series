# Ep09 scene 7 (copied from ep03/scene5): tighten long silences inside the TTS lines (pauses only, no words cut) and remap word / viseme timings.
# Writes scene5/audio/<id>.wav (48k mono f32) + scene5/audio/lines2.json.   usage: prep_audio.py
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep09/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import json, subprocess, sys, wave
import numpy as np
E = _R + '/ep09/'
BILI = '--bili' in sys.argv      # the two milder lines live in audio/bili/
AU = OUT = E + 'scene7/audio/' + ('bili/' if BILI else '')
SR = 48000
IDS = ['02', '04', '05', '06', '07', '08', '09', '12', '13', '14', '15', '16', '17']
MAXGAP = {'02': .35, '04': .42, '05': .40, '12': .22, '13': .22, '14': .36, '16': .5}
FIRSTGAP = {}
DEF_GAP = 0.2; TEMPO = 1.0; LEAD = 0.04; TAIL = 0.12
J = json.load(open(AU + 'lines.json'))
LEAD_CUT = {}
SNIP = {}
TRUNC = {}
CUT_AT = {'07': .54}                                     # 7: a level first tone.  Said alone, 真 fell like a fourth tone on every take, so it is the first 真 of a list
SPLIT = {'16': (('16a', 0), ('16b', 1), ('16c', 2))}      # 16: one file per syllable, so that each sits on its own beat

ZHOU = (); KZ = 1.0
def load(p):
    z = f'asetrate={int(24000 * KZ)},aresample=24000,atempo={1 / KZ:.6f},' if p[-6:-4] in ZHOU else ''
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-af', f'{z}atempo={TEMPO}', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                        capture_output=True).stdout, np.float32).copy()
out = {}; rep = []
for lid in IDS:
    x = load(AU + lid + '.mp3'); hop = int(0.01 * SR)
    src = {'words': [[w[0] / TEMPO, w[1] / TEMPO, w[2]] for w in J[lid]['words']], 'visemes': [[v[0] / TEMPO, v[1]] for v in J[lid]['visemes']]}
    if lid in LEAD_CUT:
        tb = [w[0] for w in src['words'] if w[2].startswith(LEAD_CUT[lid])][0] - 0.05
        f = int(0.01 * SR); k1 = int(tb * SR); x = x[k1:].copy(); x[:f] *= np.linspace(0, 1, f)
        src['words'] = [[w[0] - tb, w[1], w[2]] for w in src['words'] if w[0] >= tb]
        vv = [v for v in src['visemes'] if v[0] >= tb]
        src['visemes'] = [[0.0, 0]] + [[v[0] - tb, v[1]] for v in vv]
    if lid in SNIP:   # script-matching cut inside the line: drop [start of word a - pre, start of word b - post]
        a, b, pre, post = SNIP[lid]
        ws = [w[0] for w in src['words']]; ta = [w[0] for w in src['words'] if w[2].startswith(a)][0] - pre
        tb = [w[0] for w in src['words'] if w[2].startswith(b)][0] - post
        f = int(0.01 * SR); k0, k1 = int(ta * SR), int(tb * SR)
        x = np.concatenate([x[:k0] * np.r_[np.ones(k0 - f), np.linspace(1, 0, f)], x[k1:] * np.r_[np.linspace(0, 1, f), np.ones(len(x) - k1 - f)]]).astype(np.float32)
        sh = tb - ta
        src['words'] = [w for w in src['words'] if w[0] < ta] + [[w[0] - sh, w[1], w[2]] for w in src['words'] if w[0] >= tb]
        src['visemes'] = [v for v in src['visemes'] if v[0] < ta] + [[0 if i == 0 else v[0] - sh, v[1]] for i, v in enumerate(vv for vv in src['visemes'] if vv[0] >= tb)]
        src['visemes'] = [v for v in src['visemes'] if v[0] >= 0]
    if lid in TRUNC:   # a line cut off mid-word: keep everything before the named word
        tb = [w[0] for w in src['words'] if w[2].startswith(TRUNC[lid])][0] + 0.02; cut = int(tb * SR); f = int(0.02 * SR)
        x = x[:cut].copy(); x[-f:] *= np.linspace(1, 0, f)
        src['words'] = [w for w in src['words'] if w[0] < tb - 0.02]; src['visemes'] = [v for v in src['visemes'] if v[0] < tb]
    if lid in CUT_AT:
        tb = CUT_AT[lid]; x = x[:int(tb * SR)].copy(); f = int(.03 * SR); x[-f:] *= np.linspace(1, 0, f); src['words'] = [w for w in src['words'][:1]]; src['visemes'] = [v for v in src['visemes'] if v[0] < tb - .04] + [[tb - .04, 0]]
    if lid == '13b':
        r0 = np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, 'same'))[::hop]; th0 = r0.max() * 10 ** (-26 / 20)
        act = np.where(r0 > th0)[0]; gaps = [(a, b) for a, b in zip(act[:-1], act[1:]) if b - a > 4]
        ga, gb = gaps[-1]; cut = int((ga + 2) * hop); f = int(0.015 * SR)
        x = x[:cut].copy(); x[-f:] *= np.linspace(1, 0, f)
        src['words'] = [[src['words'][0][0], cut / SR - src['words'][0][0], '八千八']]; src['visemes'] = [v for v in src['visemes'] if v[0] < cut / SR]
        print('13b cut at', round(cut / SR, 2), 'gaps', [(round(a * .01, 2), round(b * .01, 2)) for a, b in gaps])
    r = np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, 'same'))[::hop]
    thr = max(r.max() * 10 ** (-38 / 20), 1e-4)
    sil = r < thr
    # runs of silence (in frames)
    runs = []; i = 0
    while i < len(sil):
        if sil[i]:
            j = i
            while j < len(sil) and sil[j]: j += 1
            runs.append((i, j)); i = j
        else: i += 1
    mg = MAXGAP.get(lid, DEF_GAP)
    cuts = []   # (t0, t1) source spans removed
    first_in = True
    for a, b in runs:
        t0, t1 = a * 0.01, b * 0.01
        if a == 0: keep = LEAD
        elif b >= len(sil): keep = TAIL
        else:
            keep = FIRSTGAP.get(lid, mg) if first_in and (t1 - t0) > 0.15 else mg
            if (t1 - t0) > 0.15: first_in = False
        if t1 - t0 > keep + 0.03:
            m = (t0 + t1) / 2 if 0 < a and b < len(sil) else (t1 - keep if a == 0 else t0 + keep)
            if 0 < a and b < len(sil): c0, c1 = m - (t1 - t0 - keep) / 2, m + (t1 - t0 - keep) / 2
            elif a == 0: c0, c1 = 0.0, t1 - keep
            else: c0, c1 = t0 + keep, len(x) / SR
            cuts.append((c0, c1))
    def remap(t):
        s = 0.0
        for c0, c1 in cuts:
            if t >= c1: s += c1 - c0
            elif t > c0: s += t - c0
        return t - s
    # build output with 8 ms crossfades at each cut
    segs = []; prev = 0.0
    for c0, c1 in cuts: segs.append((prev, c0)); prev = c1
    segs.append((prev, len(x) / SR))
    fx = int(0.008 * SR); y = np.zeros(0, np.float32)
    for s0, s1 in segs:
        p = x[int(s0 * SR):int(s1 * SR)].copy()
        if len(p) < 2 * fx: continue
        p[:fx] *= np.linspace(0, 1, fx); p[-fx:] *= np.linspace(1, 0, fx)
        y = np.concatenate([y, p])
    with wave.open(OUT + lid + '.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())
    d = dict(J[lid]); d['file'] = lid + '.wav'; d['dur'] = round(len(y) / SR, 3)
    d['words'] = [[round(remap(w[0]), 3), w[1], w[2]] for w in src['words']]
    d['visemes'] = sorted([[round(remap(v[0]), 3), v[1]] for v in src['visemes']])
    out[lid] = d
    rep.append((lid, float(J[lid]['dur']), d['dur'], [(round(a, 2), round(b - a, 2)) for a, b in cuts]))
for lid, parts in SPLIT.items():
    if lid not in out: continue
    d = out[lid]; w = wave.open(OUT + lid + '.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768; w.close()
    for nm, i in parts:
        a = d['words'][i][0] - .04; b = d['words'][i + 1][0] - .05 if i + 1 < len(d['words']) else d['dur']; a = max(0, a); y = x[int(a * SR):int(b * SR)].copy(); f = int(.006 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
        r = np.sqrt(np.convolve(y ** 2, np.ones(480) / 480, 'same')); act = np.where(r > r.max() * .02)[0]; e_ = min(len(y), act[-1] + int(.05 * SR)); y = y[:e_]
        with wave.open(OUT + nm + '.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())
        out[nm] = {**d, 'file': nm + '.wav', 'dur': round(len(y) / SR, 3), 'words': [[round(d['words'][i][0] - a, 3), d['words'][i][1], d['words'][i][2]]], 'visemes': [[round(v[0] - a, 3), v[1]] for v in d['visemes'] if a <= v[0] < a + len(y) / SR]}; rep.append((nm, len(y) / SR, len(y) / SR, []))
json.dump(out, open(OUT + 'lines2.json', 'w'), ensure_ascii=False)
tot0 = tot1 = 0
for lid, a, b, c in rep:
    tot0 += a; tot1 += b
    print(f'{lid:5s} {a:6.2f} -> {b:6.2f}   cuts {c}')
print(f'TOTAL {tot0:.2f} -> {tot1:.2f}')
